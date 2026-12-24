"""Stable, side-effect-free programmatic entry points for DevAid Module."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from devaid.analyzers.project import (
    _detect_frameworks,
    _detect_languages,
    _detect_package_managers,
    _read_manifest_text,
)


@dataclass(frozen=True, slots=True)
class ProjectProfile:
    """Structured metadata detected from a local project directory."""

    path: Path
    languages: tuple[str, ...]
    frameworks: tuple[str, ...]
    package_managers: tuple[str, ...]
    has_readme: bool
    is_git_repository: bool


def inspect_project(path: str | Path = ".") -> ProjectProfile:
    """Inspect local project metadata without executing code or using the network.

    Args:
        path: Existing project directory to inspect.

    Returns:
        An immutable profile containing detected project metadata.

    Raises:
        NotADirectoryError: If path does not exist or is not a directory.
    """
    root = Path(path).expanduser().resolve()
    if not root.is_dir():
        raise NotADirectoryError(f"Project directory does not exist: {root}")

    manifest_text = _read_manifest_text(root)
    readme_names = ("README", "README.md", "README.rst", "README.txt")
    return ProjectProfile(
        path=root,
        languages=tuple(_detect_languages(root)),
        frameworks=tuple(_detect_frameworks(manifest_text)),
        package_managers=tuple(_detect_package_managers(root)),
        has_readme=any((root / name).is_file() for name in readme_names),
        is_git_repository=(root / ".git").exists(),
    )


__all__ = ["ProjectProfile", "inspect_project"]
