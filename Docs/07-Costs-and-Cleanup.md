# 07 — AWS Costs, Safeguards and Cleanup

**Status:** Planning estimates only; real AWS bill not yet reviewed.

## Chargeable components

- Two application EC2 instances (during HA demonstration)
- One monitoring EC2 instance
- Application Load Balancer (hourly + LCU usage)
- EBS volumes and snapshots
- Public IPv4 addresses, where assigned
- CloudWatch ingestion, logs and alarms if beyond allowances
- Data transfer and any additional telemetry/API activity

## Operating assumptions

Use `ap-south-1`, modest instance sizes, short test windows and limited Prometheus retention. Check instance sizing carefully: a tiny monitoring instance may not have sufficient RAM for both Prometheus and Grafana under load.

## Billing checklist

- [ ] Verify account plan, free credits, and AWS billing status
- [ ] Create cost budget with email notification (alerts are not hard caps)
- [ ] Record start and stop timestamps for chargeable resources
- [ ] Inspect Cost Explorer and Bills after demonstration
- [ ] Avoid NAT Gateway in MVP
- [ ] Estimate ALB, IPv4, EBS, and EC2 together before launch

## Build session log

| Date | Resources launched | Start UTC | End UTC | Cost estimate | Actual bill/credit |
|---|---|---|---|---|---|
| [YYYY-MM-DD] | | | | | |

## Cleanup runbook (execute only after evidence is saved)

1. Disable EventBridge schedules and relevant alerts.
2. Set ASG desired/min/max to zero or delete ASG and its resources in dependency order.
3. Delete ALB, listeners, and target groups when no longer needed.
4. Terminate application and monitoring EC2 instances.
5. Delete unused EBS volumes, snapshots, Elastic IP allocations and related security groups if applicable.
6. Remove unnecessary Lambda, SNS subscriptions/topics, CloudWatch log groups, IAM roles, and launch templates.
7. Verify EC2, ALB, EBS, EIP, and relevant billing pages show no unexpected active resources.
8. Keep only safe documentation and redacted evidence in the public repository.

**Warning:** Deleting infrastructure makes the live demo URL unavailable. Capture the video first.
