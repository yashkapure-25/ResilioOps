# 02 — AWS Architecture and Data Flows

**State:** Proposed design, not as-built.

## Architecture diagram

```mermaid
flowchart TD
    U[Browser / User] -->|HTTP| ALB[Application Load Balancer]
    subgraph VPC[AWS VPC — ap-south-1]
      ALB --> TG[Target Group /health]
      subgraph ASG[EC2 Auto Scaling Group — two AZs]
        TG --> A[EC2 App A: Nginx + Gunicorn + Flask]
        TG --> B[EC2 App B: Nginx + Gunicorn + Flask]
      end
      MON[Dedicated Monitoring EC2: Prometheus + Grafana]
      MON -.->|private scrape :9100 + /metrics| A
      MON -.->|private scrape :9100 + /metrics| B
    end
    SCHED[EventBridge Scheduler] --> L[Lambda health coordinator]
    L -->|health check| ALB
    L -->|approved restart only| SSM[Systems Manager Run Command]
    SSM --> A
    SSM --> B
    L --> SNS[Amazon SNS notifications]
    ALB --> CW[CloudWatch metrics]
    L --> CW
    ASG --> CW
    IAM[IAM policies and instance profiles] -.-> SSM
    IAM -.-> L
    IAM -.-> ASG
```

## Traffic path

Browser → ALB listener → target group → healthy Nginx → Gunicorn → Flask response.

## Observability path

Prometheus on dedicated monitoring EC2 discovers or uses private EC2 targets, scrapes Node Exporter (host metrics) and Flask `/metrics` (application metrics); Grafana queries Prometheus for dashboards and alerts. CloudWatch records native AWS metrics and Lambda logs.

## Recovery paths

1. **App-process recovery:** An authorized Lambda/SSM workflow attempts a bounded restart of a failed app service on an instance confirmed reachable. Check health again and notify the operator.
2. **Infrastructure recovery:** ALB target health can inform ASG health checks; when enabled and after health check grace period, the ASG can replace unhealthy instances.
3. **Coordination:** Use instance tags, cooldowns, and staged experiments so an SSM restart test does not conflict with an ASG replacement test.

## Networking design

- Two public subnets in different AZs host the internet-facing ALB.
- For cost-controlled MVP, app instances may use public subnets but **do not** expose app ports directly to the internet. Inbound web traffic must come from ALB SG only. Public IP necessity is reviewed before launch.
- Monitoring EC2 shares VPC connectivity and does not expose Prometheus port 9090, Node Exporter 9100, or Grafana 3000 publicly. Admin access uses Systems Manager port forwarding, preferably with access controls.
- No NAT Gateway for MVP; outbound access requirements must be confirmed before launch.

## Operational limitations

- ALB health checks do not themselves restart Nginx.
- ASG replacement needs the appropriate ELB health-check configuration.
- Monitoring VM is not highly available.
- This diagram is a target design; update an as-built diagram after deployment.
