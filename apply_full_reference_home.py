"""Reference homepage on the existing complete, matched native runtime.
No third-party reference-site files copied. Keep all data and source identities.
Local staging only; do not replace the public release with this directory.
"""
from pathlib import Path
import json,hashlib,re
from bs4 import BeautifulSoup
from build_native_programs import build
R=Path(__file__).resolve().parent
P=R/"private-data"
C=P/"native-candidates/5R_2024"
D=C/"data"
def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def read(path):return json.loads(path.read_text(encoding="utf8"))
# Native 2.28.1 includes both generations. Validate every indexed source,
# rather than hand-selecting supplements or reconstructing rules pages.
books=read(D/"books.json")["book"];adventures=read(D/"adventures.json")["adventure"]
catalog={}
for kind,rows in (("book",books),("adventure",adventures)):
 assert len({r["id"].casefold() for r in rows})==len(rows)
 for r in rows:
  path=D/kind/(kind+"-"+r["id"].lower()+".json")
  assert path.is_file(),(kind,r["id"])
  obj=read(path)
  assert isinstance(obj.get("data"),list) and obj["data"],path
  catalog[r["id"]]={"kind":kind,"name":r["name"],"file":path.relative_to(C).as_posix(),"sha256":digest(path),"chapters":len(obj["data"])}
for kind,prop in (("spells","spell"),("class","class"),("bestiary","monster")):
 index=read(D/kind/"index.json")
 assert all((D/kind/f).is_file() for f in index.values())
 print(kind,len(index),sum(len(read(D/kind/f).get(prop,[])) for f in index.values()),flush=True)
before={p.relative_to(C).as_posix():digest(p) for root in (D,C/"search") for p in root.rglob("*") if p.is_file()}
s=BeautifulSoup((C/"index.html").read_text(encoding="utf8"),"html.parser")
assert s.select_one(".home__stripe"),"Original native layout missing"
def tile(href,label,icon,group,extra="",sup=""):
 # Use the installed original native icon classes, no copied reference-site font.
 ext=' target="_blank" rel="noopener noreferrer"' if href.startswith("https://") else ""
 return f'<a href="{href}" class="home__btn-page ve-btn ve-btn-default {extra} home__btn-{group}"{ext}><div class="fal {icon} home__icn-page" aria-hidden="true"></div><h4 class="ve-text-center home__lbl-page">{label}{("<sup>"+sup+"</sup>") if sup else ""}</h4></a>'
def header(label,group):return f'<div class="home__stripe-header home__h-{group}"><div class="ve-w-100 ve-text-left ve-mobile-sm__text-center">{label}</div></div>'
first=[("classes.html","職業","fa-user-shield"),("races.html","物種","fa-fist-raised"),("feats.html","專長","fa-feather-alt"),("optionalfeatures.html","職業能力","fa-paw-claws")]
second=[("backgrounds.html","背景","fa-users-crown"),("items.html","物品","fa-treasure-chest"),("spells.html","法術","fa-staff")]
tools=[("https://dndtools.top/","D&D Tools","fa-dice-d20"),("https://5rc.dndtools.top/","創生之台","fa-yin-yang"),("https://spell.dndtools.top/","魔法書","fa-quran"),("https://q.dndtools.top/","遺跡銘文","fa-scroll-old"),("conditionsdiseases.html","術語與狀態","fa-exclamation-triangle")]
dm=[("bestiary.html","怪物圖鑑","fa-dragon"),("lootgen.html","戰利品<br>生成器","fa-hand-holding-magic")]
def tiles(items,group,extra="",sup=""):
 return "".join(tile(h,l,i,group,extra,sup) for h,l,i in items)
home='<div class="home__stripe" id="reference-native-home"><div class="home__split ve-relative">'+header("玩家專區","player")
home+='<div class="ve-flex ve-flex-wrap ve-relative home__split-spaced home__split-spaced--gutter home__split-spaced--no-header home__wrp-buttons">'+tiles(first,"player","ve-mr-3")
# Same mobile arrangement, but keep items reachable rather than hiding them.
home+=tiles(second,"player","home__narrow-visible")+'</div><div class="ve-flex ve-flex-wrap home__wrp-buttons home__narrow-hidden">'+tiles(second,"player","ve-mr-3")+'</div></div>'
home+='<div class="home__split ve-relative ve-mt-5"><div class="ve-flex ve-flex-wrap ve-relative home__split-spaced home__split-spaced--gutter home__wrp-buttons">'+header("工具","rule")+tiles(tools,"rule","ve-mr-3")+'</div><div class="ve-flex ve-flex-wrap ve-relative home__wrp-buttons">'+header("地下城主專區","dm")+tiles(dm,"dm","ve-mr-3")+'</div></div></div>'
home+='<div class="container ve-text-center ve-my-3" id="reference-native-library"><a href="books.html">完整規則書與 DLC（'+str(len(books))+'）</a> ｜ <a href="adventures.html">冒險劇本（'+str(len(adventures))+'）</a> ｜ <a href="dmscreen.html">DM 帷幕</a> ｜ <a href="search.html">全站搜尋</a> ｜ <a href="https://linheng1230.github.io/TRPG_playercheet/" target="_blank" rel="noopener noreferrer">角色建立器</a><p class="ve-small">外部工具連結保留原參考網站目的地；外部網站不屬於本站翻譯範圍。原生資料採既有版本，尚未校訂的譯文保留原文。</p></div>'
old=s.select_one(".home__stripe")
if s.select_one("#reference-native-library"):s.select_one("#reference-native-library").decompose()
frag=BeautifulSoup(home,"html.parser")
old.replace_with(frag)
s.title.string="5Rtool 繁體中文站"
s.html["lang"]="zh-Hant-TW"
# Avoid serializing third-party scripts differently beyond the existing source.
out=str(s)
for name in ("index.html","5rtools.html"):
 (C/name).write_text(out,encoding="utf8",newline="\n")
assert before=={p.relative_to(C).as_posix():digest(p) for root in (D,C/"search") for p in root.rglob("*") if p.is_file()}
report={"edition":"2.28.1","books":len(books),"adventures":len(adventures),"indexedSources":catalog,"dataAndSearchUnchanged":len(before),"referenceLayout":"native home CSS and icon classes; zh-TW labels; no copied reference-site translation","publication":"local full native candidate; not public deployment"}
(P/"full-reference-native-report.json").write_text(json.dumps(report,indent=2,ensure_ascii=False),encoding="utf8")
build()
print("FULL_REFERENCE_NATIVE",len(books),len(adventures),len(before),"data files unchanged",flush=True)
