# UX copy for Russian and Uzbek

Words are interface. Same discipline as spacing. RU and UZ lines below are used in shipped products; other languages come from `glossary/ui-terms.csv`.

## Rules (all languages)

1. Name things by user intent, not system architecture. "Уведомления", not "Webhook config".
2. CTA = verb + object, sentence case. The verb stays the same through the flow: "Опубликовать" -> "Опубликовано".
3. Errors: what happened + what to do. No apology, no blame, no "Oops".
4. Empty states: one sentence of what belongs here + one action.
5. One job per text element. No marketing adjectives inside product UI.
6. Numbers, dates, currency in the locale format (see SKILL.md section 6).
7. No em dashes. Regular hyphen or a comma.
8. No emoji in product UI copy.

## Banned words and patterns

Seamless, unlock, elevate, empower, supercharge, next-level, revolutionary, "В современном мире", "Давайте погрузимся", "Это не просто ..., это ...", "Во-первых, во-вторых", OK, Submit, Proceed, Click here, Learn more (as the only CTA).

## Error patterns

| Situation | RU | UZ |
|---|---|---|
| Network | Нет соединения. Проверьте интернет и повторите. | Aloqa yoʻq. Internetni tekshirib, qayta urinib koʻring. |
| Validation | Введите номер в формате +998 90 123 45 67 | Raqamni +998 90 123 45 67 koʻrinishida kiriting |
| Not found | Проект не найден. Возможно, его удалили. | Loyiha topilmadi. Ehtimol, u oʻchirilgan. |
| Payment failed | Оплата не прошла. Проверьте карту и повторите. | Toʻlov amalga oshmadi. Kartani tekshirib, qayta urinib koʻring. |
| Permission | У вас нет доступа к этому разделу. Запросите доступ у администратора. | Bu boʻlimga kirish huquqingiz yoʻq. Administratordan ruxsat soʻrang. |

## Empty state patterns

| Context | RU | UZ |
|---|---|---|
| First use | Здесь появятся ваши проекты. [Создать проект] | Bu yerda loyihalaringiz paydo boʻladi. [Loyiha yaratish] |
| Filtered zero | По запросу «X» ничего не найдено. [Сбросить фильтры] | «X» boʻyicha hech narsa topilmadi. [Filtrlarni tozalash] |
| No notifications | Новых уведомлений нет. | Yangi bildirishnomalar yoʻq. |

## HTTP errors in UI

| Code | Behavior | RU toast |
|---|---|---|
| 400 | inline field errors, no toast | - |
| 401 | refresh token, retry once | - |
| 403 | toast | Нет доступа |
| 500 | toast | Ошибка сервера. Повторите позже. |

## Games

- Pause in a level has only Continue / Restart / Menu (Продолжить / Заново / Меню). Settings (sound, vibration, reduce motion, language) live behind a gear on the home screen.
- Card titles up to 22 characters, explanation up to 70. Use the player's name, not "he/she" or "partner".
- Language choice is one row that opens a searchable sheet, not a long row of flags.
