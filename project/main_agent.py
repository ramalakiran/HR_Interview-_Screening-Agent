from project.agents.planner import Planner
from project.agents.worker import Worker
from project.agents.evaluator import Evaluator
from project.memory.session_memory import save_session, load_session
from project.core.observability import log_agent_call
import uuid

class MainAgent:
    def __init__(self):
        self.planner = Planner()
        self.worker = Worker()
        self.evaluator = Evaluator()

    def handle_message(self, user_input: str) -> dict:
        session_id = str(uuid.uuid4())
        memory = load_session(session_id) or {}
        plan_output = self.planner.plan_screening(user_input, memory)
        worker_output = self.worker.execute_task_batch(plan_output["task_batch"])
        eval_output = self.evaluator.evaluate(worker_output["result"])
        response = {
            "response": eval_output["screening_report"],
            "session_id": session_id
        }
        save_session(session_id, {"last_report": response["response"]})
        log_agent_call("main_agent", {"session_id": session_id})
        return response

def run_agent(user_input: str):
    agent = MainAgent()
    result = agent.handle_message(user_input)
    return result["response"]