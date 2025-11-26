from typing import Dict, Any

def build_planner_context(user_input: str, memory: Dict[str, Any]) -> Dict[str, Any]:
    summary = (user_input[:800] + "...") if len(user_input) > 800 else user_input
    return {"summary": summary, "memory_snapshot": memory}

def build_worker_context(task_batch: Dict[str, Any], memory: Dict[str, Any]) -> Dict[str, Any]:
    return {"task_batch": task_batch, "memory_snapshot": memory}

def build_evaluator_context(plan: Dict[str, Any], user_status: Dict[str, Any], memory: Dict[str, Any]) -> Dict[str, Any]:
    return {"plan": plan, "user_status": user_status, "memory_snapshot": memory}