from pathlib import Path
import json,re
ROOT=Path(__file__).resolve().parent
UP=ROOT/"upstream-local"
def patch(rel,old,new):
 p=UP/rel;s=p.read_text(encoding="utf-8")
 if new in s:return
 if old not in s:raise RuntimeError(f"missing patch target {rel}: {old[:90]}")
 p.write_text(s.replace(old,new),encoding="utf-8",newline="\n")
# Keep data identifiers and filter values canonical; translate display only.
helper=r'''
globalThis.FiveRUi = {
 label(s) {
  const map = {"Cantrip":"戲法","Action":"動作","Bonus":"附贈動作","Bonus Action":"附贈動作","Reaction":"反應","Touch":"接觸","Self":"自身","Instantaneous":"瞬間","Concentration":"專注","Until dispelled":"直到解除","Unlimited":"無限","Special":"特殊","Abjuration":"防護","Conjuration":"咒法","Divination":"預言","Enchantment":"惑控","Evocation":"塑能","Illusion":"幻術","Necromancy":"死靈","Transmutation":"變化","Abj.":"防護","Conj.":"咒法","Divin.":"預言","Ench.":"惑控","Evoc.":"塑能","Illu.":"幻術","Necro.":"死靈","Trans.":"變化","Bard":"吟遊詩人","Cleric":"牧師","Druid":"德魯伊","Paladin":"聖武士","Ranger":"遊俠","Sorcerer":"術士","Warlock":"邪術師","Wizard":"法師"};
  return String(s).replace(/\b\d+(?:st|nd|rd|th)\b/g,m=>parseInt(m)+"環").replace(/\bLevel (\d+)\b/gi,"$1環")
   .replace(/\b(\d+)\s*(?:feet|foot)\b/gi,"$1 呎").replace(/\b(\d+)-foot\b/gi,"$1 呎")
   .replace(/\b(\d+)\s*(?:minutes?|Min\.)/gi,"$1 分鐘").replace(/\b(\d+)\s*(?:hours?|Hr\.)/gi,"$1 小時")
   .replace(/\b(\d+)\s*rounds?\b/gi,"$1 輪").replace(/\(rit\.\)/g,"（儀式）")
   .replace(/\bup to\b/gi,"最長").replace(/\bradius\b/gi,"半徑").replace(/\bcone\b/gi,"錐形").replace(/\bcube\b/gi,"立方體")
   .replace(/\bsphere\b/gi,"球形").replace(/\bline\b/gi,"直線")
   .replace(new RegExp(Object.keys(map).sort((a,b)=>b.length-a.length).map(k=>k.replace(/[.*+?^${}()|[\]\\]/g,"\\$&")).join("|"),"g"),m=>map[m]);
 }
};
'''
(UP/"js/5rtool-ui.js").write_text(helper,encoding="utf-8")
patch("spells.html",'<script type="text/javascript" src="sw-injector.js"></script>','<script type="text/javascript" src="js/5rtool-ui.js"></script>\n\t<script type="text/javascript" src="sw-injector.js"></script>')
for file in ("js/hist.js","js/bookutils.js","js/classes.js","js/render-dice.js","js/seo-loader.js","js/utils.js","js/bestiary/bestiary-encounterbuilder-ui.js"):
 p=UP/file;s=p.read_text(encoding="utf-8")
 s=re.sub(r'(?m)^([^\n]*document\.title[^\n]*)$',lambda m:m[1].replace("5etools","5Rtool"),s)
 p.write_text(s,encoding="utf-8",newline="\n")
for old,new in [
("PageFilterSpells.getTblLevelStr(spell).qq()","FiveRUi.label(PageFilterSpells.getTblLevelStr(spell)).qq()"),
("${time.qq()}","${FiveRUi.label(time).qq()}"),
("Parser.spSchoolAndSubschoolsAbvsShort(spell.school, spell.subschools).qq()","FiveRUi.label(Parser.spSchoolAndSubschoolsAbvsShort(spell.school, spell.subschools)).qq()"),
("Parser.spSchoolAndSubschoolsAbvsToFull(spell.school, spell.subschools).qq()","FiveRUi.label(Parser.spSchoolAndSubschoolsAbvsToFull(spell.school, spell.subschools)).qq()"),
("Parser.spRangeToFull(spell.range, {isDisplaySelfArea: true}).qq()","FiveRUi.label(Parser.spRangeToFull(spell.range, {isDisplaySelfArea: true})).qq()"),
('title="Concentration"','title="專注"'),
('_tabTitleStats = "Spell";','_tabTitleStats = "法術";')]:
 patch("js/spells.js",old,new)
for old,new in [
('const name = ent._displayName || ent.name;','const name = ent.nameZh ? `${ent.nameZh} ${ent.name}` : (ent._displayName || ent.name);'),
('return `<i>${Parser.spLevelSchoolMetaToFull(spell.level, spell.school, spell.meta, spell.subschools, {styleHint})}</i>`;','return `<i>${globalThis.FiveRUi?.label(Parser.spLevelSchoolMetaToFull(spell.level, spell.school, spell.meta, spell.subschools, {styleHint})) ?? Parser.spLevelSchoolMetaToFull(spell.level, spell.school, spell.meta, spell.subschools, {styleHint})}</i>`;'),
('<b>Casting Time:</b>','<b>施法時間：</b>'),('<b>Range:</b>','<b>射程：</b>'),('<b>Components:</b>','<b>成分：</b>'),('<b>Duration:</b>','<b>持續時間：</b>')]:
 patch("js/render.js",old,new)
for expr in ["Parser.spTimeListToFull(spell.time, spell.meta, {styleHint})","Parser.spRangeToFull(spell.range, {styleHint, isDisplaySelfArea})","Parser.spDurationToFull(spell.duration, {styleHint})"]:
 patch("js/render.js","${"+expr+"}","${globalThis.FiveRUi?.label("+expr+") ?? "+expr+"}")
patch("js/render-spells.js",'return stack.join("");','return (ent.translationStatus === "en" ? `<p class="ve-muted ve-small">SRD 5.2.1 英文原文・繁中正文校訂中</p>` : "") + stack.join("");')
for rel,old,new in [
 ("spells.html","Select an entry from the list to view it here","請從清單選取法術以查看詳細資訊"),
 ("spells.html",">Book View<",">書本檢視<"),("spells.html",">Table View<",">表格檢視<"),("spells.html",">Manage Content<",">內容管理<"),
 ("js/filter/filter-box.js",">Filter</button>",">篩選</button>"),("js/listpage.js",">Hide</button>",">隱藏</button>"),
 ("js/omnisearch.js",'_PLACEHOLDER_TEXT = "Search everywhere...";','_PLACEHOLDER_TEXT = "搜尋所有資料…";')]:
 patch(rel,old,new)
# Source is SRD, never label the imported text as full PHB.
p=UP/"js/parser.js";s=p.read_text(encoding="utf-8")
s += '\n// 5Rtool display label; source key remains XPHB for upstream compatibility.\nParser.SOURCE_JSON_TO_ABV["XPHB"] = "SRD 5.2.1";\nParser.SOURCE_JSON_TO_FULL["XPHB"] = "System Reference Document 5.2.1";\n'
p.write_text(s,encoding="utf-8",newline="\n")
print("Runtime localization patched; IDs and rule values unchanged.")
