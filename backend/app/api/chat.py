from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models import AIApp
from app.schemas import ChatRequest, ChatResponse
from app.router.matcher import generate_reply

router = APIRouter(prefix="/api/chat", tags=["智能对话"])


@router.post("", response_model=ChatResponse)
async def chat(request: ChatRequest, db: AsyncSession = Depends(get_db)):
    reply, _ = await generate_reply(request.message, request.history, [])

    return ChatResponse(
        reply=reply,
        suggested_apps=[],
        intent="",
        direct_answer=True,
    )
