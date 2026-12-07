from fastapi import APIRouter

router = APIRouter(prefix="/quests", tags=["Quests"])

@router.get("/")
def route_confirmation():
    return {'message':'quests route'}