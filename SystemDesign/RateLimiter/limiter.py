from dataclasses import dataclass
from hashlib import sha256

from redis.asyncio import Redis


_TOKEN_BUCKET_LUA = """
local capacity = tonumber(ARGV[1])
local refill_per_second = tonumber(ARGV[2])
local cost = tonumber(ARGV[3])

local time = redis.call('TIME')
local now_ms = tonumber(time[1]) * 1000
    + math.floor(tonumber(time[2]) / 1000)

local values = redis.call('HMGET', KEYS[1], 'tokens', 'updated_ms')
local tokens = tonumber(values[1]) or capacity
local last_ms = tonumber(values[2]) or now_ms

local effective_now_ms = math.max(now_ms, last_ms)
tokens = math.min(
    capacity,
    tokens + (effective_now_ms - last_ms) * refill_per_second / 1000
)

local allowed = 0
local retry_after_ms = 0

if tokens >= cost then
    tokens = tokens - cost
    allowed = 1
else
    retry_after_ms = math.ceil((cost - tokens) * 1000 / refill_per_second)
end

redis.call('HSET', KEYS[1], 'tokens', tokens, 'updated_ms', effective_now_ms)
redis.call('PEXPIRE', KEYS[1], math.max(1, math.ceil(capacity * 1000 / refill_per_second)))

return {allowed, math.floor(tokens), retry_after_ms}
"""


@dataclass(frozen=True)
class RateLimitDecision:
    allowed: bool
    remaining: int
    retry_after_ms: int


class TokenBucketLimiter:
    def __init__(
        self,
        redis: Redis,
        capacity: int,
        refill_per_second: float,
        key_prefix: str = "rate-limit:v1",
    ) -> None:
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        if refill_per_second <= 0:
            raise ValueError("refill_per_second must be positive")

        self.redis = redis
        self.capacity = capacity
        self.refill_per_second = refill_per_second
        self.key_prefix = key_prefix
        self._script = redis.register_script(_TOKEN_BUCKET_LUA)

    async def consume(self, identity: str, cost: int = 1) -> RateLimitDecision:
        if not identity:
            raise ValueError("identity must not be empty")
        if cost <= 0 or cost > self.capacity:
            raise ValueError("cost must be between 1 and capacity")

        identity_hash = sha256(identity.encode("utf-8")).hexdigest()
        result = await self._script(
            keys=[f"{self.key_prefix}:{identity_hash}"],
            args=[self.capacity, self.refill_per_second, cost],
        )

        return RateLimitDecision(
            allowed=bool(int(result[0])),
            remaining=int(result[1]),
            retry_after_ms=int(result[2]),
        )