#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Guard the publishing Scorecard workflow contract without dependencies.

Publishing to the OpenSSF API only succeeds while the workflow passes the
Scorecard webapp's verification, and a rejection shows up as a missing
badge, not a red build. These tests hold the file to the same rules.
"""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
ACTION = re.compile(r'uses: ossf/scorecard-action@[0-9a-f]{40}\b')
# The only `uses:` names the webapp accepts in the analysis job.
ALLOWED = {'actions/checkout', 'ossf/scorecard-action',
           'actions/upload-artifact', 'github/codeql-action/upload-sarif',
           'step-security/harden-runner'}


class ScorecardPolicy(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        raw = (ROOT / '.github/workflows/scorecard.yml').read_text()
        cls.workflow = '\n'.join(line.split(' #', 1)[0] for line in raw.splitlines()
                                 if not line.lstrip().startswith('#'))
        body = cls.workflow.split('\njobs:\n', 1)[1]
        cls.jobs = dict(re.findall(r'(?m)^  ([\w-]+):\n((?:(?:    .*)?\n)*)',
                                   body + '\n'))
        cls.header = cls.workflow.split('\njobs:\n', 1)[0]

    def step(self, job, name):
        match = re.search(r'^      - name: ' + re.escape(name) +
                          r'\n(.*?)(?=^      - |\Z)', self.jobs[job], re.M | re.S)
        self.assertIsNotNone(match, name)
        return match.group(1)

    def test_official_action_pinned(self):
        step = self.step('analysis', 'Run analysis')
        self.assertRegex(step, ACTION)
        self.assertNotIn('docker://', self.workflow)
        for value in ('results_file: results.sarif', 'results_format: sarif',
                      'publish_results: true'):
            self.assertIn('          ' + value + '\n', step + '\n')
        # One secret only: the read-only token Branch-Protection needs.
        self.assertEqual(re.findall(r'secrets\.\w+', self.workflow),
                         ['secrets.SCORECARD_TOKEN'])
        self.assertIn('          repo_token: ${{ secrets.SCORECARD_TOKEN'
                      ' || github.token }}\n', step + '\n')

    def test_analysis_job_passes_webapp_verification(self):
        job = self.jobs['analysis']
        self.assertIn('    runs-on: ubuntu-latest\n', job)
        for word in ('    env:', '    defaults:', '    container:', '    services:'):
            self.assertNotIn(word, job)
        steps = re.split(r'(?m)^      - ', job)[1:]
        self.assertTrue(steps)
        for step in steps:
            uses = re.search(r'(?m)^\s*uses: ([^@\s]+)@', step)
            self.assertIsNotNone(uses, 'every analysis step needs uses:\n' + step)
            self.assertIn(uses.group(1), ALLOWED)
            self.assertNotRegex(step, r'(?m)^\s*run:')
        self.assertIn('      id-token: write\n', job)

    def test_no_workflow_level_write_or_env(self):
        self.assertRegex(self.header, r'(?m)^permissions: read-all$')
        self.assertNotIn('write', self.header)
        self.assertNotRegex(self.header, r'(?m)^(env|defaults):')
        for name, job in self.jobs.items():
            if name != 'analysis':
                self.assertNotIn('id-token', job, name)

    def test_safe_validation_triggers(self):
        for event in ('pull_request', 'push', 'schedule', 'branch_protection_rule'):
            self.assertRegex(self.header, r'(?m)^  ' + event + ':')
        self.assertNotIn('pull_request_target:', self.workflow)
        self.assertIn('          persist-credentials: false',
                      self.step('analysis', 'Checkout'))
        self.assertIn('python3 scripts/test-scorecard-policy.py', self.jobs['policy'])

    def test_artifact_is_required(self):
        step = self.step('analysis', 'Upload the results as an artifact')
        self.assertRegex(step, r'uses: actions/upload-artifact@[0-9a-f]{40}')
        for value in ('path: results.sarif', 'retention-days: 5',
                      'if-no-files-found: error'):
            self.assertIn(value, step)

    def test_categorized_code_scanning(self):
        job = self.jobs['upload']
        self.assertIn('    needs: analysis\n', job)
        self.assertIn("github.event.pull_request.head.repo.fork == false", job)
        self.assertIn('      security-events: write\n', job)
        norm = self.step('upload', 'Ensure all Scorecard SARIF configurations are present')
        self.assertIn("if: github.event_name == 'pull_request'", norm)
        self.assertIn('supply-chain/branch-protection', norm)
        self.assertIn('supply-chain/online-scm', norm)
        step = self.step('upload', 'Upload posture results to code scanning')
        # Pinned by full commit SHA; the revision moves with Dependabot.
        self.assertRegex(
            step, r'uses: github/codeql-action/upload-sarif@[0-9a-f]{40}\b'
        )
        self.assertIn('sarif_file: results.sarif', step)
        self.assertIn('category: /tool:scorecard', step)

    def test_badge_shows_the_published_score(self):
        readme = (ROOT / 'README.md').read_text()
        # The README template's badge: shields.io reads the published score.
        self.assertIn('img.shields.io/ossf-scorecard/github.com/sebastienrousseau/'
                      + ROOT.name + '?', readme)
        self.assertIn('scorecard.dev/viewer/?uri=github.com/sebastienrousseau/'
                      + ROOT.name, readme)
        self.assertNotIn('not published to Scorecard', readme)


if __name__ == '__main__':
    unittest.main()
