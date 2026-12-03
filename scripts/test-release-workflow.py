#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Validate dependency ordering and failure propagation without publishing."""
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
import tomllib
import unittest

ROOT = Path(__file__).resolve().parent.parent
PROVENANCE_NAME = "xmlschema"
FAMILY = {"oxml", "xmlschema", "oxml-json"}


class ReleaseWorkflow(unittest.TestCase):
    def setUp(self):
        self.workflow = (ROOT / ".github/workflows/release.yml").read_text()
        self.manifest = tomllib.loads((ROOT / "Cargo.toml").read_text())

    def test_prerequisites_precede_compilation(self):
        dependencies = FAMILY & self.manifest.get("dependencies", {}).keys()
        wait = "- name: Wait for the crates this one depends on"
        if not dependencies:
            self.assertNotIn(wait, self.workflow)
            return
        self.assertIn(wait, self.workflow)
        self.assertLess(self.workflow.index(wait), self.workflow.index("run: cargo test"))
        block = self.workflow.split(wait, 1)[1].split("\n      - ", 1)[0]
        match = re.search(r"for dep in ([^;]+); do", block)
        self.assertIsNotNone(match)
        self.assertEqual(set(match[1].split()), dependencies)

    def test_publication_failures_are_not_ignored(self):
        self.assertNotIn("continue-on-error: true", self.workflow)
        self.assertNotIn("publish with scripts/publish.sh", self.workflow)

    def test_shared_actions_match_ci_workflow_pins(self):
        ci_workflow = (ROOT / ".github/workflows/ci.yml").read_text()
        ci_pins = dict(re.findall(r"uses:\s+([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)@([0-9a-f]{40})", ci_workflow))
        for action, sha in re.findall(r"uses:\s+([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)@([0-9a-f]{40})", self.workflow):
            if action in ci_pins:
                self.assertEqual(sha, ci_pins[action], f"{action} pin in release.yml differs from ci.yml")


class ReleaseProvenance(unittest.TestCase):
    """The attestation ships as release assets; every asset is checksummed."""

    def setUp(self):
        self.workflow = (ROOT / ".github/workflows/release.yml").read_text()

    def run_step(self, name, cwd, env):
        body = self.workflow.split(f"      - name: {name}\n", 1)[1]
        body = body.split("        run: |\n", 1)[1]
        lines = []
        for line in body.splitlines():
            if line and not line.startswith("          "):
                break
            lines.append(line[10:])
        script = "\n".join(lines)
        # Resolve only what Actions would: the preflight job's output,
        # where the workflow has that job. Any other ${{ }} is left for
        # bash to reject, so a step reading a missing output fails here.
        if "\n  preflight:\n" in self.workflow:
            script = script.replace("${{ needs.preflight.outputs.version }}", "0.0.0")
        subprocess.run(["bash", "-euo", "pipefail", "-c", script], cwd=cwd,
                       env={**env, "GITHUB_REF_NAME": "v0.0.0"}, check=True)

    def test_bundle_and_envelope_are_attached(self):
        self.assertIn("      - id: provenance\n"
                      "        uses: actions/attest-build-provenance@",
                      self.workflow)
        envelope = {"payload": "e30=", "payloadType": "application/vnd.in-toto+json",
                    "signatures": [{"sig": "AA=="}]}
        with tempfile.TemporaryDirectory() as tmp:
            bundle = Path(tmp, "bundle.json")
            bundle.write_text(json.dumps({
                "mediaType": "application/vnd.dev.sigstore.bundle.v0.3+json",
                "verificationMaterial": {}, "dsseEnvelope": envelope}))
            Path(tmp, "dist").mkdir()
            self.run_step("Attach the provenance", tmp,
                          {**os.environ, "BUNDLE": str(bundle)})
            dist = Path(tmp, "dist")
            self.assertEqual((dist / f"{PROVENANCE_NAME}-0.0.0.sigstore.json").read_text(),
                             bundle.read_text())
            lines = (dist / f"{PROVENANCE_NAME}-0.0.0.intoto.jsonl").read_text().splitlines()
            self.assertEqual([json.loads(line) for line in lines], [envelope])

    def test_checksums_cover_every_asset(self):
        compose = self.workflow.split("      - name: Compose the release page\n", 1)[1]
        block = compose.split("echo '```text'\n", 1)[1].split("echo '```'\n", 1)[0]
        self.assertEqual(block.strip(), "(cd dist && sha256sum -- *)")


if __name__ == "__main__":
    unittest.main()
