from groq import Groq
from dotenv import load_dotenv
import os

from backend.utils.logger import logger

load_dotenv()


class LLMService:
    """
    Groq LLM Service (FREE + STABLE)
    """

    def __init__(self):
        api_key = os.getenv("GROQ_API_KEY")

        if not api_key:
            raise ValueError("❌ GROQ_API_KEY missing in .env")

        self.client = Groq(api_key=api_key)

        # ✅ STABLE WORKING MODEL
        self.model = "llama-3.1-8b-instant"

    def generate(self, prompt: str) -> str:
        try:
            logger.info("Calling Groq LLM...")

            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are a professional medical AI assistant."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.3,
                max_tokens=1024
            )

            # ✅ SAFE RESPONSE HANDLING
            if not response or not response.choices:
                logger.error("Empty response from Groq")
                return "⚠️ Empty response from LLM"

            content = response.choices[0].message.content

            if not content:
                logger.error("No content returned by LLM")
                return "⚠️ No content generated"

            return content.strip()

        except Exception as e:
            logger.error(f"LLM Error: {str(e)}")
            return "⚠️ LLM failed to generate response"


# ✅ Singleton instance
llm_service = LLMService()


def generate_response(prompt: str) -> str:
    return llm_service.generate(prompt)