"""SRD 5.2.1 background projection, no private rules prose."""
from pathlib import Path
import json,re,urllib.request,subprocess,hashlib
ROOT=Path(__file__).resolve().parent
PIN="59e39dfbedd660ddaa044eed05972fe52c1b1f0c"
MD="https://raw.githubusercontent.com/downfallx/dnd-5e-srd-markdown/1b4b99dcb786cdd1a2fb26f8acec1551191f1ca4/character-origins.md"
NAMES="https://raw.githubusercontent.com/linheng1230/TRPG_playercheet/78a7eaa7428bf0eb2567735b553afb0d3898295c/assets/data/canonical-5r-zh-names.js"
def fetch(file,url):
 p=ROOT/"private-data"/file
 if not p.exists():
  p.parent.mkdir(exist_ok=True);p.write_bytes(urllib.request.urlopen(url,timeout=20).read())
 return p.read_bytes()
def build():
 raw=fetch("srd-character-origins.md",MD)
 text=raw.decode("utf8")
 names=fetch("glossary-78a7eaa7428bf0eb2567735b553afb0d3898295c.js",NAMES)
 assert hashlib.sha256(names).hexdigest()=="2ae548072743759b4bfb37d4a1fbd670039d7479ba4cb0959f585da96d508c0f"
 g=json.loads(names.decode("utf-8-sig").split("=",1)[1].strip().rstrip(";"))
 allowed=("Acolyte","Criminal","Sage","Soldier")
 en=text.split("### Background Descriptions",1)[1].split("## Character Species",1)[0]
 sections=re.split(r"(?m)^#### (.+)$",en)
 assert tuple(sections[1::2])==allowed
 native=json.loads(subprocess.check_output(["git","show",PIN+":data/backgrounds.json"],cwd=ROOT/"upstream-local"))["background"]
 by={x["name"]:x for x in native if x["source"]=="XPHB" and x.get("srd52") is True}
 assert set(by)==set(allowed)
 abilities={"Strength":"力量","Dexterity":"敏捷","Constitution":"體質","Intelligence":"智力","Wisdom":"感知","Charisma":"魅力"}
 skills={"Insight":"洞悉","Religion":"宗教","Sleight of Hand":"巧手","Stealth":"隱匿","Arcana":"奧秘","History":"歷史","Athletics":"運動","Intimidation":"威嚇"}
 headings={"Ability Scores":"屬性","Feat":"專長","Skill Proficiencies":"技能熟練","Tool Proficiency":"工具熟練","Equipment":"起始裝備"}
 output=[]
 for name,block in zip(sections[1::2],sections[2::2]):
  fields=dict(re.findall(r"(?m)^\*\*(.+?):\*\* (.+)$",block))
  assert set(fields)==set(headings),name
  x=by[name]
  # Mechanical metadata is checked against the SRD origin fields; text is from CC BY SRD, not PHB.
  ab=[a.strip() for a in fields["Ability Scores"].split(",")]
  sk=fields["Skill Proficiencies"].split(" and ")
  assert [a[:3].lower() for a in ab]==x["ability"][0]["choose"]["weighted"]["from"]
  assert set(k.lower() for k in sk)==set(x["skillProficiencies"][0])
  assert re.search(r"\(B\) 50 GP$",fields["Equipment"])
  obj={k:x[k] for k in ("name","source","edition","ability","feats","skillProficiencies","toolProficiencies","startingEquipment")}
  obj.update(nameZh=g["backgrounds"][name],srd52=True,translationStatus="partial",abilityZh="、".join(abilities[a] for a in ab),skillsZh="、".join(skills[a] for a in sk))
  # No unavailable cross-page tags: literal text remains readable.
  obj["entries"]=[{"type":"list","style":"list-hang-notitle","items":[{"type":"item","name":headings[k]+"：","entry":v.replace("_","")} for k,v in fields.items()]}]
  output.append(obj)
 return output
def patch_js(s):
 for var in ("it","bg"):
  old='const name = '+var+'.name.replace("Variant ", "");'
  assert old in s
  s=s.replace(old,'const name = '+var+'.nameZh ? `${'+var+'.nameZh} ${'+var+'.name}` : '+var+'.name.replace("Variant ", "");')
 s=s.replace('${bg._slAbility}</span>','${bg.abilityZh || bg._slAbility}</span>').replace('${bg._skillDisplay}</span>','${bg.skillsZh || bg._skillDisplay}</span>')
 s=s.replace('skills: bg._skillDisplay,','skills: bg._skillDisplay,\n\t\t\t\tabilityZh: bg.abilityZh, skillsZh: bg.skillsZh,')
 return s
if __name__=="__main__":
 print("Licensed SRD background records:",len(build()))
