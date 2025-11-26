from typing import Dict, Any
from project.core.observability import log_agent_call
from project.tools.tools import scoring_tool, explainability_tool

class Evaluator:
    """Evaluator agent computes scores and recommendations."""

    def __init__(self):
        pass

    def evaluate(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        candidate_profile = payload.get("candidate_profile", {})
        jd_profile = payload.get("jd_profile", {})
        matches = payload.get("matches", {})

        score_details = scoring_tool(candidate_profile, jd_profile, matches)
        if score_details["overall"] >= 80:
            recommendation = "ONSITE"
        elif score_details["overall"] >= 60:
            recommendation = "TECH_SCREEN"
        elif score_details["overall"] >= 40:
            recommendation = "PHONE_SCREEN"
        else:
            recommendation = "REJECT"

        rationale = explainability_tool(score_details, candidate_profile, jd_profile)
        report = {
            "score": score_details["overall"],
            "category_scores": score_details["categories"],
            "recommendation": recommendation,
            "confidence": 0.5,
            "rationale": rationale,
            "evidence": candidate_profile.get("parsed_resume", {})
        }
        log_agent_call("evaluator", {"score": report["score"], "recommendation": recommendation})
        return {"screening_report": report}