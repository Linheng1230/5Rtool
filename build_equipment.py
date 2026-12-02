"""Licensed SRD equipment projection; table-checked mechanics and pinned names."""
from build_backgrounds import ROOT,PIN,NAMES,fetch
from build_species_feats import MDROOT,blocks
import json,re,hashlib,subprocess
from fractions import Fraction
from bs4 import BeautifulSoup
def native(file):
 return json.loads(subprocess.check_output(["git","show",PIN+":data/"+file],cwd=ROOT/"upstream-local"))
def build():
 raw=fetch("glossary-78a7eaa7428bf0eb2567735b553afb0d3898295c.js",NAMES)
 assert hashlib.sha256(raw).hexdigest()=="2ae548072743759b4bfb37d4a1fbd670039d7479ba4cb0959f585da96d508c0f"
 g=json.loads(raw.decode("utf-8-sig").split("=",1)[1].strip().rstrip(";"))["items"]
 s=fetch("srd-equipment.md",MDROOT+"equipment.md").decode("utf8")
 m=fetch("srd-magic-items.md",MDROOT+"magic-items.md").decode("utf8")
 base=native("items-base.json")
 by={x["name"]:x for x in base["baseitem"] if x.get("source")=="XPHB" and x.get("srd52") is True}
 tables=BeautifulSoup(s,"html.parser").find_all("table")
 types={"B":"Bludgeoning","P":"Piercing","S":"Slashing"}
 props={"2H":"Two-Handed","A":"Ammunition","F":"Finesse","H":"Heavy","L":"Light","LD":"Loading","R":"Reach","T":"Thrown","V":"Versatile"}
 basekeys="name source edition type rarity weight value weaponCategory property mastery dmg1 dmg2 dmgType range ammoType weapon armor ac strength stealth axe bow club crossbow dagger firearm hammer lance mace polearm rapier spear sword".split()
 rows=[]; checks=[]
 for table,kind in [(tables[1],"weapon"),(tables[2],"armor")]:
  for tr in table.find_all("tr"):
   cells=[c.get_text(" ",strip=True) for c in tr.find_all("td")]
   if not cells:continue
   name=cells[0];x=by[name]
   cost,coin=cells[-1].replace(",","").split()
   assert x["value"]==int(cost)*{"GP":100,"SP":10,"CP":1}[coin],name
   weight=cells[-2]
   assert Fraction(str(x.get("weight",0)))==(Fraction(weight.split()[0]) if weight!="—" else 0),name
   if kind=="weapon":
    assert cells[1]==str(x["dmg1"])+" "+types[x["dmgType"]],(name,cells,x["dmg1"])
    assert cells[3]==x["mastery"][0].split("|")[0],name
    assert all(props[(k["uid"] if isinstance(k,dict) else k).split("|")[0]] in cells[2] for k in x.get("property",[])),name
    if x.get("dmg2"):assert x["dmg2"] in cells[2],name
   else:
    assert int(re.search(r"\d+",cells[1])[0])==x["ac"],name
    assert bool(x.get("stealth"))==(cells[3]=="Disadvantage"),name
    assert str(x.get("strength",""))==(cells[2].split()[-1] if cells[2]!="—" else ""),name
   o={k:x[k] for k in basekeys if k in x}
   alias={"Chain Mail":"Chain Armor","Ring Mail":"Ring Armor"}.get(name,name)
   term=g.get(alias)
   o.update(srd52=True,translationStatus="en",nameZh=term["zh"] if term else name)
   if not term:o["nameStatus"]="English pending canonical terminology"
   # Preserve source table specifics, including mounted lance exception, in the original native detail.
   if name=="Lance":o["entries"]=["Two-Handed (unless mounted)."]
   rows.append(o);checks.append(name)
 assert len(rows)==51
 # Reference definitions come from the SRD equipment sections, not PHB entries.
 def definitions(text):
  parts=re.split(r"\*\*([^*]+)\.\*\*\s*",text)
  return {k:v.strip() for k,v in zip(parts[1::2],parts[2::2])}
 pd=definitions(s.split("### Properties",1)[1].split("### Mastery Properties",1)[0])
 md=definitions(s.split("### Mastery Properties",1)[1].split("**Weapons**",1)[0])
 properties=[]
 for x in base["itemProperty"]:
  if x["source"]!="XPHB":continue
  n=props[x["abbreviation"]]
  properties.append({**{k:x[k] for k in ("abbreviation","source","template") if k in x},"entries":[{"type":"entries","name":n,"entries":[pd[n]]}]})
 masteries=[{"name":x["name"],"source":"XPHB","entries":[md[x["name"]]],"srd52":True} for x in base["itemMastery"]]
 assert len(properties)==9 and len(masteries)==8
 # Native type labels only, no unreviewed additional entries or variants.
 types_used={x["type"] for x in rows}|{"RG|XDMG","WD|XDMG"}
 type_rows=[{k:x[k] for k in ("name","abbreviation","source")} for x in base["itemType"] if x["abbreviation"]+"|"+x["source"] in types_used]
 # Six representative magic items with unambiguous SRD headings and previously approved names.
 magic_names={"Amulet of Health":"健康護符","Bag of Holding":"次元袋","Boots of Elvenkind":"精靈之靴","Cloak of Protection":"防護斗篷","Ring of Protection":"防護戒指","Wand of Magic Missiles":"魔法飛彈魔杖"}
 items=native("items.json")["item"]
 magic=[]
 for x in items:
  name=x["name"]
  if x.get("source")!="XDMG" or x.get("srd52") is not True or name not in magic_names:continue
  section=re.search(r"(?ms)^#### "+re.escape(name)+r"\n(.*?)(?=^#### |\Z)",m)[1].strip()
  header=re.match(r"^_(.+?)_\s*\n",section)
  assert header and x["rarity"].title() in header[1] and bool(x.get("reqAttune"))==("Requires Attunement" in header[1]),name
  o={k:x[k] for k in ("name","source","type","rarity","reqAttune","wondrous","weight","bonusAc","bonusSavingThrow","ability","containerCapacity","charges","recharge","rechargeAmount","attachedSpells") if k in x}
  o.update(nameZh=magic_names[name],srd52=True,translationStatus="en")
  o["entries"],count=blocks(section[header.end():]);assert count==0,name
  magic.append(o)
 assert len(magic)==6
 return {"baseitem":rows,"itemProperty":properties,"itemMastery":masteries,"itemType":type_rows,"itemTypeAdditionalEntries":[],"itemEntry":[]}, {"item":magic,"itemGroup":[]}
if __name__=="__main__":
 b,m=build();print("Equipment",len(b["baseitem"]),"magic",len(m["item"]))
