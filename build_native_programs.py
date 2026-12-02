"""Batch project the complete localized native runtime, without rule payloads.

Local staging only. This projection is NOT a public release approval: the
runtime and visual assets still require redistribution/security review.
No private source is modified. Native edition data is mounted by the server.
"""
from pathlib import Path
import hashlib,json,shutil
ROOT=Path(__file__).resolve().parent
PRIVATE=ROOT/"private-data"
NATIVE=PRIVATE/"native-candidates"
PROGRAMS=PRIVATE/"native-programs"
EDITIONS=("5R_2024","5E_2014")
PROVIDER_DIRS=frozenset({"data","search","homebrew","prerelease","img","card-icons"})
PROVIDER_FILES=frozenset({"rule-links.json"})
CODE_DIRS={"js":{".js"},"css":{".css"},"lib":{".js",".txt"},"bestiary":{".html"},"items":{".html"},"spells":{".html"}}
# Local runtime assets only. Public rights approval is separate.
ASSET_DIRS={"audio":{".opus"},"fonts":{".woff2",".otf",".ttf"},"icon":{".png"}}
ROOT_SUFFIXES={".html",".svg",".png",".webmanifest",".xml"}
ROOT_FILES={"LICENSE.md","sw-injector.js","sw-template.js","sw-injector-template.js"}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def inventory(ed,source=None):
 src=Path(source) if source is not None else NATIVE/ed;files=[]
 for p in src.iterdir():
  if p.is_file() and (p.suffix in ROOT_SUFFIXES or p.name in ROOT_FILES):files.append(p)
 for d,ext in (CODE_DIRS|ASSET_DIRS).items():
  files.extend(p for p in (src/d).rglob("*") if p.is_file() and p.suffix in ext)
 assert all(not p.is_symlink() and p.resolve().is_relative_to(src.resolve()) for p in files)
 return {p.relative_to(src).as_posix():p for p in sorted(files)}
def build():
 report={}
 for ed in EDITIONS:
  src=NATIVE/ed;out=PROGRAMS/ed;out.mkdir(parents=True,exist_ok=True)
  files=inventory(ed)
  existing={p.relative_to(out).as_posix() for p in out.rglob("*") if p.is_file()}
  assert existing<=files.keys(),("unexpected stale files; do not silently serve",ed,sorted(existing-files.keys()))
  manifest={}
  for rel,p in files.items():
   dest=out/rel;digest=sha(p)
   if not dest.exists() or sha(dest)!=digest:
    dest.parent.mkdir(parents=True,exist_ok=True)
    shutil.copy2(p,dest)
   manifest[rel]=digest
  assert all(sha(out/rel)==h for rel,h in manifest.items())
  assert {p.name for p in src.glob("*.html")}=={p.name for p in out.glob("*.html")}
  assert not any((out/d).exists() for d in PROVIDER_DIRS|PROVIDER_FILES)
  report[ed]={"files":len(files),"rootHtml":len(list(out.glob("*.html"))),"programBytes":sum(p.stat().st_size for p in files.values()),"sha256":manifest}
 (PRIVATE/"native-program-projection.json").write_text(json.dumps(report,indent=2),encoding="utf8")
 print(json.dumps({ed:{k:v for k,v in r.items() if k!="sha256"} for ed,r in report.items()}),flush=True)
 return report
if __name__=="__main__":build()
