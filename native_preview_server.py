from pathlib import Path
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from urllib.parse import urlsplit,unquote
import json,threading,subprocess,time,sys,html
from build_native_programs import PROGRAMS,PROVIDER_DIRS,PROVIDER_FILES,build as build_programs
ROOT=Path(__file__).resolve().parent
PRIVATE=ROOT/"private-data"
C=PRIVATE/"native-candidates"
RUNTIME=Path(r"D:\Tools\zizi-ai-runtime")/"5rtool-native-visible"
RUNTIME.mkdir(parents=True,exist_ok=True)
images={r["edition"]:Path(r["root"]) for r in json.loads((PRIVATE/"native-image-report.json").read_text(encoding="utf8"))}
PORTS={"5R_2024":17824,"5E_2014":17214}
def url(ed):return f"http://127.0.0.1:{PORTS[ed]}/"
def handler(ed):
 candidate=(C/ed).resolve()
 program=(PROGRAMS/ed).resolve()
 if not program.is_dir():build_programs()
 img=images[ed].resolve()
 class H(SimpleHTTPRequestHandler):
  def __init__(self,*a,**kw):super().__init__(*a,directory=str(candidate),**kw)
  def translate_path(self,path):
   p=unquote(urlsplit(path).path)
   parts=[x for x in p.split("/") if x]
   if any(x.startswith(".") or x==".." or "\\" in x or ":" in x for x in parts):return str(candidate/"__denied__")
   if parts and parts[0]=="card-icons":
    root=(C/"5R_2024"/"card-icons").resolve()
    target=root.joinpath(*parts[1:]).resolve()
   elif parts and parts[0]=="img":
    root=img
    target=root.joinpath(*parts).resolve()
   elif parts and parts[0] in PROVIDER_DIRS:
    root=(candidate/parts[0]).resolve()
    target=root.joinpath(*parts[1:]).resolve()
   elif len(parts)==1 and parts[0] in PROVIDER_FILES:
    root=candidate
    target=root.joinpath(*parts).resolve()
   else:
    root=program
    target=root.joinpath(*parts).resolve()
   if not target.is_relative_to(root):return str(candidate/"__denied__")
   return str(target)
  def send_head(self):
   expected=f"127.0.0.1:{self.server.server_port}"
   if self.headers.get("Host")!=expected:
    self.send_error(403,"Invalid local host");return None
   origin=self.headers.get("Origin")
   if origin and origin!="http://"+expected:
    self.send_error(403,"Cross-origin access denied");return None
   parts=[x for x in unquote(urlsplit(self.path).path).split("/") if x]
   if parts and (parts[0] in PROVIDER_DIRS or parts[0] in PROVIDER_FILES) and self.headers.get("Sec-Fetch-Site")=="cross-site":
    self.send_error(403,"Cross-site data access denied");return None
   return super().send_head()
  def list_directory(self,path):self.send_error(403);return None
  def log_message(self,*a):pass
  def end_headers(self):
   self.send_header("Content-Security-Policy","default-src 'self' data: blob:; script-src 'self' 'unsafe-inline' 'unsafe-eval'; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; font-src 'self' data:; connect-src 'self'; object-src 'none'; frame-src 'none'; frame-ancestors 'none'; form-action 'none'; base-uri 'self'")
   self.send_header("X-Robots-Tag","noindex, nofollow, noarchive")
   self.send_header("Cache-Control","no-store")
   self.send_header("Referrer-Policy","no-referrer")
   super().end_headers()
 return H
def make_switch():
 for ed in PORTS:
  r=C/ed
  other=next(x for x in PORTS if x!=ed)
  label="2024 規則（5R）" if ed=="5R_2024" else "2014 規則（5E）"
  otherLabel="2014 規則（5E）" if ed=="5R_2024" else "2024 規則（5R）"
  s=(r/"index.html").read_text(encoding="utf8")
  # Preserve original native navigation and add a clearly scoped private edition switch.
  if 'id="five-r-edition-bar"' not in s:
   bar='<div id="five-r-edition-bar" style="padding:10px 16px;background:#21364a;color:#fff;font-family:system-ui"><strong>5Rtool｜'+label+'</strong>　<a style="color:#fff;text-decoration:underline" href="'+url(other)+'index.html">切換至 '+otherLabel+'</a>　<a style="color:#fff;text-decoration:underline" href="books.html">規則書庫</a>　<a style="color:#fff;text-decoration:underline" href="spells.html">法術資料庫</a><span style="margin-left:12px;font-size:12px">私人本機預覽・繁中化施工中</span></div>'
   s=s.replace("<body>","<body>"+bar,1)
   if 'id="five-r-edition-bar"' not in s:
    import re
    s=re.sub(r"<body\b[^>]*>",lambda m:m[0]+bar,s,count=1)
   assert 'id="five-r-edition-bar"' in s
   (r/"index.html").write_text(s,encoding="utf8")
  if 'id="five-r-creator-link"' not in s:
   link='<a id="five-r-creator-link" style="color:#fff;text-decoration:underline;margin-left:12px" href="https://linheng1230.github.io/TRPG_playercheet/" target="_blank" rel="noopener noreferrer">角色建立器</a>'
   anchor='<span style="margin-left:12px;font-size:12px">'
   assert anchor in s
   s=s.replace(anchor,link+anchor,1)
   (r/"index.html").write_text(s,encoding="utf8")
def serve():
 make_switch()
 build_programs()
 servers=[]
 try:
  for ed,p in PORTS.items():
   server=ThreadingHTTPServer(("127.0.0.1",p),handler(ed))
   servers.append(server);threading.Thread(target=server.serve_forever,daemon=True).start()
  print(json.dumps({"ports":PORTS,"2024":url("5R_2024"),"2014":url("5E_2014"),"privateLocalOnly":True}),flush=True)
  if "--qa" in sys.argv:
   from qa_native_visible import run
   result=run(PORTS,headless=True)
   (RUNTIME/"qa-native-assets.json").write_text(json.dumps(result,indent=2),encoding="utf8")
   print(json.dumps(result,ensure_ascii=True),flush=True)
   return 0 if result.get("pass") else 1
  from qa_native_visible import run
  result,p=run(PORTS,headless=False)
  (RUNTIME/"latest-visible.json").write_text(json.dumps(result,indent=2),encoding="utf8")
  print(json.dumps(result,ensure_ascii=True),flush=True)
  # Serve the user-facing private app only while its dedicated browser remains open.
  while p.poll() is None:time.sleep(2)
  return 0 if result.get("pass") else 1
 finally:
  for s in servers:s.shutdown();s.server_close()
if __name__=="__main__":sys.exit(serve())
