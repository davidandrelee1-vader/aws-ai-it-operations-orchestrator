# HTTP 503 Service Unavailable Runbook

## Symptoms
- Application returning HTTP 503 errors.
- Application Load Balancer has no healthy targets.
- Application health checks are failing.
- Service unavailable following a recent deployment.

## Possible Root Causes
- Application process stopped or crashed.
- Incorrect target group health check configuration.
- Security group blocking application traffic.
- Application listening on the wrong port.
- Failed application deployment.
- Resource saturation.

## Diagnostic Procedures
1. Check ALB HealthyHostCount and UnHealthyHostCount.
2. Review target group health status and reason codes.
3. Check application and system logs.
4. Verify application listening ports using ss -tulpn.
5. Test the application health endpoint using curl.
6. Review security group rules.
7. Compare current and previous deployment configurations.

## Resolution
- Correct health check configuration if necessary.
- Restore application connectivity.
- Fix application startup errors.
- Roll back a failed deployment after approval.
- Restart services only when justified by diagnostic evidence.

## Verification
- Confirm targets return to healthy status.
- Confirm application endpoint returns HTTP 200.
- Monitor HTTP 5xx errors and request latency.
- Confirm application availability.

## Safety
- Obtain human approval before disruptive changes.
- Maintain a rollback plan.
- Document the incident and root cause.