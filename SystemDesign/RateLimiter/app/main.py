from contextlib import asynccontextmanager

from fastapi import FastAPI
from redis.asyncio import Redis

from SystemDesign.RateLimiter.app.config import (
    RATE_LIMIT_CAPACITY,
    RATE_LIMIT_REFILL_PER_SECOND,
    REDIS_URL,
)
from SystemDesign.RateLimiter.app.routes import router
from SystemDesign.RateLimiter.limiter import TokenBucketLimiter


@asynccontextmanager
async def lifespan(app: FastAPI):
    redis = Redis.from_url(REDIS_URL, decode_responses=True)

    try:
        await redis.ping()
        app.state.redis = redis
        app.state.rate_limiter = TokenBucketLimiter(
            redis=redis,
            capacity=RATE_LIMIT_CAPACITY,
            refill_per_second=RATE_LIMIT_REFILL_PER_SECOND,
        )
        yield
    finally:
        await redis.aclose()


app = FastAPI(title="Redis Rate Limiter Demo", lifespan=lifespan)
app.include_router(router)