"""Project CC BY SRD text into native species/feat pages; never import PHB prose."""
from build_backgrounds import ROOT,PIN,NAMES,fetch
import json,re,subprocess,hashlib
from bs4 import BeautifulSoup
MDROOT="https://raw.githubusercontent.com/downfallx/dnd-5e-srd-markdown/1b4b99dcb786cdd1a2fb26f8acec1551191f1ca4/"
def native(file,kind):
 rows=json.loads(subprocess.check_output(["git","show",PIN+":data/"+file],cwd=ROOT/"upstream-local"))[kind]
 return {x["name"]:x for x in rows if x.get("source")=="XPHB" and x.get("srd52") is True}
def split_sections(text):
 parts=re.split(r"(?m)^#### (.+)$",text)
 return [(name,re.split(r"(?m)^### ",body)[0].strip()) for name,body in zip(parts[1::2],parts[2::2])]
def inline(s):
 assert not re.search(r"<[^>]+>|\{@",s),s[:100]
 s=re.sub(r"\*\*(.+?)\*\*",r"{@b \1}",s)
 s=re.sub(r"(?<!\w)_([^_\n]+)_(?!\w)",r"{@i \1}",s)
 return s
def blocks(text):
 out=[]; tables=0
 for part in re.split(r"(<table>.*?</table>)",text,flags=re.S):
  if part.startswith("<table>"):
   soup=BeautifulSoup(part,"html.parser")
   rows=[[c.get_text(" ",strip=True) for c in row.find_all(["th","td"])] for row in soup.find_all("tr")]
   assert len(rows)>1 and all(len(r)==len(rows[0]) for r in rows)
   assert not soup.select("[rowspan],[colspan]")
   out.append({"type":"table","colLabels":rows[0],"rows":rows[1:]});tables+=1
  else:
   for para in re.split(r"\n\s*\n",part.strip()):
    if para.strip():out.append(inline(" ".join(para.splitlines())))
 return out,tables
def build():
 raw=fetch("glossary-78a7eaa7428bf0eb2567735b553afb0d3898295c.js",NAMES)
 assert hashlib.sha256(raw).hexdigest()=="2ae548072743759b4bfb37d4a1fbd670039d7479ba4cb0959f585da96d508c0f"
 g=json.loads(raw.decode("utf-8-sig").split("=",1)[1].strip().rstrip(";"))
 rtext=fetch("srd-character-origins.md",MDROOT+"character-origins.md").decode("utf8").split("### Species Descriptions",1)[1]
 ftext=fetch("srd-feats.md",MDROOT+"feats.md").decode("utf8")
 races=native("races.json","race");feats=native("feats.json","feat")
 names={v["en"]:v["zh"] for v in g["feats"].values()}
 rr=[];ff=[];total_tables=0
 for name,body in split_sections(rtext):
  x=races[name]
  fields=dict(re.findall(r"(?m)^\*\*(Creature Type|Size|Speed):\*\* (.+)$",body))
  assert len(fields)==3 and fields["Creature Type"]=="Humanoid"
  assert fields["Speed"]==str(x["speed"])+" feet"
  assert set(x["size"])==({"M","S"} if " or Small" in fields["Size"] else {"S"} if fields["Size"].startswith("Small") else {"M"}),(name,x["size"],fields["Size"])
  obj={k:x[k] for k in ("name","source","edition","creatureTypes","size","speed","darkvision","resist","traitTags","skillProficiencies","additionalSpells","feats") if k in x}
  obj.update(nameZh=g["races"][name],srd52=True,translationStatus="en")
  obj["creatureTypesEntry"]={"type":"item","name":"生物類型：","entry":fields["Creature Type"]}
  obj["sizeEntry"]={"type":"item","name":"體型：","entry":fields["Size"]}
  obj["speedEntry"]={"type":"item","name":"速度：","entry":fields["Speed"]}
  body=re.sub(r"(?m)^\*\*(?:Creature Type|Size|Speed):\*\* .+\n?","",body)
  obj["entries"],count=blocks(body);total_tables+=count
  rr.append(obj)
 for name,body in split_sections(ftext):
  x=feats[name]
  header=re.match(r"^_(.+?)_\s*\n",body)
  assert header,name
  category={"O":"Origin Feat","G":"General Feat","FS":"Fighting Style Feat","EB":"Epic Boon Feat"}
  assert header[1].startswith(category[x["category"]]),(name,x["category"],header[1])
  obj={k:x[k] for k in ("name","source","category","prerequisite","ability","repeatable","repeatableHidden","additionalSpells","skillToolLanguageProficiencies","senses") if k in x}
  obj.update(nameZh=names[name],srd52=True,translationStatus="en",srdCategoryText=header[1])
  obj["entries"],count=blocks(body[header.end():]);assert count==0
  ff.append(obj)
 assert len(rr)==len(races)==9 and len(ff)==len(feats)==17 and total_tables==3
 assert set(x["name"] for x in rr)==set(races) and set(x["name"] for x in ff)==set(feats)
 return rr,ff
def patch_list(s,kind):
 for var in (("race",) if kind=="race" else ("it","feat")):
  name=var+".name";expr="("+var+".nameZh ? `${"+var+".nameZh} ${"+name+"}` : "+name+")"
  # Only visible names and list search names, not URL identities.
  s=s.replace("${"+name+"}","${"+expr+"}").replace("name: "+name+",","name: "+expr+",").replace("\n\t\t\t"+name+",","\n\t\t\t"+expr+",")
 return s
def patch_feat_renderer(s):
 old="Renderer.feat.initFullEntries(ent);"
 assert old in s
 s=s.replace(old,"if (!ent.srdCategoryText) Renderer.feat.initFullEntries(ent);")
 old="const ptCategoryPrerequisite = Renderer.feat.getJoinedCategoryPrerequisites("
 assert old in s
 s=s.replace(old,'if (ent.srdCategoryText) return `<tr><td colspan="6"><i>${ent.srdCategoryText}</i></td></tr>`;\n\t\t'+old)
 return s
if __name__=="__main__":
 r,f=build();print("SRD species",len(r),"feats",len(f))
