import tempfile, unittest
from pathlib import Path
from auditor.code_auditor import scan
class CodeAuditorTests(unittest.TestCase):
 def setUp(self): self.temp=tempfile.TemporaryDirectory(); self.root=Path(self.temp.name)
 def tearDown(self): self.temp.cleanup()
 def write(self,name,content):
  path=self.root/name; path.parent.mkdir(parents=True,exist_ok=True); path.write_text(content,encoding="utf-8")
 def test_detects_risky_patterns_without_echoing_secret(self):
  secret="sk_live_SUPERSECRET123456"; self.write("src/app.py",f'api_key = "{secret}"\\neval(user_input)\\n'); report=scan(self.root)
  ids={f["id"] for f in report["findings"]}; self.assertIn("SEC003",ids); self.assertIn("CODE001",ids); self.assertNotIn(secret,str(report)); self.assertEqual(report["summary"]["files_scanned"],1)
 def test_ignores_excluded_directories(self):
  self.write("node_modules/pkg/index.js","eval(x)\\n"); self.write("src/clean.py","print('ok')\\n"); report=scan(self.root); self.assertEqual(report["summary"]["files_scanned"],1); self.assertEqual(report["summary"]["findings"],0)
 def test_empty_project_is_valid(self):
  report=scan(self.root); self.assertEqual(report["findings"],[]); self.assertEqual(report["summary"]["status"],"no_findings_from_enabled_rules")
 def test_rejects_file_as_root(self):
  p=self.root/"x.py"; p.write_text("pass",encoding="utf-8")
  with self.assertRaises(ValueError): scan(p)
 def test_line_numbers_are_reported(self):
  self.write("x.py","a = 1\\neval(x)\\n"); report=scan(self.root); finding=next(f for f in report["findings"] if f["id"]=="CODE001"); self.assertEqual(finding["line"],2)
if __name__=="__main__": unittest.main()
