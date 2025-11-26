from typing import Dict, Any
import json
import os

MEMORY_FILE = "project/memory/store.json"

def _ensure_store():
    if not os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "w") as f:
            json.dump({}, f)

def save_session(session_id: str, data: Dict[str, Any]):
    _ensure_store()
    with open(MEMORY_FILE, "r+") as f:
        store = json.load(f)
        store[session_id] = data
        f.seek(0)
        json.dump(store, f)
        f.truncate()

def load_session(session_id: str) -> Dict[str, Any]:
    _ensure_store()
    with open(MEMORY_FILE, "r") as f:
        store = json.load(f)
    return store.get(session_id, {})