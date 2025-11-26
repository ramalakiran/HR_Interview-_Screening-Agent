from typing import Dict, Any, List

def resume_parser_tool(resume_text: str) -> Dict[str, Any]:
    lines = [l.strip() for l in resume_text.splitlines() if l.strip()]
    parsed = {"text": resume_text, "lines": lines}
    return parsed

def jd_parser_tool(jd_text: str) -> Dict[str, Any]:
    skills = []
    lines = [l.strip() for l in jd_text.splitlines() if l.strip()]
    for l in lines:
        if "skill" in l.lower() or "require" in l.lower():
            parts = l.split(":")
            if len(parts) > 1:
                skills += [s.strip() for s in parts[1].split(",") if s.strip()]
            else:
                skills += [s.strip() for s in l.split("-") if s.strip()]
    if not skills and lines:
        skills = [s.strip() for s in lines[0].split(",") if s.strip()]
    return {"text": jd_text, "skills": skills}

def skills_extractor_tool(parsed_resume: Dict[str, Any]) -> List[str]:
    text = parsed_resume.get("text", "")
    keywords = ["Python", "Java", "SQL", "AWS", "Docker", "Kubernetes", "Pytorch", "TensorFlow", "React"]
    found = []
    for k in keywords:
        if k.lower() in text.lower():
            found.append(k.lower())
    return found

def experience_normalizer(parsed_resume: Dict[str, Any]) -> Dict[str, Any]:
    text = parsed_resume.get("text", "")
    years = 0
    if "year" in text.lower():
        years = 3
    return {"total_years": years}

def skill_matcher_tool(candidate_skills: List[str], jd_skills: List[str]) -> Dict[str, Any]:
    cand_set = set([s.lower() for s in candidate_skills])
    jd_set = set([s.lower() for s in jd_skills])
    exact = list(cand_set & jd_set)
    missing = list(jd_set - cand_set)
    score = int((len(exact) / (len(jd_set) + 1)) * 100)
    return {"exact_matches": exact, "missing": missing, "match_score": score}

def scoring_tool(candidate_profile: Dict[str, Any], jd_profile: Dict[str, Any], matches: Dict[str, Any]) -> Dict[str, Any]:
    skill_score = matches.get("match_score", 0)
    exp = candidate_profile.get("experience", {}).get("total_years", 0)
    exp_score = min(exp * 10, 30)
    overall = min(100, skill_score + exp_score)
    return {"overall": overall, "categories": {"skills": skill_score, "experience": exp_score}}

def explainability_tool(score_details: Dict[str, Any], candidate_profile: Dict[str, Any], jd_profile: Dict[str, Any]) -> str:
    parts = []
    parts.append(f"Overall score: {score_details['overall']}")
    parts.append(f"Skills score: {score_details['categories']['skills']}")
    parts.append(f"Experience score: {score_details['categories']['experience']}")
    return " | ".join(parts)