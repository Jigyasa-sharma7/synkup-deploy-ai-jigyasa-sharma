
from pathlib import Path


def test_project_setup_files_exist():
    """Check that essential project files exist."""

    project_root = Path(__file__).resolve().parent.parent

    required_files = [
        "README.md",
        "SYNKUP.md",
        ".gitignore",
    ]

    for file_name in required_files:
        assert (project_root / file_name).is_file(), (
            f"Missing required file: {file_name}"
        )
