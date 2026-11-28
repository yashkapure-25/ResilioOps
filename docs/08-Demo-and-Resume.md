# 08 — Demo Video Plan and Resume Evidence

## Short demonstration storyboard (target 3–4 minutes)

1. **Problem and solution (20–30 sec):** Explain why high availability and automatic recovery matter.
2. **Architecture (30 sec):** Show ALB, ASG in two AZs, application, Prometheus/Grafana, recovery.
3. **Live application (30 sec):** Open ALB URL, show two healthy targets.
4. **Observability (30 sec):** Show Prometheus target health and Grafana dashboard.
5. **Failure simulation (60–90 sec):** Stop app service on a test instance, show alert/health signals, automatic recovery and timestamps.
6. **Evidence and security (30 sec):** Show IAM/SG restrictions, logs and measured result.
7. **Conclusion (20 sec):** Explain limitations and lessons learned.

## Screenshots to collect

- ALB DNS app page
- ALB target group with two healthy targets
- ASG with two AZs
- Prometheus targets and sample queries
- Grafana dashboards with real metrics
- CloudWatch logs, recovery invocation and ASG activity
- SNS subscription and redacted notification
- Security groups and IAM role permission summary
- Test-results table and cost summary

## Resume XYZ framework

**Formula:** Accomplished [X], as measured by [Y], by doing [Z].

Use only verified, context-appropriate measurements.

- **Resilience:** Implemented automated application recovery, measured by **[N successes / M controlled failures]** and **[observed median recovery time]**, by integrating [verified AWS mechanisms].
- **High availability:** Improved service continuity in controlled failover tests, measured by **[verified response outcomes and target replacement time]**, by deploying an ALB and an EC2 ASG across two AZs.
- **Observability:** Added metrics and incident visibility, measured by **[actual number of monitored targets, dashboards and alerts]**, using Prometheus, Node Exporter and Grafana.

## Interview talking points

- Why use both application restart and ASG replacement?
- Why monitor on a separate instance?
- What happens when monitoring itself fails?
- Why is an ALB not the same as a high-availability guarantee?
- How do IAM and security groups reduce risk?
- What would you change for a production deployment?

## Final links

- GitHub: [insert verified link]
- App URL: [insert URL after deployment]
- Architecture image: [insert link]
- Demo video: [insert URL]
