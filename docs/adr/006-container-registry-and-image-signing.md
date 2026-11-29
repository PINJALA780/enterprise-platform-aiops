# ADR 006: Container Registry and Image Signing

## Status

Proposed - Awaiting Design Approval

## Context

The platform requires a secure container image publishing
and verification process.

Docker images must be stored in Amazon ECR.
GitHub Actions must authenticate to AWS without long-lived
AWS access keys.

Container images must be cryptographically signed and
verified before deployment.

## Decision

1. Amazon ECR will be the container image registry.
2. GitHub Actions will authenticate through GitHub OIDC.
3. AWS IAM will restrict access to the approved repository
   and branch.
4. Cosign will provide keyless image signing.
5. Images will be signed using their immutable digest.
6. Deployment workflows will verify the signing identity
   before allowing deployment.
7. Trivy will scan images before publishing.
8. SPDX SBOM artifacts will be generated and retained.

## Security Requirements

- No permanent AWS access keys in GitHub Secrets.
- Least-privilege IAM permissions.
- Restricted GitHub OIDC trust policy.
- Image digest recorded during publishing.
- Signature verification before deployment.
- Signing identity restricted to the trusted workflow.
- Audit trail for publishing and signing operations.

## Implementation Sequence

1. Review AWS ECR architecture.
2. Design GitHub OIDC identity provider and IAM roles.
3. Review IAM permissions and trust conditions.
4. Obtain design and cost approval.
5. Provision approved AWS resources.
6. Implement ECR publishing.
7. Implement Cosign signing.
8. Implement signature verification.
9. Validate the complete pipeline.

## Consequences

The platform gains traceability and cryptographic
verification of container images.

AWS infrastructure provisioning remains blocked
until formal design approval.
