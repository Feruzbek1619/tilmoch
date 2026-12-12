# Changelog

All notable changes are listed here. The project uses [Semantic Versioning](https://semver.org/).

## [0.1.0] - 2026-12-12

### Added
- `central-asian-localization/references/studio-rules.md`: 18 localization corrections from shipping real games, apps and sites, linked from both skills.
- New social preview: generated 3D background, text and icons set in code.
- `uzbek-transliteration` skill with a tested, dependency-free Latin <-> Cyrillic script.
- `central-asian-localization` skill with per-language rules for uz, kaa, kk, ky, tg.
- `glossary/ui-terms.csv` seed glossary of common app and game UI terms (needs native review).
- Glossary validator and CI.
- Claude Code plugin + marketplace manifests.
- `--apostrophe ascii|modifier`: the project's apostrophe convention wins.
- Hard rules and done-checklist from shipped products; RU/UZ copy patterns (`references/ux-copy.md`).
- `localization-review` skill with a dependency-free linter for .arb, JSON, strings.xml, .strings and .po.
- `export_glossary.py`: glossary to Flutter .arb, JSON, Android strings.xml, iOS .strings.
- Validator rejects keys that are reserved words in Java/Kotlin/Dart/Swift (`continue` renamed to `continue_action`).
- Plugin icon and social preview image (sources in `assets/src`).
- 13 more glossary terms; RU and UZ columns use the maintainer's product vocabulary.
