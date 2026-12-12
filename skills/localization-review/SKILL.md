---
name: localization-review
description: Review translation files and localized screens before anyone says "localized" or "done". Use after an agent or a person added or changed strings in ru, uz, kk, kaa, ky or tg; when reviewing a localization pull request; or when the user says "check the translations", "something is wrong with Uzbek/Kazakh text", "text is cut off". Works on Flutter .arb, JSON (i18next, vue-i18n, Nuxt), Android strings.xml, iOS .strings and Django .po.
---

# Localization review

An agent that translated strings will report "done" too early. This skill is the second pair of eyes: a machine pass first, then the checks a machine cannot do. Nothing is reported as done until both pass.

**Studio rules.** Also follow "Review" in [`studio-rules.md`](../central-asian-localization/references/studio-rules.md): corrections from shipping real products, with how often each came up.

## 1. Machine pass (always)

```bash
python3 scripts/lint_strings.py <folder with translation files>
python3 scripts/lint_strings.py --reference ru lib/l10n/          # ru is the source of truth
python3 scripts/lint_strings.py --apostrophe ascii assets/i18n/   # project keeps plain ' in Uzbek
```

The path is relative to this skill's folder. Python 3.11+, no dependencies. Exit code 1 means errors.

| Code | What it catches | Why it matters |
|---|---|---|
| `missing` | key exists in the reference locale but not here | screen shows a raw key or falls back silently |
| `placeholder` | `{n}`, `%s`, `{{name}}` differ between locales | crash or "Level  done" with a hole |
| `empty` | empty translation | blank button |
| `homoglyph` | a word mixing Latin and Cyrillic letters (`Ойнaу` with a Latin `a`) | search, sorting and fonts break; invisible by eye |
| `script` | Cyrillic letter inside `uz-Latn` | wrong keyboard layout while typing |
| `apostrophe` | look-alike `` ` `` `’`, or a style that differs from the project's | one app, three spellings of the same word |
| `dash-arrow`, `emoji` | em/en dash, Unicode arrow, emoji in UI copy | banned in product copy |
| `banned-cta` | OK, Submit, Proceed, Click here | says nothing; use verb + object |
| `fragment` | leading or trailing space | sign of a sentence glued from pieces |

Fix every ERROR. Read every WARN and fix it or say why it stays.

## 2. Checks a machine cannot do

Do not skip these because the linter is green. Green lint is not a working screen.

1. **Grep the code** for user-facing strings outside i18n and for logic on translated text (`=== 'Доставлен'`, `.includes('Oʻynash')`). Both are errors.
2. **Concatenation:** search for `+ ' '`, template strings that join translated pieces, `tr('level') + n`. Replace with whole sentences with placeholders.
3. **Look at the screens** in the longest language (usually uz, kk or ky) on the smallest supported width. Zoom to 100 % crops of every button, tab and label: clipping, overflow, text touching an edge, two-line labels in one-line slots.
4. **Fonts:** render the test string from `central-asian-localization` section 7 in each shipped font.
5. **Meaning:** read uz, kk, ky, tg aloud as a native speaker would. Word-for-word calques from Russian are errors even if grammatical. Mark anything you are not sure about as `needs native review` instead of guessing.

## 3. Report

One line per check, never "everything is fine":

```
lint: pass (0 errors, 2 warnings explained)
hardcoded strings: fail (src/pages/cart.vue:41 "Корзина")
concatenation: pass
screens, longest locale (kk, 360 px): not checked (no simulator in this session)
fonts: pass
needs native review: kaa (12 strings), tg (3 strings)
```

"Not checked" with the reason is an honest answer. Claiming a visual check that did not happen is not.
