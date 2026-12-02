from pathlib import Path
import json, urllib.request, hashlib, collections, re
R=Path(__file__).resolve().parent; P=R/"private-data"; C=P/"native-candidates/5R_2024"
SHA="78a7eaa7428bf0eb2567735b553afb0d3898295c"
FILE="canonical-5r-zh-names.js"
def fetch(url):
 with urllib.request.urlopen(url,timeout=15) as r:return r.read()
raw=fetch("https://raw.githubusercontent.com/linheng1230/TRPG_playercheet/"+SHA+"/assets/data/"+FILE)
live=fetch("https://linheng1230.github.io/TRPG_playercheet/assets/data/"+FILE)
assert raw==live,"glossary not deployed at selected SHA"
g=json.loads(raw.decode("utf-8-sig").split("=",1)[1].strip().rstrip(";"))
(P/("glossary-"+SHA+".js")).write_bytes(raw)
spec={"class":(list((C/"data/class").glob("class-*.json")),"classes"),
"subclass":(list((C/"data/class").glob("class-*.json")),"subclasses"),
"race":([C/"data/races.json"],"races"),
"background":([C/"data/backgrounds.json"],"backgrounds"),
"feat":([C/"data/feats.json"],"feats"),
"optionalfeature":([C/"data/optionalfeatures.json"],"optionalFeatures"),
"item":([C/"data/items.json",C/"data/items-base.json"],"items"),
"baseitem":([C/"data/items-base.json"],"items")}
def norm(s):return re.sub(r"[^a-z0-9]","",s.lower())
result={}
for typ,(files,key) in spec.items():
 lookup=collections.defaultdict(list)
 for k,v in g[key].items():lookup[norm(k)].append((k,v))
 records=[]
 for f in files:
  for x in json.loads(f.read_text(encoding="utf8")).get(typ,[]):
   if x.get("source") not in ("XPHB","XDMG","XMM"):continue
   records.append(x)
 good=[];bad=[]
 for x in records:
  opts=lookup[norm(x["name"])]
  if typ=="subclass" and not opts:opts=lookup[norm(x.get("shortName",""))]
  if len(opts)==1 and isinstance(opts[0][1],str):
   good.append((x["name"],x["source"],opts[0][1]))
  else:bad.append(x["name"])
 result[typ]={"total":len(records),"matched":len(good),"unmatched":bad}
 print(typ,len(records),len(good),"unmatched sample",ascii(bad[:12]))
 if typ=="subclass":print("glossary keys sample",ascii(list(g[key])[:6]))
print("GLOSSARY_SHA",hashlib.sha256(raw).hexdigest())
(P/"glossary-audit.json").write_text(json.dumps({"creatorSha":SHA,"sha256":hashlib.sha256(raw).hexdigest(),"categories":result},indent=2),encoding="utf8")
