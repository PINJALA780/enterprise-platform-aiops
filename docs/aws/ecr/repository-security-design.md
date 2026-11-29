
# Amazon ECR Repository Security Design

## Status

Proposed - Awaiting Design Approval

## Repository

Name: enterprise-reference-service

Visibility: Private

Region: To be confirmed during AWS design review.

## 1. Image Encryption

- Enable encryption at rest.
- Initial proposal: Amazon ECR AES-256 encryption.
- Evaluate customer-managed AWS KMS keys if compliance or
  centralized key-management requirements justify them.

## 2. Image Tag Protection

- Enable tag immutability.
- Use Git commit SHA as the image tag.
- Never rely on the latest tag for production deployment.
- Deploy using immutable image digests.

## 3. Vulnerability Scanning

- Enable ECR scan-on-push.
- Continue using Trivy in GitHub Actions.
- Review and remediate HIGH and CRITICAL vulnerabilities.
- Do not treat ECR scanning as a replacement for Trivy.

## 4. Access Control

- Keep the repository private.
- GitHub Actions receives only the required ECR publishing permissions.
- Deployment identities receive only required image-pull permissions.
- No public image access.
- Use IAM roles rather than permanent access keys.

## 5. Image Lifecycle

- Retain the latest 10 production image versions.
- Expire untagged images after 7 days.
- Validate rollback and signature-retention requirements
  before applying lifecycle rules.

## 6. Deployment Integrity

- Record the image digest after publishing.
- Sign the digest using Cosign.
- Verify the expected GitHub Actions identity before deployment.
- Reject unsigned or incorrectly signed images.

## 7. Future Considerations

- Evaluate Amazon Inspector enhanced scanning.
- Evaluate cross-region ECR replication for disaster recovery.
- Review retention requirements for audit and rollback.

## Approval

No AWS resources will be provisioned until the complete
architecture and cost review are approved.
