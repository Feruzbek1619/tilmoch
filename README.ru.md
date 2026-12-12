<div align="center">

# Tilmoch

**Переводчик для вашего ИИ-агента в Центральной Азии.**
Скиллы, которые учат Claude Code, Codex, Cursor и других агентов правильно локализовать приложения, игры и сайты
на узбекский, каракалпакский, казахский, кыргызский и таджикский.

*Tilmoch* - по-узбекски «переводчик».

[English](README.md) · [Русский](README.ru.md) · [Oʻzbekcha](README.uz.md)

</div>

## Зачем

ИИ-агенты переводят на языки Центральной Азии так, будто это «русский с другими словами»:

| Без Tilmoch | С Tilmoch |
|---|---|
| `O'zbekiston`, `O`zbekiston` и `Oʻzbekiston` вперемешку в одном приложении | Один стиль апострофа на проект, переводит скрипт |
| `5 ta oʻyinlar` | `5 ta oʻyin` - после числа существительное в единственном числе |
| `"Level " + n + " complete"` | `"{n}-daraja tugadi"` - целые фразы, без склейки |
| Узбекская кириллица переведена отдельно и расходится с латиницей | Генерируется из латиницы проверенным скриптом |
| Шрифт игры показывает empty boxes вместо `ә ұ і ҷ ӯ` | Тестовая строка шрифта проверяется до релиза |

## Установка

**Claude Code**

```text
/plugin marketplace add Feruzbek1619/tilmoch
/plugin install tilmoch@tilmoch
```

**Другие агенты** (Codex, Cursor, Gemini CLI…): склонируйте репозиторий и укажите агенту на [`AGENTS.md`](AGENTS.md).

## Что внутри

- [`uzbek-transliteration`](skills/uzbek-transliteration/SKILL.md) - латиница <-> кириллица и исправление апострофов, скрипт с тестами.
- [`central-asian-localization`](skills/central-asian-localization/SKILL.md) - коды локалей для Android/iOS/web, множественное число, вежливость, числа, даты, валюта, шрифты, длина строк.
- [`localization-review`](skills/localization-review/SKILL.md) - вторая пара глаз перед словом «готово»: проверка файлов перевода (.arb, JSON, strings.xml, .strings, .po) на пропущенные ключи, потерянные `{n}`, латинские буквы внутри кириллических слов, смешанные апострофы, эмодзи и тире.
- Экспорт словаря в Flutter `.arb`, JSON (Nuxt, i18next), Android и iOS одной командой.
- [`glossary/ui-terms.csv`](glossary/ui-terms.csv) - общий словарь терминов интерфейса для приложений и игр.

Оба скилла также ссылаются на [`studio-rules.md`](skills/central-asian-localization/references/studio-rules.md): 18 замечаний, которые владельцу студии приходилось повторять при выпуске настоящих продуктов (минимальный набор языков, убрать язык везде, поля стора для каждого языка, поиск после смены языков), и сколько раз каждое звучало.

## Помочь проекту - код не нужен

Словарь - черновик, сделанный ИИ. **Носители языка делают его настоящим.** Проверить десять строк - идеальный первый pull request. Подробнее: [CONTRIBUTING.md](CONTRIBUTING.md).

## Автор

Создатель и мейнтейнер - **Feruzbek Otaqulov** ([@Feruzbek1619](https://github.com/Feruzbek1619)), студия Dasta Creative (Узбекистан): мобильные игры и сайты для Центральной Азии.

## Лицензия

[MIT](LICENSE) © Feruzbek Otaqulov (Dasta Creative) и участники
