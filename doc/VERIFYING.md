<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com> -->
<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Verifying a release

Every xmlschema release can be checked three ways, each independent of
the others: the git tag is signed, the published crate has a checksum,
and the GitHub release carries SLSA build provenance. The examples use
0.0.20; substitute the version you are checking.

## 1. The tag is signed by a listed key

Release tags are signed with SSH keys. The keys allowed to sign are in
[`.github/allowed_signers`](../.github/allowed_signers), repeated with
their fingerprints in [`KEYS.asc`](../KEYS.asc). The release workflow
refuses a tag whose signature does not verify against that file.

```console
git fetch origin tag v0.0.20
git -c gpg.ssh.allowedSignersFile=.github/allowed_signers tag -v v0.0.20
```

Expect `Good "git" signature` and a fingerprint listed in `KEYS.asc`.

## 2. The crate matches its checksum

```console
gh release download v0.0.20 -R sebastienrousseau/xmlschema -D xmlschema-0.0.20
cd xmlschema-0.0.20
sha256sum --check xmlschema-0.0.20.sha256
curl -sL https://static.crates.io/crates/xmlschema/xmlschema-0.0.20.crate | sha256sum
```

The last line must print the same digest as the `.crate` line of
`xmlschema-0.0.20.sha256`: what crates.io serves is what was released.

## 3. The crate was built by the release workflow

```console
gh attestation verify xmlschema-0.0.20.crate \
  --bundle xmlschema-0.0.20.sigstore.json --repo sebastienrousseau/xmlschema
```

This checks the Sigstore bundle offline against the crate: which
repository, commit and workflow produced it. The release also carries
a CycloneDX SBOM, `xmlschema-0.0.20.cdx.json`.

These three steps were run against v0.0.20 when this guide was written,
and all three passed.
