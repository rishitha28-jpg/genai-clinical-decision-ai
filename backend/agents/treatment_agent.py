from backend.core.llm import generate_response
from backend.utils.logger import logger


def treatment_agent(input_text: str) -> str:
    """
    Treatment Agent:
    Suggests possible treatments, medications, and precautions.
    """

    try:
        # ✅ Input validation
        if not input_text or not input_text.strip():
            return "⚠️ Invalid input provided."

        clean_input = input_text.strip()  # ✅ FIX

        prompt = f"""
You are a medical treatment assistant.

Patient Symptoms:
{clean_input}

Task:
- Suggest ONLY general and safe care
- DO NOT suggest prescription medications
- Focus on lifestyle, hydration, and monitoring
- Emphasize medical consultation

Guidelines:
- No prescription drugs
- No dosages
- Keep advice safe and general

Output format:

1. Medications:
- Over-the-counter only (if safe)

2. Home Care:
- lifestyle advice

3. When to See a Doctor:
- clear warning signs
"""

        response = generate_response(prompt)

        logger.info("Treatment agent executed successfully")

        return response.strip()  # ✅ cleaner output

    except Exception as e:
        logger.error(f"Treatment Agent Error: {str(e)}")
        return "⚠️ Failed to generate treatment plan"