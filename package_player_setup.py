"""Publish only our setup source and verified CC-licensed game icons."""
from pathlib import Path
import json,hashlib,zipfile
ROOT=Path(__file__).resolve().parent
SOURCES=("player_native.py","native_http.py","build_native_programs.py","localize.py","START-5RTOOL.cmd","PLAYER-SETUP.md","LICENSE-UPSTREAM.md")
ICONS=ROOT/"private-data/native-candidates/5R_2024/card-icons"
PIN="82d948812bfe3f269ef8f731dcdb07b08160edc4"
def package(dest):
 source=ROOT/"private-data"/("game-icons-"+PIN+".zip")
 assert hashlib.sha256(source.read_bytes()).hexdigest()=="2b6f10a39898bd4dcb6b5590453821f7d88c5fff4f149de237b7ee183d579f01"
 attr=json.loads((ICONS/"ATTRIBUTION.json").read_text(encoding="utf8"));assert attr["commit"]==PIN
 entries={n:(ROOT/n).read_bytes() for n in SOURCES}
 with zipfile.ZipFile(source) as z:
  lic=next(n for n in z.namelist() if n.count("/")==1 and n.endswith("/license.txt"))
  assert z.read(lic)==(ICONS/"LICENSE.txt").read_bytes()
  root=lic.split("/")[0]
  for name,r in attr["icons"].items():
   data=(ICONS/(name+".svg")).read_bytes()
   assert hashlib.sha256(data).hexdigest()==r["sha256"]
   assert any(z.read(root+"/"+a+"/"+name+".svg")==data for a in r["authors"])
   entries["card-icons/"+name+".svg"]=data
  entries["card-icons/LICENSE.txt"]=z.read(lic)
 entries["card-icons/ATTRIBUTION.json"]=(ICONS/"ATTRIBUTION.json").read_bytes()
 entries["card-icons/icons.js"]=("const icon_names = "+json.dumps(sorted(attr["icons"]))+";\nconst fiveRCardIconNames = new Set(icon_names);\n").encode()
 assert len(attr["icons"])==4113
 dest=Path(dest);dest.parent.mkdir(parents=True,exist_ok=True)
 with zipfile.ZipFile(dest,"w",compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
  for n,b in sorted(entries.items()):
   info=zipfile.ZipInfo(n,(2024,1,1,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED
   z.writestr(info,b)
 with zipfile.ZipFile(dest) as z:assert set(z.namelist())==set(entries) and z.testzip() is None
 print("PLAYER_SETUP",len(entries),dest.stat().st_size,hashlib.sha256(dest.read_bytes()).hexdigest(),flush=True)
 return dest
if __name__=="__main__":package(ROOT/"private-data/5Rtool-local-setup.zip")
