from fastapi import APIRouter

router = APIRouter(prefix="/shop", tags=["Shop"])

@router.get("/")
def route_confirmation():
    return {'message':'shop route'}