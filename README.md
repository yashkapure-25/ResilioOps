# ResilioOps

**Highly Available AWS Web Application with Observability and Automated Recovery**

> **Status:** Design approved; deployment and operational claims pending verification.

ResilioOps is a junior DevOps portfolio project that deploys a small Flask service-status dashboard behind an AWS Application Load Balancer (ALB), uses an EC2 Auto Scaling Group (ASG) across two Availability Zones, collects metrics with Prometheus, displays them in Grafana, and demonstrates controlled recovery and notifications.

## Business problem

Application failures can interrupt service. Operations teams need health monitoring, automated recovery where safe, visibility into incidents, and evidence that the system behaves as intended.

## Planned stack

AWS EC2, ALB, Auto Scaling, VPC, IAM, Systems Manager, Lambda, EventBridge Scheduler, SNS, CloudWatch; Python Flask, Gunicorn, Nginx, Prometheus, Node Exporter, Grafana, GitHub.

## Documentation

- [PRD](Docs/01-PRD.md)
- [Architecture](Docs/02-Architecture.md)
- [Tech Stack](Docs/03-Tech-Stack.md)
- [Implementation Log](Docs/04-Implementation-Log.md)
- [Security Plan](Docs/05-Security.md)
- [Test Plan and Results](Docs/06-Test-Plan-and-Results.md)
- [Cost and Cleanup](Docs/07-Costs-and-Cleanup.md)
- [Demo and Resume Evidence](Docs/08-Demo-and-Resume.md)

## Current status

| Component | Status |
|---|---|
| PRD and target architecture | Planned |
| Flask application | Not deployed |
| ALB and ASG | Not deployed |
| Prometheus and Grafana | Not deployed |
| Automated recovery | Not deployed |
| Measured test results | Pending |

**Note:** This repo must not imply successful deployment until screenshots, URLs, and test evidence are available.
