from fastapi import APIRouter

router = APIRouter(prefix="/player", tags=["Player"])

@router.get("/")
def route_confirmation():
    return {'message':'player route'}