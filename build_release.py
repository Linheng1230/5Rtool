"""Maintain the existing public SRD release only.

User-approved architecture pivot 2026-12-03: no new page-by-page/category
reconstruction here. The full localized native runtime is the feature baseline
(build_native_programs.py + native_preview_server.py). Any future public
program batch must pass a separate rights and isolation review.
"""
from pathlib import Path
import json,re,shutil,hashlib,urllib.parse,subprocess
ROOT=Path(__file__).resolve().parent
UP=ROOT/"upstream-local"
OUT=ROOT/"release"
PIN="59e39dfbedd660ddaa044eed05972fe52c1b1f0c"
assert subprocess.check_output(["git","rev-parse","HEAD"],cwd=UP,text=True).strip()==PIN
OUT.mkdir(exist_ok=True)
def write(rel,txt):
 p=OUT/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(txt,encoding="utf-8",newline="\n")
def cp(rel):
 p=OUT/rel;p.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(UP/rel,p)
def data(rel,obj):write(rel,json.dumps(obj,ensure_ascii=False,separators=(",",":")))
def html(s):
 # No upstream logos, unreviewed icons, tracking or external artwork.
 s=re.sub(r'^.*<link rel="(?:icon|apple-touch-icon|mask-icon|manifest|search)"[^>]*>.*\n','',s,flags=re.M)
 s=re.sub(r'^.*<meta name="msapplication-config"[^>]*>.*\n','',s,flags=re.M)
 s=s.replace("</head>",'<link rel="icon" href="data:,">\n</head>')
 s=re.sub(r'(?m)^.*<link rel="stylesheet" href="css/fontawesome[.]css">.*\n','',s)
 assert 'noindex, nofollow, noarchive' in s
 return s
spells=json.loads((UP/"data/spells/spells-xphb.json").read_text(encoding="utf-8"))["spell"]
assert len(spells)==339 and all(x.get("srd52") is True and x.get("nameZh") for x in spells)
# Only the verified SRD spell tool is enabled in this preview; the local upstream remains intact.
spell_html=html((UP/"spells.html").read_text(encoding="utf-8"))
spell_html=spell_html.replace('<div class="view-col-group--cancer ve-h-100 mh-0">','<div class="container ve-py-1 ve-small" id="release-scope">5Rtool 開發預覽｜339 筆 SRD 5.2.1 法術・繁中名稱・正文逐步校訂。<a href="index.html#license">來源與授權</a></div>\n<div class="view-col-group--cancer ve-h-100 mh-0">',1)
# Preserve native book/table view, but disable external integrations and unavailable content manager routes in preview.

write("spells.html",spell_html)
original=html((UP/"index.html").read_text(encoding="utf-8"))
head=original.split("<body>",1)[0]
head=re.sub(r'<script[^>]*src="[^"]+"[^>]*></script>','',head)
head=head.replace("</head>",'<script type="module" src="js/styleswitch.js"></script>\n</head>')
write("index.html",head+'''<body><div class="viewport-wrapper">
<header class="page__header"><div class="container ve-flex-v-baseline"><h1 class="page__title page__title--home">5R<span>tool</span></h1><p class="page__subtitle">D&D 5R 繁體中文規則工具</p></div></header>
<nav class="container page__nav"><ul class="nav nav-pills page__nav-inner"><li class="active"><a href="index.html">首頁</a></li><li><a href="spells.html">法術</a></li><li><a href="backgrounds.html">背景</a></li><li><a href="races.html">物種</a></li><li><a href="feats.html">專長</a></li><li><a href="items.html">物品</a></li><li><a href="statgen.html">\u5c6c\u6027\u751f\u6210\u5668</a></li><li><a href="search.html">\u5168\u7ad9\u641c\u5c0b</a></li><li><a href="https://linheng1230.github.io/TRPG_playercheet/" target="_blank" rel="noopener noreferrer">角色建立器</a></li></ul></nav>
<main class="container ve-py-3"><h2>規則工具・開發預覽</h2>
<p>原版 5etools 查詢介面，優先導入 2024 SRD 5.2.1。現階段已提供 339 筆法術與繁中名稱；尚未校訂的正文明確顯示為英文原文。</p>
<div class="ve-flex ve-flex-wrap ve-my-3"><a class="ve-btn ve-btn-default ve-p-3" href="spells.html">法術資料庫｜339 筆 →</a><a class="ve-btn ve-btn-default ve-p-3" href="backgrounds.html">背景資料庫｜4 筆 →</a><a class="ve-btn ve-btn-default ve-p-3" href="races.html">物種資料庫｜9 筆 →</a><a class="ve-btn ve-btn-default ve-p-3" href="feats.html">專長資料庫｜17 筆 →</a><a class="ve-btn ve-btn-default ve-p-3" href="items.html">物品資料庫｜57 筆 →</a></div>
<p>可由角色建立器使用版本化法術識別碼開啟對應 SRD 規則。未提供的資料不會替換成其他版次。</p>
<h3>\u539f\u7248\u5de5\u5177</h3><p><a href="statgen.html">\u5c6c\u6027\u751f\u6210\u5668</a> | <a href="search.html">\u5168\u7ad9\u641c\u5c0b</a></p><p>\u5176\u4ed6\u5de5\u5177\u5c1a\u672a\u958b\u653e\uff1b\u5b8c\u6574\u66f8\u5eab\u4ecd\u4fdd\u7559\u672c\u6a5f\u7248\u3002</p>
<hr><section id="license"><h3>來源與授權</h3>
<p>本工具為非官方專案，不受 Wizards of the Coast 贊助或認可。程式基於 5etools 2.41.4，保留 <a href="LICENSE-UPSTREAM.md">MIT 授權及原作者聲明</a>。</p>
<p>This work includes material from the System Reference Document 5.2.1 (SRD 5.2.1) by Wizards of the Coast LLC, available at <a href="https://www.dndbeyond.com/srd">dndbeyond.com/srd</a>. The SRD 5.2.1 is licensed under <a href="https://creativecommons.org/licenses/by/4.0/legalcode">CC BY 4.0</a>. 本站調整語言、資料結構及呈現方式。</p>
<p>SRD Markdown conversion: <a href="https://github.com/downfallx/dnd-5e-srd-markdown">downfallx/dnd-5e-srd-markdown</a>。Structured metadata cross-check: <a href="https://github.com/5e-bits/5e-database">5e-bits/5e-database</a>。Glyphicons Halflings via Bootstrap: <a href="https://glyphicons.com/">Glyphicons</a>。</p>
<p>公開網站，不提供存取權限控制。noindex 只用於搜尋索引設定。未獲准公開的規則書資料不會部署。</p></section></main></div></body></html>''')
# Enable the licensed SRD backgrounds using the native query page.
from build_backgrounds import build as build_backgrounds, patch_js as patch_backgrounds_js
backgrounds=build_backgrounds()
bg_html=html((UP/"backgrounds.html").read_text(encoding="utf-8"))
bg_html=bg_html.replace("Select an entry from the list to view it here","請選擇背景查看詳細資料").replace(">Printer View<",">列印檢視<").replace(">Manage Content<",">內容管理<").replace(">Ability<",">屬性<").replace(">Skill Proficiencies<",">技能熟練<")
bg_html=bg_html.replace('<div class="view-col-group--cancer ve-h-100 mh-0">','<div class="container ve-py-1 ve-small" id="background-release-scope">SRD 5.2.1｜四個背景・名稱與欄位繁中化，部分內容保留英文。<a href="index.html#license">來源與授權</a></div>\n<div class="view-col-group--cancer ve-h-100 mh-0">',1)
write("backgrounds.html",bg_html)
from build_species_feats import build as build_species_feats, patch_list, patch_feat_renderer
species,feats=build_species_feats()
extra_html=[]
for page,zh,count in [("races","物種",len(species)),("feats","專長",len(feats))]:
 s=html((UP/(page+".html")).read_text(encoding="utf-8"))
 s=s.replace("Select an entry from the list to view it here","請選取項目查看規則").replace(">Printer View<",">列印檢視<").replace(">Manage Content<",">內容管理<").replace(">Ability<",">屬性<").replace(">Size<",">體型<").replace(">Category<",">類別<").replace(">Prerequisite<",">前置條件<")
 s=s.replace('<div class="view-col-group--cancer ve-h-100 mh-0">',f'<div class="container ve-py-1 ve-small">SRD 5.2.1｜{count} 筆{zh}・繁中名稱・英文規則原文。<a href="index.html#license">來源與授權</a></div>\n<div class="view-col-group--cancer ve-h-100 mh-0">',1)
 write(page+".html",s);extra_html.append(s)
from build_equipment import build as build_equipment
equipment,magic_items=build_equipment()
item_html=html((UP/"items.html").read_text(encoding="utf8"))
item_html=item_html.replace(">Cost<",">價格<").replace(">Weight<",">重量<").replace(">Rarity<",">稀有度<").replace(">Type<",">類型<")
item_html=item_html.replace('<div class="view-col ve-itm__listcontainer--initializing','<div class="view-col ve-itm__listcontainer--initializing',1)
item_html=item_html.replace("</header>","</header><div class=\"container ve-py-1 ve-small\">SRD 5.2.1｜38 種武器、13 種護甲與盾牌、6 件魔法物品。部分譯名待校訂，規則正文為英文；魔法物品不自行設定售價。<a href=\"index.html#license\">來源與授權</a></div>",1)
write("items.html",item_html);extra_html.append(item_html)
# Native utilities using only the existing licensed SRD projection.
for page in ("statgen","search"):
 s=html((UP/(page+".html")).read_text(encoding="utf8"))
 s=s.replace("</header>","</header><div class=\"container ve-py-1 ve-small\">SRD 5.2.1・僅使用本站公開規則資料。<a href=\"index.html#license\">來源與授權</a></div>",1)
 write(page+".html",s);extra_html.append(s)
# Exact runtime dependencies from native pages, including literal dynamic imports.
queue=re.findall(r'<script[^>]+src="([^"]+)"',spell_html+bg_html+"".join(extra_html))
queue.append("js/styleswitch.js")
seen=set()
while queue:
 rel=queue.pop()
 if rel in seen:continue
 if not (rel.startswith(("js/","lib/")) or rel=="sw-injector.js"):continue
 p=UP/rel
 assert p.is_file(),rel
 seen.add(rel);cp(rel)
 if p.suffix==".js":
  s=p.read_text(encoding="utf-8")
  for imp in re.findall(r'(?:\bfrom\s*|\bimport\s*\(\s*|\bimport\s*)["\'](\.{1,2}/[^"\']+\.js)["\']',s):
   path=(p.parent/imp).resolve()
   if path.is_relative_to(UP):queue.append(path.relative_to(UP).as_posix())
# Public statgen uses site-only rules; arbitrary state import stays in local native editions.
p=OUT/"js/statgen.js";s=p.read_text(encoding="utf8")
s=re.sub(r"(?m)^.*await DataLoader.pCacheAndGetAll(?:Prerelease|Brew)\([^\n]+\n", "", s)
a=s.index("\t\t\tnew TabUiUtil.TabMeta({",s.index('title: "Save to File"'));b=s.index("\t\t\tnew TabUiUtil.TabMeta({",s.index('title: "Copy Link"'))
s=s[:a]+s[b:]
a=s.index("\t\ttry {",s.index("_handleHashChange ()"));b=s.index("\n\t}\n",a)
s=s[:a]+"\t\treturn false; // Public preview does not import untrusted URL state."+s[b:]
s=s.replace('StatGenPage._STORAGE_KEY_STATE = "state"','StatGenPage._STORAGE_KEY_STATE = "5rtool-srd-state-v1"')
p.write_text(s,encoding="utf8",newline="\n")
# Legacy TCE preview is not part of the public SRD; do not fetch or display it.
p=OUT/"js/statgen/statgen-ui-comp-levelone-race.js";s=p.read_text(encoding="utf8")
a=s.index("\t_getPtsTashas () {");b=s.index("\n\t}\n",a)
s=s[:a]+'''\t_getPtsTashas () {
		return {stgTashasControls: veT`<div class="ve-hidden"></div>`, dispTashas: veT`<div class="ve-hidden"></div>`};
'''+s[b:]
p.write_text(s,encoding="utf8",newline="\n")
# Additional native libs with explicit bundled permissive notices; no unreviewed font packs.
for rel in ("lib/localforage.js","lib/elasticlunr.js","lib/polylabel.js","lib/polylabel-LICENSE.txt","lib/tinyqueue.js","lib/tinyqueue-LICENSE.txt"):
 cp(rel)
# Navigation only links to available preview pages; do not make empty tools look complete.
nav=OUT/"js/navigation.js";s=nav.read_text(encoding="utf-8")
start=s.index('this._addElement_li({page: "index.html"')
end=s.index('\n\t}',start)
s=s[:start]+'''this._addElement_li({page: "index.html", aText: "首頁"});
        this._addElement_li({page: "spells.html", aText: "法術"});
        this._addElement_li({page: "backgrounds.html", aText: "背景"});
        this._addElement_li({page: "races.html", aText: "物種"});
        this._addElement_li({page: "feats.html", aText: "專長"});
        this._addElement_li({page: "items.html", aText: "物品"});
        this._addElement_li({page: "statgen.html", aText: "\u5c6c\u6027\u751f\u6210\u5668"});
        this._addElement_li({page: "search.html", aText: "\u5168\u7ad9\u641c\u5c0b"});
        this._addElement_li({page: "index.html#license", aText: "來源與授權"});'''+s[end:]
s=s.replace('NavBar._initAdventureBookElements().then(null);','// Preview only: unavailable categories are not mounted.')
nav.write_text(s,encoding="utf-8",newline="\n")
# Original search engine, Unicode-friendly trimming.
p=OUT/"js/utils.js";s=p.read_text(encoding="utf-8")
needle='if (!isRemoveStemmer) return;'
patch='''const trimZh = token => token == null ? token : token.replace(/^[^\\p{L}\\p{N}]+|[^\\p{L}\\p{N}]+$/gu, "");
        if (elasticSearch.pipeline.get().includes(elasticlunr.trimmer)) {
            elasticlunr.Pipeline.registerFunction(trimZh, "5rtoolTrim");
            elasticSearch.pipeline.after(elasticlunr.trimmer, trimZh);
            elasticSearch.pipeline.remove(elasticlunr.trimmer);
        }
        '''
assert needle in s
p.write_text(s.replace(needle,patch+needle,1),encoding="utf-8")
# Keep original CSS layout; avoid redistributing proprietary or unverified font/image assets.
for rel in ("css/main.css","css/bootstrap.css","css/spells.css","css/index.css","css/items.css","css/statgen-bundle.css","css/search.css"):
 s=(UP/rel).read_text(encoding="utf-8")
 s=re.sub(r'@font-face\{[^{}]*\}',lambda m:m[0] if "glyphicons-halflings-regular" in m[0] else "",s)
 s=re.sub(r'url\((?:"[^"]*"|\'[^\']*\'|[^)]*)\)',lambda m:m[0] if "glyphicons-halflings-regular" in m[0] else "none",s)
 if rel=="css/main.css":s+='\nbutton[name=manage-content],button[name=manage-prerelease],button[name=manage-brew] { display:none !important; }\nbody { font-family: system-ui, "Microsoft JhengHei", sans-serif; }\n'
 write(rel,s)
cp("fonts/glyphicons-halflings-regular.woff2")
write("sw-injector.js","// Preview: no service worker or external precache.\n")
data("data/spells/spells-xphb.json",{"spell":spells})
data("data/backgrounds.json",{"background":backgrounds})
data("data/fluff-backgrounds.json",{"backgroundFluff":[]})
data("data/races.json",{"race":species,"subrace":[]})
data("data/feats.json",{"feat":feats})
data("data/fluff-races.json",{"raceFluff":[]})
data("data/fluff-feats.json",{"featFluff":[]})
data("data/items-base.json",equipment)
data("data/items.json",magic_items)
data("data/magicvariants.json",{"magicvariant":[],"linkedLootTables":{}})
data("data/fluff-items.json",{"itemFluff":[]})
s=(UP/"js/items.js").read_text(encoding="utf8")
s=s.replace("name: item.name,","name: item.nameZh && item.nameZh !== item.name ? item.nameZh + ' ' + item.name : item.name,")
write("js/items.js",s)
s=(UP/"js/items/items-listrow.js").read_text(encoding="utf8").replace("eleName.textContent = item.name;","eleName.textContent = item.nameZh && item.nameZh !== item.name ? item.nameZh + ' ' + item.name : item.name;")
write("js/items/items-listrow.js",s)
p=OUT/"js/parser.js"
write("js/parser.js",p.read_text(encoding="utf8")+'\nParser.SOURCE_JSON_TO_ABV["XDMG"] = "SRD 5.2.1";\nParser.SOURCE_JSON_TO_FULL["XDMG"] = "System Reference Document 5.2.1";\n')
write("js/races.js",patch_list((UP/"js/races.js").read_text(encoding="utf-8"),"race"))
write("js/feats.js",patch_list((UP/"js/feats.js").read_text(encoding="utf-8"),"feat"))
write("js/render-feats.js",patch_feat_renderer((UP/"js/render-feats.js").read_text(encoding="utf-8")))
write("js/backgrounds.js",patch_backgrounds_js((UP/"js/backgrounds.js").read_text(encoding="utf-8")))
for rel,obj in {"data/spells/index.json":{"XPHB":"spells-xphb.json"},"data/spells/fluff-index.json":{},"data/generated/gendata-subclass-lookup.json":{},"data/generated/gendata-spell-source-lookup.json":{},"data/generated/gendata-tag-redirects.json":{},"data/generated/gendata-nav-adventure-book-index.json":{"book":[],"adventure":[]},"homebrew/index.json":{},"prerelease/index.json":{},"data/books.json":{"book":[]},"data/adventures.json":{"adventure":[]}}.items():data(rel,obj)
def h(name):return urllib.parse.quote(name.lower(),safe="!'()*~-._")+"_xphb"
index=[{"id":i,"c":2,"u":h(x["name"]),"s":0,"r2":1,"h":1,"n":x["nameZh"]+" "+x["name"]} for i,x in enumerate(spells)]
index.extend({"id":len(spells)+i,"c":3,"u":h(x["name"]),"s":0,"r2":1,"h":1,"n":x["nameZh"]+" "+x["name"]} for i,x in enumerate(backgrounds))
for category,rows in [(10,species),(7,feats)]:
 for x in rows:index.append({"id":len(index),"c":category,"u":h(x["name"]),"s":0,"r2":1,"h":1,"n":x["nameZh"]+" "+x["name"]})
for x in equipment["baseitem"]+magic_items["item"]:
 index.append({"id":len(index),"c":4,"u":urllib.parse.quote(x["name"].lower(),safe="!'()*~-._")+"_"+x["source"].lower(),"s":0 if x["source"]=="XPHB" else 1,"r2":1,"h":1,"n":x["nameZh"]+" "+x["name"]})
data("search/index.json",{"x":index,"m":{"s":{"XPHB":0,"XDMG":1}}})
for rel in ("search/index-alt-spell.json","search/index-item.json","search/index-partnered.json"):data(rel,{"x":[],"m":{}})
for license_file in (ROOT/'licenses').glob('*.txt'):
 write('licenses/'+license_file.name,license_file.read_text(encoding='utf8'))
write("LICENSE-UPSTREAM.md",(UP/"LICENSE.md").read_text(encoding="utf-8"))
write("robots.txt","User-agent: *\nAllow: /\n")
write(".nojekyll","")
write("release-info.json",json.dumps({"name":"5Rtool","status":"development-preview","upstream":PIN,"spellCount":339,"zhNames":339,"zhDescriptions":sum(x["translationStatus"]=="zh-TW" for x in spells),"backgroundCount":len(backgrounds),"speciesCount":len(species),"featCount":len(feats),"equipmentCount":len(equipment["baseitem"]),"magicItemCount":len(magic_items["item"])},ensure_ascii=False))
from patch_public_native_entry import apply as add_native_entry
add_native_entry(OUT)
# Only the 339 publicly licensed spell identities are emitted.
from build_rule_links import create, write_page
write_page(OUT,create(spells))
# Fail closed on unexpected data, binary assets, HTML pages, or raw upstream history.
files=[p for p in OUT.rglob("*") if p.is_file() and ".git" not in p.relative_to(OUT).parts]
assert all(p.suffix!=".html" or p.name in {"index.html","spells.html","rules-link.html","backgrounds.html","races.html","feats.html","items.html","statgen.html","search.html"} for p in files)
assert all(p.suffix not in {".woff2",".otf",".ttf",".png",".webp",".zip",".pdf"} or p.relative_to(OUT).as_posix()=="fonts/glyphicons-halflings-regular.woff2" for p in files)
expected={"data/spells/spells-xphb.json","data/spells/index.json","data/spells/fluff-index.json","data/generated/gendata-subclass-lookup.json","data/generated/gendata-spell-source-lookup.json","data/generated/gendata-tag-redirects.json","data/generated/gendata-nav-adventure-book-index.json","data/books.json","data/adventures.json","data/backgrounds.json","data/fluff-backgrounds.json","data/races.json","data/fluff-races.json","data/feats.json","data/fluff-feats.json","data/items-base.json","data/items.json","data/magicvariants.json","data/fluff-items.json"}
assert {p.relative_to(OUT).as_posix() for p in files if p.relative_to(OUT).as_posix().startswith("data/")}==expected
files=[p for p in files if p.name!='release-manifest.json']
write('release-manifest.json',json.dumps({p.relative_to(OUT).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(files)},indent=2))
print(json.dumps({"files":len(files),"size":sum(p.stat().st_size for p in files),"enabled":["index","spells","backgrounds","races","feats","items","statgen","search"],"equipment":len(equipment["baseitem"]),"magicItems":len(magic_items["item"]),"species":len(species),"feats":len(feats),"spells":len(spells),"backgrounds":len(backgrounds),"zhDescriptions":sum(x["translationStatus"]=="zh-TW" for x in spells),"status":"LOCAL_PREVIEW"},ensure_ascii=False))
