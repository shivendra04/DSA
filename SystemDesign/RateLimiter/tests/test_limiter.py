from uuid import uuid4

import pytest
import pytest_asyncio
from redis.asyncio import Redis

from SystemDesign.RateLimiter.app.config import REDIS_URL
from SystemDesign.RateLimiter.limiter import TokenBucketLimiter


@pytest_asyncio.fixture
async def redis_client():
    client = Redis.from_url(REDIS_URL, decode_responses=True)
    await client.ping()
    yield client
    await client.aclose()


@pytest.mark.asyncio
async def test_token_bucket_and_identity_isolation(redis_client):
    limiter = TokenBucketLimiter(
        redis=redis_client,
        capacity=2,
        refill_per_second=0.1,
        key_prefix=f"test-rate-limit:{uuid4()}",
    )

    assert (await limiter.consume("user-a")).allowed
    assert (await limiter.consume("user-a")).allowed

    blocked = await limiter.consume("user-a")
    assert not blocked.allowed
    assert blocked.retry_after_ms > 0

    assert (await limiter.consume("user-b")).allowed