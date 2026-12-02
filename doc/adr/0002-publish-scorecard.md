<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# 0002. Publish the OpenSSF Scorecard score

- **Status:** Accepted; supersedes the non-publishing setup recorded in
  CHANGELOG 0.0.11
- **Date:** 2026-12-02
- **Deciders:** maintainer

## Context

Since 0.0.11 Scorecard ran from a digest-pinned container image with
publishing off, because Scorecard's publishing service rejects
container steps. The README showed the scan workflow's status instead
of a score, which the portfolio README template does not allow for.

## Options considered

1. Keep the digest-pinned image, unpublished, and the workflow badge.
2. Use `ossf/scorecard-action` pinned by commit SHA, publish, and show
   the template's score badge.

## Decision

Option 2, chosen by the maintainer on 2026-12-02. The publishing
service verifies the workflow, so the analysis job holds only
allowlisted `uses:` steps and is the only job with `id-token: write`;
the policy test and the code-scanning upload run as separate jobs.
`scripts/test-scorecard-policy.py` enforces those rules.

## Consequences

The score and its full report are public at
<https://scorecard.dev/viewer/?uri=github.com/sebastienrousseau/xmlschema>.
The action is pinned by commit SHA rather than image digest; the
action's own `action.yaml` names its image by tag, which Scorecard
accepts and the digest pin had avoided.
