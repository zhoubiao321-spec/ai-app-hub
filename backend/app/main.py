from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import init_db
from app.api.apps import router as apps_router
from app.api.chat import router as chat_router
from app.api.crawler_api import router as crawler_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield

app = FastAPI(
    title="AI应用枢纽",
    description="自动收集国内AI应用并智能路由用户需求",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(apps_router)
app.include_router(chat_router)
app.include_router(crawler_router)


@app.get("/api/health")
async def health():
    return {"status": "ok", "service": "AI应用枢纽"}
