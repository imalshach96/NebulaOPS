from pydantic import BaseModel
from typing import List, Dict, Any, Optional

class ChatInput(BaseModel):
    message: str
    user_id: str
    context: Optional[Dict[str, Any]] = None

class ChatResponse(BaseModel):
    message: str
    recommendations: List[str]
    metadata: Dict[str, Any]