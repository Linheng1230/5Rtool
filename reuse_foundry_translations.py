"""Reuse source-bound Foundry labels and readable text, never replace native rules.

Private 2024 only. No translations generated, no execution of embedded expressions.
Existing canonical labels/bodies win. Ambiguous names or unresolved dynamic syntax
are reported rather than guessed. Source snapshots are read-only.
"""
from pathlib import Path
import argparse,json,re,collections,hashlib,html
from bs4 import BeautifulSoup
ROOT=Path(__file__).resolve().parent
P=ROOT/"private-data"
C=P/"native-candidates/5R_2024"
FILES=("spells24","equipment24","feats24","classes24","actors24","monsterfeatures24","content24","tables24","effects")
def load(p):return json.loads(p.read_text(encoding="utf-8-sig"))
def write(p,d):p.write_text(json.dumps(d,ensure_ascii=False,separators=(",",":")),encoding="utf8",newline="\n")
def normalize(s):return s.replace("’","'").strip().casefold()
def label(key,row):
 n=row.get("name","")
 # Only explicit bilingual names with matching original English identity.
 m=re.fullmatch(r"(.+?)\s*（(.+)）",n)
 if not m or normalize(m[2])!=normalize(key):return None
 z=m[1].strip()
 if not re.search(r"[\u3400-\u9fff]",z) or re.search(r"[<>&{}\[\]\x00-\x1f]",z):return None
 return z
def plain(raw):
 if not isinstance(raw,str) or not raw.strip():return None,"no-text"
 soup=BeautifulSoup(raw,"html.parser")
 for e in soup.select("section.secret,script,style,iframe,object,embed"):e.decompose()
 # Preserve readable structure; do not run or expand Foundry expressions.
 for t in soup.find_all("tr"):
  t.replace_with(" | ".join(c.get_text(" ",strip=True) for c in t.find_all(["td","th"])))
 s=soup.get_text("\n",strip=True)
 s=re.sub(r"@UUID\[[^\]\n]+\]\{([^{}\n]+)\}",r"\1",s)
 s=re.sub(r"&Reference\[([^\]\n]+)\](?:\{([^{}\n]+)\})?",lambda m:m[2] or m[1].split(" apply=",1)[0],s)
 s=re.sub(r"\[\[/r\s+(\d+d\d+(?:\s*[+-]\s*\d+)?)\]\]",r"\1",s)
 if re.search(r"\[\[|@UUID|@Embed|&Reference\[|@Compendium|@Actor|@Item",s,re.I):return None,"dynamic-reference"
 if not re.search(r"[\u3400-\u9fff]",s):return None,"no-chinese"
 return s,"readable-candidate"
def main():
 a=argparse.ArgumentParser()
 a.add_argument("--source",required=True,type=Path);a.add_argument("--apply",action="store_true")
 args=a.parse_args()
 source=args.source.resolve()
 assert source.is_dir() and C.is_dir()
 packs={};meta={}
 for n in FILES:
  p=source/("dnd5e."+n+".json")
  raw=p.read_bytes();d=json.loads(raw.decode("utf-8-sig"))
  assert isinstance(d["entries"],dict)
  packs[n]=d["entries"]
  meta[n]={"entries":len(d["entries"]),"sha256":hashlib.sha256(raw).hexdigest()}
 # Read each native file once; enforce source, entity kind and uniqueness.
 specs=[
 ("spell","spells24",[C/"data/spells/spells-xphb.json"],{"XPHB"},False),
 ("baseitem","equipment24",[C/"data/items-base.json"],{"XPHB","XDMG"},True),
 ("item","equipment24",[C/"data/items.json"],{"XPHB","XDMG"},True),
 ("feat","feats24",[C/"data/feats.json"],{"XPHB"},True),
 ("class","classes24",list((C/"data/class").glob("class-*.json")),{"XPHB"},False),
 ("subclass","classes24",list((C/"data/class").glob("class-*.json")),{"XPHB"},False),
 ("classFeature","classes24",list((C/"data/class").glob("class-*.json")),{"XPHB"},False),
 ("subclassFeature","classes24",list((C/"data/class").glob("class-*.json")),{"XPHB"},False),
 ("monster","actors24",[C/"data/bestiary/bestiary-xphb.json",C/"data/bestiary/bestiary-xmm.json"],{"XPHB","XMM"},False)]
 data={f:load(f) for _,_,fs,_,_ in specs for f in fs}
 originals={f:json.dumps(d,ensure_ascii=False,sort_keys=True) for f,d in data.items()}
 native_index=collections.defaultdict(list)
 for kind,pack,fs,allowed,show in specs:
  for f in fs:
   for r in data[f].get(kind,[]):
    if r.get("source") in allowed:native_index[(pack,normalize(r["name"]))].append((kind,f,r))
 report={};seen=collections.defaultdict(set);records=[]
 for kind,pack,fs,allowed,show in specs:
  tally=collections.Counter()
  idx=collections.defaultdict(list)
  for en,row in packs[pack].items():idx[normalize(en)].append((en,row))
  for f in fs:
   for r in data[f].get(kind,[]):
    if r.get("source") not in allowed:continue
    # Rebuild derived overlays, including removing stale entries when the selected snapshot changes.
    if r.pop("foundryLabelSource",None):r.pop("nameZh",None)
    r.pop("foundryReferenceSource",None);r.pop("foundryReferenceZh",None)
    tally["native"]+=1;k=normalize(r["name"])
    choices=idx[k]
    if not choices:tally["no-match"]+=1;continue
    if len(choices)!=1 or len(native_index[(pack,k)])!=1:tally["ambiguous"]+=1;continue
    en,row=choices[0];z=label(en,row)
    if not z:tally["invalid-label"]+=1;continue
    tally["exact-label"]+=1;seen[pack].add(en)
    # Feature names are not a sufficient semantic identifier, even when unique.
    apply_label=kind not in ("classFeature","subclassFeature")
    if r.get("nameZh") and not r.get("foundryLabelSource"):tally["canonical-preserved"]+=1
    elif apply_label:
     r["nameZh"]=z;r["foundryLabelSource"]=pack+":"+meta[pack]["sha256"];tally["new-label"]+=1
    body,state=plain(row.get("description"))
    tally[state]+=1
    if show and body and not r.get("bodyZh"):
     r["foundryReferenceZh"]=body;r["foundryReferenceSource"]=pack+":"+meta[pack]["sha256"]
     tally["reference-display"]+=1
    records.append({"kind":kind,"source":r["source"],"name":r["name"],"pack":pack,"match":en,"label":z,"bodyState":state,"applyLabel":apply_label})
  report[kind]=dict(tally)
 # Cross-reference monster feature matches are review candidates only; actor-specific
 # attack stats and named effects require actor scope and native source.
 features=packs["monsterfeatures24"]
 native_traits=collections.Counter()
 for f in [C/"data/bestiary/bestiary-xphb.json",C/"data/bestiary/bestiary-xmm.json"]:
  for mon in data[f].get("monster",[]):
   for prop in ("trait","action","bonus","reaction","legendary","mythic"):
    for t in mon.get(prop,[]):
     if isinstance(t,dict) and t.get("name"):native_traits[normalize(t["name"])]+=1
 review={"monsterFeaturesExactName":sum(normalize(k) in native_traits for k in features),
 "bookPages":sum(len(x.get("pages",{})) for x in packs["content24"].values()),
 "tableResults":sum(len(x.get("results",{})) for x in packs["tables24"].values()),
 "effects":len(packs["effects"])}
 # Ensure all original fields remain byte-equivalent at JSON semantic level.
 additions={"nameZh","foundryLabelSource","foundryReferenceZh","foundryReferenceSource"}
 for f,d in data.items():
  original=json.loads(originals[f])
  for k,v in d.items():
   if not isinstance(v,list):assert v==original[k];continue
   assert len(v)==len(original[k])
   for x,y in zip(v,original[k]):
    if not isinstance(x,dict):assert x==y;continue
    assert {k:v for k,v in x.items() if k not in additions}=={k:v for k,v in y.items() if k not in additions}
    if y.get("nameZh") and not y.get("foundryLabelSource"):assert x.get("nameZh")==y["nameZh"]
  if args.apply and json.dumps(d,ensure_ascii=False,sort_keys=True)!=originals[f]:write(f,d)
 out={"sourceRoot":str(source),"sourceFiles":meta,"categories":report,"review":review,"nativeFieldsPreserved":True,"applied":args.apply,"records":records}
 write(P/"foundry-reuse-report.json",out)
 print(json.dumps({k:v for k,v in out.items() if k!="records"},ensure_ascii=True,indent=2))
if __name__=="__main__":main()
