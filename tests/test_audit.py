import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "audit.py"


def run_audit(content, suffix=".css", *extra):
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / f"sample{suffix}"
        f.write_text(content, encoding="utf-8")
        r = subprocess.run([sys.executable, str(SCRIPT), str(f), "--json", *extra],
                           capture_output=True, text=True)
        return r.returncode, json.loads(r.stdout)


class TestAudit(unittest.TestCase):
    def test_detects_purple_gradient(self):
        code, out = run_audit("background: linear-gradient(135deg, #7c3aed, #2563eb);")
        self.assertEqual(code, 0)
        self.assertTrue(any(f["principle"] == "11" for f in out))

    def test_detects_emoji_and_glass(self):
        code, out = run_audit(".x{backdrop-filter: blur(12px)} /* 🚀 */", ".jsx")
        principles = {f["principle"] for f in out}
        self.assertIn("13", principles)
        self.assertIn("12", principles)

    def test_clean_css_has_no_findings(self):
        code, out = run_audit(":root{--brand:#a21336} .btn{background:var(--brand);color:#fff}")
        self.assertEqual(out, [])

    def test_detects_gradient_text_and_tailwind_gradient(self):
        _, out = run_audit(".h{background-clip:text} .x{background:linear-gradient(to right,#7c3aed,#06b6d4)}", ".css")
        self.assertTrue(any(f["principle"] == "11" for f in out))
        _, out2 = run_audit('<div className="from-violet-600 to-indigo-500" />', ".jsx")
        self.assertTrue(any(f["principle"] == "11" for f in out2))

    def test_detects_buzzwords_and_vanity_stats_only_in_markup(self):
        _, out = run_audit("<p>Supercharge your seamless workflow — 99.9% uptime, 24/7</p>", ".html")
        principles = {f["principle"] for f in out}
        self.assertIn("09", principles)
        self.assertIn("06", principles)
        # os mesmos textos num .css (ex.: comentários) não disparam as regras de copy
        _, out_css = run_audit("/* seamless supercharge 99.9% */ .a{color:red}", ".css")
        self.assertEqual([f for f in out_css if f["principle"] in ("09", "06")], [])

    def test_strict_exits_nonzero_on_findings(self):
        code, _ = run_audit(".x{color:red !important}", ".css", "--strict")
        self.assertEqual(code, 1)


if __name__ == "__main__":
    unittest.main()
