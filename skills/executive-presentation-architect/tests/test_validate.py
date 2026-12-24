import importlib.util
from pathlib import Path
import unittest
import re

spec = importlib.util.spec_from_file_location("validate", Path(__file__).resolve().parents[1] / "scripts/validate.py")
v = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v)

class Gates(unittest.TestCase):
    def case(self, value=5):
        return {"scores": dict.fromkeys(v.WEIGHTS, value), "findings": [], "checks": dict.fromkeys(v.CHECKS, True)}

    def check(self, value, status, excellent=False):
        result = v.evaluate(self.case(value))
        self.assertEqual(result["status"], status)
        self.assertEqual(result["excellent"], excellent)

    def test_structure_links_and_frontmatter(self):
        root = Path(__file__).resolve().parents[1]
        skill = (root / 'SKILL.md').read_text(encoding='utf-8')
        self.assertRegex(skill, r'^---\nname: executive-presentation-architect\ndescription: .+\n---\n')
        for file in root.rglob('*.md'):
            for link in re.findall(r'\]\(([^)]+)\)', file.read_text(encoding='utf-8')):
                if not link.startswith(('http://', 'https://', '#')):
                    self.assertTrue((file.parent / link).is_file(), str(file) + ': ' + link)

    def test_weights(self):
        self.assertEqual(sum(v.WEIGHTS.values()), 100)
        self.assertEqual(len(v.WEIGHTS), 8)

    def test_boundaries(self):
        for value, status, excellent in [(0,"REBUILD",False),(3.999,"REBUILD",False),(4,"CONDITIONAL",False),(4.499,"CONDITIONAL",False),(4.5,"READY",False),(4.749,"READY",False),(4.75,"READY",True),(5,"READY",True)]:
            with self.subTest(value=value):
                self.check(value,status,excellent)

    def test_p0_overrides_missing(self):
        d = self.case(None)
        d["findings"] = [{"id":"F1","severity":"P0","open":True}]
        self.assertEqual(v.evaluate(d)["status"], "BLOCKED")

    def test_p1_blocks_ready(self):
        d = self.case()
        d["findings"] = [{"id":"F1","severity":"P1","open":True}]
        self.assertEqual(v.evaluate(d)["status"], "CONDITIONAL")
        d["scores"] = dict.fromkeys(v.WEIGHTS, 1)
        self.assertEqual(v.evaluate(d)["status"], "REBUILD")

    def test_closed_p0(self):
        d = self.case()
        d["findings"] = [{"id":"F1","severity":"P0","open":False}]
        self.assertEqual(v.evaluate(d)["status"], "READY")

    def test_all_checks_individually(self):
        for key in v.CHECKS:
            with self.subTest(key=key):
                d = self.case()
                d["checks"][key] = False
                self.assertEqual(v.evaluate(d)["status"], "PROVISIONAL")

    def test_unscored(self):
        d = self.case()
        d["scores"]["visual_design"] = None
        self.assertIsNone(v.evaluate(d)["score"])
        self.assertEqual(v.evaluate(d)["status"], "PROVISIONAL")

    def test_invalid_scores(self):
        for bad in (True, "5", -1, 6, float("nan"), float("inf"), []):
            with self.subTest(bad=bad):
                d = self.case()
                d["scores"]["evidence"] = bad
                with self.assertRaises(ValueError):
                    v.evaluate(d)

    def test_missing_or_extra_key(self):
        for field in ("scores", "checks"):
            d = self.case(); d[field].pop(next(iter(d[field])))
            with self.assertRaises(ValueError): v.evaluate(d)
            d = self.case(); d[field]["extra"] = True
            with self.assertRaises(ValueError): v.evaluate(d)

    def test_invalid_finding(self):
        for bad in ({"id":"","severity":"P0","open":True}, {"id":"x","severity":"P9","open":True}, {"id":"x","severity":"P0","open":1}):
            d = self.case(); d["findings"] = [bad]
            with self.assertRaises(ValueError): v.evaluate(d)
        d = self.case()
        d["findings"] = [{"id":"F1","severity":"P0","open":True}]*2
        with self.assertRaises(ValueError): v.evaluate(d)

    def test_invalid_boolean(self):
        d = self.case(); d["checks"]["opened_final"] = 1
        with self.assertRaises(ValueError): v.evaluate(d)

if __name__ == "__main__":
    unittest.main()
