from fastapi import APIRouter, Depends, HTTPException, Request
from redis.exceptions import RedisError

from SystemDesign.RateLimiter.app.auth import get_user_id
from SystemDesign.RateLimiter.app.dependency import enforce_rate_limit

router = APIRouter()


@router.get("/health/live")
async def liveness():
    return {"status": "alive"}


@router.get("/health/ready")
async def readiness(request: Request):
    try:
        await request.app.state.redis.ping()
    except RedisError as exc:
        raise HTTPException(status_code=503, detail="Redis unavailable") from exc

    return {"status": "ready"}


@router.get("/api/demo", dependencies=[Depends(enforce_rate_limit)])
async def demo(user_id: str = Depends(get_user_id)):
    return {"message": "Request allowed", "user_id": user_id}