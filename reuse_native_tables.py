"""Reuse existing roll-table translations by verified source/parent and exact roll ranges.
Native roll cells, results, links and CSV export are never changed.
"""
from reuse_foundry_translations import ROOT,P,C,load,write,plain,label
from pathlib import Path
import json,hashlib,re,collections,copy
report=load(P/"foundry-reuse-report.json")
src=Path(report["sourceRoot"])/"dnd5e.tables24.json"
raw=src.read_bytes();digest=hashlib.sha256(raw).hexdigest()
assert digest==report["sourceFiles"]["tables24"]["sha256"]
pack=json.loads(raw.decode("utf-8-sig"))["entries"]
D=C/"data"
files=["generated/gendata-tables.json","items.json","spells/spells-xphb.json","book/book-xphb.json","book/book-xdmg.json","bestiary/fluff-bestiary-xmm.json"]
data={f:load(D/f) for f in files}
def walk(x):
 if isinstance(x,dict):
  yield x
  for k,v in x.items():
   if k!="foundryTableReference":yield from walk(v)
 elif isinstance(x,list):
  for v in x:yield from walk(v)
def strip(x,keys):
 if isinstance(x,dict):return {k:strip(v,keys) for k,v in x.items() if k not in keys}
 if isinstance(x,list):return [strip(v,keys) for v in x]
 return x
original_data=copy.deepcopy(data)
for d in data.values():
 for x in walk(d):x.pop("foundryTableReference",None)
before=copy.deepcopy(data)
def interval(v,sides):
 if isinstance(v,dict) and v.get("type")=="cell":
  r=v.get("roll",{})
  a,b=(r["exact"],r["exact"]) if "exact" in r else (r.get("min"),r.get("max"))
 elif isinstance(v,str):
  m=re.fullmatch(r"\s*(\d+)(?:\s*[-–—]\s*(\d+))?\s*",v)
  if not m:return None
  a,b=int(m[1]),int(m[2] or m[1])
 else:return None
 if sides==100:a=100 if a==0 else a;b=100 if b==0 else b
 if not isinstance(a,int) or not isinstance(b,int) or not 1<=a<=b<=sides:return None
 return a,b
def signature(t):
 return json.dumps([t.get("colLabels"),t.get("rows")],sort_keys=True,ensure_ascii=False,separators=(",",":"))
# Explicit source-scoped parent identities; no similarity matching.
specs=[
 ("table","Mixing Potions; Potion Miscibility","XDMG","Potion Miscibility"),
 ("table","Wand of Wonder Effects","XDMG","Wand of Wonder Effects"),
 ("item","Amulet of the Planes","XDMG","Amulet of the Planes Destination"),
 ("item","Bag of Beans","XDMG","Bag of Beans Effect"),
 ("item","Candle of Invocation","XDMG","Candle of Invocation: Outer Plane Destination"),
 ("item","Deck of Illusions","XDMG","Deck of Illusions"),
 ("item","Efreeti Bottle","XDMG","Efreeti Bottle"),
 ("item","Hat of Many Spells","XDMG","Hat of Many Spells"),
 ("item","Iron Flask","XDMG","Iron Flask Contents"),
 ("item","Necklace of Prayer Beads","XDMG","Necklace of Prayer Beads Type"),
 ("item","Robe of Useful Items","XDMG","Robe of Useful Items"),
 ("item","Sphere of Annihilation","XDMG","Sphere of Annihilation Interaction Results"),
 ("item","Trinket","XPHB","Trinkets"),
 ("item","Wand of Wonder","XDMG","Wand of Wonder Effects"),
 ("spell","Confusion","XPHB","Confusion Behavior"),
 ("spell","Prismatic Spray","XPHB","Prismatic Rays")]
# XMM tables are stored in monster-family fluff, not the stat block.
for parent,caption in [
 ("Animated Objects","Animated Object Catalysts"),("Bandits","Bandit Motivations"),
 ("Cultists","Cultist Agendas"),("Doppelganger","Doppelganger Deceptions"),
 ("Fire Elemental","Fire Elemental Compositions"),("Gelatinous Cube","Gelatinous Cube Debris"),
 ("Incubus","Incubus Nightmares"),("Mages","Mage Roles"),("Minotaur of Baphomet","Minotaur Mazes"),
 ("Owlbears","Owlbear Den Features"),("Pseudodragon","Pseudodragon Treats"),
 ("Shadow","Shadow Shapes"),("Skeletons","Skeleton Pantomimes"),("Stirges","Stirge Roosts"),
 ("Stone Golem","Stone Golem Orders"),("Succubus","Succubus Temptations"),
 ("Vampires","Vampire Resting Places"),("Warriors","Warrior Roles"),("Wraith","Wraith Manifestations")]:
 specs.append(("monsterFluff",parent,"XMM",caption))
paths={"table":files[0],"item":files[1],"spell":files[2],"monsterFluff":files[5]}
counts=collections.Counter();results=[];mapped={};held=[]
def readable(v):
 if isinstance(v,dict):
  name=v.get("name") or v.get("text")
  description=v.get("description")
  if isinstance(name,str) and isinstance(description,str):v=name+"\n"+description
  else:v=name
 if not isinstance(v,str):return None,"non-text"
 # Static dice command only, retain explicit damage type and never execute.
 v=re.sub(r"\[\[/damage\s+(\d+d\d+(?:[+-]\d+)?)\s+type=([a-z]+)\]\]",r"\1 (\2)",v)
 return plain(v)
for kind,name,source,key in specs:
 entities=[x for x in data[paths[kind]].get(kind,[]) if x.get("name")==name and x.get("source")==source]
 if len(entities)!=1:held.append((name,"identity"));continue
 entity=entities[0]
 tables=[entity] if kind=="table" else [x for x in walk(entity.get("entries",[])) if x.get("type")=="table"]
 row=pack[key];z=label(key,row);options=[]
 for t in tables:
  if kind=="monsterFluff" and t.get("caption")!=key:continue
  cols=t.get("colLabels",[])
  m=re.fullmatch(r"(?:\{@dice )?1d(\d+)\}?",str(cols[0]) if cols else "")
  if not m or not z:continue
  sides=int(m[1]);native=[interval(x[0],sides) if isinstance(x,list) and x else None for x in t.get("rows",[])]
  pairs=[(interval(k,sides),v) for k,v in row.get("results",{}).items()]
  if None in native or any(k is None for k,v in pairs):continue
  if len(native)!=len(set(native)) or len(pairs)!=len({k for k,v in pairs}) or set(native)!={k for k,v in pairs}:continue
  # Full unambiguous partition; no inferred row order or probabilities.
  if sorted(n for a,b in native for n in range(a,b+1))!=list(range(1,sides+1)):continue
  options.append((t,sides,native,dict(pairs)))
 if len(options)!=1:held.append((name,"range mismatch or ambiguous"));continue
 t,sides,ranges,ref=options[0]
 out=[]
 for a,b in ranges:
  body,state=readable(ref[(a,b)])
  out.append({"range":str(a) if a==b else f"{a}–{b}","name":key,"nameZh":z,"text":body})
  counts["rows"]+=1
  if body:counts["readable"]+=1
  else:counts["heldRows"]+=1
 overlay={"name":key,"nameZh":z,"dice":f"1d{sides}","rows":out,"provenance":"tables24:"+digest}
 t["foundryTableReference"]=overlay
 mapped[(source,signature(t))]=overlay
 results.append({"kind":kind,"name":name,"source":source,"table":key,"rows":len(out),"readable":sum(bool(x["text"]) for x in out)})
 counts["mappedLocations"]+=1
# Identical native table content in a book may reuse the same projection only in the same source.
for file,source in [(files[3],"XPHB"),(files[4],"XDMG")]:
 for t in walk(data[file]):
  if t.get("type")!="table":continue
  overlay=mapped.get((source,signature(t)))
  if overlay:
   t["foundryTableReference"]=copy.deepcopy(overlay);counts["bookCopies"]+=1
# Prove no native data changed, including every roll range and every cell.
for file,d in data.items():
 assert strip(d,{"foundryTableReference"})==before[file],file
 if d!=original_data[file]:write(D/file,d)
# Reference UI after the native table, not in a rollable row or a CSV column.
p=C/"js/render.js";s=p.read_text(encoding="utf8")
old='textStack[0] += "</table>";\n\n\t\tif (entry.outro)'
new='textStack[0] += "</table>";\n\t\tif (entry.foundryTableReference) textStack[0] += Renderer.utils.getFoundryTableReferenceHtml(entry.foundryTableReference);\n\n\t\tif (entry.outro)'
if new not in s:
 assert s.count(old)==1;s=s.replace(old,new,1)
anchor="static getFoundryContextHtml (refs, title) {"
helper='''static getFoundryTableReferenceHtml (ref) {
		if (!ref || !Array.isArray(ref.rows)) return "";
		const esc = value => String(value).replace(/[&<>"']/g, ch => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[ch]));
		return '<details class="five-r-table-reference ve-my-2"><summary>'+esc(ref.nameZh)+'（既有繁中擲骰表參考）</summary><p>原版擲骰及區間不變；既有譯文待校訂，動態引用不執行。</p>'+ref.rows.map(r=>'<div class="five-r-table-reference-row ve-py-1" data-range="'+esc(r.range)+'"><b>'+esc(r.range)+'</b> '+esc(r.text || "譯文含未解析引用，請使用原文。")+'</div>').join("")+'</details>';
	}
	'''
if helper not in s:
 assert s.count(anchor)==1;s=s.replace(anchor,helper+anchor,1)
p.write_text(s,encoding="utf8",newline="\n")
counts["uniqueTables"]=len({r["table"] for r in results})
# Table names are display/search aliases only. Preserve native hashes and sort keys.
p=C/"js/tables.js";s=p.read_text(encoding="utf8")
for old,new in [
 ('<span class="ve-bold ve-col-9-5 ve-px-1">${it.name}</span>','<span class="ve-bold ve-col-9-5 ve-px-1">${it.foundryTableReference ? (it.foundryTableReference.nameZh+" "+it.name).qq() : it.name}</span>'),
 ('\n\t\t\tit.name,\n\t\t\t{\n\t\t\t\thash,\n\t\t\t\tsource,','\n\t\t\t(it.foundryTableReference ? it.foundryTableReference.nameZh+" "+it.name : it.name),\n\t\t\t{\n\t\t\t\thash,\n\t\t\t\tsource,')]:
 if new in s:continue
 assert s.count(old)==1,(old,s.count(old));s=s.replace(old,new,1)
p.write_text(s,encoding="utf8",newline="\n")
write(P/"native-table-reference-report.json",{"counts":dict(counts),"mapped":results,"held":held,"unmappedSourceKeys":sorted(set(pack)-{r["table"] for r in results}),"nativeFieldsPreserved":True})
print(json.dumps({"counts":dict(counts),"held":held,"mapped":results},ensure_ascii=True),flush=True)
