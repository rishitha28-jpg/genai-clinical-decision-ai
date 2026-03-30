from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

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
        allow_origins=["*"],  # In production, restrict this
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # ✅ Include API routes
    app.include_router(router)

    # ✅ Root endpoint
    @app.get("/")
    def root():
        return {
            "message": "🚀 GenAI Clinical Decision API is running",
            "status": "healthy"
        }

    # ✅ Health check endpoint (industry standard)
    @app.get("/health")
    def health_check():
        return {
            "status": "ok"
        }

    return app


# ✅ App instance
app = create_app()