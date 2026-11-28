# 01 — Product Requirements Document (PRD)

**Project:** ResilioOps  
**Version:** 1.0 (design baseline)  
**Region:** ap-south-1 (Mumbai)  
**Status:** Planned  

## Problem

A small business web service may become unavailable because its application process fails or its EC2 instance becomes unhealthy. Manual detection and intervention delay recovery.

## Goal

Build and demonstrate a cloud-hosted web application that remains accessible through healthy instances, provides operational visibility, detects selected failures, and performs bounded automated recovery.

## Users

- Website visitors: access a lightweight service-status dashboard.
- DevOps operator: views infrastructure health, alerts and incident evidence.

## MVP scope

| ID | Requirement | Acceptance evidence |
|---|---|---|
| FR-01 | Serve a Flask dashboard | Browser screenshot + verified HTTP response |
| FR-02 | Expose `GET /health` and `/metrics` | HTTP test output and Prometheus scrape |
| FR-03 | Route through ALB | ALB DNS URL and target group health |
| FR-04 | Use ASG across two AZs | ASG configuration and two healthy targets |
| FR-05 | Collect host and application metrics | Prometheus targets + Grafana dashboard |
| FR-06 | Detect selected failures | Alert state and logs |
| FR-07 | Recover a stopped app service where SSM remains reachable | Controlled test and recovery timestamps |
| FR-08 | Replace an unhealthy instance via ASG | ASG activity and target registration evidence |
| FR-09 | Notify operator of incidents | Confirmed email subscription and test message |
| FR-10 | Document security, costs, and tests | Repository docs and evidence links |

## Non-functional requirements

- Two app instances in distinct Availability Zones during failover tests.
- Least-privilege IAM and no hard-coded AWS access keys.
- EC2 application ports restricted to inbound traffic from ALB security group.
- Monitoring ports accessible only from approved private networking/admin path.
- Repeatable setup and cleanup procedures.
- Actual results measured; no invented uptime or recovery statistics.

## Out of scope for MVP

Production-grade SLA, zero-downtime guarantee, fully private-subnet architecture with NAT/VPC endpoints, multi-region disaster recovery, user accounts, production TLS/domain, Kubernetes, Terraform, and fully autonomous general-purpose remediation.

## Acceptance criteria

Final submission contains a working AWS deployment, at least three AWS services, IAM/security evidence, architecture diagram, implementation documentation, monitored failure and recovery demonstrations, measurable test outcomes, GitHub repository, and short demo video.

## Risks

- ALB, EC2, EBS, IPv4 and telemetry can incur charges even with low traffic.
- Application restart and instance replacement mechanisms can race; tests must isolate them.
- A dedicated monitoring EC2 server is a single point of failure for telemetry in this MVP.
- Public-facing HTTP is acceptable only for a no-login demo with no sensitive user data.
