import pytest
from pydantic import ValidationError

from course_app.models import AskRequest, Course


def test_ask_request_strips_whitespace():
    request = AskRequest(question=" What is RAG? ")

    assert request.question == "What is RAG?"
    assert request.top_k == 3


@pytest.mark.parametrize(
    "question",
    ["hi", " ", " hi ", "", pytest.param("x" * 501, id="too-long")],
)
def test_ask_request_rejects_invalid_question(question):
    with pytest.raises(ValidationError):
        AskRequest(question=question)


@pytest.mark.parametrize("top_k", [1, 10])
def test_top_k_accepts_limits(top_k):
    request = AskRequest(question="What is RAG?", top_k=top_k)
    assert request.top_k == top_k


@pytest.mark.parametrize("top_k", [0, 11])
def test_top_k_rejects_out_of_range(top_k):
    with pytest.raises(ValidationError):
        AskRequest(question="What is RAG?", top_k=top_k)


def test_from_string_with_level():
    course = Course.from_string("Python;40;advanced")

    assert course.name == "Python"
    assert course.hours == 40
    assert course.level == "advanced"


def test_from_string_without_level_uses_default():
    course = Course.from_string("Java;30")

    assert course.name == "Java"
    assert course.hours == 30
    assert course.level == "beginner"


@pytest.mark.parametrize("course_string", ["Go;0", "Go;abc"])
def test_from_string_with_invalid_hours(course_string):
    with pytest.raises(ValidationError):
        Course.from_string(course_string)


def test_from_string_without_semicolon():
    with pytest.raises(ValueError, match="not enough values to unpack"):
        Course.from_string("Go")
