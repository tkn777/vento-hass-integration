# Changelog

## [Unreleased]

## [1.0.0]

- Add the Blauberg fan symbol as the Home Assistant integration icon.
  [Blauberg source artwork](https://blaubergventilatoren.de/upload/favicon-blaub.svg)
- Add Python and Home Assistant badges and document installation on Home
  Assistant OS.
- Add lint status and MIT license badges to the README.

## [1.0.0-beta.1]

- Support Python 3.12 and run CI lint and syntax checks on Python 3.12, 3.13,
  3.14, 3.15, and 3.16-dev.
- Declare development dependencies in `pyproject.toml`.
- The release ZIP contains the contents of `custom_components/` and can be
  extracted directly into `/config/custom_components/`.
- Document release ZIP installation and VENTO model compatibility.
- Add README section icons and a version-independent release ZIP reference.
- Clarify timer byte order using the settings reply example and simplify the
  byte-order labels in the configuration dialog.
- Local Home Assistant integration for Blauberg VENTO Expert and VENTO Expert
  Duo units that use the original smart home protocol. Each master controls its
  own group of units.
- Entities for operation, airflow mode, timers, sensors, unit status, and
  linked units.
- Setup and address changes through Home Assistant, and a sample dashboard for
  three masters.
- Contribution guidelines, a security policy, GitHub workflows for linting and
  releases, and automated dependency update proposals from Dependabot.
- Document versioning, release preparation, and artifact verification in the
  release policy.
