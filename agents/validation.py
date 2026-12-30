from app.bedrock_client import ask_model
from app.state import IncidentState


def validation_agent(state: IncidentState):

    prompt = f"""
    You are an IT Operations Validation Agent.

    Incident:
    {state["incident"]}

    Available evidence:
    {state.get("logs", "No logs provided")}

    Diagnostic findings:
    {state["diagnostics"]}

    Proposed resolution:
    {state["resolution"]}

    Evaluate:
    1. Technical accuracy
    2. Consistency with available evidence
    3. Operational risks
    4. Rollback plan
    5. Verification steps
    6. Human approval requirements

    Start your response with exactly APPROVED
    or REJECTED on the first line.

    Then explain your decision.
    Reject unsupported or unsafe recommendations.
    """

    result = ask_model(prompt)

    decision = result.strip().splitlines()
    approved = bool(decision) and decision[0].strip() == "APPROVED"

    print("[Validation Agent] Completed")
    print(f"Approved: {approved}")

    return {
        "validation": result,
        "approved": approved,
        "retry_count": state.get("retry_count", 0) + 1
    }