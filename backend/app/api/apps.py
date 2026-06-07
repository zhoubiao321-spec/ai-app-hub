from typing import Optional, List
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import select, or_
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models import AIApp
from app.schemas import AIAppCreate, AIAppUpdate, AIAppResponse

router = APIRouter(prefix="/api/apps", tags=["AI应用管理"])


@router.get("", response_model=List[AIAppResponse])
async def list_apps(
    category: Optional[str] = Query(None),
    search: Optional[str] = Query(None),
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    db: AsyncSession = Depends(get_db),
):
    stmt = select(AIApp).where(AIApp.is_active == 1)
    if category:
        stmt = stmt.where(AIApp.category == category)
    if search:
        pattern = f"%{search}%"
        stmt = stmt.where(
            or_(
                AIApp.name.like(pattern),
                AIApp.description.like(pattern),
                AIApp.tags.like(pattern),
                AIApp.provider.like(pattern),
            )
        )
    stmt = stmt.order_by(AIApp.visit_count.desc(), AIApp.id.desc())
    result = await db.execute(stmt.offset((page - 1) * page_size).limit(page_size))
    return result.scalars().all()


@router.get("/categories", response_model=List[str])
async def list_categories(db: AsyncSession = Depends(get_db)):
    stmt = select(AIApp.category).where(AIApp.is_active == 1).distinct()
    result = await db.execute(stmt)
    return [row[0] for row in result.all()]


@router.get("/{app_id}", response_model=AIAppResponse)
async def get_app(app_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(AIApp).where(AIApp.id == app_id))
    app = result.scalar_one_or_none()
    if not app:
        raise HTTPException(status_code=404, detail="AI应用不存在")
    return app


@router.post("/{app_id}/visit")
async def visit_app(app_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(AIApp).where(AIApp.id == app_id))
    app = result.scalar_one_or_none()
    if not app:
        raise HTTPException(status_code=404, detail="AI应用不存在")
    app.visit_count = (app.visit_count or 0) + 1
    await db.commit()
    return {"visit_count": app.visit_count}


@router.post("", response_model=AIAppResponse)
async def create_app(data: AIAppCreate, db: AsyncSession = Depends(get_db)):
    app = AIApp(**data.model_dump())
    db.add(app)
    await db.commit()
    await db.refresh(app)
    return app


@router.put("/{app_id}", response_model=AIAppResponse)
async def update_app(app_id: int, data: AIAppUpdate, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(AIApp).where(AIApp.id == app_id))
    app = result.scalar_one_or_none()
    if not app:
        raise HTTPException(status_code=404, detail="AI应用不存在")
    for k, v in data.model_dump(exclude_unset=True).items():
        setattr(app, k, v)
    await db.commit()
    await db.refresh(app)
    return app


@router.delete("/{app_id}")
async def delete_app(app_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(AIApp).where(AIApp.id == app_id))
    app = result.scalar_one_or_none()
    if not app:
        raise HTTPException(status_code=404, detail="AI应用不存在")
    app.is_active = 0
    await db.commit()
    return {"message": "已删除"}
