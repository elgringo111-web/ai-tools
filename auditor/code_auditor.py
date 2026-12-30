#!/usr/bin/env python3
"""Read-only, dependency-free static checks for a selected source tree."""
from __future__ import annotations
import argparse, hashlib, json, os, re, sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable
VERSION = "0.1.0"
DEFAULT_EXCLUDES = {".git", ".hg", ".svn", "node_modules", "vendor", ".venv", "venv", "__pycache__", "dist", "build"}
TEXT_SUFFIXES = {".py", ".js", ".jsx", ".ts", ".tsx", ".java", ".kt", ".kts", ".go", ".rs", ".rb", ".php", ".cs", ".cpp", ".c", ".h", ".hpp", ".swift", ".sh", ".bash", ".yaml", ".yml", ".json", ".toml", ".ini", ".env", ".properties", ".xml", ".html", ".css", ".sql"}
MAX_FILE_BYTES = 1_000_000
RULES = [
("SEC001","high","Private key material",re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),"A private-key header appears in a tracked text file. Confirm whether sensitive key material is exposed; rotate it if real."),
("SEC002","high","Cloud access key pattern",re.compile(r"\\bAKIA[0-9A-Z]{16}\\b"),"A string matches a common cloud access-key identifier format. Verify without copying the value into reports."),
("SEC003","medium","Possible hard-coded credential",re.compile(r"(?i)\\b(?:api[_-]?key|secret|password|access[_-]?token)\\b\\s*[:=]\\s*['\\\"][^'\\\"\\s]{8,}['\\\"]"),"A credential-like assignment may contain a hard-coded value. Review context; examples and test fixtures can be false positives."),
("CODE001","high","Dynamic code execution",re.compile(r"\\b(?:eval|exec)\\s*\\("),"Dynamic evaluation can execute untrusted input. Verify data flow and whether the call is necessary."),
("CODE002","medium","Shell execution with shell=True",re.compile(r"\\bsubprocess\\.(?:run|Popen|call|check_output)\\s*\\([\\s\\S]{0,500}?\\bshell\\s*=\\s*True",re.MULTILINE),"Shell execution increases injection risk. Prefer argument arrays and shell=False where possible."),
("CODE003","high","Direct OS command execution",re.compile(r"\\bos\\.system\\s*\\("),"Direct shell command execution can create command-injection risk. Trace whether input is controlled."),
("SEC004","high","TLS certificate verification disabled",re.compile(r"(?i)\\bverify\\s*=\\s*False\\b"),"TLS certificate verification appears disabled. Confirm whether this is restricted to tests."),]
def iter_files(root: Path, max_files: int) -> Iterable[Path]:
 count=0
 for current,dirs,files in os.walk(root,followlinks=False):
  dirs[:]=sorted(d for d in dirs if d not in DEFAULT_EXCLUDES and not (Path(current)/d).is_symlink())
  for name in sorted(files):
   path=Path(current)/name
   if path.is_symlink() or path.suffix.lower() not in TEXT_SUFFIXES: continue
   try:
    if path.stat().st_size>MAX_FILE_BYTES: continue
   except OSError: continue
   yield path; count+=1
   if count>=max_files: return
def scan(root: Path,max_files: int=5000)->dict:
 root=root.resolve(strict=True)
 if not root.is_dir(): raise ValueError("scan target must be a directory")
 findings=[]; scanned=0; skipped_binary=0
 for path in iter_files(root,max_files):
  try: raw=path.read_bytes(); content=raw.decode("utf-8")
  except UnicodeDecodeError: skipped_binary+=1; continue
  except OSError: continue
  scanned+=1; rel=path.relative_to(root).as_posix()
  for rule_id,severity,title,pattern,recommendation in RULES:
   for match in pattern.finditer(content):
    line=content.count("\\n",0,match.start())+1
    findings.append({"id":rule_id,"severity":severity,"title":title,"file":rel,"line":line,"evidence":"Pattern matched; matched content redacted.","recommendation":recommendation,"confidence":"heuristic"})
 findings.sort(key=lambda x:(x["file"],x["line"],x["id"]))
 counts={s:sum(1 for f in findings if f["severity"]==s) for s in ("critical","high","medium","low")}
 return {"schema_version":"1.0","auditor_version":VERSION,"generated_at":datetime.now(timezone.utc).isoformat(),"target":str(root),"mode":"read-only-static-heuristics","summary":{"files_scanned":scanned,"binary_files_skipped":skipped_binary,"findings":len(findings),"severity_counts":counts,"status":"findings" if findings else "no_findings_from_enabled_rules"},"limitations":["Static heuristics only; this is not a full security audit.","No code, tests, scripts, network requests, or dependencies were executed.","No finding is proof of exploitability; absence of findings is not proof of safety.","Files over 1 MB, symlinks, excluded directories, and unsupported extensions are not scanned."],"findings":findings}
def main(argv:list[str]|None=None)->int:
 parser=argparse.ArgumentParser(description="Read-only static code audit (Python standard library only).")
 parser.add_argument("path"); parser.add_argument("--max-files",type=int,default=5000); parser.add_argument("--output")
 args=parser.parse_args(argv)
 if args.max_files<1: parser.error("--max-files must be positive")
 try: report=scan(Path(args.path),args.max_files)
 except (OSError,ValueError) as exc: print(f"audit error: {exc}",file=sys.stderr); return 2
 rendered=json.dumps(report,ensure_ascii=False,indent=2)+"\\n"
 if args.output:
  output=Path(args.output).expanduser().resolve()
  if output.exists() and output.is_dir(): print("audit error: output path is a directory",file=sys.stderr); return 2
  output.parent.mkdir(parents=True,exist_ok=True); output.write_text(rendered,encoding="utf-8")
 else: sys.stdout.write(rendered)
 return 1 if report["findings"] else 0
if __name__=="__main__": raise SystemExit(main())
