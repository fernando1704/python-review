from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class Course(BaseModel):
    name: str = Field(min_length=1)
    hours: int = Field(gt=0)
    level: Literal["beginner", "intermediate", "advanced"] = "beginner"

    @classmethod
    def from_string(cls, text: str) -> "Course":
        name, hours, *rest = text.split(";")
        course_dict: dict[str, str] = {"name": name, "hours": hours}

        if rest:
            course_dict["level"] = rest[0]

        return cls(**course_dict)


class AskRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    question: str = Field(min_length=3, max_length=500)
    top_k: int = Field(default=3, ge=1, le=10)
