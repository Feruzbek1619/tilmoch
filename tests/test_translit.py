import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "skills" / "uzbek-transliteration" / "scripts"))
from translit import normalize_latin, to_ascii_apostrophes, to_cyrillic, to_latin  # noqa: E402

# (latin, cyrillic) pairs that must round-trip in both directions
ROUND_TRIP = [
    ("Oʻzbekiston", "Ўзбекистон"),
    ("gʻalaba", "ғалаба"),
    ("shahar", "шаҳар"),
    ("choy", "чой"),
    ("yer", "ер"),
    ("ekran", "экран"),
    ("maʼno", "маъно"),
    ("Toshkent", "Тошкент"),
    ("qahramon", "қаҳрамон"),
    ("Yangi oʻyin", "Янги ўйин"),
    ("Yoʻq", "Йўқ"),
    ("poyezd", "поезд"),
    ("poet", "поэт"),
    ("yoz", "ёз"),
    ("Yuklanmoqda…", "Юкланмоқда…"),
    ("OʻZBEKISTON", "ЎЗБЕКИСТОН"),
    ("SHAHAR", "ШАҲАР"),
    ("Shahar", "Шаҳар"),
]


class TestTranslit(unittest.TestCase):
    def test_latin_to_cyrillic(self):
        for lat, cyr in ROUND_TRIP:
            with self.subTest(lat=lat):
                self.assertEqual(to_cyrillic(lat), cyr)

    def test_cyrillic_to_latin(self):
        for lat, cyr in ROUND_TRIP:
            with self.subTest(cyr=cyr):
                self.assertEqual(to_latin(cyr), lat)

    def test_tse_rules(self):
        self.assertEqual(to_latin("концерт"), "konsert")
        self.assertEqual(to_latin("милиция"), "militsiya")

    def test_hard_sign_before_e(self):
        self.assertEqual(to_latin("съезд"), "sʼyezd")

    def test_normalize_apostrophes(self):
        self.assertEqual(normalize_latin("o'yin ma'no tog`"), "oʻyin maʼno togʻ")
        self.assertEqual(normalize_latin("O’zbekiston"), "Oʻzbekiston")

    def test_normalize_keeps_correct_characters(self):
        self.assertEqual(normalize_latin("moʼjiza"), "moʼjiza")

    def test_edges(self):
        self.assertEqual(to_cyrillic("toy"), "той")       # y at end of text
        self.assertEqual(normalize_latin("'salom'"), "'salom'")  # quotes stay quotes
        self.assertEqual(to_cyrillic(""), "")

    def test_ascii_apostrophe_projects(self):
        # Some projects keep U+0027 on purpose; both directions must work with it.
        self.assertEqual(to_ascii_apostrophes(to_latin("Ўзбекистон маъноси")), "O'zbekiston ma'nosi")
        self.assertEqual(to_cyrillic("O'zbekiston ma'nosi"), "Ўзбекистон маъноси")

    def test_non_letters_untouched(self):
        self.assertEqual(to_cyrillic("Level 5: 100%"), "Левел 5: 100%")
        self.assertEqual(to_latin("123 - OK"), "123 - OK")


if __name__ == "__main__":
    unittest.main()
