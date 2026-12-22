# Contributing

Report bugs in a GitHub issue. Include the integration version, Home Assistant
version, device model, firmware version, and steps to reproduce the issue.
Remove credentials and other sensitive information from logs. Follow the
[security policy](SECURITY.md) when reporting vulnerabilities.

Keep each pull request focused on one change and describe what you tested.
Record user-facing changes under `[Unreleased]` in the
[changelog](CHANGELOG.md). To test in Home Assistant, follow the
[installation instructions](README.md#container-installation).

## Local checks

From the repository root, create a virtual environment with Python 3.12 or later.

```console
python -m venv .venv
```

Activate it with `. .venv/bin/activate` in Bash or
`.\.venv\Scripts\Activate.ps1` in PowerShell. Install and run the lint tools.

```console
python -m pip install "pip>=25.1"
python -m pip install --group dev
python -m ruff check custom_components
python -m yamllint -d relaxed .github dashboard-vento.yaml
```

The lint workflow runs Ruff, compiles the integration's Python files, and
validates its JSON files on Python 3.12 through 3.16-dev. It lints YAML once on
Python 3.14.

## Releases

Follow the [release policy](RELEASE_POLICY.md) when preparing or publishing a
release.
