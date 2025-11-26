from typing import Dict, Any
from project.core.a2a_protocol import create_message
from project.core.context_engineering import build_planner_context
from project.core.observability import log_agent_call

class Planner:
    """Planner agent builds a Task Batch from user input and memory."""

    def __init__(self):
        pass

    def plan_screening(self, user_input: str, memory: Dict[str, Any]) -> Dict[str, Any]:
        context = build_planner_context(user_input, memory)
        task_batch = {
            "intent": "EXECUTE_TASK_BATCH",
            "tasks": [
                "parse_resume",
                "extract_skills",
                "normalize_experience",
                "parse_job_description",
                "match_skills"
            ],
            "metadata": {
                "user_input": user_input,
                "context_summary": context.get("summary", "")
            }
        }
        log_agent_call("planner", {"task_count": len(task_batch["tasks"])})
        message = create_message(from_agent="planner", to_agent="worker",
                                 intent="EXECUTE_TASK_BATCH", payload=task_batch, metadata={})
        return {"message": message, "task_batch": task_batch}