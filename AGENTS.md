# AGENTS.md

Instructions for AI coding agents (Claude Code, Codex, Cursor, Gemini…) working **on** this repository or **using** its skills.

## Using Tilmoch in another project

- Skills are in `skills/<name>/SKILL.md`. Read the `SKILL.md` whose description matches the task; load files from its `references/` only when needed.
- For Uzbek script conversion, run `skills/uzbek-transliteration/scripts/translit.py` instead of converting by hand.
- Before saying translations are done, run `skills/localization-review/scripts/lint_strings.py` on the project's translation files and report the result.
- To add glossary terms to a project, use `skills/central-asian-localization/scripts/export_glossary.py` instead of copying by hand.
- For UI strings, prefer terms from `glossary/ui-terms.csv`. Rows marked `needs-native-review` are drafts: use them, but tell the user they are unreviewed.

## Working on this repository

- Keep scripts dependency-free (Python standard library only, Python ≥ 3.9).
- After any change run:
  ```bash
  python3 -m unittest discover -s tests
  python3 scripts/validate_glossary.py
  ```
- Never mark a glossary row `reviewed` yourself - only a human native speaker may.
- Respect [`SCOPE.md`](SCOPE.md). Add a line to `CHANGELOG.md` for user-visible changes.
