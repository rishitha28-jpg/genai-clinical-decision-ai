from backend.utils.logger import logger

from backend.agents.diagnosis_agent import diagnosis_agent
from backend.agents.research_agent import research_agent
from backend.agents.treatment_agent import treatment_agent
from backend.agents.risk_agent import risk_agent
from backend.agents.decision_agent import decision_agent


def run_agents(user_input: str) -> str:
    """
    Multi-agent pipeline execution
    Safe, fault-tolerant, industry-level implementation
    """

    try:
        # ✅ Input validation
        if not user_input or not user_input.strip():
            logger.warning("Empty input received in run_agents")
            return "⚠️ Invalid input"

        clean_input = user_input.strip()
        logger.info(f"User Input: {clean_input}")

        # =========================
        # Step 1: Diagnosis
        # =========================
        try:
            diagnosis_result = diagnosis_agent(clean_input)
        except Exception as e:
            logger.error(f"Diagnosis Agent Error: {str(e)}")
            diagnosis_result = "⚠️ Diagnosis unavailable"

        # =========================
        # Step 2: Research
        # =========================
        try:
            research_result = research_agent(clean_input)
        except Exception as e:
            logger.error(f"Research Agent Error: {str(e)}")
            research_result = "⚠️ Research unavailable"

        # =========================
        # Step 3: Treatment
        # =========================
        try:
            treatment_result = treatment_agent(clean_input)
        except Exception as e:
            logger.error(f"Treatment Agent Error: {str(e)}")
            treatment_result = "⚠️ Treatment unavailable"

        # =========================
        # Step 4: Risk Analysis
        # =========================
        try:
            risk_result = risk_agent(clean_input)
        except Exception as e:
            logger.error(f"Risk Agent Error: {str(e)}")
            risk_result = "⚠️ Risk unavailable"

        # =========================
        # Step 5: Final Decision
        # =========================
        try:
            final_result = decision_agent(
                clean_input,
                diagnosis_result,
                research_result,
                treatment_result,
                risk_result
            )
        except Exception as e:
            logger.error(f"Decision Agent Error: {str(e)}")
            return "⚠️ Failed to generate final decision"

        # ✅ Final validation
        if not final_result:
            logger.warning("Empty final result from decision agent")
            return "⚠️ No response generated"

        logger.info("Pipeline executed successfully")

        return final_result.strip()

    except Exception as e:
        logger.error(f"Pipeline Error: {str(e)}")
        return "⚠️ Error processing request"