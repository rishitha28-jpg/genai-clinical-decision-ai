from backend.agents.crew import run_agents
from backend.utils.logger import logger


def handle_query(question: str) -> str:
    """
    Service layer:
    Handles business logic between API and agent system
    """

    try:
        # ✅ Validate input
        if not question or not question.strip():
            logger.warning("Empty question received")
            return "⚠️ Question cannot be empty"

        clean_question = question.strip()

        logger.info(f"Processing query: {clean_question}")

        # ✅ Call agent pipeline
        result = run_agents(clean_question)

        # ✅ Validate result
        if not result:
            logger.warning("Empty response from agents")
            return "⚠️ No response generated"

        logger.info("Query processed successfully")

        return result

    except Exception as e:
        logger.error(f"Service Error: {str(e)}")
        return "⚠️ Internal server error"