# Kubernetes CrashLoopBackOff Runbook

## Symptoms
- Pods repeatedly restarting.
- Pod status shows CrashLoopBackOff.
- Application unavailable or degraded.
- Container restart count increasing.

## Possible Root Causes
- Application startup failure.
- Missing environment variables.
- Incorrect ConfigMap or Secret configuration.
- Container memory limit exceeded.
- Incorrect liveness probe.
- Faulty container image.

## Diagnostic Procedures
1. Run kubectl get pods -A.
2. Run kubectl describe pod POD_NAME -n NAMESPACE.
3. Run kubectl logs POD_NAME --previous -n NAMESPACE.
4. Review Kubernetes events.
5. Check container resource requests and limits.
6. Review startup, readiness and liveness probes.
7. Check deployment rollout history.

## Resolution
- Correct application configuration.
- Restore missing dependencies.
- Adjust resource limits based on evidence.
- Correct probe configuration.
- Roll back faulty deployments after approval.

## Verification
- Confirm pods enter Running and Ready states.
- Verify restart count stops increasing.
- Confirm service endpoints are available.
- Monitor application error rate and latency.

## Safety
- Obtain approval before production changes.
- Preserve deployment rollback history.
- Do not expose secret values in logs.