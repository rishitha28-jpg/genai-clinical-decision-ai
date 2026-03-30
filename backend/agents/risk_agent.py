from backend.core.llm import generate_response
from backend.utils.logger import logger


def risk_agent(input_text: str) -> str:
    """
    Risk Agent:
    Evaluates severity and urgency of the condition.
    """

    try:
        if not input_text.strip():
            return "⚠️ Invalid input provided."

        prompt = f"""
You are an emergency medical risk analyst.

Patient Symptoms:
{clean_input}

Task:
- Assess severity of the condition
- If symptoms indicate neurological, cardiac, or respiratory danger → mark as EMERGENCY
- Be cautious but DO NOT underestimate risk

Classification rules:
- Low → mild symptoms
- Moderate → manageable condition
- High → serious condition needing urgent care
- Emergency → life-threatening (stroke, heart attack, brain issues, breathing problems)

Output format:
Risk Level: <Low/Moderate/High/Emergency>
Reason: <clear medical justification>
"""

        response = generate_response(prompt)

        logger.info("Risk agent executed successfully")

        return response

    except Exception as e:
        logger.error(f"Risk Agent Error: {str(e)}")
        return "⚠️ Failed to assess risk"