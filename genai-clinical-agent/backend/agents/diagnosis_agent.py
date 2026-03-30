from backend.core.llm import generate_response
from backend.utils.logger import logger


def diagnosis_agent(input_text: str) -> str:
    """
    Diagnosis Agent:
    Identifies top probable diseases based on symptoms.
    Industry-level optimized (safe + controlled output).
    """

    try:
        # ✅ Input validation
        if not input_text or not input_text.strip():
            logger.warning("Diagnosis agent received empty input")
            return "⚠️ Invalid input provided."

        clean_input = input_text.strip()

        # ✅ INDUSTRY-LEVEL PROMPT
        prompt = f"""
You are a senior clinical diagnostician with expertise in internal medicine.

Patient Symptoms:
{clean_input}

Task:
- Identify ONLY the most likely diseases based on symptoms
- Limit results to TOP 3–5 conditions
- Rank from most likely to least likely
- Focus on COMMON diseases seen in general practice
- Avoid rare, critical, or life-threatening diseases unless clearly indicated
- Be conservative in assigning "High likelihood"

Output format (STRICT):
1. Disease Name (High likelihood)
2. Disease Name (Moderate likelihood)
3. Disease Name (Possible)

Rules:
- Maximum 5 diseases
- No explanations
- No extra text
"""

        response = generate_response(prompt)

        # ✅ Handle empty response
        if not response:
            logger.warning("Empty response from diagnosis agent")
            return "⚠️ No diagnosis generated"

        # ✅ CLEAN + LIMIT OUTPUT (VERY IMPORTANT)
        lines = response.split("\n")

        cleaned = []
        for line in lines:
            line = line.strip()

            # keep only numbered disease lines
            if line and (line[0].isdigit()):
                cleaned.append(line)

        # 🔥 HARD LIMIT → MAX 5
        final_output = "\n".join(cleaned[:5])

        if not final_output:
            logger.warning("No valid diseases after filtering")
            return "⚠️ Unable to generate proper diagnosis"

        logger.info("Diagnosis agent executed successfully")

        return final_output

    except Exception as e:
        logger.error(f"Diagnosis Agent Error: {str(e)}")
        return "⚠️ Failed to generate diagnosis"