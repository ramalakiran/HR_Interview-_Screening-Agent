import time
import json
import os

LOG_FILE = "project/core/logs.jsonl"

def _ensure_log():
    d = os.path.dirname(LOG_FILE)
    if d and not os.path.exists(d):
        os.makedirs(d, exist_ok=True)

def log_agent_call(agent_name: str, payload: dict):
    _ensure_log()
    entry = {"ts": time.time(), "agent": agent_name, "payload": payload}
    with open(LOG_FILE, "a") as f:
        f.write(json.dumps(entry) + "\n")

def log_tool_call(tool_name: str, payload: dict):
    log_agent_call(tool_name, payload)