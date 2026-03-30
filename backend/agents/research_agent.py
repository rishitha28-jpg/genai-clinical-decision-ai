from backend.core.llm import generate_response
from backend.utils.logger import logger


def research_agent(input_text: str) -> str:
    """
    Research Agent:
    Provides detailed medical reasoning behind symptoms.
    """

    try:
        # ✅ Input validation
        if not input_text or not input_text.strip():
            logger.warning("Research agent received empty input")
            return "⚠️ Invalid input provided."

        clean_input = input_text.strip()

        prompt = f"""
You are a medical research specialist.

Patient Symptoms:
{clean_input}

Task:
- Explain possible medical causes of these symptoms
- Describe how symptoms are physiologically connected
- Base reasoning on general medical knowledge
- Avoid unnecessary jargon
- Keep explanation clear, structured, and concise

Output format:
- Paragraph explanation
- Bullet points if needed
"""

        response = generate_response(prompt)

        # ✅ Handle empty response
        if not response:
            logger.warning("Empty response from research agent")
            return "⚠️ No explanation generated"

        logger.info("Research agent executed successfully")

        return response.strip()

    except Exception as e:
        logger.error(f"Research Agent Error: {str(e)}")
        return "⚠️ Failed to generate medical explanation"