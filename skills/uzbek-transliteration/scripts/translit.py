#!/usr/bin/env python3
"""Uzbek Latin <-> Cyrillic transliteration (dependency-free).

Follows the 1995 Uzbek Latin alphabet:
  oʻ, gʻ use U+02BB (ʻ); the tutuq belgisi uses U+02BC (ʼ).

Usage:
  translit.py --to cyrl "Oʻzbekiston"      -> Ўзбекистон
  translit.py --to latn "Ўзбекистон"       -> Oʻzbekiston
  translit.py --to cyrl < input.txt        (reads stdin when no text given)
  translit.py --normalize "o'yin ma'no"    -> oʻyin maʼno
  translit.py --to latn --apostrophe ascii "Ўйин"   -> O'yin

Apostrophe style is the project's decision, not ours. Some projects use the
correct modifier letters (ʻ ʼ), others keep a plain ASCII apostrophe (U+0027)
on purpose. Check the project's existing strings and pass --apostrophe.

Known limitation: Latin "ts" is ambiguous (native "t+s" vs. loanword "ц").
It is converted to "тс"; fix loanwords like "militsiya" -> "милиция" by hand.
"""

from __future__ import annotations

import argparse
import sys

OKINA = "ʻ"  # ʻ  used in oʻ, gʻ
TUTUQ = "ʼ"  # ʼ  tutuq belgisi (glottal stop / separator)
APOSTROPHE_VARIANTS = "'`‘’ʻʼ´"

LATIN_VOWELS = set("aeiouAEIOU")
CYRILLIC_VOWELS = set("аеёиоуэюяўыАЕЁИОУЭЮЯЎЫ")

# --- Latin -> Cyrillic ------------------------------------------------------

_LAT_SINGLE = {
    "a": "а", "b": "б", "d": "д", "f": "ф", "g": "г", "h": "ҳ", "i": "и",
    "j": "ж", "k": "к", "l": "л", "m": "м", "n": "н", "o": "о", "p": "п",
    "q": "қ", "r": "р", "s": "с", "t": "т", "u": "у", "v": "в", "x": "х",
    "y": "й", "z": "з", "c": "с", "w": "в",
}


def normalize_latin(text: str) -> str:
    """Replace look-alike apostrophes with the correct Uzbek characters."""
    out = []
    for i, ch in enumerate(text):
        # Already-correct ʻ / ʼ are kept; only look-alikes are guessed.
        if ch in APOSTROPHE_VARIANTS and ch not in (OKINA, TUTUQ):
            prev = text[i - 1] if i > 0 else ""
            nxt = text[i + 1] if i + 1 < len(text) else ""
            if prev and prev in "oOgG":
                out.append(OKINA)  # o' g' -> oʻ gʻ
                continue
            if prev.isalpha() and nxt.isalpha():
                out.append(TUTUQ)  # ma'no -> maʼno
                continue
        out.append(ch)
    return "".join(out)


def to_ascii_apostrophes(text: str) -> str:
    """For projects whose convention is a plain apostrophe (U+0027)."""
    return text.replace(OKINA, "'").replace(TUTUQ, "'")


def _case(src: str, cyr: str) -> str:
    return cyr.upper() if src[:1].isupper() else cyr


def to_cyrillic(text: str) -> str:
    text = normalize_latin(text)
    out: list[str] = []
    i, n = 0, len(text)
    while i < n:
        ch = text[i]
        lo = ch.lower()
        nxt = text[i + 1] if i + 1 < n else ""
        nxt2 = text[i + 2] if i + 2 < n else ""
        prev = text[i - 1] if i > 0 else ""

        if ch == TUTUQ:
            out.append("ъ")
            i += 1
            continue
        if lo in "og" and nxt == OKINA:
            out.append(_case(ch, "ў" if lo == "o" else "ғ"))
            i += 2
            continue
        if lo == "s" and nxt.lower() == "h":
            out.append(_case(ch, "ш"))
            i += 2
            continue
        if lo == "c" and nxt.lower() == "h":
            out.append(_case(ch, "ч"))
            i += 2
            continue
        if lo == "y" and nxt and nxt.lower() in "oua" and nxt2 != OKINA:
            out.append(_case(ch, {"o": "ё", "u": "ю", "a": "я"}[nxt.lower()]))
            i += 2
            continue
        if lo == "y" and nxt.lower() == "e":
            out.append(_case(ch, "е"))
            i += 2
            continue
        if lo == "e":
            word_start = not prev.isalpha()
            after_vowel = prev in LATIN_VOWELS
            out.append(_case(ch, "э" if (word_start or after_vowel) else "е"))
            i += 1
            continue
        if lo in _LAT_SINGLE:
            out.append(_case(ch, _LAT_SINGLE[lo]))
            i += 1
            continue
        out.append(ch)
        i += 1
    return "".join(out)


# --- Cyrillic -> Latin ------------------------------------------------------

_CYR_SINGLE = {
    "а": "a", "б": "b", "в": "v", "г": "g", "д": "d", "ж": "j", "з": "z",
    "и": "i", "й": "y", "к": "k", "л": "l", "м": "m", "н": "n", "о": "o",
    "п": "p", "р": "r", "с": "s", "т": "t", "у": "u", "ф": "f", "х": "x",
    "ҳ": "h", "қ": "q", "э": "e", "ы": "i", "ь": "",
    "ў": "o" + OKINA, "ғ": "g" + OKINA, "ш": "sh", "щ": "sh", "ч": "ch",
    "ё": "yo", "ю": "yu", "я": "ya", "ъ": TUTUQ,
}


def _case_multi(src: str, lat: str, neighbor_upper: bool) -> str:
    if not src.isupper() or not lat:
        return lat
    if len(lat) == 1:
        return lat.upper()
    # Digraph: "SH" inside an all-caps word, "Sh" otherwise.
    return lat.upper() if neighbor_upper else lat[0].upper() + lat[1:]


def to_latin(text: str) -> str:
    out: list[str] = []
    n = len(text)
    for i, ch in enumerate(text):
        lo = ch.lower()
        prev = text[i - 1] if i > 0 else ""
        nxt = text[i + 1] if i + 1 < n else ""
        neighbor_upper = (nxt.isalpha() and nxt.isupper()) or (prev.isalpha() and prev.isupper())

        if lo == "е":
            initial = not prev.isalpha() or prev in CYRILLIC_VOWELS or prev.lower() in "ъь"
            lat = "ye" if initial else "e"
        elif lo == "ц":
            after_vowel = prev in CYRILLIC_VOWELS
            lat = "ts" if after_vowel else "s"
        elif lo in _CYR_SINGLE:
            lat = _CYR_SINGLE[lo]
        else:
            out.append(ch)
            continue
        out.append(_case_multi(ch, lat, neighbor_upper))
    return "".join(out)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Uzbek Latin <-> Cyrillic transliteration")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--to", choices=["cyrl", "latn"], help="target script")
    group.add_argument("--normalize", action="store_true", help="only fix apostrophes in Latin text")
    parser.add_argument(
        "--apostrophe",
        choices=["modifier", "ascii"],
        default="modifier",
        help="apostrophe style of Latin output: modifier (ʻ ʼ, default) or ascii (') - follow the project",
    )
    parser.add_argument("text", nargs="*", help="text to convert (default: stdin)")
    args = parser.parse_args(argv)

    text = " ".join(args.text) if args.text else sys.stdin.read()
    if args.normalize:
        result = normalize_latin(text)
    elif args.to == "cyrl":
        result = to_cyrillic(text)
    else:
        result = to_latin(text)
    if args.apostrophe == "ascii" and (args.normalize or args.to == "latn"):
        result = to_ascii_apostrophes(result)
    sys.stdout.write(result if result.endswith("\n") or not args.text else result + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
