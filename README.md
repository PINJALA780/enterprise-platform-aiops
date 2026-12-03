# Enterprise Platform Engineering & AIOps Platform

### Building an Enterprise-Grade Internal Developer Platform with AWS, Kubernetes, GitOps, DevSecOps, Observability and Intelligent Operations

<p align="center">
  <img src="https://img.shields.io/badge/Platform-Engineering-blue?style=for-the-badge" alt="Platform Engineering"/>
  <img src="https://img.shields.io/badge/Cloud-AWS-orange?style=for-the-badge" alt="AWS"/>
  <img src="https://img.shields.io/badge/Orchestration-Kubernetes-326CE5?style=for-the-badge" alt="Kubernetes"/>
  <img src="https://img.shields.io/badge/GitOps-Argo%20CD-orange?style=for-the-badge" alt="Argo CD"/>
  <img src="https://img.shields.io/badge/Security-DevSecOps-success?style=for-the-badge" alt="DevSecOps"/>
</p>

---

## 1. Project Overview

**Enterprise Platform Engineering & AIOps Platform** is a cloud-native platform engineering project designed to demonstrate how organizations can build, operate and govern an Internal Developer Platform (IDP).

The platform provides developers with a self-service experience for application and infrastructure provisioning while abstracting complex cloud infrastructure and operational processes.

It combines developer self-service, infrastructure automation, continuous delivery, software supply-chain security, Kubernetes orchestration, unified observability and intelligent incident management into one integrated platform.

### Key Objectives

- Build an Internal Developer Platform using Backstage.
- Enable self-service infrastructure provisioning through Crossplane.
- Automate cloud infrastructure management on AWS.
- Implement GitOps-based deployments using Argo CD.
- Build secure CI/CD pipelines using GitHub Actions.
- Integrate DevSecOps controls into the software delivery lifecycle.
- Run containerized workloads on Amazon EKS.
- Implement workload and node autoscaling using KEDA and Karpenter.
- Establish metrics, logs and distributed tracing.
- Integrate AIOps capabilities for anomaly detection, alert correlation and Root Cause Analysis.
- Connect operational alerts to PagerDuty for incident management.

### Engineering Focus

`Platform Engineering` | `AWS` | `DevOps` | `DevSecOps` | `Kubernetes` | `GitOps` | `Infrastructure as Code` | `Observability` | `AIOps`

---

## 2. High-Level Architecture

```mermaid
flowchart TB
    DEV["Developer"] --> BS["Backstage IDP"]

    BS --> CAT["Software Catalog"]
    BS --> DOC["TechDocs"]
    BS --> TEMP["Scaffolder Templates"]

    TEMP --> PR["GitHub Pull Request"]
    PR --> REVIEW["Review and Merge"]
    REVIEW --> GIT["GitHub Main Repository"]

    GIT --> CI["GitHub Actions CI/CD"]

    CI --> GL["Gitleaks"]
    GL --> BUILD["Build and Test"]
    BUILD --> SONAR["SonarQube"]
    SONAR --> TRIVY["Trivy Security Scan"]
    TRIVY --> SBOM["SBOM Generation"]
    SBOM --> SIGN["Image Signing"]

    SIGN --> ECR["Amazon ECR"]
    ECR --> ARGO["Argo CD"]
    GIT --> ARGO

    ARGO --> EKS["Amazon EKS"]
    EKS --> APP["Application Workloads"]

    BS --> XP["Crossplane"]
    XP --> AWS["AWS Infrastructure"]
    AWS --> S3["Amazon S3"]

    EKS --> KEDA["KEDA Autoscaling"]
    EKS --> KARP["Karpenter Node Provisioning"]

    APP --> OTEL["OpenTelemetry"]
    EKS --> PROM["Prometheus"]
    PROM --> GRAF["Grafana"]
    OTEL --> DD["Datadog"]

    PROM --> AIOPS["AIOps Processing"]
    DD --> AIOPS
    AIOPS --> RCA["Anomaly Detection and RCA"]
    RCA --> PD["PagerDuty"]
```

### End-to-End Platform Workflow

1. Developer accesses the Backstage developer portal.
2. Developer selects an application or infrastructure template.
3. Backstage generates the required application or infrastructure configuration.
4. Backstage creates a GitHub pull request.
5. Changes are reviewed and merged into the main branch.
6. GitHub Actions executes the CI/CD pipeline.
7. Code quality and security checks validate the changes.
8. Container artifacts are built, scanned and signed.
9. Container images are published to the configured registry, including Amazon ECR.
10. Argo CD reconciles Kubernetes manifests from Git.
11. Amazon EKS runs the application workloads.
12. Crossplane provisions AWS infrastructure through Kubernetes-native APIs.
13. KEDA and Karpenter provide workload and node scaling capabilities.
14. Prometheus, Grafana, OpenTelemetry and Datadog provide operational visibility.
15. AIOps analyzes operational signals and generates diagnostic insights.
16. PagerDuty supports incident management and escalation.

---

## 3. Technology Stack

| Category | Technologies |
|---|---|
| Cloud Provider | AWS |
| Cloud Infrastructure | VPC, EC2, S3, IAM, EKS, ECR |
| Infrastructure as Code | Terraform |
| Internal Developer Platform | Backstage |
| Infrastructure Control Plane | Crossplane |
| Source Control | Git, GitHub |
| CI/CD | GitHub Actions |
| Containerization | Docker |
| Container Registry | Amazon ECR |
| Container Orchestration | Kubernetes |
| GitOps | Argo CD |
| Package Management | Helm |
| Application Framework | Python, FastAPI |
| Workload Autoscaling | KEDA, Kubernetes HPA |
| Node Autoscaling | Karpenter |
| Code Quality | SonarQube |
| Secret Detection | Gitleaks |
| Vulnerability Scanning | Trivy |
| Software Supply Chain | SBOM, Image Signing |
| Policy Enforcement | Kyverno |
| Metrics | Prometheus |
| Dashboards | Grafana |
| Telemetry | OpenTelemetry |
| Application Observability | Datadog |
| AIOps | Anomaly Detection, Alert Correlation, RCA |
| Incident Management | PagerDuty |

---

## 4. AWS Cloud Infrastructure

AWS provides the cloud infrastructure foundation for the platform.

### Infrastructure Components

| Component | Implementation |
|---|---|
| AWS Region | ap-south-1 |
| Kubernetes Service | Amazon EKS |
| EKS Cluster | enterprise-platform-aiops-dev |
| Kubernetes Version | 1.36 |
| Networking | Amazon VPC |
| VPC CIDR | 10.0.0.0/16 |
| Private Subnet 1 | 10.0.10.0/24 |
| Private Subnet 2 | 10.0.11.0/24 |
| Compute | EC2 / EKS Worker Nodes |
| Container Registry | Amazon ECR |
| Object Storage | Amazon S3 |
| Identity and Access | AWS IAM |
| Infrastructure Automation | Terraform and Crossplane |

### Infrastructure Engineering Principles

- Declarative infrastructure management.
- IAM-based access control.
- Private subnet-based Kubernetes worker infrastructure.
- Separation of infrastructure and application workloads.
- Version-controlled infrastructure configurations.
- Controlled infrastructure provisioning and lifecycle management.
- Cost-aware resource utilization.

---

## 5. Internal Developer Platform – Backstage

Backstage provides the developer-facing interface for the platform.

It acts as a central entry point for software discovery, documentation and self-service infrastructure workflows.

### Implemented Capabilities

- Backstage developer portal.
- Software Catalog.
- Software Templates and Scaffolder.
- TechDocs integration.
- GitHub authentication.
- FastAPI application template.
- GitHub repository creation workflow.
- GitHub Actions integration.
- Crossplane S3 infrastructure template.

### Self-Service Infrastructure Workflow

Developers can request infrastructure through a Backstage template without manually creating cloud resources.

The Crossplane S3 template collects:

- S3 bucket name.
- AWS region.
- Environment.
- Resource tags and metadata.

Backstage generates the XBucket Kubernetes manifest and submits a GitHub pull request.

After review and merge, Argo CD reconciles the GitOps repository and Crossplane processes the infrastructure request.

**Engineering benefit:** Developers interact with a standardized self-service interface while the platform team retains infrastructure governance through Git-based review and declarative provisioning.

---

## 6. Crossplane – Kubernetes-Based Infrastructure Management

Crossplane is used to expose AWS infrastructure through Kubernetes-native APIs.

Instead of requiring developers to manage individual cloud resources manually, the platform provides a custom infrastructure abstraction.

### Implemented Components

- Crossplane installation.
- AWS provider integration.
- AWS ProviderConfig.
- IAM role integration using IRSA.
- Composite Resource Definition (XRD).
- Custom XBucket API.
- Crossplane Composition.
- Function Patch and Transform.
- Managed AWS S3 Bucket resources.
- GitOps-managed Crossplane configurations.

### Custom XBucket API

Example infrastructure request:

```yaml
apiVersion: platform.example.org/v1alpha1
kind: XBucket
metadata:
  name: pinjala-platform-demo-2026-12
spec:
  bucketName: pinjala-platform-demo-2026-12
  region: ap-south-1
  tags:
    Environment: dev
    ManagedBy: Backstage
```

### Infrastructure Provisioning Architecture

```text
Backstage Scaffolder
        |
        v
GitHub Pull Request
        |
        v
GitHub Main Branch
        |
        v
Argo CD
        |
        v
XBucket Custom Resource
        |
        v
Crossplane Composition
        |
        v
AWS Managed Bucket Resource
        |
        v
Amazon S3
```

### Provisioning Validation

```bash
kubectl get providers

kubectl get providerconfigs

kubectl get compositions

kubectl get xbucket

kubectl get buckets.s3.aws.upbound.io
```

### Demonstrated Infrastructure Requests

- `crossplane-bucket156`
- `pinjala-platform-demo-2026-12`

Both XBucket resources and their corresponding managed S3 resources were observed with `SYNCED=True` and `READY=True`.

---

## 7. CI/CD – GitHub Actions

GitHub Actions automates application build, validation, security scanning and container delivery.

The pipeline provides repeatable software delivery with automated quality and security controls.

### CI/CD Pipeline

```text
Source Code
    |
    v
Gitleaks Secret Detection
    |
    v
Build and Unit Tests
    |
    v
SonarQube Code Quality
    |
    v
Trivy Vulnerability Scanning
    |
    v
SBOM Generation
    |
    v
Docker Image Build
    |
    v
Image Signing
    |
    v
Container Registry
    |
    v
GitOps Deployment
```

### Pipeline Capabilities

- Automated source validation.
- Application build and testing.
- Code quality analysis.
- Secret detection.
- Container vulnerability scanning.
- SBOM generation.
- Container image signing.
- Container artifact publishing.
- GitOps-based deployment integration.

### Engineering Benefits

- Consistent build processes.
- Automated quality validation.
- Early security issue detection.
- Improved software supply-chain visibility.
- Repeatable application delivery.

---

## 8. DevSecOps and Software Supply Chain Security

Security is integrated into the software delivery lifecycle rather than treated as a separate operational activity.

### 8.1 Gitleaks – Secret Detection

Gitleaks scans source code and repository changes for accidentally committed secrets.

Capabilities:

- Detect exposed credentials.
- Identify API keys and tokens.
- Prevent sensitive values from entering source control.
- Improve secure development practices.

### 8.2 SonarQube – Code Quality

SonarQube performs static code analysis and evaluates application quality.

Capabilities:

- Static code analysis.
- Code issue detection.
- Maintainability analysis.
- Quality Gate validation.

### 8.3 Trivy – Vulnerability Scanning

Trivy identifies security vulnerabilities in container images and software dependencies.

Capabilities:

- Operating system package vulnerability detection.
- Application dependency scanning.
- Container image security analysis.
- Vulnerability reporting.

### 8.4 SBOM – Software Bill of Materials

SBOM generation provides visibility into software components and dependencies included in application artifacts.

Benefits:

- Dependency transparency.
- Software component inventory.
- Supply-chain visibility.
- Vulnerability investigation support.

### 8.5 Container Image Signing

Image signing provides an integrity and authenticity verification mechanism for container artifacts.

It strengthens the software supply-chain process by allowing image signatures to be verified before trusted artifacts are used.

### 8.6 Kyverno – Kubernetes Policy Enforcement

Kyverno provides Kubernetes admission policy controls.

The platform uses policy enforcement to strengthen workload security and configuration governance.

### Security Control Summary

| Security Control | Purpose |
|---|---|
| AWS IAM / IRSA | Cloud identity and access control |
| Gitleaks | Secret detection |
| SonarQube | Static code quality |
| Trivy | Vulnerability scanning |
| SBOM | Software component inventory |
| Image Signing | Artifact integrity verification |
| Kyverno | Kubernetes policy enforcement |
| Kubernetes Security Context | Container hardening |
| GitHub Pull Requests | Change review and governance |
| Argo CD | Declarative deployment control |

---

## 9. Containerization and Amazon ECR

Docker packages application workloads into portable container images.

Amazon Elastic Container Registry (ECR) provides the AWS container registry capability for storing and distributing container images.

### Container Delivery Workflow

```text
Application Source
       |
       v
Docker Build
       |
       v
Security Validation
       |
       v
Trivy Image Scan
       |
       v
SBOM Generation
       |
       v
Image Signing
       |
       v
Amazon ECR
       |
       v
Amazon EKS
       |
       v
Application Deployment
```

### Amazon ECR Responsibilities

- Centralized container image storage.
- Versioned container artifacts.
- AWS-native registry integration.
- Container image distribution to EKS.
- Support for secure image delivery.
- Integration with container image scanning and signing workflows.

### ECR Console

[Open Amazon ECR in AWS Console – ap-south-1](https://ap-south-1.console.aws.amazon.com/ecr/repositories?region=ap-south-1)

The ECR implementation and pipeline configuration should use the same registry endpoint and repository naming.

---

## 10. Kubernetes Platform Engineering – Amazon EKS

Amazon EKS provides the Kubernetes orchestration layer.

### Platform Capabilities

- Kubernetes workload deployments.
- Namespace-based resource organization.
- Kubernetes Services.
- Readiness and liveness probes.
- Resource requests and limits.
- Secure container configurations.
- Helm-based component deployment.
- GitOps-based application management.

### Reference Application

The platform includes a FastAPI reference service.

| Property | Configuration |
|---|---|
| Application | FastAPI |
| Runtime | Python 3.11 |
| Container Port | 8000 |
| Kubernetes Service Port | 80 |
| Readiness Endpoint | `/ready` |
| Health Endpoint | `/health` |
| Metadata Endpoint | `/api/v1/metadata` |

### Workload Security

The reference application includes:

- Non-root container execution.
- Read-only root filesystem.
- Dropped Linux capabilities.
- CPU and memory requests.
- CPU and memory limits.
- Kubernetes readiness checks.

### Validation

```bash
kubectl get nodes -o wide

kubectl get namespaces

kubectl get deployments -A

kubectl get pods -A

kubectl get services -A
```

---

## 11. GitOps – Argo CD

Argo CD manages Kubernetes deployment reconciliation using Git as the desired-state source.

### Implemented Capabilities

- Git repository integration.
- Automated synchronization.
- Self-healing configuration.
- Kubernetes application deployment.
- Helm-based deployments.
- Crossplane resource reconciliation.
- Git-driven infrastructure changes.

### GitOps Architecture

```text
GitHub Repository
       |
       v
Argo CD
       |
       v
Desired State Comparison
       |
       v
Live Kubernetes State
       |
       v
Reconciliation
       |
       v
Healthy Application
```

### Validation

```bash
argocd app list

argocd app get crossplane-xbuckets

argocd app get reference-service

kubectl get applications -n argocd
```

The intended final state is:

- Sync Status: `Synced`
- Health Status: `Healthy`
- Automated synchronization enabled.
- Self-healing enabled.

---

## 12. Workload Autoscaling – KEDA and HPA

KEDA provides event-driven Kubernetes workload autoscaling.

The platform includes a KEDA ScaledObject for the order-service workload.

### Demonstrated Configuration

| Setting | Value |
|---|---|
| Minimum Replicas | 1 |
| Maximum Replicas | 5 |
| Polling Interval | 15 seconds |
| CPU Target | 80% |

KEDA and Kubernetes HPA work together to manage workload replica counts according to the configured scaling triggers.

### Validation

```bash
kubectl get scaledobjects -A

kubectl get hpa -A

kubectl get deployments -A

kubectl get pods -A
```

---

## 13. Dynamic Node Provisioning – Karpenter

Karpenter provides dynamic Kubernetes node provisioning.

### Implemented Components

- Karpenter Helm installation.
- NodePool configuration.
- EC2NodeClass configuration.
- AWS compute provisioning integration.
- NodeClaim lifecycle management.

### Engineering Benefits

- Dynamic compute capacity.
- Improved workload scheduling flexibility.
- Better resource utilization.
- Reduced dependence on fixed worker capacity.
- Workload-driven infrastructure scaling.

### Validation

```bash
kubectl get nodepools

kubectl get ec2nodeclasses

kubectl get nodeclaims

kubectl get nodes -o wide
```

---

## 14. Observability – Prometheus and Grafana

Prometheus and Grafana provide the metrics collection and visualization layer.

### Prometheus

Responsibilities:

- Kubernetes metrics collection.
- Application metrics collection.
- Service monitoring.
- Prometheus target health.
- Monitoring data for alerting and analysis.

### Grafana

Responsibilities:

- Kubernetes dashboards.
- Application performance visualization.
- Infrastructure monitoring.
- Workload resource monitoring.
- Operational troubleshooting.

### Validation

```bash
kubectl get pods -n monitoring

kubectl get servicemonitors -A

kubectl get prometheusrules -A
```

---

## 15. Distributed Telemetry – OpenTelemetry

OpenTelemetry provides standardized telemetry instrumentation and collection.

The platform uses OpenTelemetry for traces, metrics and logs.

### Implemented Components

- OpenTelemetry Python instrumentation.
- FastAPI instrumentation.
- OTLP exporter.
- OpenTelemetry Collector.
- Kubernetes Collector deployment.
- Datadog exporter integration.
- Prometheus metrics endpoint integration.

### Telemetry Architecture

```text
FastAPI Reference Application
           |
           v
OpenTelemetry Instrumentation
           |
           v
OpenTelemetry Collector
           |
           +----------> Datadog
           |
           +----------> Prometheus Metrics
           |
           +----------> Configured Telemetry Backends
```

### Validation

```bash
kubectl get pods -n observability

kubectl get services -n observability

kubectl get servicemonitors -A
```

---

## 16. Datadog – Application Performance Monitoring

Datadog provides application and infrastructure observability.

### Integrated Capabilities

- Kubernetes monitoring.
- Application Performance Monitoring.
- Distributed traces.
- Metrics collection.
- Log observability.
- OpenTelemetry Collector integration.

### Operational Benefits

- Application performance investigation.
- Service dependency visibility.
- Telemetry-based troubleshooting.
- Infrastructure monitoring.
- Faster identification of operational issues.

---

## 17. AIOps – Intelligent Operations

The AIOps layer focuses on improving operational analysis and incident investigation.

It uses monitoring signals and telemetry to support anomaly identification, alert correlation and Root Cause Analysis.

### Core Capabilities

- Anomaly detection.
- Alert correlation.
- Operational signal analysis.
- Root Cause Analysis (RCA).
- Diagnostic recommendations.
- Incident investigation support.

### AIOps Workflow

```text
Prometheus Metrics
       |
       +------------------+
                          |
Datadog Telemetry         |
       |                  |
       +--------+---------+
                |
                v
          AIOps Processing
                |
                v
          Anomaly Detection
                |
                v
           Alert Correlation
                |
                v
          Root Cause Analysis
                |
                v
       Diagnostic Recommendations
                |
                v
          Incident Workflow
```

### Engineering Objective

Move from reactive monitoring toward intelligent operational analysis.

AIOps helps engineers connect telemetry signals and investigate incidents with additional diagnostic context instead of relying exclusively on isolated alerts.

---

## 18. Incident Management – PagerDuty

PagerDuty provides incident management and escalation capabilities.

### Configured Components

| Component | Configuration |
|---|---|
| PagerDuty Service | Enterprise Platform AIOps |
| Escalation Policy | Enterprise Platform AIOps-ep |
| Events Integration | Events API v2 |
| Monitoring Integration | Prometheus |
| Observability Integration | Datadog |

### Incident Management Workflow

```text
Monitoring and Telemetry
          |
          v
         Alerts
          |
          v
       PagerDuty
          |
          v
    Incident Creation
          |
          v
    On-Call Escalation
          |
          v
  Investigation and Resolution
```

PagerDuty provides a centralized incident management workflow for operational alerts and incident response.

---

## 19. Architecture and Engineering Principles

### Infrastructure as Code

Infrastructure is represented declaratively and managed through version-controlled configurations.

### GitOps First

Git acts as the source of truth for application and platform deployment configuration.

### Self-Service Infrastructure

Backstage provides a controlled developer interface for requesting infrastructure.

### Kubernetes-Native Infrastructure Management

Crossplane exposes cloud resources through Kubernetes APIs and Compositions.

### Security by Design

Secret detection, code quality checks, vulnerability scanning, SBOM generation, image signing and admission policies are incorporated into the delivery lifecycle.

### Observability by Design

Metrics, traces and logs provide operational signals for troubleshooting and AIOps.

### Cost-Aware Engineering

Infrastructure lifecycle and resource utilization are considered when operating the platform.

---

## 20. Repository Structure

The repository contains the platform, application, infrastructure, GitOps and documentation components.

```text
enterprise-platform-aiops/
│
├── applications/
│   └── reference-service/
│       ├── app/
│       ├── tests/
│       ├── Dockerfile
│       └── requirements.txt
│
├── backstage/
│   ├── templates/
│   │   └── crossplane-s3/
│   └── app-config.yaml
│
├── platform/
│   ├── gitops/
│   │   └── crossplane/
│   │       └── xbuckets/
│   ├── crossplane/
│   └── kubernetes/
│
├── deployments/
│   └── helm/
│       └── reference-service/
│
├── terraform/
│
├── docs/
│   ├── adr/
│   ├── architecture/
│   └── evidence/
│
├── .github/
│   └── workflows/
│
└── README.md
```

*This is a representative architecture. Refer to the actual repository for the complete directory and file inventory.*

---

## 21. Project Screenshots and Implementation Evidence

The following screenshots demonstrate the implementation of the Enterprise Platform Engineering & AIOps Platform.

All screenshots are maintained in the repository's `docs/evidence/` directory.

| # | Implementation | Screenshot |
|---:|---|---|
| 1 | Backstage Developer Portal | [01-backstage-developer-portal.png](docs/evidence/01-backstage-developer-portal.png) |
| 2 | Backstage Software Catalog | [02-backstage-software-catalog.png](docs/evidence/02-backstage-software-catalog.png) |
| 3 | Backstage Crossplane Scaffolder | [03-backstage-crossplane-scaffolder.png](docs/evidence/03-backstage-crossplane-scaffolder.png) |
| 4 | GitHub Actions CI/CD Pipeline | [04-github-actions-cicd-pipeline.png](docs/evidence/04-github-actions-cicd-pipeline.png) |
| 5 | SonarQube Quality Gate | [05-sonarqube-quality-gate.png](docs/evidence/05-sonarqube-quality-gate.png) |
| 6 | Argo CD Synced and Healthy | [06-argocd-synced-healthy.png](docs/evidence/06-argocd-synced-healthy.png) |
| 7 | AWS EKS Cluster Overview | [07-aws-eks-cluster-overview.png](docs/evidence/07-aws-eks-cluster-overview.png) |
| 8 | Crossplane XBucket Ready | [08-crossplane-xbucket-ready.png](docs/evidence/08-crossplane-xbucket-ready.png) |
| 9 | AWS S3 Buckets Created | [09-aws-s3-buckets-created.png](docs/evidence/09-aws-s3-buckets-created.png) |
| 10 | Kubernetes Workloads Running | [10-kubernetes-workloads-running.png](docs/evidence/10-kubernetes-workloads-running.png) |
| 11 | KEDA Autoscaling | [11-keda-autoscaling.png](docs/evidence/11-keda-autoscaling.png) |
| 12 | Karpenter NodePool Ready | [12-karpenter-nodepool-ready.png](docs/evidence/12-karpenter-nodepool-ready.png) |
| 13 | Grafana and Prometheus Dashboard | [13-grafana-prometheus-dashboard.png](docs/evidence/13-grafana-prometheus-dashboard.png) |
| 14 | Datadog and OpenTelemetry Traces | [14-datadog-opentelemetry-traces.png](docs/evidence/14-datadog-opentelemetry-traces.png) |
| 15 | AIOps Root Cause Analysis and PagerDuty Incident | [15-aiops-rca-pagerduty-incident.png](docs/evidence/15-aiops-rca-pagerduty-incident.png) |
| 16 | Amazon Elastic Container Registry (ECR) | [16-amazon-ecr-container-registry.png](docs/evidence/16-amazon-ecr-container-registry.png) |

### DevSecOps Evidence

The CI/CD and security implementation also includes:

- Gitleaks secret detection.
- Trivy vulnerability scanning.
- SonarQube code quality analysis.
- SBOM generation.
- Container image signing.
- Kyverno policy enforcement.

### Evidence Folder

```text
docs/
└── evidence/
    ├── 01-backstage-developer-portal.png
    ├── 02-backstage-software-catalog.png
    ├── 03-backstage-crossplane-scaffolder.png
    ├── 04-github-actions-cicd-pipeline.png
    ├── 05-sonarqube-quality-gate.png
    ├── 06-argocd-synced-healthy.png
    ├── 07-aws-eks-cluster-overview.png
    ├── 08-crossplane-xbucket-ready.png
    ├── 09-aws-s3-buckets-created.png
    ├── 10-kubernetes-workloads-running.png
    ├── 11-keda-autoscaling.png
    ├── 12-karpenter-nodepool-ready.png
    ├── 13-grafana-prometheus-dashboard.png
    ├── 14-datadog-opentelemetry-traces.png
    ├── 15-aiops-rca-pagerduty-incident.png
    └── 16-amazon-ecr-container-registry.png
```

---

## 22. Deployment and Validation Commands

### AWS Identity

```bash
aws sts get-caller-identity

aws configure get region
```

### EKS Access

```bash
aws eks update-kubeconfig \
  --region ap-south-1 \
  --name enterprise-platform-aiops-dev

kubectl get nodes

kubectl get pods -A
```

### Crossplane

```bash
kubectl get providers

kubectl get providerconfigs

kubectl get compositions

kubectl get xbucket

kubectl get buckets.s3.aws.upbound.io
```

### Argo CD

```bash
argocd app list

argocd app get crossplane-xbuckets

argocd app get reference-service
```

### KEDA and Karpenter

```bash
kubectl get scaledobjects -A

kubectl get hpa -A

kubectl get nodepools

kubectl get ec2nodeclasses

kubectl get nodeclaims
```

### Observability

```bash
kubectl get pods -n monitoring

kubectl get pods -n observability

kubectl get pods -n datadog
```

---

## 23. Current Implementation Highlights

The project demonstrates practical implementation across the following engineering areas:

- Backstage developer portal and software catalog.
- Backstage application and infrastructure scaffolding.
- GitHub-based pull request workflow.
- GitHub Actions CI/CD.
- AWS EKS infrastructure.
- AWS IAM and IRSA integration.
- Crossplane AWS provider integration.
- Custom XBucket API and S3 provisioning.
- Argo CD GitOps integration.
- Docker-based application packaging.
- Amazon ECR registry architecture.
- Gitleaks secret detection.
- Trivy vulnerability scanning.
- SonarQube quality analysis.
- SBOM generation.
- Container image signing.
- Kyverno policy enforcement.
- KEDA workload autoscaling.
- Karpenter node provisioning.
- Prometheus and Grafana monitoring.
- OpenTelemetry collection.
- Datadog observability.
- AIOps anomaly detection and RCA demonstration.
- PagerDuty service and integrations.

**Operational note:** Configured integrations and demonstrated functionality should be distinguished from end-to-end tested delivery. For example, PagerDuty integration configuration does not by itself prove that every monitoring source has successfully delivered a test incident.

---

## 24. Future Engineering Extensions

Potential extensions to the platform include:

- Multi-team Backstage software ownership.
- Additional Crossplane infrastructure APIs.
- Multi-account AWS governance.
- Policy-driven infrastructure approval.
- Advanced AIOps correlation and remediation.
- Automated incident remediation with approval gates.
- SLO-based alerting and error-budget tracking.
- Advanced platform cost visibility.
- Disaster recovery and backup automation.
- Multi-cluster GitOps management.

These are future engineering opportunities, not claims of already completed implementation.

---

## 25. Engineering Outcomes and Learning

This project demonstrates practical engineering across:

1. Internal Developer Platform architecture.
2. AWS cloud infrastructure.
3. Kubernetes platform operations.
4. Infrastructure as Code.
5. Crossplane-based cloud provisioning.
6. GitOps and continuous delivery.
7. DevSecOps and software supply-chain security.
8. Kubernetes workload autoscaling.
9. Dynamic node provisioning.
10. Distributed observability.
11. AIOps and Root Cause Analysis.
12. Incident management and operational workflows.

The platform illustrates how developer productivity, cloud infrastructure, secure software delivery, Kubernetes operations and intelligent observability can be integrated into a unified engineering system.

---

## 26. Author and Repository

**Project:** Enterprise Platform Engineering & AIOps Platform

**GitHub Repository:**  
[PINJALA780/enterprise-platform-aiops](https://github.com/PINJALA780/enterprise-platform-aiops)

**Engineering Domains:**

- AWS Cloud Engineering
- Platform Engineering
- DevOps and DevSecOps
- Kubernetes and GitOps
- Infrastructure Automation
- Observability and AIOps
- Incident Management

---

<p align="center">
  <b>Enterprise Platform Engineering & AIOps Platform</b><br/>
  <i>Self-Service Infrastructure. Secure Delivery. Intelligent Operations.</i>
</p>
