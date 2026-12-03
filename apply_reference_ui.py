"""Reference-style zh-TW landing page and existing SRD optional features.
Use the released native runtime; no reference-site source or private prose copied.
"""
from pathlib import Path
import hashlib,json,re,shutil,subprocess,zipfile,io
from localize import html
R=Path(__file__).resolve().parent
UP=R/"upstream-local";OUT=R/"private-data/reference-ui"
BASE="b75550ee7dc6c6d99b3ae8bf5bdc2c72026e1e6e"
def write(rel,text):
 p=OUT/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(text,encoding="utf8",newline="\n")
def data(rel,obj):write(rel,json.dumps(obj,ensure_ascii=False,separators=(",",":")))
def read(rel):return (OUT/rel).read_text(encoding="utf8")
with zipfile.ZipFile(io.BytesIO(subprocess.check_output(["git","archive","--format=zip",BASE],cwd=R/"release"))) as z:
 m=json.loads(z.read("release-manifest.json"))
 OUT.mkdir(exist_ok=True)
 for rel,h in m.items():
  b=z.read(rel);assert hashlib.sha256(b).hexdigest()==h
  p=OUT/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
# The public release already includes the licensed optional-feature dataset.
d=json.loads(read("data/optionalfeatures.json"));rows=d["optionalfeature"]
assert len(rows)==36 and all(x["source"]=="SRD52" for x in rows)
raw=(R/"private-data/glossary-78a7eaa7428bf0eb2567735b553afb0d3898295c.js").read_bytes()
assert hashlib.sha256(raw).hexdigest()=="2ae548072743759b4bfb37d4a1fbd670039d7479ba4cb0959f585da96d508c0f"
g=json.loads(raw.decode("utf-8-sig").split("=",1)[1].strip().rstrip(";"))
names={n:v["zh"] for n,v in g["optionalFeatures"].items() if isinstance(v,dict) and isinstance(v.get("zh"),str)}
for x in rows:
 if x["name"] in names:x["nameZh"]=names[x["name"]]
data("data/optionalfeatures.json",d)
from urllib.parse import quote
idx=json.loads(read("search/index.json"))
assert len(idx["x"])==942
for x in rows:
 cat={"EI":8,"MM":22}[x["featureType"][0]]
 idx["x"].append({"c":cat,"u":quote(x["name"].lower(),safe="!'()*~-._")+"_srd52","s":2,"r2":1,"h":1,"n":x["nameZh"]+" "+x["name"],"id":len(idx["x"])})
data("search/index.json",idx)
page=html((UP/"optionalfeatures.html").read_text(encoding="utf8"))
page=re.sub(r'^.*<link rel="(?:icon|apple-touch-icon|mask-icon|manifest|search)"[^>]*>.*\n','',page,flags=re.M)
page=re.sub(r'^.*<meta name="msapplication-config"[^>]*>.*\n','',page,flags=re.M)
page=page.replace("</head>",'<link rel="icon" href="data:,"><style>#btngroup-manager{display:none!important}</style>\n</head>')
page=page.replace("</header>",'</header><div class="container ve-small ve-py-1">SRD 5.2.1｜公開授權職業能力。未校訂正文保留英文。</div>',1)
for a,b in {"Optional Features":"職業能力","Other Options and Features":"職業能力","Type":"類型","Prerequisite":"前置條件","Select an entry from the list to view it here":"在左側選擇職業能力，即可查看詳細規則。","Printer View":"列印檢視"}.items():
 page=page.replace(">"+a+"<",">"+b+"<")
page=re.sub(r"<title>[^<]+</title>","<title>職業能力 - 5Rtool</title>",page)
page=page.replace(">環階</button>",">等級</button>")
write("optionalfeatures.html",page)
# All dependencies are from the same pinned native checkout.
for rel in ["js/optionalfeatures.js","js/filter-optionalfeatures.js","js/render-optionalfeatures.js"]:
 s=(UP/rel).read_text(encoding="utf8")
 if rel=="js/optionalfeatures.js":
  s=s.replace("${it.name}","${it.nameZh ? (it.nameZh + ' ' + it.name).qq() : it.name}").replace("name: it.name,","name: it.nameZh ? it.nameZh + ' ' + it.name : it.name,")
  for a,b in [("Name","名稱"),("Type","類型"),("Prerequisite","前置條件"),("Level","等級")]:s=s.replace('name: "'+a+'"','name: "'+b+'"')
 write(rel,s)
for rel in ["js/optionalfeatures.js","js/filter-optionalfeatures.js","js/render-optionalfeatures.js"]:
 for imp in re.findall(r'\bfrom\s*["\'](\.[^"\']+\.js)["\']',read(rel)):
  assert (OUT/rel).parent.joinpath(imp).exists(),(rel,imp)
# Existing native navigation stays in place.
s=read("js/navigation.js")
anchor='        this._addElement_li({page: "index.html#license",'
assert s.count(anchor)==1
s=s.replace(anchor,'        this._addElement_li({page: "optionalfeatures.html", aText: "職業能力"});\n'+anchor)
write("js/navigation.js",s)
# Only reorganize the landing page, retain existing legal notices.
s=read("index.html")
start=s.index('<main class=');end=s.index('<hr><section id="license">',start)
groups=[
 ("玩家專區",[("classes.html","職業"),("races.html","物種"),("feats.html","專長"),("optionalfeatures.html","職業能力"),("backgrounds.html","背景"),("variantrules.html","規則術語"),("spells.html","法術"),("items.html","物品")]),
 ("工具",[("books.html","規則書"),("conditionsdiseases.html","術語與狀態"),("actions.html","動作"),("statgen.html","屬性生成器"),("search.html","全站搜尋"),("languages.html","語言"),("https://linheng1230.github.io/TRPG_playercheet/","角色建立器")]),
 ("地下城主專區",[("bestiary.html","怪物圖鑑／遭遇建構"),("tables.html","擲骰表")])]
main='<main class="container ve-py-3" id="reference-home">'
for heading,links in groups:
 main+='<section class="ve-my-3"><h2>'+heading+'</h2><div class="ve-flex ve-flex-wrap ve-my-2" style="gap:8px">'
 for link,label in links:main+='<a class="ve-btn ve-btn-default ve-p-3" href="'+link+'">'+label+'</a>'
 if heading=="地下城主專區":main+='<span class="ve-btn ve-btn-default" aria-disabled="true">戰利品生成器（待開放）</span>'
 main+='</div></section>'
main+='<p>5Rtool 提供 2024 SRD 5.2.1 公開規則及原版工具，直接開啟網址即可使用。繁中名稱已依既有術語整合；部分正文仍為英文，完整商業規則書及 DLC 尚未收錄。</p>'
s=s[:start]+main+s[end:]
s=s.replace('content="A suite of tools for 5th Edition Dungeons &amp; Dragons players and Dungeon Masters."','content="D&D 5R 玩家與地下城主的繁體中文規則工具。"')
s="\n".join(line.rstrip() for line in s.split("\n"))
write("index.html",s)
# Retain original entrypoint, offer the equivalent reference-style URL.
write("5rtools.html",s)
info=json.loads(read("release-info.json"));info["optionalFeatureCount"]=len(rows);info["referenceUi"]="zh-TW";data("release-info.json",info)
files={p.relative_to(OUT).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in OUT.rglob("*") if p.is_file() and p.name!="release-manifest.json"}
assert set(m)<=set(files)
assert set(files)-set(m)=={"5rtools.html","optionalfeatures.html","js/optionalfeatures.js","js/filter-optionalfeatures.js","js/render-optionalfeatures.js"}
assert {k for k in m if m[k]!=files[k]}=={"index.html","js/navigation.js","data/optionalfeatures.json","release-info.json","search/index.json"}
write("release-manifest.json",json.dumps(files,indent=2))
print("REFERENCE_UI",len(files),"OPTIONAL",len(rows),"ZH",sum(bool(x.get("nameZh")) for x in rows),flush=True)
