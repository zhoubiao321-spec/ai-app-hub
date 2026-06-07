from sqlalchemy import Column, Integer, String, Text, DateTime, Float, func

from app.database import Base


class AIApp(Base):
    __tablename__ = "ai_apps"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(200), nullable=False, index=True)
    description = Column(Text, default="")
    url = Column(String(500), nullable=False)
    category = Column(String(100), default="通用", index=True)
    tags = Column(String(500), default="")
    logo_url = Column(String(500), default="")
    provider = Column(String(200), default="")
    api_available = Column(Integer, default=0)
    api_docs_url = Column(String(500), default="")
    is_active = Column(Integer, default=1)
    visit_count = Column(Integer, default=0)
    rating = Column(Float, default=0.0)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
