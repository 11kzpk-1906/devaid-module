from pathlib import Path

import pytest

from devaid import ProjectProfile, inspect_project


def test_inspect_project_returns_structured_profile(tmp_path: Path) -> None:
    (tmp_path / "README.md").write_text("# Sample\n", encoding="utf-8")
    (tmp_path / ".git").mkdir()

    profile = inspect_project(tmp_path)

    assert isinstance(profile, ProjectProfile)
    assert profile.path == tmp_path.resolve()
    assert profile.has_readme is True
    assert profile.is_git_repository is True
    assert isinstance(profile.languages, tuple)
    assert isinstance(profile.frameworks, tuple)
    assert isinstance(profile.package_managers, tuple)


def test_inspect_project_rejects_missing_directory(tmp_path: Path) -> None:
    with pytest.raises(NotADirectoryError):
        inspect_project(tmp_path / "missing")


def test_inspect_project_accepts_string_path(tmp_path: Path) -> None:
    profile = inspect_project(str(tmp_path))
    assert profile.path == tmp_path.resolve()
