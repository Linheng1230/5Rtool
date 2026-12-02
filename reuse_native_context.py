"""Context-qualified reference projection for original book and monster views.
Never modify native English entries, rolls, entity IDs or class/actor statistics.
"""
from reuse_foundry_translations import ROOT,P,C,load,write,plain,label,normalize
from pathlib import Path
import collections,hashlib,re,json
S=Path(load(P/"foundry-reuse-report.json")["sourceRoot"])
def pack(n):
 f=S/("dnd5e."+n+".json")
 raw=f.read_bytes()
 assert hashlib.sha256(raw).hexdigest()==load(P/"foundry-reuse-report.json")["sourceFiles"][n]["sha256"]
 return json.loads(raw.decode("utf-8-sig"))["entries"]
journal=pack("content24");actors=pack("actors24")
def walk(x,path=()):
 if isinstance(x,dict):
  n=x.get("name");path=path+(n,) if isinstance(n,str) else path
  yield x,path
  for child in x.get("entries",[]):yield from walk(child,path)
 elif isinstance(x,list):
  for v in x:yield from walk(v,path)
# Only exact original book context, explicitly limited to verified chapters.
groups={
 "XPHB":{"D20 Tests":1,"Social Interaction":1,"Combat":1,"Damage and Healing":1,"Exploration":1,"Rules Glossary":10,"Mounts and Vehicles":6},
 "XDMG":{"The Basics":0,"Magic Items":6}
}
book_report={};counts=collections.Counter()
for src,groups_for_book in groups.items():
 f=C/"data/book"/("book-"+src.lower()+".json");d=load(f)
 # Remove only this adapter's projection; keep all original section IDs and data.
 for ch in d["data"]:ch.pop("foundryBookReferences",None)
 for group,ix in groups_for_book.items():
  ch=d["data"][ix];nodes=list(walk(ch))
  parents=[(x,path) for x,path in nodes if path and path[-1]==group and x.get("name")==group]
  if len(parents)!=1:
   counts["group-held"]+=1;continue
  parent,base=parents[0]
  scoped=list(walk(parent))
  for en,row in journal[group]["pages"].items():
   counts["book-page-candidates"]+=1
   matches=[x for x,path in scoped if x.get("name")==en and x.get("id")]
   if len(matches)!=1:
    counts["book-page-unmatched"]+=1;continue
   zh=label(en,row);body,status=plain(row.get("text"))
   if not zh or not body:
    counts["book-page-held"]+=1;continue
   ch.setdefault("foundryBookReferences",[]).append({"sectionId":matches[0]["id"],"name":en,"nameZh":zh,"text":body,"journal":group})
   counts["book-page-mapped"]+=1
 write(f,d)
 book_report[src]=[{"chapter":i,"references":len(x.get("foundryBookReferences",[]))} for i,x in enumerate(d["data"]) if x.get("foundryBookReferences")]
# Actor-specific item names: match unique actor and unique action/trait within the actor.
# Do not map global monster feature names or apply an attack's Foundry activity/effect.
files=[C/"data/bestiary/bestiary-xphb.json",C/"data/bestiary/bestiary-xmm.json"]
data={f:load(f) for f in files}
ident=collections.Counter(normalize(x["name"]) for d in data.values() for x in d["monster"])
for f,d in data.items():
 for mon in d["monster"]:
  mon.pop("foundryActorReferences",None)
  if ident[normalize(mon["name"])]!=1 or mon.get("source") not in ("XPHB","XMM"):continue
  row=actors.get(mon["name"],{})
  if not label(mon["name"],row):continue
  items=row.get("items",{})
  if not isinstance(items,dict):continue
  candidates=[(prop,x) for prop in ("trait","action","bonus","reaction","legendary","mythic") for x in mon.get(prop,[]) if isinstance(x,dict) and x.get("name")]
  ncount=collections.Counter(x["name"] for prop,x in candidates)
  for prop,x in candidates:
   en=x["name"]
   if ncount[en]!=1 or en not in items:continue
   z=label(en,items[en])
   if not z:continue
   body,status=plain(items[en].get("description"))
   # Reference names are useful even if the body requires dynamic actor values.
   mon.setdefault("foundryActorReferences",[]).append({"name":en,"nameZh":z,"section":prop,"text":body})
   counts["actor-action-labels"]+=1
   if body:counts["actor-reference-bodies"]+=1
  if mon.get("foundryActorReferences"):counts["actors-mapped"]+=1
 write(f,d)
# Compare native JSON against immutable archive, allowing only explicit projections.
inv=load(P/"native-archive-inventory.json")
O=Path(next(x["extracted"] for x in inv if x["edition"]=="5R_2024" and not x["withImages"]))
skip={"nameZh","foundryLabelSource","foundryReferenceSource","foundryReferenceZh","foundryBookReferences","foundryActorReferences","foundryTableReference"}
def clean(x):
 if isinstance(x,dict):return {k:clean(v) for k,v in x.items() if k not in skip}
 if isinstance(x,list):return [clean(v) for v in x]
 return x
for f in files+[C/"data/book/book-xphb.json",C/"data/book/book-xdmg.json"]:
 assert clean(load(f))==clean(load(O/f.relative_to(C))),f.name
# Existing renderer: one collapsed reference panel; never alter the original chapter or action output.
def patch(fn,old,new):
 f=C/"js"/fn;s=f.read_text(encoding="utf8")
 if new in s:return
 assert s.count(old)==1,(fn,s.count(old))
 f.write_text(s.replace(old,new,1),encoding="utf8",newline="\n")
patch("render.js","static getFoundryReferenceHtml (ent) {",'''static getFoundryContextHtml (refs, title) {
		if (!Array.isArray(refs) || !refs.length) return "";
		const esc = text => String(text).replace(/[&<>"']/g, ch => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[ch]));
		return '<details class="five-r-context-reference ve-my-2"><summary>'+esc(title)+' ('+refs.length+')</summary><p>既有譯文參考・原文及規則數值仍以原生資料與官方勘誤為準。</p>'+refs.map(r=>'<details class="five-r-context-entry"><summary>'+esc(r.nameZh)+' '+esc(r.name)+'</summary><div style="white-space:pre-wrap;line-height:1.7">'+esc(r.text || "原生數值與動態引用未轉換，請參考下方原文。")+'</div></details>').join("")+'</details>';
	}
	static getFoundryReferenceHtml (ent) {''')
patch("bookutils.js",'// If there is no source, we\'re probably in the Quick Reference, so avoid adding the "Excluded" text, as this is a composite source.','''const foundryRefs = ixChapter === -1 ? data.flatMap(d => d.foundryBookReferences || []) : data[ixChapter]?.foundryBookReferences;
			if (foundryRefs?.length) textStack.unshift(Renderer.utils.getFoundryContextHtml(foundryRefs, "本章既有繁中譯文"));
			// If there is no source, we're probably in the Quick Reference, so avoid adding the "Excluded" text, as this is a composite source.''')
# Attach actor references only at first native section carrying action or trait. No changes to action data.
patch("render-bestiary.js",'ptHeader ||= mon ? Renderer.monster.getSectionIntro(mon, {prop}) : "";','''ptHeader ||= mon ? Renderer.monster.getSectionIntro(mon, {prop}) : "";
		if (mon?.foundryActorReferences && ["trait","action","bonus","reaction","legendary","mythic"].includes(prop)) {
			const refs = mon.foundryActorReferences.filter(r => r.section === prop);
			if (refs.length) renderStack.unshift(Renderer.utils.getFoundryContextHtml(refs, "既有繁中能力參考"));
		}''')
report={"counts":dict(counts),"books":book_report,"nativeFieldsPreserved":True,"source":str(S)}
write(P/"native-context-report.json",report)
print(json.dumps(report,ensure_ascii=True),flush=True)
