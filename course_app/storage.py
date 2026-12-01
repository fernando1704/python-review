from pathlib import Path

from course_app.errors import DocumentNotFoundError
from course_app.models import Course


def save_courses(path: Path, lines: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)

    with open(path, "w", encoding="utf-8") as file:
        file.writelines(f"{line}\n" for line in lines)


def load_courses(path: Path) -> list[Course]:
    try:
        with open(path, encoding="utf-8") as file:
            return [Course.from_string(line.strip()) for line in file if line.strip()]
    except FileNotFoundError as e:
        raise DocumentNotFoundError(str(path)) from e
