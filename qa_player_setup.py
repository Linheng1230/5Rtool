"""Verify the actual distributed ZIP from a clean directory, not development imports."""
from pathlib import Path
import json,zipfile,tempfile,subprocess,time,urllib.request,urllib.error,sys,hashlib
from qa_native_visible import run
from build_native_programs import ROOT,PRIVATE,NATIVE
from native_preview_server import PORTS,images
inv=json.loads((PRIVATE/"native-archive-inventory.json").read_text(encoding="utf8"))
originals={x["edition"]:Path(x["extracted"]) for x in inv if not x["withImages"]}
zip_path=Path(sys.argv[1]) if len(sys.argv)>1 else PRIVATE/"5Rtool-local-setup.zip"
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def get(port,path,headers=None):
 with urllib.request.urlopen(urllib.request.Request(f"http://127.0.0.1:{port}/"+path,headers=headers or {}),timeout=10) as r:
  assert not r.headers.get("Access-Control-Allow-Origin")
  return r.read()
def deny(port,path,headers=None):
 try:get(port,path,headers)
 except urllib.error.HTTPError as e:return e.code in (403,404)
 return False
def snapshot(source):
 return {str(x.relative_to(source)):sha(x) for x in source.rglob("*") if x.is_file()}
def exercise(package,base,source_roots,translated):
 before={e:snapshot(p) for e,p in source_roots.items()}
 cmd=[sys.executable,str(package/"player_native.py"),"--app-dir",str(base),"--no-browser"]
 for e,p in source_roots.items():cmd.extend(["--source",str(p)])
 cmd.extend(["--images-2024",str(images["5R_2024"]),"--images-2014",str(images["5E_2014"])])
 with (base.parent/("launcher-"+base.name+".log")).open("w",encoding="utf8") as log:
  proc=subprocess.Popen(cmd,cwd=package,stdout=log,stderr=subprocess.STDOUT)
  try:
   deadline=time.monotonic()+60
   while time.monotonic()<deadline:
    if proc.poll() is not None:raise RuntimeError("Launcher exited")
    try:
     if all(b'five-r-edition-bar' in get(p,"index.html") for p in PORTS.values()):break
    except OSError:time.sleep(.25)
   else:raise RuntimeError("Launcher not ready")
   checks={}
   for ed,port in PORTS.items():
    src=source_roots[ed];prog=base/"program"/ed
    checks[ed+":completePages"]={x.name for x in prog.glob("*.html")}=={x.name for x in src.glob("*.html")}
    checks[ed+":privateDataNotCopied"]=not (prog/"data").exists() and not (prog/"search").exists()
    for rel in ("data/books.json","search/index.json","data/spells/"+("spells-xphb.json" if ed=="5R_2024" else "spells-phb.json")):
     checks[ed+":"+rel]=get(port,rel)==(src/rel).read_bytes()
    checks[ed+":localIcons"]=get(port,"card-icons/magic-swirl.svg")== (package/"card-icons/magic-swirl.svg").read_bytes()
    checks[ed+":denyCrossOrigin"]=deny(port,"data/books.json",{"Origin":"https://example.invalid"})
    checks[ed+":denyTraversal"]=deny(port,"data/%2e%2e/js/render.js")
    checks[ed+":noConfigExposure"]=deny(port,"sources.json")
   browser=run(PORTS,True,source_roots,translated)
   checks["sourceUnchanged"]=all(snapshot(p)==before[e] for e,p in source_roots.items())
   result={"checks":checks,"browser":browser,"pass":all(checks.values()) and browser["pass"]}
   print(base.name,len(checks),len(browser["checks"]),result["pass"],flush=True)
   return result
  finally:
   proc.terminate();proc.wait(timeout=10)
with tempfile.TemporaryDirectory(prefix="5r-player-package-") as t:
 root=Path(t);package=root/"downloaded-package";package.mkdir()
 with zipfile.ZipFile(zip_path) as z:
  names=z.namelist()
  assert all("/" not in n or n.startswith("card-icons/") for n in names)
  assert not any(".." in Path(n).parts or Path(n).is_absolute() for n in names)
  z.extractall(package)
 out={"zipSha256":sha(zip_path),"original":exercise(package,root/"fresh-original",originals,False),"localized":exercise(package,root/"fresh-localized",{e:NATIVE/e for e in PORTS},True)}
 out["pass"]=out["original"]["pass"] and out["localized"]["pass"]
 (PRIVATE/"qa-player-setup.json").write_text(json.dumps(out,indent=2),encoding="utf8")
 print("PORTABLE",out["pass"],flush=True)
 assert out["pass"],out
