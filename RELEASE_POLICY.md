# Release policy

## Versioning

Use `vMAJOR.MINOR.PATCH` for a stable release and
`vMAJOR.MINOR.PATCH-beta.N` for a beta. The GitHub workflow publishes tags
with a prerelease suffix as prereleases.

## Prepare and publish

1. Set `version` in the [integration manifest](custom_components/blauberg_vento_expert/manifest.json)
   to the release version without the leading `v`.
2. Move the entries for that release from `[Unreleased]` in the
   [changelog](CHANGELOG.md) to a section headed `## [VERSION]`. Keep
   `[Unreleased]` for future changes. The workflow uses the versioned section
   as the release notes.
3. Commit the release changes, tag that commit as `vVERSION`, and push the tag
   to GitHub. The tagged commit must contain the matching manifest and a
   changelog section with release notes.
4. Wait for the lint matrix and release job to complete. The
   [Release workflow](.github/workflows/release.yml) builds and publishes the
   installation ZIP after the checks pass.

## Verify the release

Check that the GitHub release has the correct tag, release notes, and
prerelease status. Under **Assets**, look for the single installation archive
`vento-hass-integration-vVERSION.zip`. Its top-level `blauberg_vento_expert/`
folder can be extracted directly into `/config/custom_components/`. See the
[installation instructions](README.md#container-installation).
