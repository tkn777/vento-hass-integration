# Changelog

## [Unreleased]

- Support Python 3.12 and run CI lint and syntax checks on Python 3.12, 3.13,
  3.14, 3.15, and 3.16-dev.
- Declare development dependencies in `pyproject.toml`.
- The release ZIP contains the contents of `custom_components/` and can be
  extracted directly into `/config/custom_components/`.
- Document release ZIP installation and identify the supported VENTO model.
- Local Home Assistant integration for the original Blauberg VENTO Expert
  A50-1 W. Each master controls its own group of units.
- Entities for operation, airflow mode, timers, sensors, unit status, and
  linked units.
- Setup and address changes through Home Assistant, and a sample dashboard for
  three masters.
- Contribution guidelines, a security policy, GitHub workflows for linting and
  releases, and automated dependency update proposals from Dependabot.
