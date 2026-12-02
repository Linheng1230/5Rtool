"""Restore offline card icons from the licensed Game-icons source.
No remote scripts or network calls from the private browser. Native export stays unchanged.
"""
from pathlib import Path
import collections,hashlib,json,re,urllib.request,zipfile,xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parent
P=ROOT/"private-data";C=P/"native-candidates/5R_2024"
PIN="82d948812bfe3f269ef8f731dcdb07b08160edc4"
cache=P/("game-icons-"+PIN+".zip")
if not cache.exists():
 with urllib.request.urlopen("https://codeload.github.com/game-icons/icons/zip/"+PIN,timeout=45) as r:
  raw=r.read(100_000_001)
 assert len(raw)<=100_000_000
 cache.write_bytes(raw)
assert hashlib.sha256(cache.read_bytes()).hexdigest()=="2b6f10a39898bd4dcb6b5590453821f7d88c5fff4f149de237b7ee183d579f01", "Pinned icon archive hash mismatch"
OUT=C/"card-icons";OUT.mkdir(exist_ok=True)
safe_tags={"svg","g","path","rect","circle","ellipse","line","polyline","polygon","defs","linearGradient","radialGradient","stop","clipPath","mask","title","desc"}
groups=collections.defaultdict(list);held=[]
def valid_svg(raw):
 if b"<!DOCTYPE" in raw.upper() or b"<!ENTITY" in raw.upper():return False
 try:root=ET.fromstring(raw)
 except ET.ParseError:return False
 if root.tag.rsplit("}",1)[-1]!="svg":return False
 for x in root.iter():
  if x.tag.rsplit("}",1)[-1] not in safe_tags:return False
  for k,v in x.attrib.items():
   k=k.rsplit("}",1)[-1].lower()
   if k.startswith("on") or k in ("href","src","style"):return False
   if "url(" in v.lower() and not re.fullmatch(r"url\(#[A-Za-z0-9_-]+\)",v):return False
 return True
with zipfile.ZipFile(cache) as z:
 license_paths=[x for x in z.namelist() if x.count("/")==1 and x.endswith("/license.txt")]
 assert len(license_paths)==1
 lic=z.read(license_paths[0]);assert b"Creative Commons 3.0 BY" in lic
 for info in z.infolist():
  parts=info.filename.split("/")
  if len(parts)!=3 or not parts[2].endswith(".svg"):continue
  _,author,fn=parts;name=fn[:-4]
  if not re.fullmatch(r"[a-z0-9][a-z0-9-]*",name) or info.file_size>200000:continue
  raw=z.read(info)
  if not valid_svg(raw):held.append(name);continue
  groups[name].append((author,raw))
manifest={}
for name,rows in sorted(groups.items()):
 if len({hashlib.sha256(raw).hexdigest() for _,raw in rows})!=1:
  held.append(name);continue
 authors=sorted({a for a,_ in rows})
 raw=rows[0][1];(OUT/(name+".svg")).write_bytes(raw)
 manifest[name]={"authors":authors,"sha256":hashlib.sha256(raw).hexdigest()}
required={"imp-laugh","crossed-swords","magic-swirl","family-tree","farmer","mighty-force","checkbox-tree","perspective-dice-six-faces-random"}
assert required<=manifest.keys(),required-manifest.keys()
(OUT/"LICENSE.txt").write_bytes(lic)
(OUT/"ATTRIBUTION.json").write_text(json.dumps({"source":"https://github.com/game-icons/icons","commit":PIN,"icons":manifest},ensure_ascii=False),encoding="utf8")
(OUT/"icons.js").write_text("const icon_names = "+json.dumps(sorted(manifest))+";\nconst fiveRCardIconNames = new Set(icon_names);\n",encoding="utf8")
for candidate in [C,P/"native-candidates/5E_2014"]:
 p=candidate/"makecards.html";s=p.read_text(encoding="utf8")
 old='src="https://rpg-cards.vercel.app/js/icons.js"';new='src="card-icons/icons.js"'
 if old in s:s=s.replace(old,new,1)
 assert new in s
 if 'id="five-r-card-attribution"' not in s:
  marker='<div id="wrp_config"></div>'
  text='<p id="five-r-card-attribution">本機圖示庫：沿用 Game-icons.net 原始圖示；<a href="card-icons/LICENSE.txt" target="_blank" rel="noopener">授權及作者</a>、<a href="card-icons/ATTRIBUTION.json" target="_blank" rel="noopener">逐圖示來源</a>。未收錄的既有圖示仍保留匯出識別碼，以預設圖示預覽。</p>'
  assert marker in s;s=s.replace(marker,text+marker,1)
 p.write_text(s,encoding="utf8",newline="\n")
 p=candidate/"js/makecards.js";s=p.read_text(encoding="utf8")
 a=s.index("\tstatic _getIconPath (iconName) {");b=s.index("\n\tstatic _pGetUserIcon",a)
 s=s[:a]+'''\tstatic _getIconPath (iconName) {
		const safeName = fiveRCardIconNames.has(iconName) ? iconName : "perspective-dice-six-faces-random";
		return "card-icons/" + safeName + ".svg";
	}
 '''+s[b:]
 p.write_text(s,encoding="utf8",newline="\n")
report={"count":len(manifest),"held":len(held),"requiredDefaults":len(required),"sourceCommit":PIN,"archiveSha256":hashlib.sha256(cache.read_bytes()).hexdigest()}
(P/"native-card-icons-report.json").write_text(json.dumps(report,indent=2),encoding="utf8")
print(report,flush=True)
