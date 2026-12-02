"""Shared isolated native HTTP mount handler; no network access outside loopback."""
from pathlib import Path
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from urllib.parse import urlsplit,unquote
from build_native_programs import PROVIDER_DIRS,PROVIDER_FILES

def create_handler(candidate,program,img,icons,mounts=None):
 candidate,program,img,icons=map(lambda x:Path(x).resolve(),(candidate,program,img,icons))
 mounts={k:Path(v).resolve() for k,v in (mounts or {}).items()}
 assert set(mounts)<=PROVIDER_DIRS-{"img","card-icons"}
 class H(SimpleHTTPRequestHandler):
  def __init__(self,*a,**kw):super().__init__(*a,directory=str(candidate),**kw)
  def translate_path(self,path):
   p=unquote(urlsplit(path).path)
   parts=[x for x in p.split("/") if x]
   if any(x.startswith(".") or x==".." or "\\" in x or ":" in x for x in parts):return str(candidate/"__denied__")
   if parts and parts[0]=="card-icons":
    root=icons
    target=root.joinpath(*parts[1:]).resolve()
   elif parts and parts[0]=="img":
    root=img
    target=root.joinpath(*parts).resolve()
   elif parts and parts[0] in PROVIDER_DIRS:
    root=mounts.get(parts[0],candidate/parts[0]).resolve()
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
  def copyfile(self,source,outputfile):
   try:super().copyfile(source,outputfile)
   except (BrokenPipeError,ConnectionResetError,ConnectionAbortedError):pass
  def end_headers(self):
   self.send_header("Content-Security-Policy","default-src 'self' data: blob:; script-src 'self' 'unsafe-inline' 'unsafe-eval'; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; font-src 'self' data:; connect-src 'self'; object-src 'none'; frame-src 'none'; frame-ancestors 'none'; form-action 'none'; base-uri 'self'")
   self.send_header("X-Robots-Tag","noindex, nofollow, noarchive")
   self.send_header("Cache-Control","no-store")
   self.send_header("Referrer-Policy","no-referrer")
   super().end_headers()
 return H
