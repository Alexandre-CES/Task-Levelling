from contextlib import asynccontextmanager

from fastapi import FastAPI

import app.models  # noqa: F401 - register all SQLAlchemy models on Base
from app.api.routes.router import api_router
from app.core.config import settings
from app.core.database import Base, SessionLocal, engine
from app.models import Attribute


def seed_default_attributes() -> None:
    """Insert default attributes if they do not exist yet."""
    with SessionLocal() as session:
        existing_names = {
            name for (name,) in session.query(Attribute.name).all()
        }
        new_attrs = [
            Attribute(**attr)
            for attr in settings.DEFAULT_ATTRIBUTES
            if attr["name"] not in existing_names
        ]
        if new_attrs:
            session.add_all(new_attrs)
            session.commit()


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    seed_default_attributes()
    yield


app = FastAPI(title="TaskLevelling API", lifespan=lifespan)
app.include_router(api_router, prefix="/api")
