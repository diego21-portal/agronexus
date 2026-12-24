# AgroNexus System Context

## Current architecture

```mermaid
flowchart TD
    Customer[Customer]
    Seller[Seller]
    Admin[Administrator]

    Customer --> Web
    Seller --> Web
    Admin --> Web

    Web[React Web Application]
    Web -->|REST API| Backend
    Backend[Django REST API]
    Backend --> Database[(PostgreSQL)]
    Backend --> Media[Persistent Media Storage]
    Backend --> Simulated[Simulated Payments and Logistics]

GitHub renderizará automáticamente los diagramas Mermaid.

### 3.7. Plantilla de Pull Request

```bash
cat > .github/pull_request_template.md <<'EOF'
## Summary

Describe the purpose of this pull request.

## Type of change

- [ ] Feature
- [ ] Bug fix
- [ ] Refactoring
- [ ] Security
- [ ] Infrastructure
- [ ] Documentation

## Validation

- [ ] Backend checks passed, when applicable
- [ ] Frontend checks passed, when applicable
- [ ] Automated tests passed
- [ ] API compatibility reviewed
- [ ] Security implications reviewed
- [ ] Documentation updated
- [ ] No credentials committed

## Deployment impact

Describe migrations, environment variables,
infrastructure changes and rollback requirements.

## Related issues

Link related GitHub issues.
