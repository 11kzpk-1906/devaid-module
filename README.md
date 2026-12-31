# DevAid Module

**A local-first Python toolkit for developer diagnostics and project health checks.**

[![CLI Tests](https://github.com/11kzpk-1906/devaid-module/actions/workflows/cli-tests.yml/badge.svg)](https://github.com/11kzpk-1906/devaid-module/actions/workflows/cli-tests.yml)
[![CodeQL](https://github.com/11kzpk-1906/devaid-module/actions/workflows/codeql.yml/badge.svg)](https://github.com/11kzpk-1906/devaid-module/actions/workflows/codeql.yml)
[![PyPI version](https://img.shields.io/pypi/v/devaid-module)](https://pypi.org/project/devaid-module/)
[![Python versions](https://img.shields.io/pypi/pyversions/devaid-module)](https://pypi.org/project/devaid-module/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

> **Status:** v0.2.0 release candidate. The public API is intentionally small and may evolve while the module remains in alpha.

> **Separate project:** This repository contains the installable module. The original [DevAid CLI repository](https://github.com/11kzpk-1906/DevAid) and its standalone releases remain independent.

## Contents

- [Features](#features)
- [Platform support](#platform-support)
- [Installation](#installation)
- [CLI quick start](#cli-quick-start)
- [Python API](#python-api)
- [Included diagnostics](#included-diagnostics)
- [Development](#development)
- [Releases](#releases)
- [License](#license)

## Features

- **Local-first:** project inspection reads local project files; the supported inspection API does not execute project code or make network requests.
- **CLI and Python:** use the `devaid` command or import `devaid` in Python.
- **Project awareness:** detect languages, frameworks, and package-manager formats.
- **Developer diagnostics:** inspect project configuration, dependencies, documentation, testing, Git, containers, and workflow readiness.
- **Extensible foundation:** analyzer modules provide a base for additional diagnostics.

## Platform support

DevAid Module is distributed as a **platform-independent Python wheel and source archive**. It does not require separate Windows, macOS, or Linux builds. The same package is intended to work on all three operating systems wherever Python 3.11+ is available.

| Operating system | Supported install | CI coverage |
| --- | --- | --- |
| Windows | Python 3.11+ via pip | Windows runner |
| macOS | Python 3.11+ via pip | macOS runner |
| Linux | Python 3.11+ via pip | Ubuntu runner |

The CI matrix tests Python 3.11, 3.12, 3.13, and 3.14 on Windows, macOS, and Ubuntu Linux. This is automated compatibility coverage, not a claim that every CPU architecture or Linux distribution has been independently tested.

## Requirements

- Python **3.11 or newer**.
- Windows, macOS, or Linux.
- Internet access is needed to install or upgrade the package; local project inspection does not require network access.

## Installation

Install the package from PyPI:

```bash
python -m pip install devaid-module
```

The PyPI distribution is named `devaid-module`; the Python import package and command-line executable are both named `devaid`.

Upgrade:

```bash
python -m pip install --upgrade devaid-module
```

## CLI quick start

Show available commands:

```bash
devaid --help
```

Check the installed version:

```bash
devaid version
```

Run the project doctor against the current directory:

```bash
devaid doctor .
```

## Python API

The supported top-level API in **v0.2.0** is `inspect_project` and its immutable result type, `ProjectProfile`.

```python
from devaid import inspect_project

profile = inspect_project(".")

print("Project:", profile.path)
print("Languages:", profile.languages)
print("Frameworks:", profile.frameworks)
print("Package managers:", profile.package_managers)
print("Has README:", profile.has_readme)
print("Git repository:", profile.is_git_repository)
```

### inspect_project(path=".")

Inspects a local project directory and returns a `ProjectProfile` with these fields:

- `path`: resolved project directory as a `Path`.
- `languages`: detected programming languages.
- `frameworks`: frameworks recognized from local project manifests.
- `package_managers`: recognized package-manager and lockfile formats.
- `has_readme`: whether a supported README file exists at the project root.
- `is_git_repository`: whether a Git metadata entry exists in the project root.

If the supplied path does not point to an existing directory, `NotADirectoryError` is raised.

Only `inspect_project`, `ProjectProfile`, and `__version__` are currently supported as top-level public API. Internal modules are used by the CLI and may change between releases.

## Included diagnostics

The distribution includes the command-line application and diagnostic modules covering areas such as:

- Project structure and language detection.
- Dependency, configuration, documentation, and environment checks.
- Security hygiene and source-pattern checks.
- Git, release, test-readiness, Docker, and workflow diagnostics.
- Backups, snapshots, and diagnostic reports.
- Analyzer discovery and execution.

Diagnostics provide heuristic guidance. They are not a security certification or a guarantee that a project is free of defects. Review findings and independently validate important changes.

## Development

Clone the repository:

```bash
git clone https://github.com/11kzpk-1906/devaid-module.git
cd devaid-module
uv sync --extra dev
uv run pytest
uv run ruff check .
uv build
```

The project uses [uv](https://docs.astral.sh/uv/) for environment and package management, [pytest](https://docs.pytest.org/) for tests, and [Ruff](https://docs.astral.sh/ruff/) for linting.

## Releases

- GitHub release archives and distribution assets: [Releases](https://github.com/11kzpk-1906/devaid-module/releases).
- PyPI package: [devaid-module](https://pypi.org/project/devaid-module/).

The v0.2.0 release is prepared as a platform-independent wheel and source archive. The tag-triggered GitHub Actions workflow builds both distributions, validates their metadata, and publishes them to PyPI through [PyPI Trusted Publishing](https://docs.pypi.org/trusted-publishers/) with OIDC rather than a long-lived API token.

**Publication status:** the source tree is versioned as `0.2.0`; the public PyPI release is not confirmed until the `v0.2.0` tag workflow completes successfully and the version appears on PyPI. The repository's PyPI trusted publisher and `pypi` GitHub environment must be configured for publication.

The currently available PyPI package may lag the source version until that workflow completes. Published PyPI versions cannot be overwritten; use a new version for each subsequent release.

## License

DevAid Module is released under the MIT License.
