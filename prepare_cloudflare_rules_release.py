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
# Druid base-feature notes, public SRD 5.2.1 only; source-qualified native display.
DRUID_NOTES = {
 ("Druidic",1):(
  "6688987980edfddf45272fde1e9731523b2de18075928d97af873d4413abf9a3",
  "繁中速查（SRD 5.2.1）｜德魯伊語：習得德魯伊語，且始終準備{@spell Speak with Animals|XPHB|動物交談}，不計入一般準備上限。可留下秘密訊息；懂德魯伊語者自動發現，其他生物須成功通過智力（調查）DC15 才察覺，且無魔法不能解讀。",
 ),
 ("Wild Companion",2):(
  "5b0266f2df52b106a1dcd5a8cd69adf464fbffa2b12d9d45f91ed24d11a44155",
  "繁中速查（SRD 5.2.1）｜荒野夥伴：以魔法動作消耗1個法術位或1次荒野變形，無需材料即可施放{@spell Find Familiar|XPHB|尋獲魔寵}。選擇法術允許的CR 0野獸形態（如貓、烏鴉），保留其數值，但生物類型改為妖精；不是從妖精圖鑑選生物。魔寵不能攻擊；完成長休後消失。此特性的施放方式不能改為免消耗的儀式施法。",
 ),
}
def project_druid_features_zh(data):
 prefix="繁中速查（SRD 5.2.1）｜"
 for (name,level),(expected,note) in DRUID_NOTES.items():
  rows=[r for r in data["classFeature"] if r.get("name")==name
   and r.get("level")==level and r.get("className")=="Druid"
   and r.get("classSource")=="XPHB" and r.get("source")=="XPHB"
   and r.get("srd52") is True]
  assert len(rows)==1, f"Expected one source-qualified Druid feature: {name}"
  entries=rows[0]["entries"]
  assert isinstance(entries,list)
  matched=[i for i,e in enumerate(entries) if isinstance(e,str) and e.startswith(prefix)]
  if matched:
   assert matched==[len(entries)-1] and entries[-1]==note, f"Unexpected existing note: {name}"
   original=entries[:-1]
  else:
   original=entries
  assert sha(json.dumps(original,ensure_ascii=False,separators=(",",":")).encode("utf8"))==expected, f"Review changed source before projecting {name}"
  if not matched: entries.append(note)
 return data

druid_key="data/class/class-druid.json"
druid_original=json.loads((OUT/druid_key).read_text(encoding="utf-8-sig"))
druid_result=project_druid_features_zh(json.loads(json.dumps(druid_original,ensure_ascii=False)))
assert set(druid_result)==set(druid_original)
changed=[]
for key,value in druid_original.items():
 if key!="classFeature":
  assert druid_result[key]==value
  continue
 assert len(druid_result[key])==len(value)
 for old,new in zip(value,druid_result[key]):
  if old==new: continue
  assert old.get("source")==old.get("classSource")=="XPHB" and old.get("srd52") is True
  assert new["entries"][:-1]==old["entries"]
  assert {k:v for k,v in new.items() if k!="entries"}=={k:v for k,v in old.items() if k!="entries"}
  changed.append((new["name"],new["level"]))
assert set(changed)==set(DRUID_NOTES) and len(changed)==2
once=json.dumps(druid_result,ensure_ascii=False,separators=(",",":"))
assert json.dumps(project_druid_features_zh(druid_result),ensure_ascii=False,separators=(",",":"))==once
write(druid_key,once)
write("licenses/srd-5.2.1-druid-zh.txt",
 "Derived from System Reference Document 5.2.1 by Wizards of the Coast LLC, licensed CC BY 4.0.\n"
 "https://www.dndbeyond.com/srd\nhttps://creativecommons.org/licenses/by/4.0/\n"
 "Changes: original Traditional Chinese quick-reference notes for the Druidic and Wild Companion features; original English rules and native source identities retained.\n")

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
# Source-pinned reference estimates for 114 existing SRD 2024 magic items.
item_rows=json.loads((OUT/"data/items.json").read_text(encoding="utf-8-sig"))["item"]
base_rows=json.loads((OUT/"data/items-base.json").read_text(encoding="utf-8-sig"))["baseitem"]
def exact_price_item(rows,name,source):
 matches=[row for row in rows if (row["name"],row["source"])==(name,source)]
 assert len(matches)==1,(name,source)
 return matches[0]
assert sum(x.get("source")=="XDMG" and x.get("srd52") is True and x.get("basicRules2024") is True for x in item_rows)==304
price_base_pins=json.loads(r'''[["dagger|xphb","Dagger",215,"M|XPHB",200,"匕首"],["greatclub|xphb","Greatclub",215,"M|XPHB",20,"巨棒"],["horn|xphb","Horn",221,"INS|XPHB",300,"號角"],["javelin|xphb","Javelin",215,"M|XPHB",50,"標槍"],["longsword|xphb","Longsword",215,"M|XPHB",1500,"長劍"],["mace|xphb","Mace",215,"M|XPHB",500,"硬頭錘"],["plate armor|xphb","Plate Armor",219,"HA|XPHB",150000,"板甲"],["quarterstaff|xphb","Quarterstaff",215,"M|XPHB",20,"長棍"],["scale mail|xphb","Scale Mail",219,"MA|XPHB",5000,"鱗甲"],["scimitar|xphb","Scimitar",215,"M|XPHB",2500,"彎刀"],["shield|xphb","Shield",219,"S|XPHB",1000,"盾牌"],["studded leather armor|xphb","Studded Leather Armor",219,"LA|XPHB",4500,"鑲釘皮甲"],["trident|xphb","Trident",215,"M|XPHB",500,"三叉戟"],["warhammer|xphb","Warhammer",215,"M|XPHB",1500,"戰錘"]]''')
price_bases={}
for key,name,page,type_,cp,zh in price_base_pins:
 row=exact_price_item(base_rows,name,"XPHB")
 assert key==name.lower()+"|xphb"
 assert (row["page"],row["type"],row["value"],row["nameZh"],row.get("srd52"),row.get("basicRules2024"))==(page,type_,cp,zh,True,True),(name,"base price changed")
 price_bases[key]=(cp,zh)
# Every record was individually read from the current exact public native snapshot.
price_pins=json.loads(r'''[["Animated Shield",229,"very rare","S|XPHB","shield|xphb",false],["Armor of Invulnerability",152,"legendary","HA|XPHB","plate armor|xphb",false],["Arrow-Catching Shield",231,"rare","S|XPHB","shield|xphb",false],["Black Dragon Scale Mail",254,"very rare","MA|XPHB","scale mail|xphb",false],["Blue Dragon Scale Mail",254,"very rare","MA|XPHB","scale mail|xphb",false],["Boots of Elvenkind",239,"uncommon",null,null,false],["Boots of Levitation",239,"rare",null,null,false],["Boots of Speed",240,"rare",null,null,false],["Boots of Striding and Springing",240,"uncommon",null,null,false],["Boots of the Winterlands",240,"uncommon",null,null,false],["Brass Dragon Scale Mail",254,"very rare","MA|XPHB","scale mail|xphb",false],["Bronze Dragon Scale Mail",254,"very rare","MA|XPHB","scale mail|xphb",false],["Copper Dragon Scale Mail",254,"very rare","MA|XPHB","scale mail|xphb",false],["Dagger of Venom",248,"rare","M|XPHB","dagger|xphb",false],["Dwarven Thrower",256,"very rare","M|XPHB","warhammer|xphb",false],["Elixir of Health",257,"rare","P|XPHB",null,true],["Glamoured Studded Leather",264,"rare","LA|XPHB","studded leather armor|xphb",false],["Gold Dragon Scale Mail",254,"very rare","MA|XPHB","scale mail|xphb",false],["Green Dragon Scale Mail",254,"very rare","MA|XPHB","scale mail|xphb",false],["Horn of Blasting",270,"rare","INS|XPHB","horn|xphb",false],["Horn of Valhalla, Brass",270,"rare","INS|XPHB","horn|xphb",false],["Horn of Valhalla, Bronze",270,"very rare","INS|XPHB","horn|xphb",false],["Horn of Valhalla, Iron",270,"legendary","INS|XPHB","horn|xphb",false],["Horn of Valhalla, Silver",270,"rare","INS|XPHB","horn|xphb",false],["Javelin of Lightning",275,"uncommon","M|XPHB","javelin|xphb",false],["Mace of Disruption",276,"rare","M|XPHB","mace|xphb",false],["Mace of Smiting",276,"rare","M|XPHB","mace|xphb",false],["Oil of Etherealness",282,"rare","P|XPHB",null,true],["Oil of Sharpness",282,"very rare","P|XPHB",null,true],["Oil of Slipperiness",283,"uncommon","P|XPHB",null,true],["Philter of Love",285,"uncommon","P|XPHB",null,true],["Potion of Acid Resistance",289,"uncommon","P|XPHB",null,true],["Potion of Animal Friendship",287,"uncommon","P|XPHB",null,true],["Potion of Clairvoyance",287,"rare","P|XPHB",null,true],["Potion of Climbing",287,"common","P|XPHB",null,true],["Potion of Cloud Giant Strength",288,"very rare","P|XPHB",null,true],["Potion of Cold Resistance",289,"uncommon","P|XPHB",null,true],["Potion of Diminution",287,"rare","P|XPHB",null,true],["Potion of Fire Giant Strength",288,"rare","P|XPHB",null,true],["Potion of Fire Resistance",289,"uncommon","P|XPHB",null,true],["Potion of Flying",287,"very rare","P|XPHB",null,true],["Potion of Force Resistance",289,"uncommon","P|XPHB",null,true],["Potion of Frost Giant Strength",288,"rare","P|XPHB",null,true],["Potion of Gaseous Form",287,"rare","P|XPHB",null,true],["Potion of Greater Healing",288,"uncommon","P|XPHB",null,true],["Potion of Growth",288,"uncommon","P|XPHB",null,true],["Potion of Heroism",288,"rare","P|XPHB",null,true],["Potion of Hill Giant Strength",288,"uncommon","P|XPHB",null,true],["Potion of Invisibility",288,"rare","P|XPHB",null,true],["Potion of Invulnerability",288,"rare","P|XPHB",null,true],["Potion of Lightning Resistance",289,"uncommon","P|XPHB",null,true],["Potion of Longevity",288,"very rare","P|XPHB",null,true],["Potion of Mind Reading",288,"rare","P|XPHB",null,true],["Potion of Necrotic Resistance",289,"uncommon","P|XPHB",null,true],["Potion of Poison",288,"uncommon","P|XPHB",null,true],["Potion of Poison Resistance",289,"uncommon","P|XPHB",null,true],["Potion of Psychic Resistance",289,"uncommon","P|XPHB",null,true],["Potion of Radiant Resistance",289,"uncommon","P|XPHB",null,true],["Potion of Speed",289,"very rare","P|XPHB",null,true],["Potion of Stone Giant Strength",288,"rare","P|XPHB",null,true],["Potion of Storm Giant Strength",288,"legendary","P|XPHB",null,true],["Potion of Superior Healing",288,"rare","P|XPHB",null,true],["Potion of Supreme Healing",288,"very rare","P|XPHB",null,true],["Potion of Thunder Resistance",289,"uncommon","P|XPHB",null,true],["Potion of Vitality",289,"very rare","P|XPHB",null,true],["Potion of Water Breathing",289,"uncommon","P|XPHB",null,true],["Quarterstaff of the Acrobat",291,"very rare","M|XPHB","quarterstaff|xphb",false],["Red Dragon Scale Mail",254,"very rare","MA|XPHB","scale mail|xphb",false],["Ring of Acid Resistance",294,"rare","RG|XDMG",null,false],["Ring of Animal Influence",292,"rare","RG|XDMG",null,false],["Ring of Cold Resistance",294,"rare","RG|XDMG",null,false],["Ring of Djinni Summoning",292,"legendary","RG|XDMG",null,false],["Ring of Elemental Command (Air)",292,"legendary","RG|XDMG",null,false],["Ring of Elemental Command (Earth)",292,"legendary","RG|XDMG",null,false],["Ring of Elemental Command (Fire)",292,"legendary","RG|XDMG",null,false],["Ring of Elemental Command (Water)",292,"legendary","RG|XDMG",null,false],["Ring of Evasion",293,"rare","RG|XDMG",null,false],["Ring of Feather Falling",293,"rare","RG|XDMG",null,false],["Ring of Fire Resistance",294,"rare","RG|XDMG",null,false],["Ring of Force Resistance",294,"rare","RG|XDMG",null,false],["Ring of Free Action",293,"rare","RG|XDMG",null,false],["Ring of Invisibility",293,"legendary","RG|XDMG",null,false],["Ring of Jumping",293,"uncommon","RG|XDMG",null,false],["Ring of Lightning Resistance",294,"rare","RG|XDMG",null,false],["Ring of Mind Shielding",293,"uncommon","RG|XDMG",null,false],["Ring of Necrotic Resistance",294,"rare","RG|XDMG",null,false],["Ring of Poison Resistance",294,"rare","RG|XDMG",null,false],["Ring of Protection",294,"rare","RG|XDMG",null,false],["Ring of Psychic Resistance",294,"rare","RG|XDMG",null,false],["Ring of Radiant Resistance",294,"rare","RG|XDMG",null,false],["Ring of Regeneration",294,"very rare","RG|XDMG",null,false],["Ring of Shooting Stars",294,"very rare","RG|XDMG",null,false],["Ring of Spell Storing",295,"rare","RG|XDMG",null,false],["Ring of Spell Turning",295,"legendary","RG|XDMG",null,false],["Ring of Swimming",295,"uncommon","RG|XDMG",null,false],["Ring of Telekinesis",295,"very rare","RG|XDMG",null,false],["Ring of the Ram",296,"rare","RG|XDMG",null,false],["Ring of Three Wishes",296,"legendary","RG|XDMG",null,false],["Ring of Thunder Resistance",294,"rare","RG|XDMG",null,false],["Ring of Warmth",296,"uncommon","RG|XDMG",null,false],["Ring of Water Walking",296,"uncommon","RG|XDMG",null,false],["Ring of X-ray Vision",296,"rare","RG|XDMG",null,false],["Scimitar of Speed",302,"very rare","M|XPHB","scimitar|xphb",false],["Sentinel Shield",303,"uncommon","S|XPHB","shield|xphb",false],["Shield of Missile Attraction",304,"rare","S|XPHB","shield|xphb",false],["Shield of the Cavalier",304,"very rare","S|XPHB","shield|xphb",false],["Silver Dragon Scale Mail",254,"very rare","MA|XPHB","scale mail|xphb",false],["Slippers of Spider Climbing",304,"uncommon",null,null,false],["Spellguard Shield",305,"very rare","S|XPHB","shield|xphb",false],["Sun Blade",312,"rare","M|XPHB","longsword|xphb",false],["Thunderous Greatclub",316,"very rare","M|XPHB","greatclub|xphb",false],["Trident of Fish Command",317,"uncommon","M|XPHB","trident|xphb",false],["White Dragon Scale Mail",254,"very rare","MA|XPHB","scale mail|xphb",false],["Winged Boots",325,"uncommon",null,null,false]]''')
assert len(price_pins)==114 and len({x[0] for x in price_pins})==114
assert len(price_bases)==14
price_rarity_cp={"common":10000,"uncommon":40000,"rare":400000,"very rare":4000000,"legendary":20000000}
def price_format_cp(cp):
 assert isinstance(cp,int) and cp>0
 return " ".join(f"{amount:,} {unit}" for amount,unit in [(cp//100,"GP"),(cp%100//10,"SP"),(cp%10,"CP")] if amount)
item_reference_values={}
consumable_count=base_count=ring_count=shoe_count=0
for name,page,rarity,type_,base,source_cns in price_pins:
 row=exact_price_item(item_rows,name,"XDMG")
 assert (row["page"],row["rarity"],row.get("type"),row.get("baseItem"),"CNS" in row.get("miscTags",[]),row.get("srd52"),row.get("basicRules2024"))==(page,rarity,type_,base,source_cns,True,True),(name,"review new item metadata")
 assert row.get("value") is None,(name,"preserve newly priced item")
 assert rarity in price_rarity_cp and type_!="SC|XPHB"
 consumed=False
 if type_=="P|XPHB":
  assert source_cns and base is None
  consumed=True
 elif name=="Ring of Three Wishes":
  # Official final source explicitly lists Consumable; last charge permanently
  # removes magic. Not a heuristic based on temporary recharge limits.
  assert type_=="RG|XDMG" and not source_cns and base is None
  assert "becomes nonmagical" in str(row["entries"]) and "last charge" in str(row["entries"])
  consumed=True
 else:
  assert not source_cns
 if type_=="RG|XDMG":
  ring_count+=1
  assert base is None
 if type_ is None and base is None:
  shoe_count+=1
  assert row.get("wondrous") is True
 cp=price_rarity_cp[rarity]//(2 if consumed else 1)
 if consumed: consumable_count+=1
 reason="消耗品半價" if consumed else "稀有度"
 if base:
  base_count+=1
  assert not consumed
  extra,zh=price_bases[base]
  cp+=extra
  reason="含"+zh+" "+price_format_cp(extra)
 label="DMG 2024 參考價："+price_format_cp(cp)+"（"+reason+"，實際交易由 DM 決定）"
 item_reference_values[name]=[page,rarity,label]
assert (consumable_count,base_count,ring_count,shoe_count)==(41,33,34,7)
# Add 70 separately reviewed reusable/no-base items to the existing 114-label map.
# Do not replace or mutate the earlier exact-price records.
price_reusable_pins=json.loads(r'''[["Belt of Cloud Giant Strength",236,"legendary","3b254aaeea36d1c43b63471731d4e5fd69b65093bec54f0cf7bb8c43a5c06078"],["Belt of Dwarvenkind",235,"rare","75a61757a78f7391c2b438ab2123874a57c00755ec741e579e73c22ee4e23ba9"],["Belt of Fire Giant Strength",236,"very rare","fd710a6b56a1c4873c79c4235bbe4d1d4594781e32ec83df5e1a109d7ee8d549"],["Belt of Frost Giant Strength",236,"very rare","fd2d0403ecdd7ab0d057742807d6b8dfb140113b4840499f2c27e554ed338f2c"],["Belt of Hill Giant Strength",236,"rare","64c4edc38a6422491dc28e7126de4725f91119fa5e5016c3b76b867c67a8cb07"],["Belt of Stone Giant Strength",236,"very rare","fd2d0403ecdd7ab0d057742807d6b8dfb140113b4840499f2c27e554ed338f2c"],["Belt of Storm Giant Strength",236,"legendary","b44b5faa4a71906addbed46d305ccb88688a19a495e6208dbfa75317dff571cf"],["Bracers of Archery",240,"uncommon","e8a5068e0175b49fc5d6bbdefb8f610c8a1ec8021bd6390cbd12f47070e5b671"],["Bracers of Defense",241,"rare","193f66b295c60b102ca96c39ff9215b802f584fae8c9453737c784d0e6966eb7"],["Brooch of Shielding",241,"uncommon","92a28fa91e84cfa5793df79f0bbb982340c83fce346fa38dc6044174b0ff0934"],["Cape of the Mountebank",242,"rare","c0330838d9a10b39d697425cb619888aad1ee781044859667f48d908ba4553c4"],["Circlet of Blasting",244,"uncommon","685cd17ca2c3afffd4006a6b85d3914210b359fafec7acba8fb0a065bacf88d0"],["Cloak of Arachnida",244,"very rare","1cb23dc4afa997a23126836e7778cfaf57641b3119eabb6401323ea495f2c2b9"],["Cloak of Displacement",244,"rare","8235c3c47b3bfef983727870047381520f5bcca7af7a99078dfb03011ff1ef2e"],["Cloak of Elvenkind",244,"uncommon","5bbd0e72e94a07a97de06e0f44bd378a19ff7306e1486ed8504c6b9adc281970"],["Cloak of Invisibility",244,"legendary","54da41b800c6477217e0a698a85ecf36eb58d7adb4fa355ad552569ca7535822"],["Cloak of Protection",245,"uncommon","b782a3fd770a6af273ee82cfc419a8d3cd5ecfb01e71586dba74fa3e174e3163"],["Cloak of the Bat",245,"rare","61b103b3bc1411d440b5e97be6423f4d26f5fee518eb66f8e2faf4669eb57108"],["Cloak of the Manta Ray",245,"uncommon","deafc5949f4392047096f0487cef0c94478e1f5cdf7b1bfe595aa0a14e27a3f0"],["Cube of Force",246,"rare","aa4355b9b81d396a6158d58517ff44c6336185270d2c2667519bc25a71708ca3"],["Cubic Gate",247,"legendary","45048bff384f995fefebd30e087882ef91bd4a14cfd459eb05836f8cbfd884c9"],["Eyes of Charming",261,"uncommon","df05aec61ada884f30c1dbb251561060ae9c94efc6987853314931293a96d2a5"],["Eyes of Minute Seeing",261,"uncommon","f9b348785cacd7451018d90fea872b90ce255960e036e1c162502b798c228208"],["Eyes of the Eagle",261,"uncommon","2f50ea771621f653ee3a1d155acfcc3dc12402a38d7976ea87309fc9c5676612"],["Figurine of Wondrous Power, Bronze Griffon",261,"rare","6dd6c636449c7d8eeb65a88dc1422d95d7860ed847f3fd16bfd42cf2bd4ba4d5"],["Figurine of Wondrous Power, Ebony Fly",261,"rare","04c867dead2afd2e057c3016379e7351aaee149096259256ff745ad4f7eef5c7"],["Figurine of Wondrous Power, Golden Lions",261,"rare","e338b1ced6f75f9863b5d9d8cff01c6db667fb7de39819c99d8d7ebaef7a1fb6"],["Figurine of Wondrous Power, Ivory Goats",261,"rare","2edd3fcb8133388d5de7cb1865e9b31e1ae5cc7ca39cbcb434de6ea4ef051997"],["Figurine of Wondrous Power, Marble Elephant",261,"rare","eb81b64ca3bfb5d6ada2270b9da7598f34332d6a62be72aabeaf8eb3e8749fe1"],["Figurine of Wondrous Power, Obsidian Steed",261,"very rare","0db1253512e032620e14a6a1ccf96aba784d073abbf6d4172169880e006044ac"],["Figurine of Wondrous Power, Onyx Dog",261,"rare","4d5f2342f3a597b0dedfb65210e50a61283c03e48dd347094f71b7e9889f8611"],["Figurine of Wondrous Power, Serpentine Owl",261,"rare","9cb06427e6a268beefc506d4f982d856241e23913537e9a26995308217c7da09"],["Figurine of Wondrous Power, Silver Raven",261,"uncommon","464c57d9b1495eae81337c5b429a7be038bdce2e8f6396c59eb6b28cf2bfe082"],["Gauntlets of Ogre Power",264,"uncommon","ccf3e003f600d1078e749a44edaea40bf17c85c1acb1c841384d8f55039bdd28"],["Gloves of Missile Snaring",265,"uncommon","ac170dfb922d094b73d4dab3e0e8312198bd855ce030f0437642014da746c951"],["Gloves of Swimming and Climbing",265,"uncommon","2d4cbd4c3a79af0a164ff92063f47fb5e6c5446fa221fd25e96586fe0e8100eb"],["Gloves of Thievery",265,"uncommon","cca8492e00b30b2f9c9b83da948beb141d5eb231c1864d046b1f7bec46cd2540"],["Goggles of Night",265,"uncommon","7d224a3c660b40ed979bab1436e16225b98a0cdde3130a0552e792da56ac81ce"],["Hat of Disguise",266,"uncommon","96f88eb43e4a6667cfdff5e7d51b13121e05793d7286a5546cf669d90750fd15"],["Headband of Intellect",268,"uncommon","825194aa04471a810250169dcd04005946f51a475392f9911e1c3ad07af361cc"],["Helm of Comprehending Languages",268,"uncommon","93750e8c2c4e68fe1e5e9b093165a7123382e93e81be6ec38274cf2e8a0deddf"],["Helm of Telepathy",268,"uncommon","ebcb67fe261870518d682de3124961f4f2034df8a2df8cafbe4f2045330c6122"],["Helm of Teleportation",268,"rare","da4daf9214909a360e49e7fa22a22fb85c59ce503ac7f07750690137e56033be"],["Horseshoes of a Zephyr",270,"very rare","5bfcea2d836724b339fa8ac2c4cc4cf3604a940a3ddbe2f98e81976e43b29e10"],["Horseshoes of Speed",270,"rare","92444874a0ce1644d8549a9e32088aa68ec1978dc90247ce7300155690fda00b"],["Ioun Stone, Agility",273,"very rare","c25bba14caf14b5a971c83395782f9c3501e8f96ff12c9b17a05b5a0a0a7708e"],["Ioun Stone, Awareness",273,"rare","814ef1b01ca5d38d2d430edac80c940caea61ff599cbfdad7c5131fc823fe02a"],["Ioun Stone, Fortitude",273,"very rare","c3f45c777851e1c0b73efd9e1ef74a7b529b3fc8d6b35cd586713169fa930fd2"],["Ioun Stone, Insight",273,"very rare","13495e0877f344cc98ac02748e02fe6dc9ec344161294ad3fbc7d897c0e876eb"],["Ioun Stone, Intellect",273,"very rare","a0833e64d18296360186564bf77dc1f001f4a1cd1825315cf09b83921a714d26"],["Ioun Stone, Leadership",273,"very rare","ace4c872445e20901446c769ee66b48fb7103d2c87e4cd2cf13673a1172aca1f"],["Ioun Stone, Mastery",273,"legendary","aa9267e44073b6398d62c5c8b2219196567904f6aaf5ec476f26b540d4a3d81f"],["Ioun Stone, Protection",273,"rare","1c984e319a1c2375a8c4dbab18383177e58567dc12f23313159c1e8825b6ce26"],["Ioun Stone, Regeneration",273,"legendary","142a2f27bacc535bf6666b7da8ee04945b8ac756b1dcf1aabd1732c04170f4af"],["Ioun Stone, Reserve",273,"rare","7d9e8f3d08ba7762e3454394cf595c472dfce0ecde76e5a67325bd99724e5b8b"],["Ioun Stone, Strength",273,"very rare","29b2ca39e2799fdd36b50995b136be28c6aaf2357d94e3b923e3540a51a6b4e2"],["Ioun Stone, Sustenance",273,"rare","e0d99f7927fd719bc5d77183f7c00bfe34c5c43886106477b55a740f9e4bdc07"],["Mantle of Spell Resistance",276,"rare","94ee36c1c7547a4893fb6c3f1fb640783677f17b36726c314b7283610de514ef"],["Medallion of Thoughts",278,"uncommon","780b6f887c755f87974a3848a78e3caaf1d8ca359f367c04134930d81066d921"],["Necklace of Adaptation",280,"uncommon","7aa6660d7bf6a6cc334e93a88b0a5134cf05b025296a13ce036a80b8e20b79b9"],["Necklace of Prayer Beads",281,"rare","68109c741bc905bbaed68886e0fc4a06798c30281c1cb14926bf142aacd6858b"],["Periapt of Health",284,"uncommon","31f1239af4a12a0a7751ae1e2622558a2813e1f6d46fa79074ed15089c4cde44"],["Periapt of Proof against Poison",284,"rare","d4eaeda5c09365a95cb8c1726094d1256ea1b4ac2411968364c85fa059d7f0de"],["Periapt of Wound Closure",284,"uncommon","fffe8f1ab79256de210e48f301e8958570b87fbb6e51748d4bb1226dffeb2413"],["Portable Hole",286,"rare","0ffc9eff1223431f7c469579313e126c1ebf38b29376267b8bf5d01bf7558155"],["Sending Stones",303,"uncommon","3dcc7af863eeea8205ac4cb3867b463e231778f4e940245eb75d1696a4ad9276"],["Stone of Controlling Earth Elementals",312,"rare","67407e53ac068fa3591f2f853d2f653970405d9e4420a0f0f63231b1cf452745"],["Stone of Good Luck",312,"uncommon","a2bf7db6e44a3fe80a4e3d62f61124b6a6570c587779591a51c288ed9d9ff122"],["Talisman of the Sphere",315,"legendary","1f84d40b5c7fc9edf87d9958be0db6a550bd8befe99f1d9e2ad79b6968d98464"],["Wings of Flying",324,"rare","6f91042233efdeca359a72e9e6e489ecbbbad464698601002b7bd5952ad24e91"]]''')
assert len(item_reference_values)==114
assert len(price_reusable_pins)==70 and len({x[0] for x in price_reusable_pins})==70
for name,page,rarity,entries_pin in price_reusable_pins:
 row=exact_price_item(item_rows,name,"XDMG")
 assert name not in item_reference_values
 assert (row["page"],row["rarity"],row.get("type"),row.get("baseItem"),row.get("wondrous"),"CNS" in row.get("miscTags",[]),row.get("srd52"),row.get("basicRules2024"),row.get("value"))==(page,rarity,None,None,True,False,True,True,None),(name,"review reusable item metadata")
 assert sha(json.dumps(row["entries"],ensure_ascii=False,sort_keys=True,separators=(",",":")).encode("utf8"))==entries_pin,(name,"review changed native source body")
 cp=price_rarity_cp[rarity]
 label="DMG 2024 參考價："+price_format_cp(cp)+"（稀有度，實際交易由 DM 決定）"
 item_reference_values[name]=[page,rarity,label]
assert len(item_reference_values)==184

item_render_key="js/render-items.js"
item_render_bytes=(OUT/item_render_key).read_bytes()
assert sha(item_render_bytes)=="dc4a76057172ce20a9b30e64c68b2a374fcd6063403ab443a6d9c96edc159557","Review changed native item renderer"
item_render=item_render_bytes.decode("utf8")
item_value_anchor='\t\tconst textLeft = [Parser.itemValueToFullMultiCurrency(ent, {styleHint: this._style}), Parser.itemWeightToFull(ent)].filter(Boolean).join(", ").uppercaseFirst();'
assert item_render.count(item_value_anchor)==1
item_value_projection='\t\tconst explicitValue = Parser.itemValueToFullMultiCurrency(ent, {styleHint: this._style});\n\t\tconst referenceValues = '+json.dumps(item_reference_values,ensure_ascii=False,separators=(",",":"))+';\n\t\tconst reference = Object.hasOwn(referenceValues, ent.name) ? referenceValues[ent.name] : null;\n\t\tconst referenceValue = !explicitValue && ent.source === "XDMG" && ent.srd52 === true && ent.basicRules2024 === true && reference?.[0] === ent.page && reference?.[1] === ent.rarity ? reference[2] : "";\n\t\tconst textLeft = [explicitValue || referenceValue, Parser.itemWeightToFull(ent)].filter(Boolean).join(", ").uppercaseFirst();'
write(item_render_key,item_render.replace(item_value_anchor,item_value_projection,1))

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
