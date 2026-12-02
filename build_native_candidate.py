from pathlib import Path
import json,shutil,re,hashlib,collections
ROOT=Path(__file__).resolve().parent
inv=json.loads((ROOT/"private-data/native-archive-inventory.json").read_text(encoding="utf8"))
from localize import html as localize,labels
report=[]
for row in inv:
 if row["withImages"]:continue
 src=Path(row["extracted"]);ed=row["edition"]
 target=ROOT/"private-data"/"native-candidates"/ed
 if target.exists():raise RuntimeError("candidate already exists: "+str(target))
 # Retain the native matched runtime/data pair rather than mixing two incompatible versions.
 shutil.copytree(src,target,ignore=shutil.ignore_patterns(".git","node_modules","test","spellcheck","node"))
 html_files=list(target.glob("*.html"))
 for p in html_files:
  s=localize(p.read_text(encoding="utf8"))
  p.write_text(s,encoding="utf8")
 nav=target/"js/navigation.js";s=nav.read_text(encoding="utf8")
 for en,zh in labels.items():
  s=re.sub(r'(\b(?:aText|html):\s*")'+re.escape(en)+r'(")',lambda m:m[1]+zh+m[2],s)
 nav.write_text(s,encoding="utf8")
 sw=target/"sw-injector.js"
 if sw.exists():sw.write_text("// Private local preview: service worker disabled.\n",encoding="utf8")
 # Preserve exact upstream data bytes; localization affects interface only in this pass.
 keys=["data/books.json","data/adventures.json","data/spells/spells-phb.json"]
 if ed=="5R_2024":keys+=["data/book/book-xphb.json","data/spells/spells-xphb.json"]
 assert all(hashlib.sha256((src/k).read_bytes()).digest()==hashlib.sha256((target/k).read_bytes()).digest() for k in keys)
 report.append({"edition":ed,"root":str(target),"html":len(html_files),"dataFilesPreserved":len(keys),"status":"private-native-candidate","sourceArchive":row["name"]})
 print("CANDIDATE",report[-1],flush=True)
(ROOT/"private-data/native-candidate-report.json").write_text(json.dumps(report,indent=2),encoding="utf8")
