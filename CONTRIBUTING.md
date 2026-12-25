# Contributing to AgroNexus

## Development workflow

1. Synchronize the main branch.
2. Create a dedicated feature or fix branch.
3. Implement focused changes.
4. Add or update automated tests.
5. Run the applicable quality checks.
6. Update technical documentation.
7. Open a pull request against main.
8. Resolve review findings before merging.

## Branch conventions

- feature/<description>
- fix/<description>
- docs/<description>
- release/<version>

## Commit conventions

Use Conventional Commits:

- feat: introduce functionality
- fix: correct a defect
- docs: update documentation
- refactor: improve internal implementation
- test: add or update tests
- ci: modify automation
- chore: maintenance tasks
- security: security improvements

## Quality requirements

- No unresolved critical security findings.
- No failing required CI checks.
- No committed credentials.
- Tests for modified business behavior.
- Documentation consistent with implementation.

## Release management

Create annotated version tags only after the release
commit has been merged and validated.

Follow Semantic Versioning for public contracts.
