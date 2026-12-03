# Reference Service

Production-oriented FastAPI microservice managed by the Enterprise Platform Engineering and AIOps platform.

## Architecture

- Runtime: Python 3.11 and FastAPI
- Container: Docker
- Orchestration: Kubernetes on Amazon EKS
- Deployment: Helm and Argo CD
- CI/CD: GitHub Actions
- Observability: OpenTelemetry, Prometheus and Datadog

## API Endpoints

| Endpoint | Purpose |
|---|---|
| `/` | Service information |
| `/health` | Liveness health check |
| `/ready` | Readiness check |
| `/api/v1/metadata` | Service metadata |

## Deployment

The service is packaged as a Docker image, deployed through Helm and reconciled by Argo CD.

Argo CD application: `reference-service`

## Observability

The service uses OpenTelemetry instrumentation to export telemetry for monitoring and troubleshooting.

## Security

The container uses a non-root user, read-only root filesystem and dropped Linux capabilities.
