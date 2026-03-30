from backend.core.llm import generate_response
from backend.utils.logger import logger


def decision_agent(
    user_input: str,
    diagnosis: str,
    research: str,
    treatment: str,
    risk: str
) -> str:
    """
    Decision Agent:
    Combines outputs from all agents and produces final structured response.
    """

    try:
        # =========================
        # ✅ INPUT VALIDATION
        # =========================
        if not user_input or not user_input.strip():
            return "⚠️ Invalid input provided."

        # Normalize risk
        risk = risk.strip()

        # =========================
        # 🎯 FINAL INDUSTRY PROMPT
        # =========================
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

==============================
FINAL OUTPUT FORMAT (STRICT)
==============================

1. Possible Diseases:
- List ONLY top 3 most likely diseases
- Format strictly:
  - Disease (High likelihood)
  - Disease (Moderate likelihood)
  - Disease (Possible)
- Do NOT include any explanation before the list
- If symptoms indicate serious/emergency conditions, DO NOT include mild/common diseases

2. Medical Explanation:
- Maximum 2–3 lines ONLY
- Clear, concise, and clinically relevant
- Must align with risk level

3. Treatment Plan:
- Provide general care only (rest, hydration, monitoring)
- DO NOT mention any medications or drug names
- Always include: "Consult a doctor"

4. Risk Level:
- Provide ONLY one word:
  Low OR Moderate OR High OR Emergency
- MUST match EXACTLY:
  {risk}
- DO NOT repeat "Risk Level:" again
- DO NOT include explanation here

5. Reason:
- Provide 1 short line explaining the risk

6. Final Advice:
- Clear next steps
- Mention when to seek urgent care

7. Confidence:
- Provide a percentage (e.g., 90%)
- Follow:
  - 85–95% → strong certainty (especially for emergency cases)
  - 60–80% → moderate certainty
  - 40–60% → low certainty

==============================
RULES
==============================
- Be concise and structured
- Do NOT exceed 3 diseases
- Do NOT add extra text before or after
- Do NOT contradict risk level
- Maintain strict medical safety
- Output must be clean and UI-friendly

Return EXACTLY in the format above.
"""

        # =========================
        # 🤖 GENERATE RESPONSE
        # =========================
        response = generate_response(prompt)

        # =========================
        # ✅ POST VALIDATION
        # =========================
        if not response or not response.strip():
            logger.warning("Empty response from LLM")

            return (
                "1. Possible Diseases:\n"
                "- Unable to determine\n\n"
                "2. Medical Explanation:\n"
                "Insufficient information provided.\n\n"
                "3. Treatment Plan:\n"
                "Rest, hydration, and consult a doctor.\n\n"
                f"4. Risk Level:\n{risk}\n\n"
                "5. Reason:\n"
                "Unable to assess accurately.\n\n"
                "6. Final Advice:\n"
                "Seek medical evaluation.\n\n"
                "7. Confidence:\n50%"
            )

        # Ensure risk exists
        if "Risk Level" not in response:
            response += f"\n\n4. Risk Level:\n{risk}"

        logger.info("Decision agent executed successfully")

        return response

    except Exception as e:
        logger.error(f"Decision Agent Error: {str(e)}")

        return (
            "1. Possible Diseases:\n"
            "- Unable to determine\n\n"
            "2. Medical Explanation:\n"
            "An error occurred during analysis.\n\n"
            "3. Treatment Plan:\n"
            "Rest, hydration, and consult a doctor.\n\n"
            "4. Risk Level:\nModerate\n\n"
            "5. Reason:\n"
            "System fallback due to error.\n\n"
            "6. Final Advice:\n"
            "Seek medical evaluation.\n\n"
            "7. Confidence:\n40%"
        )