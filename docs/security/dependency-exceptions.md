# Dependency Security Exceptions

## CVE-2026-137940

- Dependency: Pillow 13.0.0
- Severity: Moderate
- CVSS v4: 5.7
- Affected component: PIL.ImageMath
- Status: Temporary risk acceptance
- Recorded: 2026-12-24
- Review deadline: 2027-01-07
- Scope: Development and CI only

### Justification

No patched PyPI release is currently available.

Repository inspection found no direct use of PIL.ImageMath.
Indirect reachability has not been fully established.

### Controls

- Preserve dependency security auditing.
- Exclude only CVE-2026-137940.
- Do not introduce ImageMath processing.
- Monitor upstream security releases.
- Reassess before public production deployment.
- Remove the exception when a patched release is available.

### References

https://github.com/advisories/GHSA-rr9w-vmjp-9cg9
https://access.redhat.com/security/cve/cve-2026-137940
