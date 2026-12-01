import pytest

from course_app.errors import DocumentNotFoundError
from course_app.models import Course
from course_app.storage import load_courses, save_courses


@pytest.fixture
def sample_lines() -> list[str]:
    return ["Python;40;advanced", "Java;30", "SQL;20;intermediate"]


@pytest.fixture
def courses_path(tmp_path):
    return tmp_path / "courses.txt"


def test_save_and_load(courses_path, sample_lines):
    save_courses(courses_path, sample_lines)

    courses = load_courses(courses_path)

    assert courses == [
        Course(name="Python", hours=40, level="advanced"),
        Course(name="Java", hours=30),
        Course(name="SQL", hours=20, level="intermediate"),
    ]


def test_blank_lines_are_ignored(courses_path, sample_lines):
    save_courses(courses_path, sample_lines + ["", "   "])

    courses = load_courses(courses_path)

    assert len(courses) == len(sample_lines)


def test_load_missing_file_raises_document_not_found(tmp_path):
    path = tmp_path / "missing.txt"

    with pytest.raises(DocumentNotFoundError) as exc_info:
        load_courses(path)

    assert exc_info.value.doc_id == str(path)


def test_save_creates_missing_folder(tmp_path, sample_lines):
    file_path = tmp_path / "data" / "courses.txt"

    save_courses(file_path, sample_lines)

    assert file_path.exists()
