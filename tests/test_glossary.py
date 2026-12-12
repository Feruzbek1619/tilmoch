import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from validate_glossary import RESERVED, validate  # noqa: E402


class TestRepository(unittest.TestCase):
    def test_glossary_is_valid(self):
        self.assertEqual(validate(), [])

    def test_reserved_word_keys_are_rejected(self):
        import tempfile
        with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False, encoding="utf-8") as f:
            f.write("key,en,ru,uz_latn,uz_cyrl,kaa,kk,ky,tg,status,notes\n")
            f.write("continue,Continue,,Davom etish,,,,,,needs-native-review,\n")
        errors = validate(Path(f.name))
        Path(f.name).unlink()
        self.assertTrue(any("reserved word" in e for e in errors))
        self.assertIn("new", RESERVED)

    def test_plugin_manifests_parse(self):
        for name in ("plugin.json", "marketplace.json"):
            with self.subTest(name=name):
                data = json.loads((ROOT / ".claude-plugin" / name).read_text(encoding="utf-8"))
                self.assertEqual(data["name"], "tilmoch")

    def test_every_skill_has_frontmatter(self):
        skills = sorted((ROOT / "skills").glob("*/SKILL.md"))
        self.assertTrue(skills)
        for skill in skills:
            with self.subTest(skill=skill.parent.name):
                text = skill.read_text(encoding="utf-8")
                self.assertTrue(text.startswith("---\n"))
                head = text.split("---", 2)[1]
                self.assertIn(f"name: {skill.parent.name}\n", head)
                self.assertIn("description: ", head)


if __name__ == "__main__":
    unittest.main()
