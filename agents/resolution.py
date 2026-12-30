from app.bedrock_client import ask_model
from app.state import IncidentState


def resolution_agent(state: IncidentState):

    prompt = f"""
    You are an IT Operations Resolution Agent.

    Incident:
    {state["incident"]}

    Research findings:
    {state["research"]}

    Diagnostic findings:
    {state["diagnostics"]}

    Previous validation feedback:
    {state.get("validation", "None")}

    Provide:
    1. Recommended remediation steps
    2. Relevant AWS or Linux commands
    3. Potential risks
    4. Rollback plan
    5. Post-remediation verification steps

    Prioritize non-disruptive actions.
    Require human approval for infrastructure changes.
    Do not claim that any commands were executed.
    """

    result = ask_model(prompt)

    print("[Resolution Agent] Completed")

    return {"resolution": result}