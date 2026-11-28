# 03 — Technology Stack and Design Decisions

| Component | Choice | Reason |
|---|---|---|
| Frontend | HTML, CSS, Bootstrap | Small, easily demonstrated status dashboard |
| Application | Python Flask | Simple HTTP, `/health`, `/metrics` endpoints |
| Process serving | Gunicorn behind Nginx | Demonstrate standard Linux service stack |
| App compute | EC2 in ASG | Hands-on Linux, scaling and replacement |
| Load balancing | Application Load Balancer | HTTP routing and target health checks |
| Scaling | EC2 Auto Scaling | Desired capacity and unhealthy instance replacement |
| Host metrics | Prometheus Node Exporter | CPU, RAM, disk and network telemetry |
| App metrics | Prometheus Python client | Request and error counters, latency histograms |
| Metrics store | Self-hosted Prometheus | Learn scrape jobs, labels, retention and queries |
| Dashboards | Grafana OSS | Build infra and service-health dashboards |
| AWS telemetry | CloudWatch | Native ALB/ASG metrics, Lambda logs and alarms |
| Recovery | Lambda + EventBridge Scheduler + SSM | Controlled incident logic and remote service restart |
| Notifications | SNS email | Low-complexity incident delivery |
| Security | IAM instance profiles + security groups | Temporary credentials, scoped network paths |
| Source control | GitHub | Versioned code and docs |

## Monitoring panels planned

- `up` state per monitored target
- CPU busy percentage, available memory, filesystem utilization
- HTTP request throughput (requests/second)
- HTTP 5xx rate, request latency (p95 if histogram implemented)
- ALB healthy target count (native CloudWatch, separately or via integration)

## Naming convention

Resource names will start with `resilioops-`, e.g. `resilioops-asg`, `resilioops-alb`, `resilioops-app-sg`, and `resilioops-monitor`.

## Version control

Pin application dependencies and record version numbers after installation. Do not paste an untested installation command into the 'verified' runbook.
