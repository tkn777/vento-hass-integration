# Beiträge

Beschreibe Fehler in einem GitHub-Issue mit der Version der Integration und von
Home Assistant, dem Gerätemodell, der Firmware und den Schritten zum
Nachstellen. Entferne Zugangsdaten und andere vertrauliche Informationen aus
Logs. Für Schwachstellen gilt die [Sicherheitsrichtlinie](SECURITY.md).

Halte Pull Requests auf eine Änderung begrenzt. Beschreibe, was du geprüft
hast. Halte nutzerrelevante Änderungen im [Changelog](CHANGELOG.md) unter
`[Unreleased]` fest. Für einen Test in Home Assistant folge der
[Installationsanleitung](README.md#installation-im-container).

## Lokale Prüfungen

Führe die Befehle mit Python 3.14 im Repository-Verzeichnis aus.

```console
python -m pip install -r requirements-dev.txt
python -m ruff check --isolated --select E4,E7,E9,F --target-version py312 custom_components
python -m yamllint -d relaxed .github dashboard-vento.yaml
```

Der Lint-Workflow prüft zusätzlich die JSON-Dateien der Integration.

## Releases

Für eine Veröffentlichung müssen die Version im Integrationsmanifest und die
Überschrift `## [VERSION]` im Changelog zum Tag `vVERSION` passen. Der Push
eines solchen Tags startet den Release-Workflow. Nach erfolgreicher Prüfung
veröffentlicht er ein Installations-ZIP mit den Notizen aus dem Changelog.
Ein Tag mit Vorabversionssuffix wie `v1.0.0-beta.1` erzeugt ein GitHub-Prerelease.
