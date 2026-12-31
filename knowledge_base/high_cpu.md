# High CPU Utilization Runbook

## Symptoms
- CPU utilization consistently above 90 percent.
- Increased application latency.
- Slow response times.
- Infrastructure resource saturation.

## Possible Root Causes
- Increased application traffic.
- Inefficient application code.
- Excessive retries or infinite loops.
- Background processes consuming resources.
- Insufficient compute capacity.

## Diagnostic Procedures
1. Review CPU utilization metrics.
2. Run top to identify resource-intensive processes.
3. Run ps aux --sort=-%cpu to identify high CPU consumers.
4. Review application logs for errors and retries.
5. Compare CPU utilization with traffic metrics.
6. Review recent deployments and configuration changes.

## Resolution
- Correct inefficient application behavior.
- Reduce unnecessary retries.
- Scale compute resources when justified.
- Roll back problematic deployments after approval.
- Terminate processes only after impact assessment and approval.

## Verification
- Confirm CPU utilization returns to acceptable levels.
- Monitor p95 and p99 application latency.
- Verify application availability.
- Confirm resource saturation has been resolved.

## Safety
- Do not terminate critical processes without approval.
- Assess business impact before scaling.
- Document root cause and preventive actions.