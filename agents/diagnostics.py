from app.bedrock_client import ask_model
from app.state import IncidentState


def diagnostics_agent(state: IncidentState):

    prompt = f"""
    You are an IT Operations Diagnostics Agent.

    Incident:
    {state["incident"]}

    Research findings:
    {state["research"]}

    Available logs:
    {state.get("logs", "No logs provided")}

    Identify:
    1. Most probable root cause
    2. Supporting evidence
    3. Affected infrastructure components
    4. Additional diagnostic steps

    Distinguish confirmed evidence from assumptions.
    Do not invent logs or metrics.
    """

    result = ask_model(prompt)

    print("[Diagnostics Agent] Completed")

    return {"diagnostics": result}