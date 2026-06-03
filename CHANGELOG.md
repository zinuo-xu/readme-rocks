# Changelog

All notable changes to readme-rocks will be documented in this file.

## [0.1.0] - 2026-01-15

### Added

- Initial release of readme-rocks
- `score` command: analyze a README and assign a quality score (0-100)
- `suggest` command: get actionable improvement recommendations
- `generate` command: create high-quality README templates
- 15 quality checks across 7 categories:
  - **Essentials** (25pts): Title, description, badges
  - **Quickstart** (20pts): Installation, usage instructions
  - **Documentation** (20pts): API docs, code examples
  - **Community** (15pts): Contributing, license, code of conduct
  - **Visuals** (10pts): Screenshots, logo, formatting
  - **Structure** (5pts): Table of contents, section organization
  - **Freshness** (5pts): Recent activity indicators
- Rich terminal reporting with letter grades (A-F)
- JSON output mode for CI/CD integration
- GitHub Action for automated README scoring
- Template generator for new projects
