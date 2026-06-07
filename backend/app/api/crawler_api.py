from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models import AIApp
from app.crawler.sources import PredefinedCrawler

router = APIRouter(prefix="/api/crawler", tags=["爬虫管理"])


@router.post("/seed")
async def seed_apps(db: AsyncSession = Depends(get_db)):
    from sqlalchemy import select, func

    count_result = await db.execute(select(func.count(AIApp.id)))
    count = count_result.scalar()
    if count and count > 0:
        return {"message": f"数据库中已有 {count} 条记录，跳过初始化", "count": count}

    crawler = PredefinedCrawler()
    apps = await crawler.crawl()
    for app_data in apps:
        app = AIApp(**app_data.model_dump())
        db.add(app)
    await db.commit()
    return {"message": f"成功导入 {len(apps)} 个AI应用", "count": len(apps)}
