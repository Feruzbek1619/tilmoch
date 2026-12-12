# Studio rules from real shipping

Localization corrections a studio owner had to give agents again and again while shipping games, apps and sites for Central Asia and beyond. "Seen" is how often each came up across about 5000 messages. Where a rule here and the skill text disagree, the stricter one wins.

## Scope and languages (`central-asian-localization`)

- The minimum shippable set is Russian, English and Uzbek, with a language switch in every game and app. Kazakh, Karakalpak, Kyrgyz, Tajik and European languages come in a second wave for products with content. *Seen: 15.*
- When the owner removes a language ("no Russian version here"), remove it everywhere: interface, banners, settings, store assets, not only the default strings file. *Seen: 5.*
- When content arrives in two languages, translate it into every other shipped language in the same task, not later. *Seen: 6.*
- Localize for the real audience. A product meant for the world needs content that works in the CIS and Europe, not only local words and dishes. *Seen: 4.*
- Pick the regional variant per market (for example Latin American Spanish, not Spain Spanish) and ask when the market is not stated. *Seen: 2.*
- Choose the starting language by the visitor's location or browser language, and always keep a manual switch. *Seen: 3.*
- Country pages use real photos of that country. A country picker lists about 50 relevant countries, is searchable, and puts neighbours first. *Seen: 6.*

## Words and tone (`central-asian-localization`)

- Translations read as if a native speaker wrote them. Entertainment content is playful and positive, never robotic. *Seen: 9.*
- Texts the owner translated also get a native proofread. In Uzbek UI, prefer the short everyday word over a long compound. *Seen: 4.*
- Personal names appear in each language in that language's own script and spelling, as the owner gave them. *Seen: 2.*
- Follow the project's own i18n spec: dot-notation keys grouped by page or feature, new keys in the source locale only unless told "all", every hardcoded string replaced by a key. When the project's i18n has no placeholders, write whole-sentence variants; never concatenate. *Seen: 4.*
- Offer an in-app text size control (for example 1x, 1.5x, 2x) in dashboards and content apps, and keep one font family set across all screens. *Seen: 3.*

## Stores, links and search (`central-asian-localization`)

- Store listings, screenshots and video metadata use the platform's own per-language fields. Never stuff many languages into one description. *Seen: 14.*
- Link preview banners are language-neutral: one image with the logo, no per-language wording. *Seen: 3.*

## Review (`localization-review`)

- After translating, scan every page and card for leftover English and for labels cut to a fragment, in every language, not only the new strings. *Seen: 7.*
- A full audit walks through each language for every user role (customer, seller, admin), every page and every button. *Seen: 5.*
- Privacy policy and terms exist in every shipped language and are proofread by a native speaker before submission. *Seen: 3.*
- After adding languages to a website, check search impressions: one site lost almost all of them after a language change. Verify per-language URLs, hreflang, canonical tags, and unique titles and descriptions per page. *Seen: 3.*
