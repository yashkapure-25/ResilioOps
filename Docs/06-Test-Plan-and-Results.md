# 06 — Test Plan, Evaluation and Results

**Status:** Planned; results fields intentionally blank.

## Tests

| Test ID | Scenario | Expected behavior | Actual result | Evidence | Pass/Fail |
|---|---|---|---|---|---|
| T01 | `/health` on app | Returns HTTP 200 | Pending | | |
| T02 | ALB DNS page | Loads dashboard | Pending | | |
| T03 | Two AZ targets | Two healthy targets | Pending | | |
| T04 | Repeated browser requests | Responses include both instance IDs | Pending | | |
| T05 | Node Exporter scrape | `up == 1` for targets | Pending | | |
| T06 | Flask metrics scrape | Request metrics visible | Pending | | |
| T07 | Grafana dashboard | Displays live metrics | Pending | | |
| T08 | Stop app service | Failed target/alert observed | Pending | | |
| T09 | Trigger SSM restart | App service returns healthy | Pending | | |
| T10 | Instance failure simulation | ASG replaces unhealthy instance | Pending | | |
| T11 | SNS notification | Email received after subscription confirmation | Pending | | |
| T12 | Security-group check | No direct public metrics access | Pending | | |
| T13 | Monitoring failure | Document what breaks and alert limitations | Pending | | |
| T14 | Recovery cooldown | No infinite remediation loop | Pending | | |

## Measurement definitions

- **Recovery duration:** First confirmed failure timestamp → first confirmed sustained healthy timestamp, measured in seconds.
- **Alert latency:** First detected incident timestamp → notification receipt timestamp, measured in seconds.
- **Recovery success rate:** Number of successful, verified recoveries ÷ number of controlled recovery attempts × 100.
- **Test pass rate:** Passed test cases ÷ executed test cases × 100.
- **Response latency:** Use the actual measured values from Prometheus; do not claim production p95 until instrumented.

## Controlled recovery trial table

| Trial | Failure injected at (UTC) | Detected at | Recovery invoked at | Healthy again at | Duration (sec) | Successful? |
|---|---|---|---|---|---|---|
| 1 | | | | | | |
| 2 | | | | | | |
| 3 | | | | | | |
| 4 | | | | | | |
| 5 | | | | | | |
| 6 | | | | | | |
| 7 | | | | | | |
| 8 | | | | | | |
| 9 | | | | | | |
| 10 | | | | | | |

## Experiment safety

Perform failure injection only on owned demonstration resources. Isolate SSM restart tests from ASG replacement tests and record any grace-period/cooldown configuration.

## Results summary

- Test cases executed: **Pending**
- Tests passed: **Pending**
- Automated recoveries: **Pending**
- Median recovery duration: **Pending**
- Evidence links: **Pending**
