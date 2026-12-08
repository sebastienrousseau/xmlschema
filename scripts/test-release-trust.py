#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Exercise release trust boundaries without credentials or publication."""
import os
from pathlib import Path
import re
import subprocess
import tempfile
import textwrap
import tomllib
import unittest

ROOT = Path(__file__).resolve().parent.parent
# The approved release signers: the original ED25519 key, from 0.0.18
# the maintainer's Secretive (Secure Enclave) ECDSA key, and from 0.0.21
# the CachyOS workstation's ED25519 key. Every entry names the noreply
# address.
SIGNER = ('sebastienrousseau@users.noreply.github.com namespaces="git" ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIDjGRQyeM79nAb4GHcpGzXMKq7HE3xyEOev4gVsnBN1e\n'
          'sebastienrousseau@users.noreply.github.com namespaces="git" ecdsa-sha2-nistp256 AAAAE2VjZHNhLXNoYTItbmlzdHAyNTYAAAAIbmlzdHAyNTYAAABBBPreWyAFLkagDnH3b494TeKWSaFWAhpZEvF5QZKxBZygMT1vbfbfLf4HPRwnmAp0lODna8RLaO7uG5D0c885V6M=\n'
          'sebastienrousseau@users.noreply.github.com namespaces="git" ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIDpyzi+T8b2k/LF5b5F4LpczG41nhKAa+DksbII8NDEq\n')


def run(args, cwd, env):
    return subprocess.run(args, cwd=cwd, env=env, check=True,
                          text=True, capture_output=True, timeout=30)


class ReleaseTrust(unittest.TestCase):
    def setUp(self):
        self.workflow = (ROOT / ".github/workflows/release.yml").read_text()
        self.crate = tomllib.loads((ROOT / "Cargo.toml").read_text())["package"]["name"]

    def test_oidc_is_the_only_publication_credential(self):
        self.assertNotIn("secrets.CARGO_REGISTRY_TOKEN", self.workflow)
        self.assertIn("id-token: write", self.workflow)
        self.assertIn("contents: read", self.workflow)
        self.assertIn("uses: rust-lang/crates-io-auth-action@3268eb413133e2960fa4ae0e963ca76380c54cd9", self.workflow)
        self.assertIn("CARGO_REGISTRY_TOKEN: ${{ steps.auth.outputs.token }}", self.workflow)
        auth = self.workflow.index("id: auth")
        self.assertLess(self.workflow.index("run: cargo test --locked"), auth)
        self.assertLess(auth, self.workflow.index("run: cargo publish --locked"))
        self.assertIn("fetch-depth: 0", self.workflow)

    def test_approved_public_signer(self):
        path = ROOT / ".github/allowed_signers"
        self.assertTrue(path.is_file(), "missing approved public signer")
        self.assertEqual(path.read_text(), SIGNER)

    def test_real_signed_tag_gate(self):
        marker = "- name: The tag must be signed by a listed key"
        self.assertIn(marker, self.workflow)
        self.assertLess(self.workflow.index(marker), self.workflow.index("id: published"))
        block = self.workflow.split(marker, 1)[1].split("\n      - ", 1)[0]
        script = textwrap.dedent(block.split("run: |\n", 1)[1])
        env = dict(os.environ, GIT_CONFIG_NOSYSTEM="1",
                   GIT_CONFIG_GLOBAL=os.devnull, GITHUB_REF_NAME="v0.0.11")
        with tempfile.TemporaryDirectory() as folder:
            fixture = Path(folder)
            run(["git", "init", "-q", "."], fixture, env)
            for key, kind in (("trusted", "ed25519"), ("untrusted", "ed25519"),
                              ("trusted_ecdsa", "ecdsa")):
                run(["ssh-keygen", "-q", "-t", kind, "-N", "",
                     "-f", str(fixture / key)], fixture, env)
            settings = {"user.name": "Release test", "user.email": "test@example.invalid",
                        "gpg.format": "ssh", "commit.gpgsign": "false",
                        "tag.gpgsign": "false", "core.hooksPath": os.devnull,
                        "user.signingkey": str(fixture / "trusted")}
            for name, value in settings.items():
                run(["git", "config", name, value], fixture, env)
            run(["git", "commit", "-q", "--allow-empty", "-m", "fixture"], fixture, env)
            (fixture / ".github").mkdir()
            (fixture / ".github/allowed_signers").write_text("".join(
                'test@example.invalid namespaces="git" '
                + (fixture / (key + ".pub")).read_text().strip() + "\n"
                for key in ("trusted", "trusted_ecdsa")))
            cases = [
                (["-s", "-m", self.crate + " v0.0.11"], True),
                (["-s", "-m", "wrong v0.0.11"], False),
                (["-a", "-m", self.crate + " v0.0.11"], False),
                ([], False),
                # An ECDSA signer, the Secretive key type, verifies too.
                (["-s", "-u", str(fixture / "trusted_ecdsa"),
                  "-m", self.crate + " v0.0.11"], True),
                (["-s", "-u", str(fixture / "untrusted"),
                  "-m", self.crate + " v0.0.11"], False),
            ]
            for args, accepted in cases:
                with self.subTest(args=args):
                    run(["git", "tag", *args, "v0.0.11"], fixture, env)
                    result = subprocess.run(["bash", "-euo", "pipefail", "-c", script],
                                            cwd=fixture, env=env, text=True,
                                            capture_output=True, timeout=30)
                    self.assertEqual(result.returncode == 0, accepted, result.stderr)
                    run(["git", "tag", "-d", "v0.0.11"], fixture, env)


if __name__ == "__main__":
    unittest.main()
