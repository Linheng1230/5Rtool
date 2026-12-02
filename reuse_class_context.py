"""Private class feature references with native identity and scoped Foundry evidence."""
from reuse_foundry_translations import ROOT,P,C,load,write,plain,label,normalize
from pathlib import Path
import collections,hashlib,json
report=load(P/"foundry-reuse-report.json");S=Path(report["sourceRoot"])
def pack(n):
 f=S/("dnd5e."+n+".json");raw=f.read_bytes()
 assert hashlib.sha256(raw).hexdigest()==report["sourceFiles"][n]["sha256"]
 return json.loads(raw.decode("utf-8-sig"))["entries"]
classes=pack("classes24");actors=pack("actors24")
files=sorted((C/"data/class").glob("class-*.json"))
data={f:load(f) for f in files}
cl={r["name"] for d in data.values() for r in d.get("class",[]) if r.get("source")=="XPHB"}
sc={(r["className"],r["shortName"]):r["name"] for d in data.values() for r in d.get("subclass",[]) if r.get("source")=="XPHB"}
by=collections.defaultdict(list)
for f,d in data.items():
 for kind in ("classFeature","subclassFeature"):
  for r in d.get(kind,[]):
   r.pop("foundryClassReferences",None)
   if r.get("source")=="XPHB" and r.get("classSource")=="XPHB":
    by[normalize(r["name"])].append((kind,r))
ctx=collections.defaultdict(list)
for key,actor in actors.items():
 items=actor.get("items",{})
 parents=cl & items.keys()
 if len(parents)!=1:continue
 parent=next(iter(parents))
 if not label(parent,items[parent]):continue
 subs={n for (c,_),n in sc.items() if c==parent and n in items and label(n,items[n])}
 if len(subs)>1:continue
 subclass=next(iter(subs),None)
 for n,row in items.items():
  z=label(n,row)
  if z:ctx[(parent,None,n)].append((key,z,row))
  if z and subclass:ctx[(parent,subclass,n)].append((key,z,row))
counts=collections.Counter();mapped=[]
for key,choices in by.items():
 for kind,r in choices:
  counts["native"]+=1
  en=r["name"];row=classes.get(en)
  if not row or not label(en,row):counts["no-exact-label"]+=1;continue
  # Hold shared names, even when a PC uses them: level-specific identity is not established.
  if len(choices)!=1:counts["ambiguous-native"]+=1;continue
  parent=r["className"]
  sub=sc.get((parent,r.get("subclassShortName"))) if kind=="subclassFeature" else None
  if kind=="subclassFeature" and (not sub or r.get("subclassSource")!="XPHB"):
   counts["scope-held"]+=1;continue
  z=label(en,row)
  ev=[(k,v) for k,n,v in ctx[(parent,sub,en)] if n==z]
  if not ev:counts["scope-held"]+=1;continue
  body,status=plain(row.get("description"))
  # Readable body stays a reference, not a mechanical replacement.
  r["foundryClassReferences"]=[{"name":en,"nameZh":z,"text":body,"provenance":"classes24:"+report["sourceFiles"]["classes24"]["sha256"]}]
  mapped.append({"class":parent,"subclass":sub,"level":r["level"],"name":en,"actors":[k for k,_ in ev],"bodyState":status})
  counts["mapped"]+=1
  counts[kind]+=1
  if body:counts["readable-body"]+=1
# Verify source preservation before writes.
inv=load(P/"native-archive-inventory.json")
O=Path(next(x["extracted"] for x in inv if x["edition"]=="5R_2024" and not x["withImages"]))
skip={"nameZh","foundryLabelSource","foundryReferenceSource","foundryReferenceZh","foundryClassReferences"}
def clean(x):
 if isinstance(x,dict):return {k:clean(v) for k,v in x.items() if k not in skip}
 if isinstance(x,list):return [clean(v) for v in x]
 return x
for f,d in data.items():
 assert clean(d)==clean(load(O/f.relative_to(C))),f.name
for f,d in data.items():write(f,d)
# Collect contextual references from nested native feature entries, not from unrelated entities.
p=C/"js/render.js";s=p.read_text(encoding="utf8")
anchor="static getFoundryContextHtml (refs, title) {"
helper='''static getFoundryClassContextHtml (ent) {
		const refs = [];
		const seen = new Set();
		const walk = node => {
			if (Array.isArray(node)) { node.forEach(walk); return; }
			if (!node || typeof node !== "object") return;
			for (const ref of node.foundryClassReferences || []) {
				const key = JSON.stringify([ref.name, ref.provenance]);
				if (seen.has(key)) continue;
				seen.add(key); refs.push(ref);
			}
			walk(node.entries);
		};
		walk(ent);
		return this.getFoundryContextHtml(refs, "????????");
	}
	'''
if helper not in s:
 assert s.count(anchor)==1
 p.write_text(s.replace(anchor,helper+anchor,1),encoding="utf8",newline="\n")
p=C/"js/classes.js";s=p.read_text(encoding="utf8")
for target,render in [("feature",'renderer.render(Renderer.class.getDisplayNamedClassFeatureEntry(feature, {styleHint}))'),("toRender",'renderer.render(Renderer.class.getDisplayNamedSubclassFeatureEntry(toRender, {styleHint, isEditionMismatch}))')]:
 new=render+f' + Renderer.utils.getFoundryClassContextHtml({target})'
 prev=render+f' + Renderer.utils.getFoundryContextHtml({target}.foundryClassReferences, "????????")'
 if new in s:continue
 if prev in s:s=s.replace(prev,new,1)
 else:
  assert s.count(render)==1
  s=s.replace(render,new,1)
p.write_text(s,encoding="utf8",newline="\n")
write(P/"class-context-report.json",{"counts":dict(counts),"records":mapped,"nativeFieldsPreserved":True})
print(dict(counts),flush=True)
