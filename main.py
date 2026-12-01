from pathlib import Path

from pydantic import ValidationError

from course_app.models import AskRequest
from course_app.storage import load_courses, save_courses
from course_app.timing import Timer

COURSES_FILE = Path(__file__).parent / "data" / "courses.txt"


def main() -> None:
    lines = ["Python;40;advanced", "Java;30", "SQL;20;intermediate", ""]

    save_courses(COURSES_FILE, lines)

    with Timer("loading courses"):
        courses = load_courses(COURSES_FILE)

    print(courses)

    total = sum(c.hours for c in courses)

    print(f"Total hours: {total}")

    ask_requests = [
        {"question": "What is RAG?", "top_k": 5},
        {"question": "hi"},
    ]

    for kwargs in ask_requests:
        try:
            print(AskRequest(**kwargs))
        except ValidationError as e:
            print(e)


if __name__ == "__main__":
    main()
