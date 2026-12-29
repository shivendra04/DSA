from math import ceil

from fastapi import Depends, HTTPException, Request, Response
from redis.exceptions import RedisError

from SystemDesign.RateLimiter.app.auth import get_user_id


async def enforce_rate_limit(
    request: Request,
    response: Response,
    user_id: str = Depends(get_user_id),
) -> None:
    limiter = request.app.state.rate_limiter

    try:
        decision = await limiter.consume(user_id)
    except RedisError as exc:
        raise HTTPException(
            status_code=503,
            detail="Rate limiting service unavailable",
        ) from exc

    response.headers["X-RateLimit-Limit"] = str(limiter.capacity)
    response.headers["X-RateLimit-Remaining"] = str(decision.remaining)

    if not decision.allowed:
        retry_after = max(1, ceil(decision.retry_after_ms / 1000))
        raise HTTPException(
            status_code=429,
            detail="Rate limit exceeded",
            headers={
                "Retry-After": str(retry_after),
                "X-RateLimit-Limit": str(limiter.capacity),
                "X-RateLimit-Remaining": str(decision.remaining),
            },
        )