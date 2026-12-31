# Critical CVE Remediation Runbook

## Symptoms
- Trivy reports critical container vulnerabilities.
- Security monitoring identifies a vulnerable dependency.
- CI/CD security gate blocks deployment.

## Possible Root Causes
- Outdated container base image.
- Vulnerable application dependency.
- Unpatched operating system package.
- Unsupported software version.

## Diagnostic Procedures
1. Identify the CVE identifier.
2. Identify the affected package and version.
3. Review vendor security advisories.
4. Determine whether a fixed version exists.
5. Assess application exposure and business impact.
6. Identify affected container images and workloads.

## Resolution
- Update the vulnerable dependency.
- Replace the vulnerable base image.
- Rebuild the container image.
- Run automated application tests.
- Rescan the image using Trivy.
- Deploy the corrected image after approval.

## Verification
- Confirm the vulnerability is remediated.
- Confirm security policy requirements are satisfied.
- Verify application functionality.
- Monitor production health after authorized deployment.

## Safety
- Do not bypass vulnerability scanning.
- Document temporary risk exceptions.
- Maintain rollback capability.
- Coordinate remediation with security stakeholders.