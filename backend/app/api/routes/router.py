from fastapi import APIRouter
from app.api.routes.v1 import player, quests, shop

v1_router = APIRouter(prefix="/v1")
v1_router.include_router(quests.router)
v1_router.include_router(player.router)
v1_router.include_router(shop.router)

# Roteador principal da API
api_router = APIRouter()
api_router.include_router(v1_router)