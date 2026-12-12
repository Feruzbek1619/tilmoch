# Contributing to Tilmoch

Thank you! Tilmoch only works if native speakers check it. **You do not need to be a programmer to help.**

## The easiest ways to help (no code)

| You speak… | You can… |
|---|---|
| Uzbek, Karakalpak, Kazakh, Kyrgyz or Tajik | Review rows in [`glossary/ui-terms.csv`](glossary/ui-terms.csv) marked `needs-native-review` |
| Any of them | Add a missing UI term (open a **New term** issue or send a PR) |
| A language we don't cover yet (Turkmen, Uyghur…) | Open a **New language** issue |

## Glossary rules

- One row = one UI concept. `key` is `snake_case` English, unique.
- The glossary is canonical data, so Uzbek Latin in it uses the **correct apostrophes**: `oʻ`, `gʻ` use `ʻ` (U+02BB); the tutuq belgisi uses `ʼ` (U+02BC). Plain `'` is rejected by CI here. (Projects that use `'` convert on export with `--apostrophe ascii`.)
- `uz_cyrl` must equal the transliteration of `uz_latn`. Generate it:
  ```bash
  python3 skills/uzbek-transliteration/scripts/translit.py --to cyrl "Yangi oʻyin"
  ```
- When you have checked a word in your language column as a native speaker, add `<lang>: @your-username` to that row's `notes` (e.g. `AI draft; kk: @username`). Leave `status` as it is: the maintainer sets `reviewed` once every language in the row has a reviewer.
- No git needed: open the file on GitHub, press the pencil icon, edit, then **Propose changes**. GitHub creates the pull request for you.
- Button labels: verb + object, sentence case, formal (`siz` / `Сіз` / `Сиз` / `Шумо`), no trailing period, no emoji, no em dashes.
- Never write OK, Submit or Proceed. Errors say what happened and what to do.

## Skills

Each skill lives in `skills/<name>/SKILL.md` and follows the [Agent Skills format](https://github.com/anthropics/skills). Keep `SKILL.md` short; put long material in `references/` and code in `scripts/`. Read [`SCOPE.md`](SCOPE.md) before proposing a new skill.

## Before you open a PR

```bash
python3 -m unittest discover -s tests
python3 scripts/validate_glossary.py
```

Both run in CI. One logical change per PR. Small PRs are reviewed fastest.

## Code of conduct

By participating you agree to the [Code of Conduct](CODE_OF_CONDUCT.md).
