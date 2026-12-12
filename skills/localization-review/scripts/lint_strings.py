#!/usr/bin/env python3
"""Lint translation files for Central Asian locales (dependency-free).

Reads: Flutter .arb, JSON (i18next / vue-i18n / Nuxt, nested or flat),
Android strings.xml, iOS .strings, gettext .po (Django).
Locale is detected from the file or folder name: app_uz.arb, uz.json,
values-b+uz+Latn/strings.xml, kk.lproj/Localizable.strings, locale/ky/LC_MESSAGES/django.po.

Usage:
  lint_strings.py lib/l10n/                 # every supported file under the folder
  lint_strings.py --reference ru assets/i18n/
  lint_strings.py --apostrophe ascii lib/l10n/   # project keeps plain ' in Uzbek

Exit code: 1 if any ERROR, else 0. Output: path:key: LEVEL code message
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path

OKINA, TUTUQ = "ʻ", "ʼ"
EXTENSIONS = {".arb", ".json", ".xml", ".strings", ".po"}

DASHES_ARROWS = re.compile("[\u2013\u2014\u2190-\u21ff\u27f5-\u27ff]")
EMOJI = re.compile("[\U0001f300-\U0001faff\u2600-\u27bf\u2b50\u2b55]")
PLACEHOLDER = re.compile(r"\{\{\s*\w+\s*\}\}|\{\w+\}|%(\d+\$)?[sdif@]|%\(\w+\)s")
CYRILLIC = re.compile("[Ѐ-ӿ]")
LATIN = re.compile("[A-Za-z]")
MIXED_WORD = re.compile("[\\wʻʼ']+")
BANNED_WHOLE = {"ok", "submit", "proceed", "click here"}
CYRILLIC_LOCALES = {"ru", "kk", "ky", "tg", "uz-cyrl"}
UZ_LATIN_LOCALES = {"uz", "uz-latn"}

# ---------------------------------------------------------------- locale detection

LOCALE_RE = re.compile(
    r"(?:^|[_\-./+])(ru|en|uz|kk|kaa|ky|tg)(?:[_\-+](latn|cyrl|uz|kz|kg|tj))?(?=$|[_\-./+])",
    re.IGNORECASE,
)


def detect_locale(path: Path) -> str | None:
    """Best guess from the file name first, then from parent folders."""
    candidates = [path.stem] + [p.name for p in path.parents][:4]
    for name in candidates:
        name = name.replace("values-b+", "").replace("values-", "").replace(".lproj", "")
        m = LOCALE_RE.search("_" + name + "_")
        if m:
            lang = m.group(1).lower()
            script = (m.group(2) or "").lower()
            if lang == "uz" and script == "cyrl":
                return "uz-cyrl"
            return lang
    return None


# ---------------------------------------------------------------- parsers


def _flatten(obj, prefix=""):
    for k, v in obj.items():
        key = f"{prefix}.{k}" if prefix else k
        if isinstance(v, dict):
            yield from _flatten(v, key)
        elif isinstance(v, str):
            yield key, v


def parse(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    suffix = path.suffix.lower()
    if suffix in (".arb", ".json"):
        data = json.loads(text)
        return {k: v for k, v in _flatten(data) if not k.split(".")[-1].startswith("@")}
    if suffix == ".xml":
        root = ET.fromstring(text)
        out = {}
        for el in root.iter("string"):
            out[el.get("name", "")] = "".join(el.itertext()).replace("\\'", "'").replace('\\"', '"')
        for el in root.iter("plurals"):
            for item in el.iter("item"):
                out[f"{el.get('name')}.{item.get('quantity')}"] = "".join(item.itertext()).replace("\\'", "'")
        return out
    if suffix == ".strings":
        pairs = re.findall(r'"((?:[^"\\]|\\.)*)"\s*=\s*"((?:[^"\\]|\\.)*)"\s*;', text)
        return {k: v.replace('\\"', '"').replace("\\n", "\n") for k, v in pairs}
    if suffix == ".po":
        out, msgid, msgstr, mode = {}, [], [], None
        for line in text.splitlines() + [""]:
            line = line.strip()
            if line.startswith("msgid "):
                if msgid and "".join(msgid):
                    out["".join(msgid)] = "".join(msgstr)
                msgid, msgstr, mode = [line[6:].strip('"')], [], "id"
            elif line.startswith("msgstr "):
                msgstr, mode = [line[7:].strip('"')], "str"
            elif line.startswith('"') and mode:
                (msgid if mode == "id" else msgstr).append(line.strip('"'))
            elif not line and msgid and "".join(msgid):
                out["".join(msgid)] = "".join(msgstr)
                msgid, msgstr, mode = [], [], None
        return out
    return {}


# ---------------------------------------------------------------- checks


class Report:
    def __init__(self):
        self.items: list[tuple[str, str, str, str, str]] = []

    def add(self, path, key, level, code, msg):
        self.items.append((str(path), key, level, code, msg))

    @property
    def errors(self):
        return sum(1 for i in self.items if i[2] == "ERROR")


def check_values(path: Path, locale: str | None, strings: dict[str, str], rep: Report, apostrophe: str):
    for key, value in strings.items():
        if not value.strip():
            rep.add(path, key, "ERROR", "empty", "empty translation")
            continue
        if DASHES_ARROWS.search(value):
            rep.add(path, key, "ERROR", "dash-arrow", "em/en dash or Unicode arrow; use a hyphen or a comma")
        if EMOJI.search(value):
            rep.add(path, key, "ERROR", "emoji", "emoji in UI copy")
        if value.strip().lower() in BANNED_WHOLE:
            rep.add(path, key, "WARN", "banned-cta", f"'{value.strip()}' says nothing; use verb + object")
        if value != value.strip() and not value.strip().endswith(":"):
            rep.add(path, key, "WARN", "fragment", "leading/trailing space: looks like a concatenated sentence piece")
        if locale in UZ_LATIN_LOCALES and CYRILLIC.search(value):
            rep.add(path, key, "ERROR", "script", "Cyrillic letter in a Latin-script locale")
        if locale in CYRILLIC_LOCALES:
            for word in MIXED_WORD.findall(value):
                if CYRILLIC.search(word) and LATIN.search(word):
                    rep.add(path, key, "ERROR", "homoglyph", f"word mixes Latin and Cyrillic letters: '{word}'")
                    break
        if locale in UZ_LATIN_LOCALES:
            if re.search("[`‘’´]", value):
                rep.add(path, key, "ERROR", "apostrophe", "look-alike apostrophe (` ‘ ’ ´); run translit.py --normalize")
            has_ascii = bool(re.search(r"[a-zA-Z]'[a-zA-Z]", value))
            has_mod = OKINA in value or TUTUQ in value
            if apostrophe == "modifier" and has_ascii:
                rep.add(path, key, "ERROR", "apostrophe", "plain ' but the project uses ʻ ʼ")
            if apostrophe == "ascii" and has_mod:
                rep.add(path, key, "ERROR", "apostrophe", "ʻ ʼ but the project uses plain '")


def detect_apostrophe(all_uz_values: list[str]) -> str:
    ascii_n = sum(len(re.findall(r"[a-zA-Z]'[a-zA-Z]", v)) for v in all_uz_values)
    mod_n = sum(v.count(OKINA) + v.count(TUTUQ) for v in all_uz_values)
    return "ascii" if ascii_n > mod_n else "modifier"


def check_cross_locale(files: dict[str, tuple[Path, dict[str, str]]], reference: str | None, rep: Report):
    if len(files) < 2:
        return
    ref = reference if reference in files else max(files, key=lambda loc: len(files[loc][1]))
    ref_path, ref_strings = files[ref]
    for loc, (path, strings) in files.items():
        if loc == ref:
            continue
        for key in ref_strings.keys() - strings.keys():
            rep.add(path, key, "ERROR", "missing", f"key exists in '{ref}' but not here")
        for key in strings.keys() & ref_strings.keys():
            a = sorted(m.group(0) for m in PLACEHOLDER.finditer(ref_strings[key]))
            b = sorted(m.group(0) for m in PLACEHOLDER.finditer(strings[key]))
            if a != b:
                rep.add(path, key, "ERROR", "placeholder", f"placeholders {b} differ from '{ref}' {a}")


def lint(paths: list[Path], reference: str | None = None, apostrophe: str = "auto") -> Report:
    rep = Report()
    files: list[Path] = []
    for p in paths:
        if p.is_dir():
            files += [f for f in sorted(p.rglob("*")) if f.suffix.lower() in EXTENSIONS and f.is_file()]
        elif p.is_file():
            files.append(p)
    groups: dict[str, dict[str, tuple[Path, dict[str, str]]]] = defaultdict(dict)
    parsed = []
    for f in files:
        try:
            strings = parse(f)
        except (json.JSONDecodeError, ET.ParseError, UnicodeDecodeError) as exc:
            rep.add(f, "-", "ERROR", "parse", f"cannot read file: {exc}")
            continue
        if not strings:
            continue
        loc = detect_locale(f)
        parsed.append((f, loc, strings))
        group = f"{f.parent.parent if f.suffix.lower() in ('.xml', '.strings', '.po') else f.parent}|{f.suffix.lower()}"
        if loc:
            groups[group][loc] = (f, strings)
    if apostrophe == "auto":
        uz_values = [v for _, loc, s in parsed if loc in UZ_LATIN_LOCALES for v in s.values()]
        apostrophe = detect_apostrophe(uz_values)
    for f, loc, strings in parsed:
        check_values(f, loc, strings, rep, apostrophe)
    for group in groups.values():
        check_cross_locale(group, reference, rep)
    return rep


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Lint translation files for Central Asian locales")
    parser.add_argument("paths", nargs="+", type=Path)
    parser.add_argument("--reference", help="locale whose keys are the source of truth (default: the largest file)")
    parser.add_argument("--apostrophe", choices=["auto", "modifier", "ascii"], default="auto",
                        help="Uzbek apostrophe convention of the project (default: detect from the files)")
    args = parser.parse_args(argv)
    rep = lint(args.paths, args.reference, args.apostrophe)
    for path, key, level, code, msg in rep.items:
        print(f"{path}:{key}: {level} {code} {msg}")
    warns = len(rep.items) - rep.errors
    print(f"\n{rep.errors} error(s), {warns} warning(s)")
    return 1 if rep.errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
