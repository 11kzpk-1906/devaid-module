"""Stable, side-effect-free programmatic entry points for DevAid Module."""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import TypeAlias

from devaid.analyzers.project import (
    _detect_frameworks,
    _detect_languages,
    _detect_package_managers,
    _read_manifest_text,
)

ProfileValue: TypeAlias = str | bool | list[str]


@dataclass(frozen=True, slots=True)
class ProjectProfile:
    """Structured metadata detected from a local project directory."""

    path: Path
    languages: tuple[str, ...]
    frameworks: tuple[str, ...]
    package_managers: tuple[str, ...]
    has_readme: bool
    is_git_repository: bool

    def to_dict(self) -> dict[str, ProfileValue]:
        """Return a JSON-compatible representation of this profile.

        Paths are converted to strings and tuple fields become lists so the
        result can be passed directly to JSON encoders and API clients.
        """
        return {
            "path": str(self.path),
            "languages": list(self.languages),
            "frameworks": list(self.frameworks),
            "package_managers": list(self.package_managers),
            "has_readme": self.has_readme,
            "is_git_repository": self.is_git_repository,
        }

    def to_json(self, *, indent: int | None = 2) -> str:
        """Serialize this profile as JSON without writing any files."""
        return json.dumps(self.to_dict(), indent=indent)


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
