from backend.core.llm import generate_response
from backend.utils.logger import logger
import re


def treatment_agent(input_text: str) -> str:
    """
    Treatment Agent:
    Suggests safe, general care guidance.
    Industry-level optimized (safe + structured + controlled).
    """

    try:
        # =========================
        # ✅ INPUT VALIDATION
        # =========================
        if not input_text or not input_text.strip():
            logger.warning("Treatment agent received empty input")
            return "⚠️ Invalid input provided."

        clean_input = input_text.strip()

        # =========================
        # 🎯 INDUSTRY PROMPT
        # =========================
        prompt = f"""
You are a medical treatment assistant.

Patient Symptoms:
{clean_input}

Task:
- Suggest ONLY safe and general care
- Focus on lifestyle, hydration, rest, and monitoring
- Emphasize consulting a doctor

STRICT RULES:
- DO NOT mention prescription drugs
- DO NOT mention drug names
- DO NOT give dosage
- Keep advice safe and general

Output format (STRICT):

1. Home Care:
- Simple lifestyle steps

2. Monitoring:
- What to observe

3. When to See a Doctor:
- Clear warning signs

Constraints:
- Keep response concise
- No extra text before or after
- Always include all 3 sections
"""

        # =========================
        # 🤖 GENERATE RESPONSE
        # =========================
        response = generate_response(prompt)

        if not response or not response.strip():
            logger.warning("Empty response from treatment agent")
            return _fallback_response()

        # =========================
        # 🧹 CLEAN OUTPUT (STRONG FILTER)
        # =========================
        lines = response.strip().split("\n")
        cleaned = []
        seen = set()

        for line in lines:
            line = line.strip()

            if not line:
                continue

            lower = line.lower()

            # 🚫 Strong safety filter
            if any(word in lower for word in [
                "tablet", "mg", "dose", "dosage", "prescription",
                "antibiotic", "drug", "medicine", "medication"
            ]):
                continue

            # Normalize bullets
            if line.startswith("*"):
                line = "- " + line[1:].strip()

            # Remove duplicates
            if line not in seen:
                seen.add(line)
                cleaned.append(line)

        # =========================
        # 🔒 ENSURE STRUCTURE EXISTS
        # =========================
        text = "\n".join(cleaned)

        if "1. Home Care" not in text:
            cleaned.insert(0, "1. Home Care:\n- Rest and stay hydrated")

        if "2. Monitoring" not in text:
            cleaned.append("\n2. Monitoring:\n- Observe symptoms closely")

        if "3. When to See a Doctor" not in text:
            cleaned.append(
                "\n3. When to See a Doctor:\n- If symptoms worsen or persist"
            )

        # =========================
        # 🔒 LIMIT SIZE
        # =========================
        cleaned = cleaned[:12]

        final_output = "\n".join(cleaned).strip()

        logger.info("Treatment agent executed successfully")

        return final_output

    except Exception as e:
        logger.error(f"Treatment Agent Error: {str(e)}")
        return _fallback_response()


# =========================
# 🔒 FALLBACK RESPONSE
# =========================
def _fallback_response():
    return (
        "1. Home Care:\n"
        "- Rest and stay hydrated\n"
        "- Maintain a balanced diet\n\n"
        "2. Monitoring:\n"
        "- Watch for worsening symptoms\n"
        "- Track fever or discomfort\n\n"
        "3. When to See a Doctor:\n"
        "- If symptoms worsen or persist\n"
        "- If severe pain or breathing issues occur"
    )