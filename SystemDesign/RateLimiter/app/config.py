import os

REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")
RATE_LIMIT_CAPACITY = int(os.getenv("RATE_LIMIT_CAPACITY", "10"))
RATE_LIMIT_REFILL_PER_SECOND = float(
    os.getenv("RATE_LIMIT_REFILL_PER_SECOND", "1")
)

# Local-demo credentials only. Replace with your real auth system before production.
DEMO_API_KEYS = {
    os.getenv("DEMO_API_KEY_USER_1", "local-key-user-1"): "user-1",
    os.getenv("DEMO_API_KEY_USER_2", "local-key-user-2"): "user-2",
}