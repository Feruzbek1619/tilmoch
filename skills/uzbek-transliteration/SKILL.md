---
name: uzbek-transliteration
description: Convert Uzbek text between Latin and Cyrillic scripts and bring Uzbek apostrophes (oʻ, gʻ, ʼ) to the project's convention. Use when the user needs Uzbek strings in the other script, ships an app/game/site in both uz-Latn and uz-Cyrl, or has Uzbek Latin text with mixed apostrophes (', `, ’, ʻ).
---

# Uzbek transliteration

Uzbek is written in two scripts. Latin is official (1995 alphabet); Cyrillic is still read by many older users, in press and in some regions. Apps for Uzbekistan often ship both: `uz-Latn` and `uz-Cyrl`.

## Always use the script, never convert by hand

```bash
python3 scripts/translit.py --to cyrl "Yangi oʻyin"                  # Янги ўйин
python3 scripts/translit.py --to latn "Янги ўйин"                    # Yangi oʻyin
python3 scripts/translit.py --to latn --apostrophe ascii "Ўйин"      # O'yin
python3 scripts/translit.py --normalize "o'yin ma'no"                # oʻyin maʼno
python3 scripts/translit.py --to cyrl < strings_uz.txt                # whole file via stdin
```

The path is relative to this skill's folder. Python 3.11+, no dependencies.

## Apostrophes: the project decides

| Use | Correct character | ASCII convention |
|---|---|---|
| oʻ, gʻ | ʻ U+02BB | ' U+0027 |
| tutuq belgisi | ʼ U+02BC | ' U+0027 |

1. Before writing any Uzbek string, read the project's existing Uzbek strings and see which style it uses.
2. Correct letters (`ʻ ʼ`) are the default for new projects. Some projects keep the plain `'` on purpose (fonts, search, legacy data). Follow the project, never impose your own.
3. Pass `--apostrophe ascii` or `--apostrophe modifier` so the output matches.
4. The only wrong state is a mix: `'`, `` ` ``, `’` and `ʻ` in one app. Run `--normalize` on everything you touch.

Cyrillic conversion accepts both styles as input.

## Rules the script applies

- `e` becomes `э` at word start and after a vowel, otherwise `е`; `ye` becomes `е`.
- `yo / yu / ya` become `ё / ю / я`, but `yoʻ` stays `йў` (*yoʻq* = *йўқ*).
- `h` = `ҳ`, `x` = `х`, `q` = `қ`, `sh` = `ш`, `ch` = `ч`, `ʼ` = `ъ`.
- Cyrillic `ц` becomes `s` at word start and after a consonant, `ts` after a vowel; `е` becomes `ye` at word start and after a vowel.
- Case is kept: `Шаҳар` = `Shahar`, `ШАҲАР` = `SHAHAR`.

## Known limits: check by hand

- Latin `ts` always becomes `тс`. Russian loanwords need a manual fix: *militsiya* should be **милиция**.
- Loanwords with `ь` lose it in Latin and don't get it back (*filtr* gives *филтр*, official spelling is *фильтр*).
- Brand and proper names keep the owner's established spelling.

After converting, show the user 3 to 5 sample lines in both scripts so a native speaker can spot-check.
