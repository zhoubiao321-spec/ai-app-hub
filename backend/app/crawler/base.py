from abc import ABC, abstractmethod
from typing import List

from app.schemas import AIAppCreate


class BaseCrawler(ABC):
    @abstractmethod
    async def crawl(self) -> List[AIAppCreate]:
        pass
