from backend.core.llm import generate_response
from backend.utils.logger import logger
import re


def research_agent(input_text: str) -> str:
    """
    Research Agent:
    Provides concise medical reasoning behind symptoms.
    Industry-level optimized (clear + safe + controlled output).
    """

    try:
        # =========================
        # ✅ INPUT VALIDATION
        # =========================
        if not input_text or not input_text.strip():
            logger.warning("Research agent received empty input")
            return "⚠️ Invalid input provided."

        clean_input = input_text.strip()

        # =========================
        # 🎯 INDUSTRY PROMPT
        # =========================
        prompt = f"""
You are a medical research specialist.

Patient Symptoms:
{clean_input}

Task:
- Explain possible medical causes of these symptoms
- Describe how symptoms are physiologically connected
- Keep explanation SIMPLE and clinically relevant
- Avoid complex jargon
- Focus on common conditions unless clearly severe

Output format (STRICT):
- Short explanation (MAX 3–4 lines)
- Optional 2–3 bullet points
- No extra text before or after

Rules:
- Do NOT include disease names (no diagnosis)
- Do NOT include treatment advice
- Keep under 4 lines + bullets
- Keep language simple and clear
"""

        # =========================
        # 🤖 GENERATE RESPONSE
        # =========================
        response = generate_response(prompt)

        if not response or not response.strip():
            logger.warning("Empty response from research agent")
            return _fallback_response()

        # =========================
        # 🧹 CLEAN + NORMALIZE OUTPUT
        # =========================
        lines = response.strip().split("\n")

        cleaned = []
        for line in lines:
            line = line.strip()

            if not line:
                continue

            # ❌ Remove unwanted diagnosis/treatment words
            if any(word in line.lower() for word in [
                "disease", "diagnosis", "treatment", "medication", "drug"
            ]):
                continue

            # Normalize bullet formatting
            if line.startswith("*"):
                line = "- " + line[1:].strip()

            cleaned.append(line)

        # =========================
        # 🔒 LIMIT OUTPUT SIZE
        # =========================
        cleaned = cleaned[:6]

        if not cleaned:
            logger.warning("All lines filtered out, using fallback")
            return _fallback_response()

        final_output = "\n".join(cleaned)

        logger.info("Research agent executed successfully")

        return final_output

    except Exception as e:
        logger.error(f"Research Agent Error: {str(e)}")
        return _fallback_response()


# =========================
# 🔒 FALLBACK RESPONSE
# =========================
def _fallback_response():
    return (
        "Symptoms may be related to a common underlying condition affecting normal body functions.\n"
        "- Inflammation or immune response may be involved\n"
        "- Multiple symptoms can occur due to body stress or infection\n"
        "- Further clinical evaluation may be needed"
    )