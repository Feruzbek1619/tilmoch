---
name: central-asian-localization
description: Localize apps, games, websites and dashboards into Russian, Uzbek (Latin/Cyrillic), Kazakh, Karakalpak, Kyrgyz and Tajik. Use when adding these languages to an Android/iOS/Flutter/Unity/React Native/Nuxt/Django project, writing or reviewing UI strings, buttons, errors, empty states, store listings, plurals, number/date/currency formats, or choosing fonts for these alphabets.
---

# Central Asian localization

Rules collected from real shipped products (mobile games, marketplaces, dashboards, sites) for Central Asia. Every rule below came from a bug a user or the owner actually saw. Most bugs come from treating these languages as "Russian with other words".

**Studio rules.** Also follow "Scope and languages", "Words and tone" and "Stores, links and search" in [`studio-rules.md`](references/studio-rules.md): corrections from shipping real products, with how often each came up.

## 0. Hard rules (never break)

1. **No user-facing string in a component.** Every string goes through i18n or a content file. This is the most common complaint and the first thing to check.
2. **Never decide UI behavior by a translated string** (`/доставлен/.test(status)`). Use machine codes (`statusCode`). The second language breaks otherwise.
3. **The project decides the Uzbek apostrophe.** Some projects use the correct `ʻ` (U+02BB) and `ʼ` (U+02BC), some keep plain `'` (U+0027) on purpose. Read existing strings first, never impose your own. Convert with `uzbek-transliteration --apostrophe ascii|modifier`. Mixing styles inside one app is the only wrong answer.
4. **Cache keys include the locale. Slugs are translated per locale.** One shared slug map breaks the second language.
5. **Default locale and route prefixes come from the project config** (e.g. `ru` without prefix, `/uz/...`). Don't guess.
6. **All languages must load, loudly.** Add a test that opens every locale. Never swallow a loading error with an empty `catch`: one project shipped with languages silently missing.
7. **No em dashes, en dashes, Unicode arrows or emoji in UI copy.** Regular hyphen or a comma.

## 1. Language pack and locale codes

Default pack, in this order: `ru`, `uz-Latn`, `kk`, `kaa`, `ky`, `tg` (+ `en`; `uz-Cyrl` when the audience is older or official).

| Language | Code | Script | Android `values-...` | iOS / web |
|---|---|---|---|---|
| Russian | `ru` | Cyrillic | `values-ru` | `ru` |
| Uzbek (Latin) | `uz-Latn-UZ` | Latin | `values-b+uz+Latn` | `uz-Latn` |
| Uzbek (Cyrillic) | `uz-Cyrl-UZ` | Cyrillic | `values-b+uz+Cyrl` | `uz-Cyrl` |
| Kazakh | `kk-KZ` | Cyrillic | `values-kk` | `kk` |
| Karakalpak | `kaa` | Latin | `values-b+kaa` | `kaa` |
| Kyrgyz | `ky-KG` | Cyrillic | `values-ky` | `ky` |
| Tajik | `tg-TJ` | Cyrillic | `values-tg` | `tg` |

Karakalpak has limited OS support: set an explicit fallback (`uz-Latn`, then `ru`). Karakalpak strings need a native reviewer whenever one is available.

## 2. Words: glossary first, then copy rules

- Take standard terms from `glossary/ui-terms.csv` at the repository root. Rows with `needs-native-review` are drafts: use them and tell the user.
- Write as a native speaker would say it. Never translate Russian constructions word by word.
- Full copy rules with ready RU/UZ errors and empty states: [references/ux-copy.md](references/ux-copy.md). The short version:
  - CTA = verb + object, sentence case. The verb stays the same through the flow: button "Опубликовать" produces toast "Опубликовано".
  - Error = what happened + what to do. No apology, no blame, no "Oops".
  - Empty state = one sentence about what belongs here + one action.
  - Banned: OK, Submit, Proceed, Click here, "Learn more" as the only CTA, marketing adjectives inside product UI.

## 3. Never build sentences by concatenation

Turkic languages (uz, kaa, kk, ky) attach suffixes, and vowel harmony (kk, ky, kaa) changes them. `"Level " + n + " complete"` cannot be translated. Use whole sentences with placeholders: `level_complete = "{n}-daraja tugadi"`.

## 4. Plurals and counting

After a number, nouns stay **singular** in all five languages: uz *5 ta oʻyin* (not *oʻyinlar*), kk *5 ойын*, ky *5 оюн*, tg *5 бозӣ*. Still use the platform plural API (ICU / `plurals.xml` / ARB) with the categories CLDR defines for each locale. Russian keeps its own one/few/many forms.

## 5. Formality

Formal by default: ru **Вы**, uz/kaa **siz**, kk **Сіз**, ky **Сиз**, tg **Шумо**. Casual *sen* / *сен* / *ту* only when the brand voice asks for it.

## 6. Numbers, dates, money, phone

| | Format |
|---|---|
| Date / time | `04.11.2026`, 24h `14:30`, week starts Monday |
| Thousands / decimal | space (non-breaking) / comma: `12 500,50` |
| Uzbek sum (UZS) | **no decimals**: `1 250 000 сум` (ru), `1 250 000 soʻm` (uz) |
| USD | `$1,250` |
| Tenge / som / somoni | `12 500 ₸`, `12 500 сом`, `12 500 сомонӣ` (currency after the number) |
| Phone (UZ) | `+998 90 123 45 67` |

Use the platform formatter (`Intl`, `NumberFormat`, `NSNumberFormatter`) with the locale, then check the output against this table.

## 7. Fonts: render this before release

Many display and game fonts cover only basic Cyrillic and show empty boxes. Render in every font you ship:

```
uz: Oʻ oʻ Gʻ gʻ ʼ  Ў ў Ғ ғ Қ қ Ҳ ҳ
kaa: Á á Ǵ ǵ Í ı Ń ń Ó ó Ú ú
kk: Ә ә Ғ ғ Қ қ Ң ң Ө ө Ұ ұ Ү ү Һ һ І і
ky: Ң ң Ө ө Ү ү
tg: Ғ ғ Ӣ ӣ Қ қ Ӯ ӯ Ҳ ҳ Ҷ ҷ
```

## 8. Length

Uzbek runs 15 to 25 % longer than Russian; Kazakh and Kyrgyz agglutination makes some labels longer still (*Жөндөөлөр*). Reserve width in buttons, tabs and table headers, allow two lines in titles, and **test the longest string of all languages in every element**, not only the RU build.

## 9. Done means checked

Do not say "localized" or "done" until every item passes. Report each as pass / fail (what) / not checked (why).

- [ ] No hardcoded user-facing strings in changed components.
- [ ] No UI logic depends on translated text.
- [ ] One apostrophe convention in the whole project, matching its existing strings.
- [ ] `uz-Cyrl` generated from `uz-Latn` with the script, not translated separately.
- [ ] No concatenated sentences; placeholders everywhere.
- [ ] Every locale loads in a test; no swallowed errors.
- [ ] Fonts render the test string.
- [ ] Every screen checked in the longest language, with 100 % crops of buttons and labels: no clipping, no overflow, nothing touching an edge.
- [ ] Unreviewed draft strings listed for the user.

Per-language details (alphabet, script situation, common mistakes): [references/languages.md](references/languages.md).
