import uvicorn
import os
from backend.core.config import settings
from backend.utils.logger import logger


def main():
    """
    Entry point for running FastAPI application
    """

    try:
        logger.info("🚀 Starting GenAI Clinical Decision System...")

        logger.info(f"Environment: {settings.ENV}")
        logger.info(f"Host: {settings.HOST}")
        logger.info(f"Port: {settings.PORT}")

        # ✅ FORCE PRODUCTION SAFE SETTINGS
        port = int(os.environ.get("PORT", 10000))

        uvicorn.run(
            "backend.api.main:app",
            host="0.0.0.0",
            port=port,
            reload=False  # ❌ MUST be False on Render
        )

    except Exception as e:
        logger.error(f"Failed to start server: {str(e)}")


if __name__ == "__main__":
    main()