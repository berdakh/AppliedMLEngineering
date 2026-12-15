# Module 4 — AWS deployment (days 22–30)

**Default: dry-run only.** No provisioning is authorized by this lesson. Use [AWS Pricing Calculator](https://calculator.aws/) and an explicit budget before enabling any infrastructure.

Design ECR → ECS Fargate → ALB, private model artifacts in S3, scoped task and execution roles, CloudWatch logs and a private database only if required. Task execution role pulls images/logs; task role grants application access. Avoid permanent access keys.

Read-only preflight (requires configured AWS CLI and permission):

```bash
aws sts get-caller-identity
aws configure list
```

Create a proposed resource inventory, regional cost estimate (including NAT, public IPv4, logs, storage and ALB), security group graph and rollback steps. Estimate compute as task count × running hours × combined vCPU/memory price. Budgets are alerts, not hard caps. Do not deploy until explicitly approved.

Cleanup plan: delete ECS service/tasks, ALB and target groups, optional databases/cache and retained snapshots, NAT gateways, unattached addresses, ECR images/repository, S3 objects/versions and log groups as applicable. Verify inventory and billing after cleanup. Never delete shared resources. Cloud deployment remains an unexecuted design lab.
