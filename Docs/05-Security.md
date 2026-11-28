# 05 — Security and Permissions Plan

**Status:** Planned — review actual IAM policies and security groups before deployment.

## Core principles

- No long-lived access keys in code, scripts, or GitHub.
- IAM roles with narrowly scoped permissions for EC2, Lambda and Scheduler.
- Separate ALB, application, and monitoring security groups.
- No public SSH access; use Systems Manager Session Manager where feasible.
- Grafana admin credentials must be rotated, stored securely, and never committed.
- Do not put PII or secrets into test requests, screenshots or logs.

## Proposed security group access

| Source | Destination | Port | Reason |
|---|---|---|---|
| Internet | ALB SG | TCP 80 | Demo website HTTP |
| ALB SG | App SG | TCP 80 | Serve app and ALB health probes |
| Monitoring SG | App SG | TCP 9100 | Node Exporter host metrics |
| Monitoring SG | App SG | TCP 8000 or configured metrics port | Flask metrics scrape (if not served via Nginx) |
| Admin through SSM | Monitoring instance | SSM port forwarding | Access Grafana without public port 3000 |

All other inbound sources should be denied. Use exact subnet/SG IDs when deployed.

## IAM role inventory

- **Application EC2 role:** SSM managed-instance permissions; add only required monitoring discovery capability.
- **Monitoring EC2 role:** EC2 `DescribeInstances` for Prometheus EC2 service discovery, scoped where possible; SSM management.
- **Lambda role:** CloudWatch Logs, targeted SSM Run Command and notification permissions, bounded to designated resources.
- **Scheduler invocation role:** Invoke only the intended Lambda function.

## Required verification

- [ ] Public ALB reachable; direct app port not reachable publicly
- [ ] Grafana, Prometheus and Node Exporter not exposed publicly
- [ ] IAM policies reviewed for least privilege
- [ ] No keys/secrets in repository (`git grep` / secret scan)
- [ ] SSM management access tested
- [ ] Alerts configured for incidents

## Known MVP limitations

Internet-facing site initially uses HTTP, no app authentication, and does not process private user information. Before any production use, use HTTPS, private compute, centralized auth, secrets management, more rigorous hardening and HA for telemetry.

