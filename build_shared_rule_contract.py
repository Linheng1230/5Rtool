"""Versioned shared rules identity and verified-field projection.
Use the exact deployed creator data, existing native mapping, no new prose.
No production creator mutation; all outputs are review candidates.
"""
from pathlib import Path
import json,hashlib,re,urllib.request
R=Path(__file__).resolve().parent
P=R/"private-data"
C=P/"native-candidates/5R_2024"
OUT=P/"shared-rule-contract"
SHA="ffc2f24deff9234ca8003ed63a22ce16cbf6f32f"
def sha(b):return hashlib.sha256(b).hexdigest()
def read(p):return json.loads(p.read_text(encoding="utf8"))
def write(p,obj):
 p.parent.mkdir(parents=True,exist_ok=True)
 p.write_bytes(json.dumps(obj,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode("utf8"))
def fetch(rel):
 u="https://raw.githubusercontent.com/Linheng1230/TRPG_playercheet/"+SHA+"/assets/data/"+rel
 v="https://linheng1230.github.io/TRPG_playercheet/assets/data/"+rel
 a=urllib.request.urlopen(u,timeout=20).read()
 b=urllib.request.urlopen(v,timeout=20).read()
 assert a==b,rel
 return a
raw=fetch("spells-phb-2024.js")
bodyraw=fetch("spell-rules-2024.js")
def parse(b,key):
 s=b.decode("utf-8-sig")
 m=re.search(r"globalThis\."+re.escape(key)+r"\s*=\s*",s)
 assert m,key
 return json.JSONDecoder().raw_decode(s[m.end():])[0]
rows=parse(raw,"SPELLS_2024_TUPLES")
bodies=parse(bodyraw,"SPELLS_2024_FULL_RULES")
byid={r[0]:r for r in rows}
byname={r["name"]:r for r in read(C/"data/spells/spells-xphb.json")["spell"]}
prev=read(P/"creator-spell-bridge.json")
full=read(C/"rule-links.json")["entries"]
public=read(R/"release/rule-links.json")["entries"]
assert len(byid)==len(byname)==len(prev["identities"])==len(full)==391
out=[];conflicts=[];aliases=[];bodycount=0
for m in prev["identities"]:
 r=byid[m["creatorId"]];n=byname[m["name"]]
 assert n["source"]=="XPHB" and r[4]==n["level"] and r[3]==n["nameZh"]
 assert full[r[0]]["hash"]==m["nativeHash"]
 if r[2]!=n["name"]:aliases.append({"id":r[0],"creatorName":r[2],"nativeName":n["name"]})
 school=n["school"] if n["school"]==r[5] else None
 if school is None:conflicts.append({"id":r[0],"native":n["school"],"creator":r[5]})
 digest=sha(bodies[r[0]].encode("utf8")) if n.get("bodyZh") and n["bodyZh"]==bodies.get(r[0]) else None
 if digest:bodycount+=1
 entry={"id":r[0],"key":"2024:spell:XPHB:"+r[0],"edition":"2024","kind":"spell","source":"XPHB","name":n["name"],"nameZh":r[3],"creatorName":r[2],"level":r[4],"school":school,"schoolStatus":"matched" if school else "review","nativeHash":m["nativeHash"],"translationStatus":"same-existing-body" if digest else "review","translationSha256":digest}
 # Current public release is a strict subset; never link to unavailable records.
 if r[0] in public:entry["publicHash"]=public[r[0]]["hash"]
 out.append(entry)
assert len(out)==391 and len(conflicts)==7 and len(aliases)==5 and bodycount==384
assert len({e["key"] for e in out})==391
# A single contract record projects to both existing formats. Preserve save IDs,
# untouched tuple fields and native data; no replacement of disputed fields.
for e in out:
 r=byid[e["id"]];n=byname[e["name"]]
 assert [e["nameZh"],e["level"]]==[r[3],r[4]]==[n["nameZh"],n["level"]]
 if e["school"]:assert e["school"]==r[5]==n["school"]
 if "publicHash" in e:assert public[e["id"]]["hash"]==e["publicHash"]
records={"schemaVersion":1,"scope":"spell identity, names, level and matched school; no full mechanics certification","edition":"2024","source":"XPHB","records":sorted(out,key=lambda e:e["id"])}
payload=json.dumps(records,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode("utf8")
digest=sha(payload)
file="spells-2024."+digest+".json"
OUT.mkdir(exist_ok=True)
(OUT/file).write_bytes(payload)
manifest={"schemaVersion":1,"revision":digest,"file":file,"sha256":digest,"count":391,"creatorRevision":SHA,"creatorTupleSha256":sha(raw),"creatorBodySha256":sha(bodyraw),"nativeSha256":sha((C/"data/spells/spells-xphb.json").read_bytes()),"publicCount":sum("publicHash" in e for e in out),"matchedSchool":384,"heldSchool":7,"sameExistingBody":bodycount,"translationBodiesIncluded":False}
write(OUT/"manifest.json",manifest)
write(P/"shared-rule-contract-report.json",{"manifest":manifest,"conflicts":conflicts,"aliases":aliases,"checks":{"identities":391,"uniqueKeys":391,"namesAndLevels":391,"matchedSchool":384,"heldSchool":7,"existingBodyHash":384,"publicLinks":manifest["publicCount"],"sourceLiveBytes":2},"creatorWrites":0})
print(json.dumps(manifest,ensure_ascii=True),flush=True)
