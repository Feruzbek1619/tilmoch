# Language notes

> Contributors: correct anything here with a PR - native-speaker knowledge beats this file.

## Uzbek - `uz`

- **Family:** Turkic (Karluk). Little vowel harmony, so suffixes mostly don't change.
- **Script:** Latin is official (1995 alphabet, 29 letters + ʼ). Cyrillic is still common among older readers, in some media and documents. For a wide audience ship both.
- **Special letters:** oʻ, gʻ (U+02BB), sh, ch, ng, ʼ (U+02BC). Cyrillic: ў, ғ, қ, ҳ.
- **Counting word:** *ta* after numbers - *3 ta xabar* (3 messages).
- **Common mistakes:** plain `'` instead of ʻ/ʼ; `x` vs `h` confusion (*xabar* "news" vs *hayot* "life"); translating from Russian instead of from meaning.

## Karakalpak - `kaa`

- **Family:** Turkic (Kipchak), close to Kazakh. Vowel harmony applies.
- **Script:** Latin (current alphabet uses á, ǵ, ı, ń, ó, ú, plus q, x, w, sh, ch). Older materials use Cyrillic.
- **Region:** Republic of Karakalpakstan (Uzbekistan). Speakers usually also read Uzbek and Russian - fallback to `uz-Latn` is acceptable.
- **Common mistakes:** dotless `ı` replaced by `i`; `ǵ`/`ń` missing in fonts; using Uzbek words instead of Karakalpak ones.

## Kazakh - `kk`

- **Family:** Turkic (Kipchak). Strong vowel harmony: suffix forms depend on the word.
- **Script:** Cyrillic is in everyday use. A transition to a Latin alphabet is planned by the government; follow the client's choice and keep strings script-independent.
- **Special letters:** ә ғ қ ң ө ұ ү һ і (42-letter Cyrillic alphabet).
- **Currency:** tenge, ₸.
- **Common mistakes:** Russian `и`/`у` used where Kazakh needs `і`/`ұ`/`ү`; fonts lacking ә, ұ, і.

## Kyrgyz - `ky`

- **Family:** Turkic (Kipchak). Vowel harmony applies (including rounding).
- **Script:** Cyrillic. Extra letters: ң ө ү.
- **Currency:** som (сом, KGS).
- **Common mistakes:** using Kazakh forms (the languages are close, but words and endings differ); missing ң/ө/ү in fonts.

## Tajik - `tg`

- **Family:** Iranian (Persian), **not Turkic**. No vowel harmony; plural suffixes -ҳо / -он; uses the izofa construction (*бозии нав* - "new game").
- **Script:** Cyrillic with ғ ӣ қ ӯ ҳ ҷ.
- **Currency:** somoni (сомонӣ, TJS).
- **Common mistakes:** ӣ/ӯ written as и/у; izofa -и dropped; treating Tajik like a Turkic language in grammar rules.

## Russian as a bridge

Many teams translate from Russian. That's fine as a source, but avoid calques: translate the **meaning** of the UI action, and check the glossary first.
