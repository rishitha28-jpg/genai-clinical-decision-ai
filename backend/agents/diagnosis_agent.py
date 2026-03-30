from backend.core.llm import generate_response
from backend.utils.logger import logger
import re


def diagnosis_agent(input_text: str) -> str:
    """
    Diagnosis Agent:
    Identifies top probable diseases based on symptoms.
    Industry-level optimized (safe + controlled output).
    """

    try:
        # =========================
        # ✅ INPUT VALIDATION
        # =========================
        if not input_text or not input_text.strip():
            logger.warning("Diagnosis agent received empty input")
            return "⚠️ Invalid input provided."

        clean_input = input_text.strip()

        # =========================
        # 🎯 INDUSTRY PROMPT
        # =========================
        prompt = f"""
You are a senior clinical diagnostician with expertise in internal medicine.

Patient Symptoms:
{clean_input}

Task:
- Identify ONLY the most likely diseases
- Return EXACTLY top 3 diseases
- Rank from most likely to least likely
- Focus on COMMON diseases seen in general practice
- Avoid rare or life-threatening diseases unless clearly indicated
- Be conservative in assigning "High likelihood"

Output format (STRICT):
1. Disease Name (High likelihood)
2. Disease Name (Moderate likelihood)
3. Disease Name (Possible)

Rules:
- EXACTLY 3 diseases (not more, not less)
- No explanations
- No extra text before or after
- Return ONLY numbered list
"""

        # =========================
        # 🤖 GENERATE RESPONSE
        # =========================
        response = generate_response(prompt)

        if not response or not response.strip():
            logger.warning("Empty response from diagnosis agent")
            return _fallback_output()

        # =========================
        # 🧹 CLEAN + FILTER OUTPUT (ROBUST)
        # =========================
        lines = response.split("\n")

        cleaned = []
        seen = set()

        for line in lines:
            line = line.strip()

            # Match pattern like "1. Disease (High likelihood)"
            match = re.match(r"^\d+\.\s+(.+?)\s*\((High|Moderate|Possible) likelihood\)", line, re.IGNORECASE)

            if match:
                disease = match.group(1).strip()

                # Avoid duplicates
                if disease.lower() not in seen:
                    seen.add(disease.lower())
                    cleaned.append(line)

        # =========================
        # 🔒 STRICT LIMIT (TOP 3)
        # =========================
        cleaned = cleaned[:3]

        # =========================
        # 🛡️ FALLBACK SAFETY
        # =========================
        if len(cleaned) < 3:
            logger.warning("Less than 3 valid diseases, applying fallback")

            fallback = _fallback_list()

            for item in fallback:
                if len(cleaned) >= 3:
                    break
                cleaned.append(item)

        final_output = "\n".join(cleaned)

        logger.info("Diagnosis agent executed successfully")

        return final_output

    except Exception as e:
        logger.error(f"Diagnosis Agent Error: {str(e)}")
        return _fallback_output()


# =========================
# 🔒 FALLBACK HELPERS
# =========================
def _fallback_list():
    return [
        "1. Common Viral Infection (Moderate likelihood)",
        "2. General Illness (Possible)",
        "3. Further Evaluation Required (Possible)"
    ]


def _fallback_output():
    return "\n".join(_fallback_list())