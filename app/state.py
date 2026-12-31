from typing import TypedDict


class IncidentState(TypedDict, total=False):
    incident: str
    logs: str
    research: str
    diagnostics: str
    resolution: str
    validation: str
    approved: bool
    retry_count: int
    retrieved_context: str
    sources: list[str]