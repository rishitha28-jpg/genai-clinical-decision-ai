import os
from dotenv import load_dotenv


load_dotenv()


class Settings:
    """
    Application configuration (centralized settings)
    """

    def __init__(self):
        # 🔐 API Keys
        self.GROQ_API_KEY: str = os.getenv("GROQ_API_KEY", "")

        # ⚙️ App Config
        self.ENV: str = os.getenv("ENV", "development")
        self.DEBUG: bool = self.ENV == "development"

        # 📂 Storage
        self.VECTOR_DB_PATH: str = os.getenv("VECTOR_DB_PATH", "db")

        # 🌐 Server
        self.HOST: str = os.getenv("HOST", "0.0.0.0")
        self.PORT: int = int(os.getenv("PORT", 8000))

        # ✅ Validate critical configs
        self._validate()

    def _validate(self):
        """
        Validate required environment variables
        """
        if not self.GROQ_API_KEY:
            raise ValueError("❌ GROQ_API_KEY is missing in .env file")


# ✅ Singleton instance (used everywhere)
settings = Settings()