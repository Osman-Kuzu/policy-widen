import json, subprocess, sys, tempfile, unittest
from pathlib import Path

class T(unittest.TestCase):
    def test_widen(self):
        old = {"Statement": [{"Action": ["s3:GetObject"], "Resource": "arn:aws:s3:::b"}]}
        new = {"Statement": [{"Action": ["s3:GetObject", "s3:*"], "Resource": "*"}]}
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "o.json").write_text(json.dumps(old), encoding="utf-8")
            (root / "n.json").write_text(json.dumps(new), encoding="utf-8")
            p = subprocess.run([sys.executable, "policy-widen.py", str(root / "o.json"), str(root / "n.json")], capture_output=True, text=True, cwd=Path(__file__).parent)
            self.assertEqual(p.returncode, 1)
            self.assertIn("action added: s3:*", p.stdout)
            self.assertIn("resource widened to *", p.stdout)
            self.assertNotIn("s3:GetObject", p.stdout.split("added: ")[1] if False else p.stdout.replace("action added: s3:*", ""))

if __name__ == "__main__":
    unittest.main()
