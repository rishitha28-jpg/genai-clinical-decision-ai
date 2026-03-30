from pydantic import BaseModel, Field, validator


class Query(BaseModel):
    """
    Request model for clinical query
    """

    question: str = Field(
        ...,
        min_length=3,
        max_length=1000,
        description="User clinical query (symptoms or medical question)",
        example="Patient has fever, headache, and cough for 3 days"
    )

    @validator("question")
    def validate_question(cls, value: str):
        """
        Extra validation to prevent empty or meaningless input
        """
        if not value.strip():
            raise ValueError("Question cannot be empty or whitespace")

        if len(value.strip()) < 3:
            raise ValueError("Question too short")

        return value.strip()