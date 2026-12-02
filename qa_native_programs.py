"""Verify all native entrypoints and mounted payloads using actual HTTP and Chrome."""
from native_preview_server import handler,ThreadingHTTPServer,build_programs,C,images,PRIVATE,PORTS
from build_native_programs import PROGRAMS,PROVIDER_DIRS,PROVIDER_FILES
from qa_native_visible import run
import threading,urllib.request,urllib.error,json
def get(base,path,headers=None):
 with urllib.request.urlopen(urllib.request.Request(base+path,headers=headers or {}),timeout=15) as r:
  assert not r.headers.get("Access-Control-Allow-Origin")
  return r.read()
def denied(base,path,headers=None):
 try:get(base,path,headers)
 except urllib.error.HTTPError as e:return e.code in (403,404)
 return False
manifest=build_programs();servers=[];ports={};checks={}
try:
 for ed in manifest:
  server=ThreadingHTTPServer(("127.0.0.1",PORTS[ed]),handler(ed))
  servers.append(server);ports[ed]=server.server_port
  threading.Thread(target=server.serve_forever,daemon=True).start()
  base=f"http://127.0.0.1:{server.server_port}/"
  for path in manifest[ed]["sha256"]:
   if path.endswith(".html"):
    checks[f"{ed}:{path}"]=get(base,path)==(PROGRAMS/ed/path).read_bytes()
  for path in ["data/books.json","data/adventures.json","search/index.json","data/spells/"+("spells-xphb.json" if ed=="5R_2024" else "spells-phb.json"),"homebrew/index.json","prerelease/index.json"]:
   checks[f"{ed}:provider:{path}"]=get(base,path)==(C/ed/path).read_bytes()
  checks[f"{ed}:sharedIcons"]=get(base,"card-icons/magic-swirl.svg")== (C/"5R_2024/card-icons/magic-swirl.svg").read_bytes()
  pic=next(p for p in (images[ed]/"img").rglob("*") if p.is_file() and p.suffix.lower() in {".png",".webp",".jpg"})
  path=pic.relative_to(images[ed]).as_posix()
  from urllib.parse import quote
  checks[f"{ed}:imageProvider"]=get(base,quote(path))==pic.read_bytes()
  for path in ["data/","card-icons/","data/%2e%2e/js/render.js","private-data/native-archive-inventory.json","package-lock.json"]:
   checks[f"{ed}:deny:{path}"]=denied(base,path)
  checks[f"{ed}:host"]=denied(base,"data/books.json",{"Host":"example.invalid"})
  checks[f"{ed}:origin"]=denied(base,"data/books.json",{"Origin":"https://example.invalid"})
  checks[f"{ed}:crosssite"]=denied(base,"data/books.json",{"Sec-Fetch-Site":"cross-site"})
  checks[f"{ed}:noPayload"]=not any((PROGRAMS/ed/p).exists() for p in PROVIDER_DIRS|PROVIDER_FILES)
 checks["2024:privateResolver"]=get(f"http://127.0.0.1:{ports['5R_2024']}/","rule-links.json")== (C/"5R_2024/rule-links.json").read_bytes()
 checks["2014:privateResolverNotMixed"]=denied(f"http://127.0.0.1:{ports['5E_2014']}/","rule-links.json")
 assert all(checks.values()),[k for k,v in checks.items() if not v]
 print("HTTP_PROGRAM_PROVIDER",len(checks),"PASS",flush=True)
 result=run(ports,headless=True)
 out={"checks":checks,"browser":result,"pass":all(checks.values()) and result["pass"]}
 (PRIVATE/"qa-native-programs.json").write_text(json.dumps(out,indent=2),encoding="utf8")
 print("NATIVE_BROWSER",len(result["checks"]),result["pass"],flush=True)
 assert out["pass"],result
finally:
 for server in servers:server.shutdown();server.server_close()
