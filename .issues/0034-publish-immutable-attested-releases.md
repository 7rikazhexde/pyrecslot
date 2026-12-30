---
id: 34
title: Publish immutable and attested releases
type: security
area: distribution
status: done
created: 2026-12-23
---

Release files could be changed after publication, and their origin could not be verified.

## Changes

- Create a draft, attach all files, and then publish it as an immutable release
- Build the Python packages in the workflow, and attest them and the installer with `actions/attest`
- Publish to PyPI with Trusted Publishing (`pypi.yml`) after an approval in the environment `pypi`, without a stored token
- Document the verification with `gh attestation verify`

## Limitations

- A published release cannot be corrected. An error requires a new version.
