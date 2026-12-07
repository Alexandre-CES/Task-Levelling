from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.models import player, quest, reward, attribute
from app.api.routes.router import api_router
from app.core.database import Base, engine


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(title="TaskLevelling API", lifespan=lifespan)
app.include_router(api_router, prefix="/api")