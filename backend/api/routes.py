from fastapi import APIRouter, HTTPException, status
from backend.models.request_model import Query
from backend.services.agent_service import handle_query
from backend.utils.logger import logger


router = APIRouter(prefix="/api/v1", tags=["Clinical AI"])


@router.post("/analyze", status_code=status.HTTP_200_OK)
async def analyze(query: Query):
    """
    Analyze patient symptoms using multi-agent AI system
    """

    try:
        # ✅ Input validation (extra safety)
        if not query.question.strip():
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Question cannot be empty"
            )

        logger.info(f"Incoming request: {query.question}")

        result = handle_query(query.question)

        logger.info("Request processed successfully")

        return {
            "status": "success",
            "message": "Analysis completed",
            "data": {
                "query": query.question,
                "response": result
            }
        }

    except HTTPException as http_err:
        # ✅ Known errors
        logger.warning(f"Client error: {str(http_err.detail)}")
        raise http_err

    except Exception as e:
        # ✅ Unexpected errors
        logger.error(f"Server error: {str(e)}")

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error. Please try again later."
        )