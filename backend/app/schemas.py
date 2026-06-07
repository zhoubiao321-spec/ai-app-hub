from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class AIAppBase(BaseModel):
    name: str
    description: str = ""
    url: str
    category: str = "通用"
    tags: str = ""
    logo_url: str = ""
    provider: str = ""
    api_available: int = 0
    api_docs_url: str = ""


class AIAppCreate(AIAppBase):
    pass


class AIAppUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    url: Optional[str] = None
    category: Optional[str] = None
    tags: Optional[str] = None
    logo_url: Optional[str] = None
    provider: Optional[str] = None
    api_available: Optional[int] = None
    api_docs_url: Optional[str] = None
    is_active: Optional[int] = None
    rating: Optional[float] = None


class AIAppResponse(AIAppBase):
    id: int
    is_active: int
    visit_count: int
    rating: float
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class ChatRequest(BaseModel):
    message: str
    history: Optional[List[dict]] = []


class ChatResponse(BaseModel):
    reply: str
    suggested_apps: List[AIAppResponse] = []
    intent: str = ""
    direct_answer: bool = False
