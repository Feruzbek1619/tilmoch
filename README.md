<div align="center">

# Tilmoch

**Your AI agent's interpreter for Central Asia.**
Skills that teach Claude Code, Codex, Cursor and other agents to localize apps, games and sites into
Uzbek, Karakalpak, Kazakh, Kyrgyz and Tajik - correctly.

*Tilmoch* (tilmoch) means "interpreter" in Uzbek.

[English](README.md) · [Русский](README.ru.md) · [Oʻzbekcha](README.uz.md)

![CI](https://github.com/Feruzbek1619/tilmoch/actions/workflows/ci.yml/badge.svg)
![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)
![Languages](https://img.shields.io/badge/languages-uz%20%C2%B7%20kaa%20%C2%B7%20kk%20%C2%B7%20ky%20%C2%B7%20tg-green)

<img src="assets/social-preview.png" alt="Tilmoch: the word Play in Russian, Uzbek Latin and Cyrillic, Kazakh, Karakalpak, Kyrgyz and Tajik" width="720">

</div>

## Why

AI agents translate into Central Asian languages as if they were "Russian with other words". The result:

| Without Tilmoch | With Tilmoch |
|---|---|
| `O'zbekiston`, `O`zbekiston` and `Oʻzbekiston` mixed in one app | One apostrophe convention per project, converted by a script |
| `5 ta oʻyinlar` | `5 ta oʻyin` - nouns stay singular after numbers |
| `"Level " + n + " complete"` | `"{n}-daraja tugadi"` - whole sentences, no concatenation |
| Uzbek Cyrillic translated separately, drifting from Latin | Generated from Latin by a tested script |
| Game font shows empty boxes for `ә ұ і ҷ ӯ` | Font test string checked before release |

## Install

**Claude Code**

```text
/plugin marketplace add Feruzbek1619/tilmoch
/plugin install tilmoch@tilmoch
```

**Any other agent** (Codex, Cursor, Gemini CLI…): clone the repo and point the agent at [`AGENTS.md`](AGENTS.md), or copy a folder from `skills/` into your agent's skills directory.

## What's inside

| | What it does |
|---|---|
| [`uzbek-transliteration`](skills/uzbek-transliteration/SKILL.md) | Latin <-> Cyrillic conversion and apostrophe fixing, with a dependency-free, tested Python script |
| [`central-asian-localization`](skills/central-asian-localization/SKILL.md) | Hard rules from shipped products, locale codes for Android/iOS/web, RU/UZ copy patterns, plurals, formality, UZS/KZT/KGS/TJS formats, fonts, string length, a done-checklist |
| [`localization-review`](skills/localization-review/SKILL.md) | A second pair of eyes before anyone says "done": a linter for .arb, JSON, strings.xml, .strings and .po (missing keys, lost placeholders, Latin letters hidden in Cyrillic words, mixed apostrophes, emoji, dashes) plus the checks a machine cannot do |
| [`glossary/ui-terms.csv`](glossary/ui-terms.csv) | Shared UI glossary for apps and games: en, ru, uz-Latn, uz-Cyrl, kaa, kk, ky, tg |

Try the scripts directly (Python 3.11+, no dependencies):

```bash
# Uzbek Latin <-> Cyrillic
python3 skills/uzbek-transliteration/scripts/translit.py --to cyrl "Yangi oʻyin"   # Янги ўйин

# Check your project's translation files
python3 skills/localization-review/scripts/lint_strings.py lib/l10n/

# Drop the glossary into your project: arb | json | android | ios
python3 skills/central-asian-localization/scripts/export_glossary.py --format arb --out lib/l10n
```

Example lint output:

```text
app_kk.arb:play: ERROR homoglyph word mixes Latin and Cyrillic letters: 'Ойнaу'
app_uz.arb:levelDone: ERROR placeholder placeholders [] differ from 'ru' ['{n}']
app_uz.arb:shop: ERROR emoji emoji in UI copy
```

Both skills also link [`studio-rules.md`](skills/central-asian-localization/references/studio-rules.md): 18 corrections a studio owner had to repeat while shipping real products (minimum language set, removing a language everywhere, store fields per language, search after a language change), each with how often it came up.

## Languages

| Language | Code | Script | Glossary |
|---|---|---|---|
| Uzbek | `uz-Latn`, `uz-Cyrl` | Latin + Cyrillic | draft |
| Karakalpak | `kaa` | Latin | draft - **reviewers wanted** |
| Kazakh | `kk` | Cyrillic | draft - **reviewers wanted** |
| Kyrgyz | `ky` | Cyrillic | draft - **reviewers wanted** |
| Tajik | `tg` | Cyrillic | draft - **reviewers wanted** |

## Contributing - no code needed

The glossary is an AI-made draft. **Native speakers make it real.** If you speak one of these languages, reviewing ten rows is a perfect first pull request. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Roadmap

- [ ] Native review of all glossary columns
- [ ] Store-listing (Google Play / App Store) localization skill
- [ ] Kazakh Cyrillic <-> Latin transliteration
- [ ] Turkmen and Uyghur
- [x] Export glossary to Flutter `.arb`, JSON, Android `strings.xml`, iOS `.strings`
- [ ] Unity Localization tables and Django `.po` export

## Author

Created and maintained by **Feruzbek Otaqulov** - [@Feruzbek1619](https://github.com/Feruzbek1619), founder of the Dasta Creative studio (Uzbekistan), who makes mobile games and sites for Central Asia.

## License

[MIT](LICENSE) © Feruzbek Otaqulov (Dasta Creative) and contributors
