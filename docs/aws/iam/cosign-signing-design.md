# Cosign Container Image Signing Design

## Status

Proposed - Awaiting Design Approval

## Objective

Ensure container images published to Amazon ECR
are cryptographically signed and verified before deployment.

## Signing Approach

- Tool: Sigstore Cosign
- Signing method: Keyless signing
- Identity provider: GitHub Actions OIDC
- Image registry: Amazon ECR
- Image reference: Immutable SHA-256 digest
- Transparency log: Sigstore Rekor

## Signing Workflow

1. GitHub Actions builds the Docker image.
2. Trivy scans the image.
3. SPDX SBOM is generated.
4. GitHub Actions authenticates to AWS through OIDC.
5. Docker image is pushed to Amazon ECR.
6. The image digest is retrieved.
7. Cosign signs the exact image digest.
8. Signature is stored alongside the image in ECR.

## Verification Workflow

1. Deployment pipeline retrieves the image digest.
2. Cosign verifies the image signature.
3. Verification checks the expected GitHub repository.
4. Verification checks the expected GitHub workflow identity.
5. Deployment is permitted only after successful verification.

## Security Controls

- No permanent private signing keys.
- No long-lived AWS credentials.
- Restrict AWS IAM trust to the approved GitHub repository.
- Sign immutable image digests.
- Verify the expected signing certificate identity.
- Verify the expected OIDC issuer.
- Maintain signing and verification audit records.

## Failure Handling

- Reject unsigned images.
- Reject images with invalid signatures.
- Reject unexpected signing identities.
- Reject images whose digest does not match the deployment reference.
- Do not bypass verification automatically.

## Implementation Sequence

1. Approve ECR and IAM architecture.
2. Configure GitHub OIDC in AWS.
3. Configure least-privilege ECR access.
4. Publish image to ECR.
5. Sign the image using Cosign.
6. Verify the signature.
7. Test invalid and unsigned image rejection.
