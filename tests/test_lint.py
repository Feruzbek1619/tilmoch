import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "skills" / "localization-review" / "scripts"))
from lint_strings import detect_locale, lint, parse  # noqa: E402


def codes(report):
    return sorted({(Path(p).name, key, code) for p, key, _, code, _ in report.items})


class TestLint(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, rel, text):
        path = self.dir / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path

    def test_detect_locale(self):
        cases = {
            "lib/l10n/app_uz.arb": "uz",
            "assets/i18n/kk.json": "kk",
            "res/values-b+uz+Cyrl/strings.xml": "uz-cyrl",
            "res/values-ky/strings.xml": "ky",
            "ios/tg.lproj/Localizable.strings": "tg",
            "locale/kaa/LC_MESSAGES/django.po": "kaa",
            "locales/ru-RU.json": "ru",
        }
        for rel, loc in cases.items():
            with self.subTest(rel=rel):
                self.assertEqual(detect_locale(Path(rel)), loc)

    def test_clean_files_pass(self):
        self.write("app_ru.arb", '{"@@locale":"ru","play":"Играть","done":"Уровень {n} пройден"}')
        self.write("app_uz.arb", '{"@@locale":"uz","play":"Oʻynash","done":"{n}-daraja tugadi"}')
        self.assertEqual(lint([self.dir]).items, [])

    def test_finds_real_bugs(self):
        self.write("app_ru.arb", '{"play":"Играть","done":"Уровень {n} пройден","shop":"Магазин"}')
        self.write("app_uz.arb", '{"play":"Oʻynash","done":"Daraja tugadi","shop":"Doʻkon \u2014 yangi"}')
        self.write("app_kk.arb", '{"play":"Ойнaу","done":"{n}-деңгей"}')
        found = codes(lint([self.dir]))
        self.assertIn(("app_kk.arb", "play", "homoglyph"), found)
        self.assertIn(("app_kk.arb", "shop", "missing"), found)
        self.assertIn(("app_uz.arb", "done", "placeholder"), found)
        self.assertIn(("app_uz.arb", "shop", "dash-arrow"), found)

    def test_apostrophe_follows_project(self):
        self.write("uz.json", '{"a":"O\'ynash","b":"Ma\'no","c":"Doʻkon"}')
        found = codes(lint([self.dir]))  # auto: plain ' is the majority
        self.assertIn(("uz.json", "c", "apostrophe"), found)
        self.assertNotIn(("uz.json", "a", "apostrophe"), found)
        found = codes(lint([self.dir], apostrophe="modifier"))
        self.assertIn(("uz.json", "a", "apostrophe"), found)

    def test_formats_parse(self):
        xml = self.write("res/values-ru/strings.xml",
                         '<resources><string name="play">Играть</string>'
                         '<string name="quote">Don\\\'t</string></resources>')
        self.assertEqual(parse(xml), {"play": "Играть", "quote": "Don't"})
        strings = self.write("ru.lproj/Localizable.strings", '"play" = "Играть";\n"say" = "\\"Привет\\"";\n')
        self.assertEqual(parse(strings), {"play": "Играть", "say": '"Привет"'})
        po = self.write("locale/ru/LC_MESSAGES/django.po",
                        'msgid ""\nmsgstr ""\n\nmsgid "Play"\nmsgstr "Играть"\n\nmsgid "Long"\nmsgstr ""\n"Очень "\n"длинно"\n')
        self.assertEqual(parse(po), {"Play": "Играть", "Long": "Очень длинно"})
        nested = self.write("kk.json", '{"menu":{"play":"Ойнау"},"@meta":{"x":"y"}}')
        self.assertEqual(parse(nested), {"menu.play": "Ойнау", "@meta.x": "y"})


if __name__ == "__main__":
    unittest.main()
