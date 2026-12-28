# Changelog

All notable changes to PlayCraft will be documented in this file.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.0.0/).

---

## [Unreleased]

### Added
- Plugin icon for the Claude plugin directory
- `listing-verifier` agent — checks any listing block (any locale) with `scripts/check_listing.py`
  for exact character counts and fixed rules, then the checks that need judgment
- `scripts/check_listing.py` and `tests/` — stdlib Python, 11 unit tests
- Per-locale fan-out in `/playcraft:store-listing` step 6: one locale-agent per locale in parallel,
  listing-verifier on every block, up to two retries for a failing locale

### Changed
- `/playcraft:store-listing` verifies the listing with listing-verifier instead of counting
  characters itself
- `listing-verifier` now counts characters and applies the fixed rules itself, without a script.
  Counts near a limit are approximate; confirm them in Play Console

### Removed
- The release reminder hook, `scripts/check_listing.py`, `tests/` and the repo's own agent
  instruction files, which the Claude plugin directory does not accept. The release steps the
  reminder named are now in the README

### Fixed
- `plugin.json` has a `version` again, and it matches the GitHub release. Installed copies update when
  that number goes up, so every release must raise it (#38)
- The release reminder hook prints one fixed JSON answer, so it is clear that it can only show a
  message and never decides on a command or changes it (#31)
- Plugin directory validation: skill trigger wording moved into each `description`, the unread
  `privacy_policy` key removed from `marketplace.json`, the hook's match patterns written out in
  full, and the hook test passes the hook only `PATH`

## [1.0.0] — 2026-04-06

### Added
- `/playcraft:store-listing` — generate complete Play Store title, short description, and full description with character limit enforcement
- `/playcraft:release-notes` — write user-friendly release notes under 500 characters
- `/playcraft:aso-audit` — score listing out of 30 across title, short desc, and full desc with keyword recommendations
- `/playcraft:declarations` — generate complete Play Console policy declarations checklist (data safety, financial, AI content, families, identity)
- `/playcraft:screenshots` — write captions (~30 chars), alt text, and slot recommendations for up to 8 screenshots
- `/playcraft:setup` — show current plugin config and how to update it
- `aso-agent` — keyword research and density analysis for Google Play ASO
- `listing-writer` — specialist copywriter for Play Store titles and descriptions
- `policy-checker` — pre-submission policy compliance review against Play Store policies
- `locale-agent` — localization for 14 locales including Southeast Asia priority (th-TH, id-ID, ms-MY, zh-TW, zh-CN, ja-JP, ko-KR) and global tier 2
- `play-policy-2026` skill — 2025–2026 Play Store rules, character limits, and new requirements
- `closed-testing` skill — closed testing requirements for new developer accounts (12 testers, 14 days)
- `financial-declarations` skill — financial features declaration walkthrough with Play Console navigation paths
- `ai-content-declarations` skill — AI-generated content declaration guide (2025 requirement)
- `developer-identity-th` skill — identity verification and tax setup for Thailand-based developers
- `pre-release-check` hook — pre-flight checklist reminder before release builds
- `userConfig` integration — developer details set once at install, used globally across all projects
- MIT License
