# Security Policy

## Supported versions

Security fixes target the latest maintained release.

## Reporting a vulnerability

Do not disclose exploitable vulnerabilities through
public issues or pull requests.

Use GitHub private vulnerability reporting when enabled,
or contact the repository maintainer privately.

Include:

- Affected component and version.
- Vulnerability description.
- Steps to reproduce.
- Potential impact.
- Suggested mitigation, if available.

Never include production credentials or personal data.

## Security requirements

- Secrets must not be committed.
- Production traffic must use HTTPS.
- Access control must be enforced server-side.
- Authentication and authorization changes require tests.
- Dependencies must be reviewed for vulnerabilities.
- Container images must be scanned before deployment.
- Sensitive information must not appear in application logs.

## Scope

Payment and logistics integrations are currently simulated.
The repository must not be treated as a certified
production payment processing system.
