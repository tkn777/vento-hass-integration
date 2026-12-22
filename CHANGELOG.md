# Changelog

## [Unreleased]

### Changed

- The release ZIP contains the contents of `custom_components/` and can be
  extracted directly into `/config/custom_components/`.
- The project documentation, sample dashboard, and integration strings are
  now provided in English only.
- Ruff uses the project configuration for both local linting and CI. The
  contribution guide documents the local virtual environment setup.

## [1.0.0-beta.1]

### Added

- Local Home Assistant integration for the original Blauberg VENTO Expert W.
  Each master controls its own group of units.
- Entities for operation, airflow mode, timers, sensors, unit status, and
  linked units.
- Setup and address changes through Home Assistant, and a sample dashboard for
  three masters.
- Contribution guidelines, a security policy, GitHub workflows for linting and
  releases, and automated dependency update proposals from Dependabot.
