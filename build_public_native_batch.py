"""One batch of native public pages from the pinned program, using licensed SRD data.
Existing public release is input; stage separately, never copy private runtime data.
"""
from pathlib import Path
import json,zipfile,hashlib,re,shutil,urllib.parse,subprocess
from localize import html as localize,labels
ROOT=Path(__file__).resolve().parent
UP=ROOT/"upstream-local";OLD=ROOT/"release";OUT=ROOT/"private-data/public-native-batch"
PIN="d06d1dadee357857767b1e4da985df6609509bcf"
Z=ROOT/"private-data"/("hewnhero-srd-"+PIN+".zip")
assert hashlib.sha256(Z.read_bytes()).hexdigest()=="f529e3b0561c4828790067f11e874e2fc898cea45972a02b0b99eedd085f270d"
assert subprocess.check_output(["git","rev-parse","HEAD"],cwd=UP,text=True).strip()=="59e39dfbedd660ddaa044eed05972fe52c1b1f0c"
z=zipfile.ZipFile(Z);prefix=z.namelist()[0].split("/")[0]+"/"
def read(rel):return json.loads(z.read(prefix+rel))
def write(rel,s):
 p=OUT/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s,encoding="utf8",newline="\n")
def data(rel,d):write(rel,json.dumps(d,ensure_ascii=False,separators=(",",":")))
def load(rel):return json.loads((OUT/rel).read_text(encoding="utf8"))
def native(rel):return (UP/rel).read_text(encoding="utf8")
def select(d):
 return {k:([r for r in v if r.get("source")=="SRD52"] if isinstance(v,list) else v) for k,v in d.items()}
# Copy only previously released payload verified against its manifest.
import io
BASE="25063c7a3921bd176e4c992a147509613e0119b2"
with zipfile.ZipFile(io.BytesIO(subprocess.check_output(["git","archive","--format=zip",BASE],cwd=OLD))) as base_zip:
 old=json.loads(base_zip.read("release-manifest.json"))
 OUT.mkdir(exist_ok=True)
 for rel,digest in old.items():
  raw=base_zip.read(rel)
  assert hashlib.sha256(raw).hexdigest()==digest,rel
  dest=OUT/rel;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(raw)
# Source-declared CC BY data, avoid the pack's flavor text, artwork, Foundry
# exports, and generated cross-book spell lookup (contains non-SRD sources).
license_text=z.read(prefix+"LICENSE").decode("utf8")
assert "Creative Commons Attribution 4.0" in license_text
write("licenses/hewnhero-srd-LICENSE.txt",license_text)
book=read("data/book/book-srd52.json")
assert len(book["data"])==16 and not re.search(r'"type"\s*:\s*"image"',json.dumps(book))
meta=select(read("data/books.json"))
# Book index uses id/name/source.
assert len(meta["book"])==1 and meta["book"][0]["id"]=="SRD52"
meta["book"][0]["coverUrl"]="img/covers/srd52.svg"
data("data/books.json",meta);data("data/book/book-srd52.json",{"bookData":[{"id":"SRD52","source":"SRD52","data":book["data"]}]})
# Original plain typographic cover, not a copied commercial book image.
write("img/covers/srd52.svg",'<svg xmlns="http://www.w3.org/2000/svg" width="240" height="320" viewBox="0 0 240 320"><rect width="240" height="320" rx="4" fill="#263747"/><rect x="12" y="12" width="216" height="296" rx="3" fill="none" stroke="#c8bda5" stroke-width="2"/><g text-anchor="middle" fill="#fff" font-family="sans-serif"><text x="120" y="120" font-size="28">SRD</text><text x="120" y="156" font-size="28">5.2.1</text><text x="120" y="204" font-size="16">5Rtool</text></g></svg>')
data("data/generated/gendata-nav-adventure-book-index.json",{"book":meta["book"],"adventure":[]})
# Independently verify monster names against the pinned SRD Markdown.
source=ROOT/"private-data"
heads=set(re.findall(r"^#{2,6} (.+)$","\n".join((source/("srd-"+f)).read_text(encoding="utf8") for f in ["monsters-A-Z.md","animals.md"]),re.M))
monsters=[x for x in read("data/bestiary/bestiary-srd52.json")["monster"] if x["source"]=="SRD52" and x["name"] in heads]
assert len(monsters)==330 and len({x["name"] for x in monsters})==330
# Reuse established common terminology only (no private bodies).
glossary=source/"shared-glossary-result.json"
private=source/"native-candidates/5R_2024/data"
def name_index(files,key,src):
 return {x["name"]:x["nameZh"] for f in files for x in json.loads(f.read_text(encoding="utf8")).get(key,[]) if x.get("source")==src and x.get("nameZh")}
mon_names=name_index([private/"bestiary/bestiary-xmm.json"],"monster","XMM")
cl_names=name_index(list((private/"class").glob("class-*.json")),"class","XPHB")
# Do not reuse unreviewed reference names as authoritative; labels are search aliases.
for x in monsters:
 for k in ("hasToken","token","tokenUrl","tokenHref","soundClip","hasFluff","hasFluffImages"):x.pop(k,None)
 if x["name"] in mon_names:x["nameZh"]=mon_names[x["name"]]
data("data/bestiary/bestiary-srd52.json",{"monster":monsters})
data("data/bestiary/index.json",{"SRD52":"bestiary-srd52.json"})
data("data/bestiary/fluff-index.json",{})
data("data/bestiary/legendarygroups.json",read("data/bestiary/legendarygroups.json"))
data("data/bestiary/template.json",read("data/bestiary/template.json"))
classes=[];subs=[]
index=read("data/class/index.json")
for rel in index.values():
 d=select(read("data/class/"+rel))
 for x in d["class"]:
  if x["name"] in cl_names:x["nameZh"]=cl_names[x["name"]]
 classes+=d["class"];subs+=d["subclass"]
 data("data/class/"+rel,d)
assert len(classes)==12 and len(subs)==12
data("data/class/index.json",index);data("data/class/fluff-index.json",{})
# Four source-confirmed class options are omitted from the pack's reference
# indexes. Inline their actual SRD class paragraphs rather than importing PHB.
md=(source/"srd-classes.md").read_text(encoding="utf8")
def inline_option(name):
 if name in ("Blessed Warrior","Druidic Warrior"):
  m=re.search(r"(?m)^(?:\*\*|_)"+re.escape(name)+r"\.(?:\*\*|_) (.+)$",md)
  assert m,name
  text=m.group(1)
 else:
  m=re.search(r"(?ms)^#### "+re.escape(name)+r"\s*\n(.*?)(?=^#{2,6} |\Z)",md)
  assert m,name
  text=m.group(1).strip()
 return {"type":"entries","name":name,"entries":[re.sub(r"_([^_]+)_",r"{@i \1}",x.strip()) for x in text.split("\n\n") if x.strip()]}
missing={n+"|SRD52":inline_option(n) for n in ("Blessed Warrior","Druidic Warrior","Seeking Spell","Transmuted Spell")}
def resolve_options(x):
 if isinstance(x,list):return [resolve_options(y) for y in x]
 if isinstance(x,dict):
  ref=x.get("feat") if x.get("type")=="refFeat" else x.get("optionalfeature") if x.get("type")=="refOptionalfeature" else None
  if ref in missing:return missing[ref]
  return {k:resolve_options(v) for k,v in x.items()}
 return x
for rel in index.values():
 path="data/class/"+rel
 data(path,resolve_options(load(path)))
# Class option dependencies from the licensed pack, no commercial fallback.
data("data/optionalfeatures.json",select(read("data/optionalfeatures.json")))
data("data/fluff-optionalfeatures.json",{"optionalfeatureFluff":[]})
data("data/generated/gendata-variantrules.json",read("data/generated/gendata-variantrules.json"))
# Generic upstream encounter shapes are program templates, not book encounters.
enc=json.loads(subprocess.check_output(["git","show","HEAD:data/encounterbuilder.json"],cwd=UP))
assert all(x["source"]=="Generic" for x in enc["encounterShape"])
data("data/encounterbuilder.json",enc)
# Simple rule reference categories using the same licensed pack.
categories={"actions":("action",42),"conditionsdiseases":("condition",6),"variantrules":("variantrule",12),"tables":("table",24),"languages":("language",43)}
new_index=[]
def add(rows,cat):
 for x in rows:
  n=x.get("name")
  if not n:continue
  new_index.append({"c":cat,"u":urllib.parse.quote(n.lower(),safe="!'()*~-._")+"_srd52","s":2,"r2":1,"h":1,"n":(x.get("nameZh")+" " if x.get("nameZh") else "")+n})
add(monsters,1);add(classes,5)
for page,(kind,cat) in categories.items():
 d=select(read("data/"+page+".json"));data("data/"+page+".json",d);add(d[kind],cat)
 if page=="conditionsdiseases":
  add(d["disease"],21);add(d["status"],49)
  data("data/fluff-conditionsdiseases.json",{"conditionFluff":[],"diseaseFluff":[],"statusFluff":[]})
 if page=="languages":data("data/fluff-languages.json",{"languageFluff":[]})
data("data/generated/gendata-tables.json",read("data/generated/gendata-tables.json"))
idx=load("search/index.json");idx["m"]["s"]["SRD52"]=2
for x in new_index:x["id"]=len(idx["x"]);idx["x"].append(x)
data("search/index.json",idx)
# One native program dependency closure, preserving existing patched code.
pages=["books","book","classes","bestiary","actions","conditionsdiseases","variantrules","tables","languages"]
scripts=[]
for page in pages:
 s=localize(native(page+".html"))
 if page=="book":s=re.sub(r'<tr><td colspan="6" class="ve-muted">What the fuck[^\n]*?</td></tr>','',s)
 s=re.sub(r'^.*<link rel="(?:icon|apple-touch-icon|mask-icon|manifest|search)"[^>]*>.*\n','',s,flags=re.M)
 s=re.sub(r'^.*<meta name="msapplication-config"[^>]*>.*\n','',s,flags=re.M)
 s=re.sub(r'(?m)^.*<link rel="stylesheet" href="css/fontawesome[.]css">.*\n','',s)
 s=s.replace("</head>",'<link rel="icon" href="data:,">\n</head>')
 s=s.replace("</header>",'</header><div class="container ve-small ve-py-1">SRD 5.2.1 ｜ 公開授權規則，不含完整商業書籍。 <a href="index.html#license">來源與授權</a></div>',1)
 assert "noindex, nofollow, noarchive" in s
 write(page+".html",s)
 scripts.extend(re.findall(r'<script[^>]+src="([^"]+)"',s))
 for css in re.findall(r'<link[^>]+href="(css/[^"]+\.css)"',s):
  if (OUT/css).exists():continue
  t=native(css);t=re.sub(r'@font-face\{[^{}]*\}','',t);t=re.sub(r'url\((?:"[^"]*"|\'[^\']*\'|[^)]*)\)','none',t);write(css,t)
seen=set()
while scripts:
 rel=scripts.pop()
 if rel in seen:continue
 seen.add(rel)
 if not rel.startswith(("js/","lib/")):continue
 p=UP/rel
 assert p.is_file(),rel
 if not (OUT/rel).exists():
  # Only source JS; no opaque binaries or unreviewed art.
  assert p.suffix==".js"
  write(rel,p.read_text(encoding="utf8"))
 s=(OUT/rel).read_text(encoding="utf8")
 for imp in re.findall(r'(?:\bfrom\s*|\bimport\s*\(\s*|\bimport\s*)["\'](\.{1,2}/[^"\']+\.js)["\']',s):
  path=(p.parent/imp).resolve()
  assert path.is_relative_to(UP)
  scripts.append(path.relative_to(UP).as_posix())
# Native source registration. Preserve XPHB/XDMG identities and legacy public links.
p=OUT/"js/parser.js"
write("js/parser.js",p.read_text(encoding="utf8")+'''
Parser.SOURCE_JSON_TO_ABV["SRD52"]="SRD 5.2.1";
Parser.SOURCE_JSON_TO_FULL["SRD52"]="System Reference Document 5.2.1";
Parser.SOURCE_JSON_TO_DATE["SRD52"]="2025-05-01";
''')
# Native class and monster list search aliases (original IDs unchanged).
for rel,entity in [("js/bestiary.js","mon"),("js/classes.js","cls")]:
 s=(OUT/rel).read_text(encoding="utf8")
 expr=f"({entity}.nameZh ? {entity}.nameZh + ' ' + {entity}.name : {entity}.name)"
 s=s.replace(f"txt: {entity}.name"+"})",f"txt: {expr}"+"})").replace(f"name: {entity}.name,",f"name: {expr},")
 s=s.replace("${cls.name}","${cls.nameZh ? cls.nameZh + ' ' + cls.name : cls.name}",1) if entity=="cls" else s
 write(rel,s)
# SRD pack's native cross-links to previously released entities resolve to
# their existing edition/source, without changing public URLs or creating duplicates.
spell_names={x["name"].casefold():x["source"] for x in load("data/spells/spells-xphb.json")["spell"]}
item_names={x["name"].casefold():x["source"] for x in load("data/items-base.json")["baseitem"]+load("data/items.json")["item"]}
bg_names={x["name"].casefold():x["source"] for x in load("data/backgrounds.json")["background"]}
race_names={x["name"].casefold():x["source"] for x in load("data/races.json")["race"]}
feat_names={x["name"].casefold():x["source"] for x in load("data/feats.json")["feat"]}
remap={"spell":spell_names,"item":item_names,"background":bg_names,"race":race_names,"feat":feat_names}
def rewrite(x):
 if isinstance(x,list):return [rewrite(y) for y in x]
 if isinstance(x,dict):return {k:rewrite(v) for k,v in x.items()}
 if not isinstance(x,str):return x
 def tag(m):
  typ,body=m[1],m[2];parts=body.split("|")
  if typ in {"optionalfeature","optfeature"}:return parts[2] if len(parts)>2 and parts[2] else parts[0]
  if typ not in remap or len(parts)<2 or parts[1].lower()!="srd52":return m[0]
  source=remap[typ].get(parts[0].casefold())
  if source:parts[1]=source;return "{@"+typ+" "+"|".join(parts)+"}"
  return parts[2] if len(parts)>2 and parts[2] else parts[0]
 return re.sub(r"\{@(\w+) ([^{}]+)\}",tag,x)
for rel in ["data/book/book-srd52.json","data/bestiary/bestiary-srd52.json","data/optionalfeatures.json"]+["data/class/"+x for x in index.values()]+["data/"+x+".json" for x in categories]:
 data(rel,rewrite(load(rel)))
# Navigation and homepage additions as one batch. Remove distractions to
# local install/private mount from the main player path, leave support docs in repo.
nav=(OUT/"js/navigation.js").read_text(encoding="utf8")
names={"books":"規則書","classes":"職業","bestiary":"怪物圖鑑／遭遇建構","actions":"動作","conditionsdiseases":"狀態與疾病","variantrules":"規則速查","tables":"擲骰表","languages":"語言"}
marker='        this._addElement_li({page: "index.html#license",'
assert nav.count(marker)==1
nav=nav.replace(marker,"".join(f'        this._addElement_li({{page: "{k}.html", aText: "{v}"}});\n' for k,v in names.items())+marker)
write("js/navigation.js",nav)
s=(OUT/"index.html").read_text(encoding="utf8")
s=re.sub(r'<section id="native-installation"[^>]*>[\s\S]*?</section>','',s)
s=re.sub(r'<h3>原版工具</h3>[\s\S]*?<hr><section id="license">','<h3>原版工具及規則資料</h3><div class="ve-flex ve-flex-wrap ve-my-3">'+''.join(f'<a class="ve-btn ve-btn-default ve-p-3" href="{k}.html">{v}</a>' for k,v in names.items())+'<a class="ve-btn ve-btn-default ve-p-3" href="statgen.html">屬性生成器</a><a class="ve-btn ve-btn-default ve-p-3" href="search.html">全站搜尋</a></div><p>所有玩家使用同一網址，不需安裝或選擇資料夾。公開內容以 SRD 5.2.1 為範圍；商業規則書、額外子職業及 DLC 未公開。</p><hr><section id="license">',s,count=1)
assert all(f'href="{k}.html"' in s for k in names)
s=s.replace("</section></main>",'<p>Additional SRD data packaging: <a href="https://github.com/CoolFireGiant/hewnhero-srd">hewnhero-srd</a>, CC BY 4.0; pinned '+PIN+'.</p></section></main>')
write("index.html",s)
info=load("release-info.json");info.update(status="public-srd-native-batch",monsterCount=len(monsters),classCount=len(classes),subclassCount=len(subs),srdBookChapters=16,packPin=PIN)
data("release-info.json",info)
# No raw archive or private fields in publication.
files=[p for p in OUT.rglob("*") if p.is_file() and p.name!="release-manifest.json"]
assert all(p.suffix not in {".pdf",".zip",".png",".webp",".otf",".ttf"} for p in files)
manifest={p.relative_to(OUT).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(files)}
write("release-manifest.json",json.dumps(manifest,indent=2))
print("BATCH",len(files),"INDEX",len(idx["x"]),"MONSTERS",len(monsters),"CLASSES",len(classes),"SUBCLASSES",len(subs),"PAGES",len(pages),"NAME_ALIASES",sum(bool(x.get("nameZh")) for x in monsters),flush=True)
