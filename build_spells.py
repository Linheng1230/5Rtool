from pathlib import Path
from html.parser import HTMLParser
import json,re,urllib.request,subprocess,hashlib,unicodedata
ROOT=Path(__file__).resolve().parent
UP=ROOT/"upstream-local"
CACHE=ROOT/"private-data"
CACHE.mkdir(exist_ok=True)
SRC="https://raw.githubusercontent.com/5e-bits/5e-database/a6212beb4b278917c2cff41c2b04c4ef4f3e0d6f/"
MD="https://raw.githubusercontent.com/downfallx/dnd-5e-srd-markdown/1b4b99dcb786cdd1a2fb26f8acec1551191f1ca4/"
CAN="https://raw.githubusercontent.com/linheng1230/TRPG_playercheet/80f1a80ea92e5bd0009e0d49cbd07dc671d0b012/assets/data/"
def fetch(name,url):
 p=CACHE/name
 if not p.exists():p.write_bytes(urllib.request.urlopen(url,timeout=30).read())
 return p.read_text(encoding="utf-8-sig")
def norm(s):return re.sub(r"[^a-z0-9]","",unicodedata.normalize("NFKD",s).lower())
def put(rel,obj):
 p=UP/rel;p.parent.mkdir(parents=True,exist_ok=True)
 p.write_text(json.dumps(obj,ensure_ascii=False,separators=(",",":")),encoding="utf-8")
def inline(s):
 s=re.sub(r"\*\*(.+?)\*\*",r"{@b \1}",s)
 s=re.sub(r"_(.+?)_",r"{@i \1}",s)
 s=re.sub(r"\*(.+?)\*",r"{@i \1}",s)
 return s.strip()
class TableParser(HTMLParser):
 def __init__(self):super().__init__();self.rows=[];self.row=None;self.cell=None
 def handle_starttag(self,tag,attrs):
  if tag=="tr":self.row=[]
  elif tag in ("th","td") and self.row is not None:self.cell=[]
  elif tag=="br" and self.cell is not None:self.cell.append(" ")
 def handle_data(self,d):
  if self.cell is not None:self.cell.append(d)
 def handle_endtag(self,tag):
  if tag in ("th","td") and self.cell is not None:
   self.row.append(inline(" ".join("".join(self.cell).split())));self.cell=None
  elif tag=="tr" and self.row is not None:self.rows.append(self.row);self.row=None
def parse_body(body):
 entries=[]
 for block in re.split(r"(<table\b[^>]*>.*?</table>)",body,flags=re.S|re.I):
  if block.startswith("<table"):
   t=TableParser();t.feed(block)
   if t.rows:
    width=max(map(len,t.rows))
    rows=[r+[""]*(width-len(r)) for r in t.rows]
    entries.append({"type":"table","colLabels":rows[0],"rows":rows[1:]})
  else:
   for para in re.split(r"\n\s*\n",block.strip()):
    if not para.strip():continue
    para=re.sub(r"^#{1,6}\s+(.+)$",r"**\1**",para,flags=re.M)
    para=re.sub(r"^>\s?", "",para,flags=re.M)
    para=inline(" ".join(line.strip() for line in para.splitlines()))
    if para:entries.append(para)
 return entries
srd=json.loads(fetch("srd-spells.json",SRC+"src/2024/en/5e-SRD-Spells.json"))
md=fetch("srd-spells.md",MD+"spells.md").split("## Spell Descriptions",1)[1]
names_raw=json.loads(fetch("canonical-names.js",CAN+"canonical-5r-zh-names.js").split("=",1)[1].strip().rstrip(";"))["spells"]
names={norm(k):v for k,v in names_raw.items()}
srd_keys={norm(r["name"]) for r in srd}
heads=[m for m in re.finditer(r"^#### (.+?)\s*$",md,re.M) if norm(m[1]) in srd_keys]
blocks={norm(m[1]):md[m.end():heads[i+1].start() if i+1<len(heads) else len(md)] for i,m in enumerate(heads)}
source=json.loads(subprocess.check_output(["git","show","HEAD:data/spells/spells-xphb.json"],cwd=UP))["spell"]
by={norm(s["name"] if s["srd52"] is True else s["srd52"]):s for s in source if s.get("srd52")}
renamed={"Acid Arrow":"酸液箭","Arcane Hand":"奧術之手","Arcane Sword":"奧術劍","Arcanist's Magic Aura":"奧術師的魔法靈光","Black Tentacles":"黑觸手","Faithful Hound":"忠實獵犬","Floating Disk":"浮空碟","Freezing Sphere":"冰凍法球","Hideous Laughter":"狂笑術","Instant Summons":"即刻召喚","Irresistible Dance":"不可抗拒之舞","Magnificent Mansion":"華麗宅邸","Private Sanctum":"私人聖所","Resilient Sphere":"彈力法球","Secret Chest":"秘密寶箱","Telepathic Bond":"心靈連結","Tiny Hut":"小屋術","Shining Smite":"光輝斬"}
translations=json.loads((ROOT/"spell-translations.json").read_text(encoding="utf-8"))
out=[];missing=[];lookup={};tables=0
for row in srd:
 name=row["name"]; key=norm(name); sp=by.get(key)
 if key not in blocks or not sp:
  missing.append(name);continue
 obj={k:sp[k] for k in ("level","school","time","range","components","duration","meta") if k in sp}
 if "m" in obj["components"] and row.get("material"):
  if isinstance(obj["components"]["m"],dict):obj["components"]["m"]["text"]=row["material"]
  else:obj["components"]["m"]=row["material"]
 if obj["level"]!=row["level"]:missing.append(name+" (level mismatch)");continue
 body=blocks[key].strip()
 # SRD paragraphs after the duration line, including subordinate stat blocks/tables.
 mt=re.search(r"^\*\*Duration:\*\*[^\n]*\n",body,re.M)
 if not mt:missing.append(name+" (duration header)");continue
 body=body[mt.end():].strip()
 zh=renamed.get(name,names.get(key,""))
 obj.update(name=name,source="XPHB",srd52=True,nameZh=zh,alias=[zh] if zh else [],entries=parse_body(body),translationStatus="en")
 if name in translations:
  t=translations[name];obj["entries"]=t["entries"];obj["translationStatus"]="zh-TW"
  if t.get("timeCondition"):obj["time"][0]["condition"]=t["timeCondition"]
  if t.get('material'):
   if isinstance(obj['components'].get('m'),dict):obj['components']['m']['text']=t['material']
   else:obj['components']['m']=t['material']
  if t.get("higher"):obj["entriesHigherLevel"]=[{"type":"entries","name":t["higher"]["name"],"entries":t["higher"]["entries"]}]
 if not obj["entries"]:missing.append(name+" (empty body)");continue
 classes=[{"name":x["name"],"source":"XPHB"} for x in row.get("classes",[])]
 obj["classes"]={"fromClassList":classes}
 tables+=sum(isinstance(e,dict) and e.get("type")=="table" for e in obj["entries"])
 out.append(obj)
assert len(out)==len(srd)==339 and not missing,(len(out),missing)
assert all(x["nameZh"] for x in out),[x["name"] for x in out if not x["nameZh"]]
put("data/spells/spells-xphb.json",{"spell":out})
put("data/spells/index.json",{"XPHB":"spells-xphb.json"})
report={"srdDatasetCount":len(srd),"crossmatched":len(out),"zhNames":sum(bool(x["nameZh"]) for x in out),"zhDescriptions":sum(x["translationStatus"]=="zh-TW" for x in out),"tables":tables,"missing":missing,"sources":{"structured":SRC,"markdown":MD,"canonicalNames":CAN},"dataSha256":hashlib.sha256((UP/"data/spells/spells-xphb.json").read_bytes()).hexdigest()}
(ROOT/"spell-build-report.json").write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
print(json.dumps(report,ensure_ascii=True))
