# Crossplane S3 Platform Abstraction

## Overview

This module provides a platform-level Kubernetes API for requesting AWS S3 buckets through Crossplane.

Application teams use the XBucket custom resource instead of directly managing AWS provider resources.

**Status:** Configuration validated. No AWS S3 bucket has been created.

## Architecture

Platform Developer
       |
       v
XBucket Custom Resource
       |
       v
Crossplane Composition
       |
       v
Patch-and-Transform Function
       |
       v
Upbound AWS S3 Provider
       |
       v
AWS S3

## Components

| Component | Version / Configuration |
|---|---|
| Crossplane | 2.5.0 |
| AWS S3 Provider | v2.3.0 |
| AWS Provider Family | v2.3.0 |
| Patch-and-Transform | v0.8.2 |
| AWS Region | ap-south-1 |
| ProviderConfig | default |
| Authentication | EKS IRSA |

## Platform API

- API Group: platform.example.org
- API Version: v1alpha1
- Kind: XBucket
- Plural: xbuckets
- Scope: Namespaced

### Supported fields

| Field | Type | Description |
|---|---|---|
| spec.bucketName | string | Requested S3 bucket name |
| spec.region | string | AWS region; defaults to ap-south-1 |
| spec.tags | map | AWS resource tags |

## Composition

Composition name: xbucket-aws-s3

Pipeline function: function-patch-and-transform

### Field mappings

| XBucket field | AWS managed-resource field |
|---|---|
| spec.bucketName | metadata.annotations[crossplane.io/external-name] |
| spec.region | spec.forProvider.region |
| spec.tags | spec.forProvider.tags |

The installed AWS provider Bucket CRD does not expose spec.forProvider.bucket. The external-name annotation identifies the external S3 bucket.

### Resource safety

- ProviderConfig: default
- Deletion policy: Orphan
- No actual S3 bucket created during implementation.

Orphan prevents Crossplane from automatically deleting the external bucket when its managed resource is deleted. It does not prevent provisioning.

## Authentication and IAM

The AWS provider uses EKS IAM Roles for Service Accounts (IRSA).

IAM role:
CrossplaneAWSProviderRole

IAM policy:
CrossplaneS3BucketManagement

Actual AWS API authorization still requires a controlled reconciliation test. ProviderConfig configuration alone does not prove that credentials and permissions work.

## Validation Results

- Crossplane core installed.
- AWS S3 provider healthy.
- AWS provider-family healthy.
- ProviderConfig configured with IRSA.
- Patch-and-Transform function healthy.
- XBucket XRD established.
- XBucket schema inspected.
- Composition server-side dry-run passed.
- Composition revision 2 created.
- Synced=True.
- ValidPipeline=True.
- No XBucket instances exist.
- No S3 managed Bucket resources exist.

## Provisioning Safety

No AWS bucket has been provisioned.

Before creating an XBucket instance:

1. Review IAM permissions.
2. Confirm globally unique S3 bucket naming.
3. Validate region and tags.
4. Review encryption and public-access-block requirements.
5. Review AWS cost and cleanup implications.
6. Obtain explicit provisioning approval.

Creating an XBucket instance triggers Crossplane reconciliation and may create an actual AWS S3 bucket.

## Repository Files

- xrd.yaml — XBucket API definition.
- composition.yaml — AWS S3 Composition.
- README.md — Architecture and implementation documentation.
