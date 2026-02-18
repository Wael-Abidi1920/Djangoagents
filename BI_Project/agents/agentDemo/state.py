from typing import TypedDict, Optional, Dict

class AgentState(TypedDict):
    user_input: str
    structured_output: Optional[Dict]
    error: Optional[str]
