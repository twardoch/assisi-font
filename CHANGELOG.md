# Changelog

All notable changes to the Assisi font project are recorded here. The format
loosely follows [Keep a Changelog](https://keepachangelog.com/), and versions
track the `vX.Y.Z` git tags.

## [Unreleased]

### Repository health

- Repaired a corrupt git object store: the pack file
  `pack-61de47ee…` had lost its `.idx` index, which made every object in that
  pack unreadable and broke `git fsck`, `git status`, and `git log`. Regenerated
  the index with `git index-pack`; `git fsck` is now clean.

### Changed

- **CI**: pinned the `fonttools/setup-fontspector` action to an explicit commit
  (`d534042`) instead of the moving `@main` ref, so builds stay reproducible.
- **README**: rewrote the Google Fonts template boilerplate into a real project
  description — variable-font axes (`wdth`, `wght`), build commands, character
  set, and licensing. Fixed the QA badge URLs to point at this repository's
  GitHub Pages site instead of the upstream template.

### Added

- `build.sh`, `install.sh`, `publish.sh` — thin wrappers over the Makefile for
  building, installing to the system font directory, and running QA locally.
- `docs/assets/icon.png` — a project icon.

### Housekeeping

- `.gitignore`: ignore FontLab autosave backup directories (`*.backup/`) and the
  generated `out/` directory, so timestamped source copies and build artefacts
  no longer get committed.

## [1.0.0]

- Initial tagged release: variable font with `wdth` + `wght` axes, gftools build
  pipeline, Fontspector QA, and GitHub Pages specimen deployment.
