import uuid
import time
from typing import Dict, Any

def create_message(from_agent: str, to_agent: str, intent: str, payload: Dict[str, Any], metadata: Dict[str, Any]) -> Dict[str, Any]:
    message = {
        "message_id": str(uuid.uuid4()),
        "session_id": metadata.get("session_id", str(uuid.uuid4())),
        "from_agent": from_agent,
        "to_agent": to_agent,
        "timestamp": time.time(),
        "intent": intent,
        "payload": payload,
        "metadata": metadata
    }
    return message

def validate_message(message: Dict[str, Any]) -> bool:
    required = ["message_id", "from_agent", "to_agent", "intent", "payload"]
    return all(k in message for k in required)