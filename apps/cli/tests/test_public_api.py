import json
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


def test_project_profile_to_dict_is_json_compatible(tmp_path: Path) -> None:
    (tmp_path / "README.md").write_text("# Sample\n", encoding="utf-8")

    profile = inspect_project(tmp_path)
    data = profile.to_dict()

    assert data["path"] == str(tmp_path.resolve())
    assert data["languages"] == list(profile.languages)
    assert data["frameworks"] == list(profile.frameworks)
    assert data["package_managers"] == list(profile.package_managers)
    assert data["has_readme"] is True
    assert isinstance(json.dumps(data), str)


def test_project_profile_to_json_round_trips(tmp_path: Path) -> None:
    profile = inspect_project(tmp_path)

    decoded = json.loads(profile.to_json())

    assert decoded == profile.to_dict()


def test_project_profile_to_json_supports_compact_output(tmp_path: Path) -> None:
    profile = inspect_project(tmp_path)

    assert "\\n" not in profile.to_json(indent=None)


@pytest.mark.parametrize("readme_name", ["README", "README.rst", "README.txt"])
def test_inspect_project_recognizes_common_readme_names(
    tmp_path: Path, readme_name: str
) -> None:
    (tmp_path / readme_name).write_text("Project docs\n", encoding="utf-8")
    assert inspect_project(tmp_path).has_readme is True


def test_inspect_project_recognizes_git_worktree_file(tmp_path: Path) -> None:
    (tmp_path / ".git").write_text("gitdir: ../.git/worktrees/sample\n", encoding="utf-8")
    assert inspect_project(tmp_path).is_git_repository is True


def test_inspect_project_rejects_missing_directory(tmp_path: Path) -> None:
    with pytest.raises(NotADirectoryError):
        inspect_project(tmp_path / "missing")


def test_inspect_project_accepts_string_path(tmp_path: Path) -> None:
    profile = inspect_project(str(tmp_path))
    assert profile.path == tmp_path.resolve()
