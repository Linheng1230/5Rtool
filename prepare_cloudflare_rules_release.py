"""Full native rules release, scoped to user-approved rule data and open software.
The original art/audio/PDF/Pro font library stays local. No third-party reference
bodies are published merely because a source archive contains them.
"""
from pathlib import Path
import hashlib,json,re,shutil,tarfile
from collections import Counter
from sync_creator_spell_labels import project
from sync_srd_monster_action_zh import project_monsters, ATTRIBUTION, project_monster_spell_labels
R=Path(__file__).resolve().parent
P=R/"private-data"
SRC=P/"cloudflare-main-candidate"
OUT=P/"cloudflare-full-rules-release"
ASSETS=P/"cloudflare-assets-candidate"
FA=P/"fortawesome-fontawesome-free-6.7.2.tgz"
BS=P/"bootstrap-3.4.1.tgz"
def sha(b):return hashlib.sha256(b).hexdigest()
def write(k,v):
 p=OUT/k;p.parent.mkdir(parents=True,exist_ok=True)
 p.write_bytes(v if isinstance(v,bytes) else v.encode("utf8"))
def read(k):return (SRC/k).read_text(encoding="utf-8-sig")
def obj(k):return json.loads(read(k))
assert sha(FA.read_bytes())=="794284b4ac7f3e30825bbeea1a073f542c45dff83f8146625f600f1015c9d52b"
assert sha(BS.read_bytes())=="990c17dbc1560f3262b6a5404c6ed01ff5a58487b8f553663a284c37fb8ec5cc"
assert "MIT License" in read("LICENSE.md")
assert "Font Awesome Pro" in read("css/fontawesome.css")
m=obj("release-manifest.json")
assert all(sha((SRC/k).read_bytes())==h for k,h in m.items())
assert not any(marker in (SRC/k).read_bytes() for k in m if k.startswith('data/') and k.endswith('.json') for marker in (b'creatorNameZhSource', b'creatorActorReferences', b'creatorSpellcastingReferences', b'creatorReferenceSource', b'creatorReferenceZh')), 'Creator monster name/body projection is private pending publication/license review'
assert not OUT.exists(), "Use a fresh output, or inspect/rebuild the existing exact candidate"
OUT.mkdir()
held=Counter();overlays=Counter();data_counts=Counter()
foundry_refs={"foundryReferenceZh","foundryReferenceSource","foundryLabelSource","foundryActorReferences","foundryClassReferences","foundryTableReference","foundryBookReferences"}
def clean(v):
 if isinstance(v,dict):
  out={}
  for k,x in v.items():
   if k in foundry_refs:overlays[k]+=1;continue
   out[k]=clean(x)
  return out
 if isinstance(v,list):return [clean(x) for x in v]
 return v
# Keep native data and identity schema, not original commercial artwork, audio,
# proprietary fonts, or other unreviewed binary media. Reuse public creator text.
for k,h in m.items():
 p=Path(k)
 if k in {"_headers","_redirects","release-info.json","css/fontawesome.css","404.html"}:continue
 if k.startswith(("fonts/","audio/","icon/","card-icons/")) or p.suffix.lower() in {".png",".svg",".webp",".gif",".ico",".woff2",".woff",".otf",".ttf",".opus",".pdf"}:
  held[k.split("/")[0]]+=1;continue
 if p.suffix.lower() not in {".html",".js",".mjs",".css",".json",".txt",".md",".xml",".webmanifest"} and k!=".nojekyll":raise ValueError(k)
 if k.startswith("data/") and p.suffix==".json":
  raw=obj(k);v=clean(raw);data_counts["files"]+=1
  if v!=raw:
   write(k,json.dumps(v,ensure_ascii=False,separators=(",",":")));data_counts["reference_overlay_filtered"]+=1
  else:write(k,(SRC/k).read_bytes())
 else:write(k,(SRC/k).read_bytes())
# Bestiary is an ES module. Bind its three scaler dependencies explicitly rather
# than depending on the separately-loaded global shim during hash navigation.
# This fixes a reproduced ScaleCreature ReferenceError on the native card view.
scaler_key="js/bestiary.js"
scaler_bytes=(OUT/scaler_key).read_bytes()
assert sha(scaler_bytes)=="6b346e09ac01194b8a4df3602cc5b409d591c9334b17d85ee296eb161ef810f2", "Review changed native bestiary runtime before projecting scaler imports"
scaler_imports=(b'import {ScaleCreature} from "./scalecreature/scalecreature-scaler-cr.js";\n'
 b'import {ScaleSpellSummonedCreature} from "./scalecreature/scalecreature-scaler-summon-spell.js";\n'
 b'import {ScaleClassSummonedCreature} from "./scalecreature/scalecreature-scaler-summon-class.js";\n')
# Make page-filter dependencies explicit as well. A repeated real public navigation
# exposed PageFilterBase/PageFilterBestiary initialization failures. The classic
# script's behavior is retained, with native classes exported/imported directly.
filter_key="js/filter-bestiary.js"
filter_bytes=(OUT/filter_key).read_bytes()
assert sha(filter_bytes)=="7846bfdcdc5bf8fd26085339246ba3df537703f4e4f65e87e04cfd8ee53e26d8", "Review changed native bestiary filter before projecting module dependencies"
filter_imports=(b'import "./filter.js";\n'
 b'import "./filter-common.js";\n'
 b'import {PageFilterBase} from "./filter/filter-page-filter-base.js";\n'
 b'import {ModalFilterBase} from "./filter/filter-modal-filter-base.js";\n')
write(filter_key,filter_imports+filter_bytes+b'\nexport {PageFilterBestiary, ModalFilterBestiary, ListSyntaxBestiary};\n')
write(scaler_key,scaler_imports+b'import {PageFilterBestiary, ListSyntaxBestiary} from "./filter-bestiary.js";\n'+scaler_bytes)

# Source-qualified display correction in the existing release projection.
# All input hashes were verified above; the final manifest hashes the corrected output.
spell_key="data/spells/spells-xphb.json"
index_key="search/index.json"
spell_data=json.loads((OUT/spell_key).read_text(encoding="utf-8-sig"))
search_data=json.loads((OUT/index_key).read_text(encoding="utf-8-sig"))
link_key="rule-links.json"
link_data=json.loads((OUT/link_key).read_text(encoding="utf-8-sig"))
for k,v in zip((spell_key,index_key,link_key),project(spell_data,search_data,link_data)):
 write(k,json.dumps(v,ensure_ascii=False,separators=(",",":")))
# Native SRD-only bilingual notes; do not replace original action rules or import private bodies.
monster_key="data/bestiary/bestiary-xmm.json"
monster_data=json.loads((OUT/monster_key).read_text(encoding="utf-8-sig"))
monster_data=project_monsters(monster_data)
monster_data=project_monster_spell_labels(monster_data,spell_data,link_data)
write(monster_key,json.dumps(monster_data,ensure_ascii=False,separators=(",",":")))
write("licenses/srd-5.2.1-monster-zh.txt",ATTRIBUTION)
# Localized legendary shared-pool header in the matched native renderer.
# Derive the exact permitted names from the already-pinned 77 legendary action notes.
from sync_srd_monster_action_zh import NOTES
legend_zh_names=sorted({name for name,kind,_ in NOTES if kind=="legendary"})
assert len(legend_zh_names)==30
assert sum(kind=="legendary" for _,kind,_ in NOTES)==77
def legend_replace_once(text, old, new):
 assert text.count(old)==1, "Review changed native legendary renderer anchor"
 return text.replace(old,new,1)
legend_renderer_key="js/render.js"
legend_renderer_bytes=(OUT/legend_renderer_key).read_bytes()
assert sha(legend_renderer_bytes)=="907ba46c3de8f4a224939ee6a108046b3a6aa3d11aa994157bf1593406c635af", "Review changed native shared renderer"
legend_renderer=legend_renderer_bytes.decode("utf-8")
legend_predicate="\tstatic isSrdLegendaryZh (mon) {\n\t\treturn mon?.source === \"XMM\" && mon.srd52 === true && __VERIFIED_SRD_NAMES__.includes(mon.name)\n\t\t\t&& mon.legendary?.some(it => it.entries?.some(e => typeof e === \"string\" && e.startsWith(\"繁中速查（SRD 5.2.1）｜\"))) === true;\n\t}\n\n".replace("__VERIFIED_SRD_NAMES__",json.dumps(legend_zh_names,ensure_ascii=False,separators=(",",":")))
legend_anchor="\tstatic getLegendaryActionIntroEntry (mon, {isUseDisplayName = false, styleHint = null} = {}) {"
legend_renderer=legend_replace_once(legend_renderer,legend_anchor,legend_predicate+legend_anchor)
legend_counts="\t\tconst legendaryActions = mon.legendaryActions || 3;\n\t\tconst legendaryActionsLair = mon.legendaryActionsLair || legendaryActions;"
legend_renderer=legend_replace_once(legend_renderer,legend_counts,legend_counts+"\n\t\tif (Renderer.monster.isSrdLegendaryZh(mon)) {\n\t\t\tconst lair = legendaryActionsLair !== legendaryActions ? `（巢穴內 ${legendaryActionsLair} 次）` : \"\";\n\t\t\treturn {entries: [`{@note 傳奇動作次數：${legendaryActions} 次${lair}。其他生物回合結束後，可消耗 1 次使用下列一項動作；自身回合開始時全部恢復。失能或無法執行動作時不可使用。}`]};\n\t\t}")
legend_compact="\t_getCommonHtmlParts_legendaryActions ({mon, renderer, entsLegendaryAction}) {\n\t\treturn Renderer.monster.getCompactRenderedStringSection({\n\t\t\tent: {...mon, legendary: entsLegendaryAction},\n\t\t\trenderer,\n\t\t\ttitle: \"Legendary Actions\",\n\t\t\tkey: \"legendary\","
legend_renderer=legend_replace_once(legend_renderer,legend_compact,legend_compact.replace('title: "Legendary Actions"',"title: Renderer.monster.isSrdLegendaryZh(mon) ? \"傳奇動作\" : \"Legendary Actions\"",1))
write(legend_renderer_key,legend_renderer)
legend_full_key="js/render-bestiary.js"
legend_full_bytes=(OUT/legend_full_key).read_bytes()
assert sha(legend_full_bytes)=="97572461784afaf2822a71128ad95d442c965ffd4dde5e72ba116ca58f6feea7", "Review changed native full bestiary renderer"
legend_full=legend_full_bytes.decode("utf-8")
legend_full_anchor="\t_getCommonHtmlParts_legendaryActions ({mon, entsLegendaryAction}) {\n\t\tif (!entsLegendaryAction?.length) return \"\";\n\t\tconst ptHeader = Renderer.monster.getLegendaryActionIntro(mon, {styleHint: this._style});\n\t\treturn `${this._getRenderedSectionHeader({mon, title: \"Legendary Actions\", prop: \"legendary\"})}"
legend_full=legend_replace_once(legend_full,legend_full_anchor,legend_full_anchor.replace('title: "Legendary Actions"',"title: Renderer.monster.isSrdLegendaryZh(mon) ? \"傳奇動作\" : \"Legendary Actions\"",1))
write(legend_full_key,legend_full)

# Localize only section headings on existing source-pinned XMM SRD cards.
# The unchanged upstream runtime hashes were already verified above.
monster_zh_names=sorted({name for name,_,_ in NOTES})
assert len(monster_zh_names)==329 and len(NOTES)==1317
monster_zh_predicate="\tstatic isSrdMonsterAbilityZh (mon) {\n\t\tif (mon?.source !== \"XMM\" || mon.srd52 !== true || !__VERIFIED_SRD_NAMES__.includes(mon.name)) return false;\n\t\treturn [\"trait\", \"action\", \"bonus\", \"reaction\", \"legendary\", \"spellcasting\"].some(k => Array.isArray(mon[k]) && mon[k].some(it => (k === \"spellcasting\" ? it.headerEntries : it.entries)?.some(e => typeof e === \"string\" && e.startsWith(\"繁中速查（SRD 5.2.1）｜\"))));\n\t}\n\n".replace("__VERIFIED_SRD_NAMES__",json.dumps(monster_zh_names,ensure_ascii=False,separators=(",",":")))
legend_renderer=legend_replace_once(legend_renderer,legend_anchor,monster_zh_predicate+legend_anchor)
monster_compact_anchor="\t_getHtmlParts_traits ({mon, renderer, entsTrait}) {\n\t\treturn Renderer.monster.getCompactRenderedStringSection({\n\t\t\tent: {...mon, trait: entsTrait},\n\t\t\trenderer,\n\t\t\ttitle: \"Traits\",\n\t\t\tkey: \"trait\","
legend_renderer=legend_replace_once(legend_renderer,monster_compact_anchor,monster_compact_anchor.replace("title: \"Traits\"","title: Renderer.monster.isSrdMonsterAbilityZh(mon) ? \"特性\" : \"Traits\"",1))
monster_full_anchor="\t_getHtmlParts_traits ({mon, entsTrait}) {\n\t\treturn `${entsTrait?.length ? `${this._getRenderedSectionHeader({mon, title: \"Traits\", prop: \"trait\"})}"
legend_full=legend_replace_once(legend_full,monster_full_anchor,monster_full_anchor.replace("title: \"Traits\"","title: Renderer.monster.isSrdMonsterAbilityZh(mon) ? \"特性\" : \"Traits\"",1))
monster_compact_anchor="\t_getCommonHtmlParts_actions ({mon, renderer, entsAction}) {\n\t\treturn Renderer.monster.getCompactRenderedStringSection({\n\t\t\tent: {...mon, action: entsAction},\n\t\t\trenderer,\n\t\t\ttitle: \"Actions\",\n\t\t\tkey: \"action\","
legend_renderer=legend_replace_once(legend_renderer,monster_compact_anchor,monster_compact_anchor.replace("title: \"Actions\"","title: Renderer.monster.isSrdMonsterAbilityZh(mon) ? \"動作\" : \"Actions\"",1))
monster_full_anchor="\t_getCommonHtmlParts_actions ({mon, entsAction}) {\n\t\treturn `${entsAction?.length ? `${this._getRenderedSectionHeader({mon, title: \"Actions\", prop: \"action\"})}"
legend_full=legend_replace_once(legend_full,monster_full_anchor,monster_full_anchor.replace("title: \"Actions\"","title: Renderer.monster.isSrdMonsterAbilityZh(mon) ? \"動作\" : \"Actions\"",1))
monster_compact_anchor="\t_getCommonHtmlParts_bonusActions ({mon, renderer, entsBonusAction}) {\n\t\treturn Renderer.monster.getCompactRenderedStringSection({\n\t\t\tent: {...mon, bonus: entsBonusAction},\n\t\t\trenderer,\n\t\t\ttitle: \"Bonus Actions\",\n\t\t\tkey: \"bonus\","
legend_renderer=legend_replace_once(legend_renderer,monster_compact_anchor,monster_compact_anchor.replace("title: \"Bonus Actions\"","title: Renderer.monster.isSrdMonsterAbilityZh(mon) ? \"附贈動作\" : \"Bonus Actions\"",1))
monster_full_anchor="\t_getCommonHtmlParts_bonusActions ({mon, entsBonusAction}) {\n\t\treturn `${entsBonusAction?.length ? `${this._getRenderedSectionHeader({mon, title: \"Bonus Actions\", prop: \"bonus\"})}"
legend_full=legend_replace_once(legend_full,monster_full_anchor,monster_full_anchor.replace("title: \"Bonus Actions\"","title: Renderer.monster.isSrdMonsterAbilityZh(mon) ? \"附贈動作\" : \"Bonus Actions\"",1))
monster_compact_anchor="\t_getCommonHtmlParts_reactions ({mon, renderer, entsReaction}) {\n\t\treturn Renderer.monster.getCompactRenderedStringSection({\n\t\t\tent: {...mon, reaction: entsReaction},\n\t\t\trenderer,\n\t\t\ttitle: \"Reactions\",\n\t\t\tkey: \"reaction\","
legend_renderer=legend_replace_once(legend_renderer,monster_compact_anchor,monster_compact_anchor.replace("title: \"Reactions\"","title: Renderer.monster.isSrdMonsterAbilityZh(mon) ? \"反應\" : \"Reactions\"",1))
monster_full_anchor="\t_getCommonHtmlParts_reactions ({mon, entsReaction}) {\n\t\treturn `${entsReaction?.length ? `${this._getRenderedSectionHeader({mon, title: \"Reactions\", prop: \"reaction\"})}"
legend_full=legend_replace_once(legend_full,monster_full_anchor,monster_full_anchor.replace("title: \"Reactions\"","title: Renderer.monster.isSrdMonsterAbilityZh(mon) ? \"反應\" : \"Reactions\"",1))
write(legend_renderer_key,legend_renderer)
write(legend_full_key,legend_full)
# Public upstream licenses from the already-reviewed release; original MIT
# and Ace/polylabel/tinyqueue notices remain present.
# Tracked notices are LF-canonical; Windows autocrlf must not change release bytes.
for p in (R/"release/licenses").glob("*.txt"):write("licenses/"+p.name,p.read_bytes().replace(b"\r\n",b"\n"))
# Native bundled third party libraries carry their original open-source notices;
# retain supplemental license notices for the known upstream projects.
for n in ("peerjs","lzma"):
 f=P/("license-"+n+".txt")
 assert f.is_file() and "Permission is hereby granted" in f.read_text(encoding="utf8"),n
 write("licenses/"+n+".txt",f.read_bytes())
with tarfile.open(FA) as t:
 def get(n):return t.extractfile("package/"+n).read()
 css=get("css/all.min.css").decode("utf8").replace("../webfonts/","../fonts/fontawesome-free/")
 write("licenses/fontawesome-free.txt",get("LICENSE.txt"))
 for n in t.getnames():
  if n.startswith("package/webfonts/") and n.endswith((".woff2",".ttf")):write("fonts/fontawesome-free/"+Path(n).name,t.extractfile(n).read())
 # Pro-only styles use the Free solid family, unavailable icons use honest
 # generic fallbacks rather than loading unlicensed Pro glyphs.
 classes=set(re.findall(r"\.((?:fa-)[a-z0-9-]+)(?=[,{])",css))
 original_names=set()
 for sel in re.findall(r"([^{}]+)\{--fa:[^{}]+\}",read("css/fontawesome.css")):
  original_names.update(re.findall(r"\.(fa-[a-z0-9-]+)",sel))
 used=set()
 for f in OUT.rglob("*"):
  if f.is_file() and f.suffix in {".js",".html",".css"}:used.update(re.findall(r"\bfa-[a-z0-9-]+\b",f.read_text(encoding="utf-8-sig")))
 missing=sorted((used & original_names)-classes)
 mappings={"fa-paw-claws":"fa-paw","fa-users-crown":"fa-users","fa-treasure-chest":"fa-box-open","fa-staff":"fa-wand-sparkles","fa-scroll-old":"fa-scroll","fa-hand-holding-magic":"fa-wand-magic","fa-quran":"fa-book-quran","fa-helmet-battle":"fa-helmet-safety","fa-fist-raised":"fa-hand-fist"}
 fallback=[]
 for icon in missing:
  target=mappings.get(icon,"fa-circle-question")
  match=re.search(r"[^{}]*\."+re.escape(target)+r"(?=[,{])[^{}]*\{--fa:([^}]+)\}",css)
  if not match:match=re.search(r"\.fa-circle-question\{--fa:([^}]+)\}",css)
  assert match,target
  fallback.append("."+icon+"{--fa:"+match.group(1)+"}")
 style=".fal,.fa-light,.fat,.fa-thin,.fad,.fa-duotone,.far,.fa-regular{font-family:'Font Awesome 6 Free'!important;font-weight:900!important;display:inline-block;font-style:normal;line-height:1;text-rendering:auto;-webkit-font-smoothing:antialiased}.fal::before,.fa-light::before,.fat::before,.fa-thin::before,.fad::before,.fa-duotone::before{content:var(--fa)}"
 write("css/fontawesome.css",css+"\n"+style+"\n"+"".join(fallback))
with tarfile.open(BS) as t:
 raw=t.extractfile("package/fonts/glyphicons-halflings-regular.woff2").read()
 assert raw==(SRC/"fonts/glyphicons-halflings-regular.woff2").read_bytes()
 write("fonts/glyphicons-halflings-regular.woff2",raw)
 write("licenses/bootstrap-glyphicons.txt",t.extractfile("package/LICENSE").read())
# System fallback for fonts not in this publication scope; preserve other CSS.
for k in ("css/main.css","css/bootstrap.css"):
 s=(OUT/k).read_text(encoding="utf-8-sig")
 s=re.sub(r"@font-face\{[^{}]+\}",lambda m:m[0] if "Glyphicons Halflings" in m[0] else "",s)
 for font in ("Convergence","Roboto",'"Blambot Casual"'):s=s.replace("font-family:"+font,"font-family:system-ui")
 write(k,s)
s=(OUT/"css/bestiary.css").read_text(encoding="utf-8-sig")
s=re.sub(r'url\(["\']?\.\./img/bestiary/stat-block-top-texture\.webp["\']?\)',"none",s)
write("css/bestiary.css",s)
# Generic site notice, not a substitute monster portrait or map.
svg='<svg xmlns="http://www.w3.org/2000/svg" width="240" height="180" viewBox="0 0 240 180"><rect width="240" height="180" rx="4" fill="#eef0f2"/><text x="120" y="88" text-anchor="middle" font-family="sans-serif" font-size="15" fill="#46535e">圖資尚未發布</text><text x="120" y="110" text-anchor="middle" font-family="sans-serif" font-size="11" fill="#46535e">5Rtool</text></svg>'
write("asset-unavailable.svg",svg)
write("asset-unavailable.html",'<!doctype html><html lang="zh-Hant-TW"><meta charset="utf-8"><meta name="robots" content="noindex"><title>素材尚未發布</title><link rel="icon" href="data:,"><h1>素材尚未發布</h1><p>這個圖片、地圖、音效或原版 PDF 尚未確認個別發布範圍，原始檔案仍保留在本機書庫。</p><a href="/">返回 5Rtool</a></html>')
write("404.html",'<!doctype html><meta charset="utf-8"><title>404</title><link rel="icon" href="data:,"><p>找不到指定資源。</p>')
for f in OUT.rglob("*.html"):
 if f.name in ("asset-unavailable.html","404.html"):continue
 s=f.read_text(encoding="utf-8-sig")
 s=re.sub(r'<link\b[^>]*\brel=["\'](?:icon|apple-touch-icon|mask-icon|manifest|search)["\'][^>]*>','',s,flags=re.I)
 s=re.sub(r'<meta\b[^>]*\bname=["\']msapplication-config["\'][^>]*>','',s,flags=re.I)
 s=s.replace("</head>",'<link rel="icon" href="data:,">\n</head>',1)
 if f.name=="bestiary.html" and f.parent==OUT:
  # Imported once through the bestiary ES module (rather than independently).
  for script_name in ("filter-common.js","filter-bestiary.js"):
   tag=f'<script type="text/javascript" defer src="js/{script_name}"></script>'
   assert s.count(tag)==1, script_name
   s=s.replace(tag,"",1)
 if f.name in ("index.html","5rtools.html","5etools.html"):
  note='<div class="container ve-small ve-py-2" id="publication-scope">完整原生規則資料（2014／2024）。目前部分正文仍為英文；原版圖資、地圖、音效與 PDF 未發布，圖示使用開源免費版。<a href="books.html">規則書與擴充</a>｜<a href="adventures.html">冒險劇本</a>｜<a href="https://linheng1230.github.io/TRPG_playercheet/">角色建立器</a></div>'
  s=s.replace("</header>","</header>"+note,1)
 write(f.relative_to(OUT).as_posix(),s)
# Known exceptional media routes must not be confused with readable images.
pdfs=sorted(p.relative_to(ASSETS).as_posix() for p in ASSETS.rglob("*.pdf"))
pdfs.append("img/pdf/XDMG/combined-tracking-sheets.pdf")
redirects="".join("/"+k.replace(" ","%20")+" /asset-unavailable.html 302\n" for k in sorted(set(pdfs)))
redirects+="/img/* /asset-unavailable.svg 302\n/audio/* /asset-unavailable.html 302\n/card-icons/* https://5rtool-tw-assets.pages.dev/card-icons/:splat 302\n"
write("_redirects",redirects)
write("_headers",read("_headers"))
# Keep rule-links IDs, hashes and immutable shared revision unchanged; the approved display label is normalized above.
assert len(obj("rule-links.json")["entries"])==391
books=json.loads((OUT/"data/books.json").read_text(encoding="utf8"))["book"]
adv=json.loads((OUT/"data/adventures.json").read_text(encoding="utf8"))["adventure"]
assert len(books)==61 and len(adv)==98
info={"nativeVersion":"2.28.1","books":len(books),"adventures":len(adv),"scope":"user-authorized native rule data, open runtime, no commercial artwork/audio/PDF or Pro fonts; third-party reference bodies held","heldReferenceOverlays":dict(overlays),"fontAwesome":"Free 6.7.2","dataFiles":dict(data_counts),"fallbackIconClasses":len(fallback)}
write("release-info.json",json.dumps(info,indent=2))
files={p.relative_to(OUT).as_posix():sha(p.read_bytes()) for p in OUT.rglob("*") if p.is_file() and p.name!="release-manifest.json"}
write("release-manifest.json",json.dumps(files,indent=2))
assert not any(k.startswith(("audio/","fonts/languages/","fonts/fontawesome/","img/")) for k in files)
assert len(files)+1<=20000 and max(p.stat().st_size for p in OUT.rglob("*") if p.is_file())<=25*1024**2
report={"info":info,"files":len(files)+1,"heldAssetPaths":dict(held),"pdfRoutes":len(set(pdfs))}
(P/"cloudflare-full-rules-release-report.json").write_text(json.dumps(report,indent=2),encoding="utf8")
print(json.dumps(report,ensure_ascii=True),flush=True)
