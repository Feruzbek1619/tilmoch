#!/usr/bin/env python3
"""Export the Tilmoch glossary to the format your project uses (dependency-free).

Formats:
  arb       Flutter gen-l10n      app_<lang>.arb   (keys in lowerCamelCase)
  json      i18next / vue-i18n / Nuxt i18n   <lang>.json
  android   values-<qualifier>/strings.xml   (apostrophes and quotes escaped)
  ios       <lang>.lproj/Localizable.strings

Usage:
  export_glossary.py --format arb --out lib/l10n
  export_glossary.py --format android --out app/src/main/res --langs ru,uz,kk
  export_glossary.py --format json --out locales --apostrophe ascii --prefix common

Rows marked needs-native-review are exported too; the script prints how many,
so you can tell the user which strings are still drafts.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path
from xml.sax.saxutils import escape

HERE = Path(__file__).resolve().parent
DEFAULT_GLOSSARY = HERE.parents[2] / "glossary" / "ui-terms.csv"

# language code -> (glossary column, android qualifier, ios folder)
LANGS = {
    "en": ("en", "values", "en"),
    "ru": ("ru", "values-ru", "ru"),
    "uz": ("uz_latn", "values-b+uz+Latn", "uz-Latn"),
    "uz-Cyrl": ("uz_cyrl", "values-b+uz+Cyrl", "uz-Cyrl"),
    "kk": ("kk", "values-kk", "kk"),
    "kaa": ("kaa", "values-b+kaa", "kaa"),
    "ky": ("ky", "values-ky", "ky"),
    "tg": ("tg", "values-tg", "tg"),
}


def camel(key: str) -> str:
    head, *rest = key.split("_")
    return head + "".join(p.capitalize() for p in rest)


def load(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def apply_apostrophe(text: str, lang: str, style: str) -> str:
    if style == "ascii" and lang == "uz":
        return text.replace("\u02bb", "'").replace("\u02bc", "'")
    return text


def android_escape(text: str) -> str:
    """strings.xml rules: XML entities, then backslash, apostrophe and quote escapes."""
    text = escape(text).replace("\\", "\\\\").replace("'", "\\'").replace('"', '\\"')
    if text[:1] in ("@", "?"):
        text = "\\" + text  # a leading @ or ? would be read as a resource reference
    return text


def ios_escape(text: str) -> str:
    return text.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n")


def export(rows, fmt: str, out: Path, langs: list[str], apostrophe: str, prefix: str | None) -> list[Path]:
    written: list[Path] = []
    for lang in langs:
        column, android_dir, ios_dir = LANGS[lang]
        pairs = []
        for row in rows:
            value = (row.get(column) or "").strip()
            if value:
                key = f"{prefix}_{row['key']}" if prefix else row["key"]
                pairs.append((key, apply_apostrophe(value, lang, apostrophe)))
        if fmt == "arb":
            data = {"@@locale": lang.replace("-", "_")}
            data.update({camel(k): v for k, v in pairs})
            target = out / f"app_{lang.replace('-', '_')}.arb"
            body = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
        elif fmt == "json":
            data = {prefix: {k[len(prefix) + 1:]: v for k, v in pairs}} if prefix else dict(pairs)
            target = out / f"{lang}.json"
            body = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
        elif fmt == "android":
            lines = ['<?xml version="1.0" encoding="utf-8"?>', "<resources>"]
            lines += [f'    <string name="{k}">{android_escape(v)}</string>' for k, v in pairs]
            lines.append("</resources>")
            target = out / android_dir / "strings.xml"
            body = "\n".join(lines) + "\n"
        elif fmt == "ios":
            target = out / f"{ios_dir}.lproj" / "Localizable.strings"
            body = "".join(f'"{k}" = "{ios_escape(v)}";\n' for k, v in pairs)
        else:
            raise ValueError(fmt)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(body, encoding="utf-8")
        written.append(target)
    return written


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Export the Tilmoch glossary")
    parser.add_argument("--format", required=True, choices=["arb", "json", "android", "ios"])
    parser.add_argument("--out", required=True, type=Path, help="output folder")
    parser.add_argument("--langs", default="en,ru,uz,kk,kaa,ky,tg", help=f"comma list from: {','.join(LANGS)}")
    parser.add_argument("--apostrophe", choices=["modifier", "ascii"], default="modifier",
                        help="Uzbek apostrophe style of the target project")
    parser.add_argument("--prefix", help="namespace for keys, e.g. 'common' -> common_play")
    parser.add_argument("--glossary", type=Path, default=DEFAULT_GLOSSARY)
    args = parser.parse_args(argv)

    langs = [l.strip() for l in args.langs.split(",") if l.strip()]
    unknown = [l for l in langs if l not in LANGS]
    if unknown:
        parser.error(f"unknown language(s): {', '.join(unknown)}")
    rows = load(args.glossary)
    for path in export(rows, args.format, args.out, langs, args.apostrophe, args.prefix):
        print(f"wrote {path}")
    drafts = sum(1 for r in rows if r["status"] != "reviewed")
    if drafts:
        print(f"note: {drafts} of {len(rows)} terms are not native-reviewed yet (status needs-native-review)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
