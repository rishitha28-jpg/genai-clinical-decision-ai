from backend.core.llm import generate_response
from backend.utils.logger import logger


def risk_agent(input_text: str) -> str:
    """
    Risk Agent:
    Evaluates severity and urgency of the condition.
    Uses hybrid approach: rule-based + LLM.
    """

    try:
        if not input_text or not input_text.strip():
            return "Risk Level: Low\nReason: Invalid or empty input."

        # ✅ Normalize input
        clean_input = input_text.lower().strip()

        # ============================
        # 🚨 RULE-BASED EMERGENCY DETECTION
        # ============================
        emergency_keywords = [
            "chest pain",
            "difficulty breathing",
            "shortness of breath",
            "unconscious",
            "fainted",
            "slurred speech",
            "left arm pain",
            "paralysis",
            "vision loss",
            "severe headache",
            "confusion"
        ]

        if any(word in clean_input for word in emergency_keywords):
            return (
                "Risk Level: Emergency\n"
                "Reason: Symptoms indicate possible life-threatening condition "
                "(cardiac, stroke, or respiratory emergency). Immediate medical attention required."
            )

        # ============================
        # ⚠️ HIGH RISK CONDITIONS
        # ============================
        if "high fever" in clean_input and "rash" in clean_input:
            return (
                "Risk Level: High\n"
                "Reason: High fever with rash may indicate serious infection requiring urgent evaluation."
            )

        # ============================
        # 🟡 MODERATE OVERRIDE (IMPORTANT)
        # ============================
        common_mild_patterns = [
            "fever", "cough", "cold", "headache", "sore throat"
        ]

        if any(symptom in clean_input for symptom in common_mild_patterns):
            return (
                "Risk Level: Moderate\n"
                "Reason: Symptoms suggest a common infection or mild condition. Monitor and consult a doctor if symptoms worsen."
            )

        # ============================
        # 🤖 LLM-BASED ANALYSIS
        # ============================
        prompt = f"""
You are a clinical risk assessment AI.

Patient Symptoms:
{clean_input}

Task:
- Classify risk level: Low, Moderate, High, or Emergency
- Be realistic and avoid overestimating risk
- DO NOT mark Emergency unless strong critical symptoms exist

Output STRICTLY in this format:
Risk Level: <Low/Moderate/High/Emergency>
Reason: <short justification (1-2 lines)>
"""

        response = generate_response(prompt)

        logger.info("Risk agent executed successfully")

        return response

    except Exception as e:
        logger.error(f"Risk Agent Error: {str(e)}")
        return (
            "Risk Level: Moderate\n"
            "Reason: Unable to fully assess risk. Recommend medical consultation."
        )