# DevAid Module

**A reusable, local-first developer diagnostics toolkit for Python projects.**

DevAid Module packages the diagnostic engine and command-line capabilities from the original [DevAid](https://github.com/11kzpk-1906/DevAid) project so they can be installed and used from Python environments.

> This is the module/distribution project. The original DevAid CLI repository and its releases remain independent and unchanged.

## Install

Python 3.11 or newer is required.

```powershell
python -m pip install devaid-module
```

The PyPI distribution is named `devaid-module`; its Python import package is named `devaid`.

## Use the command line

```powershell
devaid --help
devaid version
devaid doctor .
```

## Use it from Python

The first supported programmatic entry point is `inspect_project`. It returns structured project metadata and does not execute project code or make network requests.

```python
from devaid import inspect_project

profile = inspect_project(".")

print(profile.path)
print(profile.languages)
print(profile.frameworks)
print(profile.package_managers)
print(profile.has_readme)
print(profile.is_git_repository)
```

The result is an immutable `ProjectProfile` dataclass:

- `path`: resolved project directory.
- `languages`: detected languages.
- `frameworks`: frameworks recognized from local manifests.
- `package_managers`: recognized lockfile/package-manager formats.
- `has_readme`: whether the project contains a root README.
- `is_git_repository`: whether the project contains a `.git` directory.

Invalid paths raise `NotADirectoryError`.

## Python API status

The public API is being introduced incrementally. `inspect_project`, `ProjectProfile`, and the package version are the supported top-level API for v0.1.0. Internal modules under `devaid.diagnostics`, `devaid.commands`, and `devaid.analyzers` are included for the CLI and advanced integrations, but their internal interfaces may evolve between releases.

## Included capabilities

The package includes the DevAid project analysis and diagnostic modules, such as:

- Project and language detection.
- Dependency, configuration, documentation, and environment checks.
- Security hygiene and source-pattern checks.
- Git, release, test-readiness, Docker, and workflow diagnostics.
- Backups, snapshots, reports, and command-line utilities.
- Analyzer plugin discovery and execution.

Diagnostics are heuristic guidance, not a guarantee that a project is secure or defect-free. Review findings before acting on them.

## Development

Clone this repository and install its development dependencies with [uv](https://docs.astral.sh/uv/):

```powershell
git clone https://github.com/11kzpk-1906/devaid-module.git
cd devaid-module
uv sync --extra dev
uv run pytest
uv run ruff check .
uv build
```

## Publishing

Releases are published to PyPI by GitHub Actions using PyPI Trusted Publishing (OIDC). A maintainer must configure the trusted publisher for:

| Setting | Value |
| --- | --- |
| PyPI project | `devaid-module` |
| Owner | `11kzpk-1906` |
| Repository | `devaid-module` |
| Workflow | `publish.yml` |
| GitHub environment | `pypi` |

After the publisher is configured and the release checks pass, pushing a version tag such as `v0.1.0` triggers the publishing workflow. No long-lived PyPI API token is stored in GitHub.

## License

MIT. See [LICENSE](LICENSE).
