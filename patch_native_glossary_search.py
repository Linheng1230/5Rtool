from pathlib import Path
import json,collections,re,urllib.parse
R=Path(__file__).resolve().parent;P=R/"private-data";C=P/"native-candidates/5R_2024"
load=lambda f:json.loads(f.read_text(encoding="utf8"))
inv=load(P/"native-archive-inventory.json")
O=Path(next(x["extracted"] for x in inv if x["edition"]=="5R_2024" and not x["withImages"]))
# Derive the index from exact source/category/name identity, no new rules.
entries={}
def add(f,kind,cats):
 for x in load(f).get(kind,[]):
  if not x.get("nameZh") or x.get("source") not in ("XPHB","XDMG","XMM"):continue
  name=x["name"] if kind!="subclass" else x["name"]+" ("+x["className"]+")"
  for cat in cats:
   key=(cat,x["source"],name)
   assert key not in entries or entries[key]==x["nameZh"],key
   entries[key]=x["nameZh"]
for f in (C/"data/class").glob("class-*.json"):
 add(f,"class",[5]);add(f,"subclass",[40])
for f,k,cats in [("spells/spells-xphb.json","spell",[2]),("races.json","race",[10]),("backgrounds.json","background",[3]),("feats.json","feat",[7]),("items.json","item",[4]),("items-base.json","baseitem",[4]),("optionalfeatures.json","optionalfeature",[8,22,23,26,27,28,29,32,33,34,35,36,37,38,39])]:
 add(C/"data"/f,k,cats)
for f in ("bestiary-xphb.json","bestiary-xmm.json"):
 add(C/"data/bestiary"/f,"monster",[1])
d=load(O/"search/index.json");src={v:k for k,v in d["m"]["s"].items()};counts=collections.Counter()
for x in d["x"]:
 zh=entries.get((x["c"],src.get(x.get("s"),x.get("s")),x["n"]))
 if zh:
  x["n"]=zh+" "+x["n"];counts[x["c"]]+=1
# All record hashes, category IDs, source IDs and record IDs are retained.
old=load(O/"search/index.json")
assert [{k:v for k,v in x.items() if k!="n"} for x in d["x"]]==[{k:v for k,v in x.items() if k!="n"} for x in old["x"]]
assert d["m"]==old["m"]
(C/"search/index.json").write_text(json.dumps(d,ensure_ascii=False,separators=(",",":")),encoding="utf8",newline="\n")
p=C/"js/utils.js";s=p.read_text(encoding="utf8")
needle="\t\tconst stemmer = elasticlunr.Pipeline.getRegisteredFunction(\"stemmer\");"
patch='''		// Keep Unicode letters/numbers in the upstream full-text index.
		const trimZh = token => token == null ? token : token.replace(/^[^\\p{L}\\p{N}]+|[^\\p{L}\\p{N}]+$/gu, "");
		if (elasticSearch.pipeline.get().includes(elasticlunr.trimmer)) {
			elasticlunr.Pipeline.registerFunction(trimZh, "5rtoolNativeTrim");
			elasticSearch.pipeline.after(elasticlunr.trimmer, trimZh);
			elasticSearch.pipeline.remove(elasticlunr.trimmer);
		}
'''
if "5rtoolNativeTrim" not in s:
 assert needle in s
 p.write_text(s.replace(needle,patch+needle,1),encoding="utf8",newline="\n")
report={"searchIndexLocalized":sum(counts.values()),"categories":dict(counts),"identitiesPreserved":len(d["x"]),"scope":"private 2024"}
(P/"shared-glossary-search-report.json").write_text(json.dumps(report,indent=2),encoding="utf8")
print(report)
