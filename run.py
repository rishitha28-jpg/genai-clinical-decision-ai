import uvicorn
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

        uvicorn.run(
            "backend.api.main:app",
            host=settings.HOST,
            port=settings.PORT,
            reload=settings.DEBUG  # ✅ Only reload in development
        )

    except Exception as e:
        logger.error(f"Failed to start server: {str(e)}")


if __name__ == "__main__":
    main()