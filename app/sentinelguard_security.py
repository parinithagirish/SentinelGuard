import logging
import os

from fastapi import Security, HTTPException
from fastapi.security import APIKeyHeader

API_KEY = os.getenv("SENTINELGUARD_API_KEY", "sentinelguard_demo_key_2026")

logging.basicConfig(
    filename="SentinelGuard_Security.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger("SentinelGuard")

api_key_header = APIKeyHeader(name="X-API-Key")


def verify_api_key(
    api_key: str = Security(api_key_header)
):
    if api_key != API_KEY:
        logger.warning("Unauthorized API access attempt")
        raise HTTPException(
            status_code=403,
            detail="Invalid or missing API key"
        )

    logger.info("Authorized API access")
    return api_key