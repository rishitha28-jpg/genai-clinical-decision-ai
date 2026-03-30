from backend.core.llm import generate_response
from backend.utils.logger import logger


def decision_agent(
    user_input: str,
    diagnosis: str,
    research: str,
    treatment: str,   # ✅ FIXED
    risk: str
) -> str:
    """
    Decision Agent:
    Combines outputs from all agents and produces final structured response.
    """

    try:
        if not user_input.strip():
            return "⚠️ Invalid input provided."

        prompt = f"""
You are a Chief Medical Advisor.

Analyze the following patient case carefully:

Patient Symptoms:
{user_input}

Diagnosis Findings:
{diagnosis}

Medical Explanation:
{research}

Suggested Treatment:
{treatment}

Risk Assessment:
{risk}

Provide a FINAL structured response in this exact format:

1. Possible Diseases:
2. Medical Explanation:
3. Treatment Plan:
4. Risk Level (Low / Moderate / High / Emergency):
5. Final Advice:

Ensure:
- Clear and professional language
- Medically relevant reasoning
- No unnecessary text
"""

        response = generate_response(prompt)

        logger.info("Decision agent executed successfully")

        return response

    except Exception as e:
        logger.error(f"Decision Agent Error: {str(e)}")
        return "⚠️ Failed to generate final decision"