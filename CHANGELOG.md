# Changelog

All notable changes to this project will be documented in this file.

## [Unreleased]

### Added

- Added `$image2-ppt-workflow update` workflow.
- Added `00_更新并安装Skill.py` to download the latest Skill from GitHub and install it into the current, project, or global skills directory.

### Changed

- Changed image generation batch policy to exactly 10 images per batch, except when the total or remaining slide count is under 10.
- Added batch-plan validation to the batch prompt script so non-final batches must contain exactly 10 pages.

## [0.1.0] - 2026-06-15

### Added

- Initial release of `image2-ppt-workflow` Codex Skill.
- Chinese-only workflow for PPT image generation.
- Material analysis stage.
- Interactive planning questions.
- Task summary and user confirmation stage.
- Page planning and batch planning templates.
- `build_state.json` continuation mechanism.
- Built-in `$imagegen` prompt templates.
- Local PPTX assembly script.
- Image sequence checking script.
- Manifest generation script.
- MIT License and GitHub-ready open source metadata.
