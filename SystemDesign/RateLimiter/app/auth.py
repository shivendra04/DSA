from typing import Annotated

from fastapi import Header, HTTPException

from SystemDesign.RateLimiter.app.config import DEMO_API_KEYS


async def get_user_id(
    api_key: Annotated[str | None, Header(alias="X-API-Key")] = None,
) -> str:
    if api_key is None or api_key not in DEMO_API_KEYS:
        raise HTTPException(status_code=401, detail="Invalid or missing API key")

    return DEMO_API_KEYS[api_key]