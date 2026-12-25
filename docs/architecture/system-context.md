# AgroNexus System Context

## Current architecture

```mermaid
flowchart TD
    Customer[Customer] --> Web
    Seller[Seller] --> Web
    Admin[Administrator] --> Web

    Web[React Web Application]
    Web -->|REST API| Backend
    Backend[Django REST API]
    Backend --> Database[(PostgreSQL)]
    Backend --> Media[Persistent Media Storage]
    Backend --> Simulated[Simulated Payments and Logistics]
```

## Target architecture

```mermaid
flowchart TD
    Web[React Web Application] --> API
    Mobile[React Native Mobile App] --> API

    API[Django REST API]
    API --> DB[(Managed PostgreSQL)]
    API --> Storage[Object Storage]
    API --> Redis[(Redis)]
    Redis --> Workers[Celery Workers]
    Workers --> External[External Integrations]
    API --> Monitoring[Observability]
    Workers --> Monitoring
```

## Architectural boundaries

- Presentation: web and mobile clients.
- Application: business workflows and API contracts.
- Domain: business rules and state transitions.
- Infrastructure: persistence and external integrations.

The target diagram describes planned capabilities.
