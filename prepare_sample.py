from pathlib import Path
import json, subprocess, re
root=Path(__file__).resolve().parent/"upstream-local"
def put(rel,obj):
 p=root/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(obj,ensure_ascii=False,separators=(",",":")),encoding="utf-8")
def read(rel):
 return json.loads(subprocess.check_output(["git","show","HEAD:"+rel],cwd=root))
# Golden sample, only SRD 5.2 spells, with independently written zh-TW descriptions.
names={"Cure Wounds":("療傷術",["接觸一個生物，使其恢復 {@dice 2d8}＋你的施法屬性調整值的生命值。"],"使用高環法術位",["每高於一環一級，治療量增加 {@dice 2d8}。"]),
"Fire Bolt":("火焰箭",["選擇射程內一個生物或物體，進行遠程法術攻擊。命中時造成 {@damage 1d10} 火焰傷害。未被穿戴或攜帶的易燃物若被命中，會開始燃燒。"],"戲法升級",["角色等級達到 5、11、17 時，傷害依序變為 {@damage 2d10}、{@damage 3d10}、{@damage 4d10}。"]),
"Shield":("護盾術",["直到你的下個回合開始，AC＋5（包含觸發本法術的攻擊），且不會受到魔法飛彈的傷害。"],None,None)}
out=[]
for sp in read("data/spells/spells-xphb.json")["spell"]:
 if sp["name"] not in names:continue
 assert sp["srd52"] is True
 zh,entries,heading,higher=names[sp["name"]]
 obj={k:sp[k] for k in ("name","source","level","school","time","range","components","duration","srd52")}
 obj["alias"]=[zh];obj["nameZh"]=zh;obj["entries"]=entries
 if higher:obj["entriesHigherLevel"]=[{"type":"entries","name":heading,"entries":higher}]
 if obj["name"]=="Shield":obj["time"]=[{"number":1,"unit":"reaction","condition":"被攻擊命中，或成為魔法飛彈的目標時"}]
 out.append(obj)
assert len(out)==3
put("data/spells/index.json",{"XPHB":"spells-xphb.json"})
put("data/spells/spells-xphb.json",{"spell":out})
put("data/spells/fluff-index.json",{})
for rel in ['data/generated/gendata-tag-redirects.json', 'prerelease/index.json', 'homebrew/index.json']: put(rel,{})
put("data/generated/gendata-nav-adventure-book-index.json",{"book":[],"adventure":[]})
put("data/generated/gendata-subclass-lookup.json",{})
put("data/generated/gendata-spell-source-lookup.json",{})
for rel in ["search/index.json","search/index-alt-spell.json","search/index-item.json","search/index-partnered.json"]:
 put(rel,{"x":[],"m":{}})
for rel in ["data/books.json","data/adventures.json"]:put(rel,{Path(rel).stem.rstrip("s"):[]})
# Names remain canonical for links and hashes.
path=root/"js/spells.js"
s=path.read_text(encoding="utf-8")
s=s.replace("${spell.name.qq()}</span>","${(spell.nameZh ? spell.nameZh + ' ' + spell.name : spell.name).qq()}</span>")
s=s.replace("name: spell.name,","name: spell.nameZh ? spell.nameZh + ' ' + spell.name : spell.name,")
path.write_text(s,encoding="utf-8")
(root/"sw-injector.js").write_text("// Local golden-sample preview: service worker intentionally disabled.\n",encoding="utf-8")
print("Prepared 3 SRD 5.2 sample spells; no paid corpus or generated upstream indexes copied.")
