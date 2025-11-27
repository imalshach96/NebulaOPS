from typing import Dict, Any

class InputHandler:
    """Validate and normalize incoming requests to the orchestration layer.

    Responsibilities:
    - Validate required fields
    - Normalize message text
    - Attach minimal metadata
    """

    def validate(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        if not isinstance(payload, dict):
            raise ValueError("payload must be a dict")

        message = payload.get("message")
        user_id = payload.get("user_id") or payload.get("userId")

        if not message or not isinstance(message, str):
            raise ValueError("message is required and must be a string")
        if not user_id or not isinstance(user_id, str):
            raise ValueError("user_id is required and must be a string")

        return self.normalize({"message": message, "user_id": user_id, "context": payload.get("context")})

    def normalize(self, data: Dict[str, Any]) -> Dict[str, Any]:
        # Basic normalization: trim and collapse whitespace
        message = data.get("message", "").strip()
        # collapse repeated whitespace
        message = " ".join(message.split())
        return {"message": message, "user_id": data.get("user_id"), "context": data.get("context")}
