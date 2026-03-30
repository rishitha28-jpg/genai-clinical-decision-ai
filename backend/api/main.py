from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from backend.api.routes import router


def create_app() -> FastAPI:
    """
    Create and configure FastAPI application
    """

    app = FastAPI(
        title="GenAI Clinical Decision System",
        description="AI-powered multi-agent system for clinical insights using Groq (FREE)",
        version="1.0.0"
    )

    # ✅ Enable CORS (important for frontend integration)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],  # ⚠️ Restrict in production
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # ✅ Include API routes
    app.include_router(router)

    # ✅ Root endpoint
    @app.get("/")
    async def root():
        return {
            "message": "🚀 GenAI Clinical Decision API is running",
            "status": "healthy"
        }

    # ✅ Health check endpoint (industry standard)
    @app.get("/health")
    async def health_check():
        return {
            "status": "ok"
        }

    # ✅ Global exception handler (VERY IMPORTANT)
    @app.exception_handler(Exception)
    async def global_exception_handler(request, exc):
        return JSONResponse(
            status_code=500,
            content={
                "status": "error",
                "message": "Something went wrong",
                "details": str(exc)
            }
        )

    return app


# ✅ App instance
app = create_app()