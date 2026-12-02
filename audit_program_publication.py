"""Batch publication inventory. A candidate is NOT an automatic rights approval."""
from pathlib import Path
from collections import Counter
import json,re,hashlib
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
from build_native_programs import ROOT,PRIVATE,PROGRAMS,NATIVE,EDITIONS,PROVIDER_DIRS,PROVIDER_FILES,sha
class Assets(HTMLParser):
 def __init__(self):super().__init__();self.refs=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if tag=="script" and a.get("src"):self.refs.append(a["src"])
  if tag=="link" and a.get("href"):self.refs.append(a["href"])
  if tag in {"img","audio","source"} and a.get("src"):self.refs.append(a["src"])
def audit():
 archive=json.loads((PRIVATE/"native-archive-inventory.json").read_text(encoding="utf8"))
 released=json.loads((ROOT/"release/release-manifest.json").read_text(encoding="utf8"))
 report={}
 for ed in EDITIONS:
  program=PROGRAMS/ed
  original=Path(next(x["extracted"] for x in archive if x["edition"]==ed and not x["withImages"]))
  files={p.relative_to(program).as_posix():p for p in program.rglob("*") if p.is_file()}
  rows={};deps={};counts=Counter()
  for rel,p in sorted(files.items()):
   h=sha(p);o=original/rel;original_match=o.is_file() and sha(o)==h
   if released.get(rel)==h:status="existing-public-identical"
   elif p.suffix in {".js",".css",".html"} and not rel.startswith("lib/"):
    status="upstream-code-review" if original_match else "modified-code-review"
   elif rel=="LICENSE.md":status="upstream-license-notice"
   elif rel.startswith("lib/"):status="third-party-license-review"
   else:status="asset-license-review"
   counts[status]+=1
   rows[rel]={"sha256":h,"bytes":p.stat().st_size,"archiveMatch":original_match,"status":status}
   if p.suffix==".html":
    parser=Assets();parser.feed(p.read_text(encoding="utf8"))
    refs=[]
    for ref in parser.refs:
     u=urlsplit(ref)
     if u.scheme=="data":continue
     if u.scheme or u.netloc:kind="external"
     else:
      path=((program/unquote(u.path).lstrip("/")) if u.path.startswith("/") else (p.parent/unquote(u.path))).resolve()
      if not path.is_relative_to(program.resolve()):kind="outside"
      elif path.is_file():kind="program"
      elif path.relative_to(program.resolve()).parts and path.relative_to(program.resolve()).parts[0] in PROVIDER_DIRS|PROVIDER_FILES:kind="provider"
      else:kind="missing"
     refs.append({"path":ref,"kind":kind})
    deps[rel]=refs
  # Source paths, not a copy of content. JS data dependencies may be dynamic;
  # only literal data references are classified by this static pass.
  js_data={}
  for rel,p in files.items():
   if p.suffix!=".js" or not rel.startswith("js/"):continue
   paths=sorted(set(re.findall(r"\b(?:data|search|homebrew|prerelease)/[a-zA-Z0-9_./-]+\.json",p.read_text(encoding="utf8"))))
   if paths:js_data[rel]=[{"path":x,"currentPublic":x in released,"native":(NATIVE/ed/x).is_file()} for x in paths]
  dep_counts=Counter(x["kind"] for rs in deps.values() for x in rs)
  report[ed]={"counts":dict(counts),"files":rows,"htmlDependencies":deps,"dependencyCounts":dict(dep_counts),"literalJsDataDependencies":js_data,"publicApproval":False}
 result={"editions":report,"releaseManifestFiles":len(released),"scope":"private inventory; not a rights approval or full runtime dependency proof"}
 (PRIVATE/"native-publication-audit.json").write_text(json.dumps(result,indent=2),encoding="utf8")
 print(json.dumps({e:{"counts":r["counts"],"htmlDeps":r["dependencyCounts"],"jsWithDataPaths":len(r["literalJsDataDependencies"]),"missingPublicDataPaths":len({x["path"] for a in r["literalJsDataDependencies"].values() for x in a if not x["currentPublic"]})} for e,r in report.items()},indent=2))
 return result
if __name__=="__main__":audit()
