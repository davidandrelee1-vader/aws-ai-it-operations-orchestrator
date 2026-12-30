from app.bedrock_client import ask_model
from app.state import IncidentState


def research_agent(state: IncidentState):

    prompt = f"""
    You are an IT Operations Research Agent.

    Incident:
    {state["incident"]}

    Identify:
    1. Relevant technical concepts
    2. Common causes
    3. Recommended troubleshooting procedures

    Be concise and do not invent evidence.
    """

    result = ask_model(prompt)

    print("[Research Agent] Completed")

    return {"research": result}