from fastapi import APIRouter, Depends, HTTPException
from typing import Dict
from ..agents.orchestration_agent import OrchestrationAgent
from ..schemas.chat import ChatInput, ChatResponse

router = APIRouter(
    prefix="/chat",
    tags=["chat"]
)

orchestration_agent = OrchestrationAgent()

@router.post("/message", response_model=ChatResponse)
async def process_chat_message(chat_input: ChatInput):
    """
    Process a chat message through the orchestration agent
    """
    try:
        response = await orchestration_agent.process_message(
            chat_input.message,
            chat_input.user_id
        )
        return ChatResponse(
            message=response["response"],
            recommendations=response.get("recommendations", []),
            metadata=response
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))