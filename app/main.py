from app.orchestrator import orchestrator


def main():

    incident = {
        "incident": "Production application returning HTTP 503 errors",
        "logs": """
        ALB healthy target count: 0
        Application health check failed
        Recent application deployment detected
        Health endpoint returning HTTP 500
        """,
        "approved": False,
        "retry_count": 0
    }

    print("\nStarting AI IT Operations Orchestrator\n")

    result = orchestrator.invoke(incident)

    print("\n========== INCIDENT REPORT ==========")

    print("\n--- RESEARCH ---")
    print(result["research"])

    print("\n--- DIAGNOSTICS ---")
    print(result["diagnostics"])

    print("\n--- RESOLUTION ---")
    print(result["resolution"])

    print("\n--- VALIDATION ---")
    print(result["validation"])

    print("\n--- WORKFLOW STATUS ---")

    if result["approved"]:
        print("AI validation passed. Human approval required before changes.")
    else:
        print("Validation failed. Escalate for human review.")

    print("Validation attempts:", result["retry_count"])


if __name__ == "__main__":
    main()