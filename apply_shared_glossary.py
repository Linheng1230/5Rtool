from pathlib import Path
import json, hashlib, re, collections, urllib.request, html
R=Path(__file__).resolve().parent; P=R/"private-data"; C=P/"native-candidates/5R_2024"
SHA="78a7eaa7428bf0eb2567735b553afb0d3898295c"
raw=(P/("glossary-"+SHA+".js")).read_bytes()
assert hashlib.sha256(raw).hexdigest()=="2ae548072743759b4bfb37d4a1fbd670039d7479ba4cb0959f585da96d508c0f"
g=json.loads(raw.decode("utf-8-sig").split("=",1)[1].strip().rstrip(";"))
def norm(s):return re.sub(r"[^a-z0-9]","",s.lower())
def load(f):return json.loads(f.read_text(encoding="utf8"))
def write(f,x):f.write_text(json.dumps(x,ensure_ascii=False,separators=(",",":")),encoding="utf8",newline="\n")
# Only source-qualified exact matches, explicit spelling alias for Wild Heart.
spec={"class":(list((C/"data/class").glob("class-*.json")),"classes"),
"subclass":(list((C/"data/class").glob("class-*.json")),"subclasses"),
"race":([C/"data/races.json"],"races"),
"background":([C/"data/backgrounds.json"],"backgrounds"),
"feat":([C/"data/feats.json"],"feats"),
"optionalfeature":([C/"data/optionalfeatures.json"],"optionalFeatures"),
"item":([C/"data/items.json"],"items"),
"baseitem":([C/"data/items-base.json"],"items")}
lookups={}
for typ,(_,cat) in spec.items():
 lookup=collections.defaultdict(list)
 for key,val in g[cat].items():
  en=val.get("en",key) if isinstance(val,dict) else key
  zh=val.get("zh") if isinstance(val,dict) else val
  if isinstance(zh,str) and zh.strip():lookup[norm(en)].append(zh)
 lookups[typ]=lookup
report={}
# Confirm exact source records are unchanged except added display field.
inv=load(P/"native-archive-inventory.json")
orig=Path(next(x["extracted"] for x in inv if x["edition"]=="5R_2024" and not x["withImages"]))
for typ,(files,cat) in spec.items():
 good=[];missing=[]
 for f in files:
  d=load(f)
  original=load(orig/f.relative_to(C))
  for x in d.get(typ,[]):
   if x.get("source")!="XPHB":continue
   name=x["name"];key=name
   if typ=="subclass":
    key=x["className"]+"|"+name
    key={"Barbarian|Path of the Wild Heart":"Barbarian|Path of Wild Heart","Paladin|Oath of the Ancients":"Paladin|Oath of Ancients","Sorcerer|Wild Magic Sorcery":"Sorcerer|Wild Magic"}.get(key,key)
   opts=lookups[typ][norm(key)]
   if len(opts)==1:
    x["nameZh"]=opts[0];good.append({"name":name,"source":x["source"],"zh":opts[0]})
   else:missing.append(name)
  strip=lambda rows:[{k:v for k,v in x.items() if k!="nameZh"} for x in rows]
  assert strip(d.get(typ,[]))==original.get(typ,[]),(typ,f.name)
  if d!=load(f):write(f,d)
 report[typ]={"mapped":len(good),"total":len(good)+len(missing),"missing":missing}
 print(typ,len(good),len(good)+len(missing),"missing",ascii(missing[:12]),flush=True)
# Magic item labels: source-qualified exact ID pairing from deployed creator assets.
def verified(name):
 url="https://raw.githubusercontent.com/linheng1230/TRPG_playercheet/"+SHA+"/assets/data/"+name
 with urllib.request.urlopen(url,timeout=20) as r: b=r.read()
 with urllib.request.urlopen("https://linheng1230.github.io/TRPG_playercheet/assets/data/"+name,timeout=20) as r: live=r.read()
 assert b==live,name
 print("verified",name,hashlib.sha256(b).hexdigest(),flush=True)
 return json.JSONDecoder().raw_decode(b.decode("utf-8-sig").split("Object.freeze(",1)[1])[0]
base=verified("magic-items-5r.js");zh=verified("magic-items-5r-zh.js")
by=collections.defaultdict(list)
for x in base:
 z=zh.get(x["id"],{}).get("nameZh")
 if z and x.get("source")=="XDMG":by[(x["name"],x["source"])].append(z)
f=C/"data/items.json";d=load(f);n=0;miss=[]
for x in d["item"]:
 if x["source"]!="XDMG":continue
 opts=by[(x["name"],x["source"])]
 if len(opts)==1:x["nameZh"]=opts[0];n+=1
 else:miss.append(x["name"])
assert [{k:v for k,v in x.items() if k!="nameZh"} for x in d["item"]]==load(orig/"data/items.json")["item"]
write(f,d)
report["magicItem"]={"mapped":n,"total":n+len(miss),"missing":miss}
print("magicItem",n,n+len(miss),flush=True)
# Native renderer already handles nameZh in detail headings. Keep hash, source and original name.
def patch(file,pairs):
 f=C/"js"/file;s=f.read_text(encoding="utf8")
 for a,b in pairs:
  if b in s:continue
  assert a in s,(file,a)
  s=s.replace(a,b)
 f.write_text(s,encoding="utf8",newline="\n")
for file,var in [("classes.js","cls"),("races.js","race"),("feats.js","feat"),("optionalfeatures.js","it")]:
 expr=var+'.nameZh ? `${'+var+'.nameZh} ${'+var+'.name}` : '+var+'.name'
 patch(file,[("${"+var+".name}","${"+expr+"}"),("\n\t\t\t"+var+".name,","\n\t\t\t"+expr+",")])
patch("backgrounds.js", [('const name = bg.name.replace("Variant ", "");','const name = bg.nameZh ? `${bg.nameZh} ${bg.name}` : bg.name.replace("Variant ", "");')])
patch("items.js",[("text: item.name}","text: item.nameZh ? `${item.nameZh} ${item.name}` : item.name}"),("\n\t\t\t\titem.name,","\n\t\t\t\t(item.nameZh ? `${item.nameZh} ${item.name}` : item.name),")])
patch("classes.js",[('dispName.txt(this._state.isShowScSources ? ClassesPage.getBaseShortName(sc) : sc.shortName);','dispName.txt(sc.nameZh ? `${sc.nameZh} ${sc.shortName}` : (this._state.isShowScSources ? ClassesPage.getBaseShortName(sc) : sc.shortName));'),("\n\t\t\tsc.name,","\n\t\t\t(sc.nameZh ? `${sc.nameZh} ${sc.name}` : sc.name),")])
(P/"shared-glossary-result.json").write_text(json.dumps({"revision":SHA,"categories":report,"originalMechanicalFieldsPreserved":True,"scope":"private native candidate only"},ensure_ascii=False,indent=2),encoding="utf8")
print("GLOSSARY_OVERLAY_PASS",flush=True)
