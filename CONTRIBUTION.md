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

From the repository root, create a virtual environment with Python 3.14.

```console
python -m venv .venv
```

Activate it with `. .venv/bin/activate` in Bash or
`.\.venv\Scripts\Activate.ps1` in PowerShell. Install and run the lint tools.

```console
python -m pip install -r requirements-dev.txt
python -m ruff check custom_components
python -m yamllint -d relaxed .github dashboard-vento.yaml
```

The lint workflow also validates the integration's JSON files.

## Releases

The version in the integration manifest and the `## [VERSION]` heading in the
changelog must match the `vVERSION` tag. Pushing that tag starts the release
workflow. Once the checks pass, the workflow publishes an installation ZIP with
release notes from the changelog. A tag with a prerelease suffix such as
`v1.0.0-beta.1` creates a GitHub prerelease.
