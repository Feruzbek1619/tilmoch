#!/usr/bin/env python3
"""Validate glossary/ui-terms.csv. Exit code 1 on any problem (used by CI).

The glossary is canonical data, so it always stores the correct modifier
letters (ʻ ʼ). Projects that use a plain apostrophe convert on export with
translit.py --apostrophe ascii.
"""

from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "skills" / "uzbek-transliteration" / "scripts"))
from translit import to_cyrillic  # noqa: E402

GLOSSARY = ROOT / "glossary" / "ui-terms.csv"
COLUMNS = ["key", "en", "ru", "uz_latn", "uz_cyrl", "kaa", "kk", "ky", "tg", "status", "notes"]
STATUSES = {"needs-native-review", "reviewed"}
BAD_APOSTROPHES = "'`‘’´"
KEY_RE = re.compile(r"^[a-z][a-z0-9_]*$")
# Keys become identifiers in Android R.string, Flutter gen-l10n and Swift code.
RESERVED = set("""
abstract as assert async await boolean break byte case catch char class const continue default
deferred do double dynamic else enum export extends extension external factory false final finally
float for fun func get goto if implements import in init inout int interface internal is late let
library long mixin native new null object operator package part private protected protocol public
repeat required rethrow return self set short static strictfp struct subscript super switch
synchronized this throw throws transient true try typealias typedef val var void volatile when
where while with yield
""".split())


def validate(path: Path = GLOSSARY) -> list[str]:
    errors: list[str] = []
    with path.open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != COLUMNS:
            return [f"header must be: {','.join(COLUMNS)}"]
        seen: set[str] = set()
        for line, row in enumerate(reader, start=2):
            key = row["key"]
            where = f"line {line} ({key or 'no key'})"
            if not KEY_RE.match(key or ""):
                errors.append(f"{where}: key must be snake_case")
            if key in RESERVED:
                errors.append(f"{where}: '{key}' is a reserved word in Java/Kotlin/Dart/Swift; Android and Flutter builds fail")
            if key in seen:
                errors.append(f"{where}: duplicate key")
            seen.add(key)
            for col in ("en", "uz_latn", "status"):
                if not (row[col] or "").strip():
                    errors.append(f"{where}: '{col}' is empty")
            if row["status"] not in STATUSES:
                errors.append(f"{where}: status must be one of {sorted(STATUSES)}")
            for col in COLUMNS:
                value = row[col] or ""
                if value != value.strip():
                    errors.append(f"{where}: '{col}' has leading/trailing spaces")
            if any(c in (row["uz_latn"] or "") for c in BAD_APOSTROPHES):
                errors.append(f"{where}: uz_latn uses a plain apostrophe; use ʻ (U+02BB) or ʼ (U+02BC)")
            if row["uz_cyrl"] and row["uz_latn"]:
                expected = to_cyrillic(row["uz_latn"])
                if row["uz_cyrl"] != expected:
                    errors.append(f"{where}: uz_cyrl is '{row['uz_cyrl']}', transliteration gives '{expected}'")
    return errors


def main() -> int:
    errors = validate()
    for e in errors:
        print(f"ERROR: {e}")
    if errors:
        print(f"\n{len(errors)} problem(s) in {GLOSSARY.relative_to(ROOT)}")
        return 1
    print(f"OK: {GLOSSARY.relative_to(ROOT)} is valid")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
