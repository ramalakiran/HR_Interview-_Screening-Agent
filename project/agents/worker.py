from typing import Dict, Any
from project.tools.tools import resume_parser_tool, skills_extractor_tool, jd_parser_tool, experience_normalizer, skill_matcher_tool
from project.core.observability import log_agent_call
from project.core.a2a_protocol import create_message

class Worker:
    """Worker agent executes parsing and extraction tasks using tools."""

    def __init__(self):
        pass

    def execute_task_batch(self, task_batch: Dict[str, Any]) -> Dict[str, Any]:
        payload = task_batch.get("metadata", {})
        user_input = payload.get("user_input", "")
        parts = user_input.split("---JD---")
        resume_text = parts[0].strip() if parts else ""
        jd_text = parts[1].strip() if len(parts) > 1 else ""

        parsed_resume = resume_parser_tool(resume_text)
        parsed_jd = jd_parser_tool(jd_text)
        skills = skills_extractor_tool(parsed_resume)
        normalized_exp = experience_normalizer(parsed_resume)

        matches = skill_matcher_tool(skills, parsed_jd.get("skills", []))

        candidate_profile = {
            "parsed_resume": parsed_resume,
            "skills": skills,
            "experience": normalized_exp,
        }
        jd_profile = parsed_jd
        result = {
            "candidate_profile": candidate_profile,
            "jd_profile": jd_profile,
            "matches": matches
        }
        log_agent_call("worker", {"tasks": task_batch.get("tasks", [])})
        message = create_message(from_agent="worker", to_agent="evaluator", intent="EVALUATE_PLAN", payload=result, metadata={})
        return {"message": message, "result": result}