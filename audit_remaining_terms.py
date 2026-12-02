from pathlib import Path
import json,collections,hashlib
from bs4 import BeautifulSoup
from opencc import OpenCC
R=Path(__file__).resolve().parent
P=R/"private-data"
S=Path(r"D:\DND-Library\50_RULES_REFERENCE\5R_2024\dc7-20261202")
report=json.loads((P/"shared-glossary-result.json").read_text(encoding="utf8"))
cc=OpenCC("s2twp")
def index(file):
 raw=file.read_bytes();d=json.loads(raw);idx=collections.defaultdict(set)
 for row in d["entries"].values():
  if not isinstance(row,dict) or not isinstance(row.get("description"),str) or not row.get("name"):continue
  tags=BeautifulSoup(row["description"],"html.parser").select("p.item-original")
  if len(tags)==1:
   en=tags[0].get_text(strip=True)
   if en:idx[en].add(cc.convert(row["name"]))
 return idx,hashlib.sha256(raw).hexdigest()
phb,hp=index(S/"dnd5e-collection-2024.phb-content.json")
dmg,hd=index(S/"dnd5e-collection-2024.dmg-content.json")
res={}
for cat in ["feat","item","baseitem","magicItem"]:
 idx=dmg if cat=="magicItem" else phb
 proposed=[];unresolved=[]
 for name in report["categories"][cat]["missing"]:
  choices=idx.get(name,set())
  if len(choices)==1:proposed.append({"en":name,"zhCandidate":next(iter(choices)),"status":"pending-canonical-owner-review","source":"XDMG" if cat=="magicItem" else "XPHB"})
  else:unresolved.append({"en":name,"candidateCount":len(choices)})
 res[cat]={"candidates":proposed,"unresolved":unresolved}
 print(cat,"exact original-name candidates",len(proposed),"unresolved",len(unresolved),flush=True)
(P/"remaining-term-candidates.json").write_text(json.dumps({"status":"review-only-no-runtime-write","sourceHashes":{"phb":hp,"dmg":hd},"categories":res},ensure_ascii=False,indent=2),encoding="utf8")
