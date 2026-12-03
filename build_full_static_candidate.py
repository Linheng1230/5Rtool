"""Full reference-style native static staging, with no player-side service.
The user's authorized rule-library scope is the existing native dataset.
This script creates a local review candidate, never pushes or uploads it.
Original art/fonts/third-party prose have their own redistribution scope.
"""
from pathlib import Path
import hashlib,json,shutil
from bs4 import BeautifulSoup
from build_native_programs import PROGRAMS,PRIVATE,NATIVE
R=Path(__file__).resolve().parent
ED="5R_2024"; C=NATIVE/ED; PROGRAM=PROGRAMS/ED
OUT=PRIVATE/"full-static-candidate"
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(rel,s):
 p=OUT/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s,encoding="utf8",newline="\n")
def source_files(root,prefix=""):
 return {prefix+x.relative_to(root).as_posix():x for x in root.rglob("*") if x.is_file() and not x.is_symlink()}
files=source_files(PROGRAM)
for folder in ("data","search","homebrew","prerelease","card-icons"):
 files.update(source_files(C/folder,folder+"/"))
# Existing resolver is needed to preserve creator links.
if (C/"rule-links.json").is_file():files["rule-links.json"]=C/"rule-links.json"
extra={"release-info.json","release-manifest.json",".nojekyll","robots.txt"}
OUT.mkdir(exist_ok=True)
existing={p.relative_to(OUT).as_posix() for p in OUT.rglob("*") if p.is_file()}
assert existing<=set(files)|extra,("Unexpected candidate files",existing-set(files)-extra)
assert all(not any(x in rel.split("/") for x in (".git","node_modules","private-data","__pycache__")) for rel in files)
for rel,src in files.items():
 dest=OUT/rel;dest.parent.mkdir(parents=True,exist_ok=True)
 if rel in ("index.html","5rtools.html"):
  doc=BeautifulSoup(src.read_text(encoding="utf8"),"html.parser")
  bar=doc.select_one("#five-r-edition-bar")
  if bar:bar.decompose()
  write(rel,str(doc))
 elif not dest.exists() or sha(dest)!=sha(src):shutil.copyfile(src,dest)
# Keep all native book, adventure, class, and other data byte-identical.
d=OUT/"data";books=json.loads((d/"books.json").read_text(encoding="utf8"))["book"];adv=json.loads((d/"adventures.json").read_text(encoding="utf8"))["adventure"]
data_files=[rel for rel in files if rel.startswith(("data/","search/"))]
assert len(books)==61 and len(adv)==98 and all(sha(OUT/rel)==sha(files[rel]) for rel in data_files)
# Local candidate retains existing runtime assets only for actual compatibility
# checks. No image archive is copied. No claim these assets can be published.
review=[rel for rel in files if rel.startswith(("fonts/","audio/","icon/","lib/")) or rel.split("/")[0].startswith("favicon")]
info={"name":"5Rtool","nativeVersion":"2.28.1","books":len(books),"adventures":len(adv),"dataAndSearchFiles":len(data_files),"scope":"local static candidate; not public deployment","assetReviewCount":len(review),"imageLibraryIncluded":False}
write("release-info.json",json.dumps(info,indent=2))
write(".nojekyll","");write("robots.txt","User-agent: *\nAllow: /\n")
manifest={p.relative_to(OUT).as_posix():sha(p) for p in OUT.rglob("*") if p.is_file() and p.name!="release-manifest.json"}
write("release-manifest.json",json.dumps(manifest,indent=2))
report={"info":info,"files":len(manifest),"bytes":sum((OUT/k).stat().st_size for k in manifest),"reviewPaths":review,"publicationApproved":False,"notes":"User confirmed commercial rule data publication; retain original asset/third-party scope and actual static live QA as separate gates. No reference-site rule prose copied."}
(PRIVATE/"full-static-candidate-report.json").write_text(json.dumps(report,indent=2),encoding="utf8")
print(json.dumps({k:v for k,v in report.items() if k!="reviewPaths"},ensure_ascii=True),flush=True)
