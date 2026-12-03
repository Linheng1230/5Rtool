"""Exercise the two actual Wrangler Pages dev sites, not a custom redirect simulator."""
from pathlib import Path
import os,sys,subprocess,time,json,urllib.request,hashlib,tempfile,ssl,base64,datetime,ipaddress
from cryptography import x509
from cryptography.hazmat.primitives import hashes,serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.x509.oid import NameOID
R=Path(__file__).resolve().parent
P=R/"private-data"
MAIN=P/"cloudflare-main-candidate";ASSETS=P/"cloudflare-assets-candidate"
PORTS={"main":17940,"assets":17941}
URL={k:f"https://127.0.0.1:{v}/" for k,v in PORTS.items()}
report=json.loads((P/"cloudflare-split-report.json").read_text(encoding="utf8"))
assert report["assetOrigin"]==URL["assets"].rstrip("/")
assert all(x["fits"] for x in report["projects"].values())
import socket
for port in PORTS.values():
 with socket.socket() as s:s.bind(("127.0.0.1",port))
procs=[];logs=[]
env=dict(os.environ,WRANGLER_SEND_METRICS="false")
# Ephemeral certificate trusted only by this test's TLS client and Chrome SPKI pin.
tls=tempfile.TemporaryDirectory(prefix="5r-cf-qa-tls-")
key=rsa.generate_private_key(public_exponent=65537,key_size=2048)
name=x509.Name([x509.NameAttribute(NameOID.COMMON_NAME,"127.0.0.1")])
now=datetime.datetime.now(datetime.timezone.utc)
cert=(x509.CertificateBuilder().subject_name(name).issuer_name(name).public_key(key.public_key()).serial_number(x509.random_serial_number()).not_valid_before(now-datetime.timedelta(minutes=1)).not_valid_after(now+datetime.timedelta(hours=1)).add_extension(x509.SubjectAlternativeName([x509.IPAddress(ipaddress.ip_address("127.0.0.1"))]),critical=False).sign(key,hashes.SHA256()))
crt=Path(tls.name)/"cert.pem";pem=Path(tls.name)/"key.pem"
crt.write_bytes(cert.public_bytes(serialization.Encoding.PEM))
pem.write_bytes(key.private_bytes(serialization.Encoding.PEM,serialization.PrivateFormat.PKCS8,serialization.NoEncryption()))
ctx=ssl.create_default_context(cafile=str(crt))
spki=base64.b64encode(hashlib.sha256(key.public_key().public_bytes(serialization.Encoding.DER,serialization.PublicFormat.SubjectPublicKeyInfo)).digest()).decode()
def get(url):
 return urllib.request.urlopen(url,timeout=5,context=ctx)
try:
 for name,folder in (("assets",ASSETS),("main",MAIN)):
  log=(P/("wrangler-"+name+"-qa.log")).open("wb");logs.append(log)
  cmd=["cmd.exe","/d","/c","npx.cmd","--offline","--yes","--package=wrangler@4.170.0","--","wrangler","pages","dev",str(folder),"--ip","127.0.0.1","--port",str(PORTS[name]),"--compatibility-date","2026-12-03","--local-protocol","https","--https-cert-path",str(crt),"--https-key-path",str(pem)]
  proc=subprocess.Popen(cmd,cwd=R,stdout=log,stderr=subprocess.STDOUT,env=env);procs.append(proc)
  deadline=time.monotonic()+70
  while time.monotonic()<deadline:
   if proc.poll() is not None:raise RuntimeError(name+" Wrangler exited")
   try:
    with get(URL[name]+("404.html" if name=="assets" else "release-info.json")) as response:
     if response.status==200:break
   except (OSError,ValueError):time.sleep(.5)
  else:raise RuntimeError(name+" Wrangler not ready")
  print("WRANGLER READY",name,flush=True)
 for rel in ("img/covers/XPHB.webp","img/bestiary/tokens/XMM/Aboleth.webp","img/book/XMM/stat-block-overview.webp"):
  with get(URL["main"]+rel) as response:
   assert response.geturl()==URL["assets"]+rel,(rel,response.geturl())
   assert response.headers.get("Access-Control-Allow-Origin")=="*"
   assert response.read()==(ASSETS/rel).read_bytes()
 print("HTTP CROSS ORIGIN ASSETS 3/3",flush=True)
 s=(R/"qa_release.py").read_text(encoding="utf8").replace('OUT=ROOT/"release"','OUT=ROOT/"private-data/cloudflare-main-candidate"')
 s=s.replace('"--headless=new",','"--headless=new",'+json.dumps("--ignore-certificate-errors-spki-list="+spki)+',',1)
 a=s.index('   call("Page.navigate",{"url":base})');b=s.index('   result["errors"]=errors',a)
 n=r'''
   def nav(path,expr,t=15):
    call("Page.navigate",{"url":base+path})
    wanted=path.split("#")[0]
    pathname="/"+wanted
    alternatives=[pathname,pathname.removesuffix(".html")]
    return wait("location.origin==="+json.dumps(base.rstrip("/"))+" && "+json.dumps(alternatives)+".includes(location.pathname) && document.readyState==='complete' && ("+expr+")",t)
   checks["home"]=nav("5rtools.html","!!document.querySelector('#reference-native-home')")
   checks["noLocalLauncher"]=ev("!document.querySelector('#five-r-edition-bar') && !document.querySelector('a[href^=\"http://127.0.0.1\"]')") is True
   checks["groups"]=ev("Array.from(document.querySelectorAll('#reference-native-home .home__stripe-header')).map(x=>x.textContent.trim()).join('|')==='玩家專區|工具|地下城主專區'") is True
   checks["books"]=nav("books.html","document.querySelectorAll('a[href^=\"book.html#\"]').length>=61")
   checks["adventures"]=nav("adventures.html","document.querySelectorAll('a[href^=\"adventure.html#\"]').length>=98")
   for code in ("xphb","xdmg","xmm","xge","tce","fraif","frhof","efa"):
    checks["book:"+code]=nav("book.html#"+code+",0","document.querySelector('#pagecontent')?.innerText.length>100",20)
   checks["spell391"]=nav("spells.html#fire%20bolt_xphb","document.querySelector('#pagecontent')?.innerText.includes('1d10') && Array.from(document.querySelectorAll('#listcontainer a')).filter(a=>a.getAttribute('href')?.toLowerCase().endsWith('_xphb')).length===391",20)
   checks["loot"]=nav("lootgen.html","Array.from(document.querySelectorAll('button')).some(b=>b.innerText==='Roll Loot')")
   checks["classes"]=nav("classes.html","document.body.innerText.includes('Fighter') && document.body.innerText.includes('Wizard')")
   checks["monster"]=nav("bestiary.html#aboleth_xmm","document.querySelector('#pagecontent')?.innerText.includes('Aboleth')",20)
   checks["canvasCORS"]=ev("new Promise(ok=>{const i=new Image;i.crossOrigin='anonymous';i.onload=()=>{try{const c=document.createElement('canvas');c.width=1;c.height=1;c.getContext('2d').drawImage(i,0,0,1,1);ok(c.toDataURL().startsWith('data:image/png'))}catch{ok(false)}};i.onerror=()=>ok(false);i.src='img/covers/XPHB.webp'})") is True
   checks["sharedContract"]=ev("fetch('shared-rules/manifest.json').then(r=>r.json()).then(async m=>{const client=await import('./shared-rules/client.mjs');const c=await client.loadSpellContract(new URL('shared-rules/',location.href),m.revision);return c.get('fire-bolt')?.level===0&&c.get('fire-bolt')?.source==='XPHB'&&c.get('fire-bolt','2014')===null;})") is True
   call("Page.navigate",{"url":base+"rules-link.html?edition=2024&kind=spell&id=fire-bolt"})
   checks["nativeResolver"]=wait("location.hash.toLowerCase()==='#fire%20bolt_xphb' && document.querySelector('#pagecontent')?.innerText.includes('1d10')",20)
   # Actual download from the exceptional asset redirect, exact original hash.
   import hashlib
   import pathlib
   download=pathlib.Path(profile)/"download";download.mkdir()
   call("Browser.setDownloadBehavior",{"behavior":"allow","downloadPath":str(download)})
   call("Page.navigate",{"url":base+"img/pdf/XDMG/combined-tracking-sheets.pdf"})
   checks["pdfRedirect"]=wait("location.origin==='https://127.0.0.1:17941' && document.readyState==='complete' && typeof document.querySelector('#download')?.onclick==='function'",20)
   ev("document.querySelector('#download').click()")
   checks["pdfReassembled"]=wait("!document.querySelector('#ready').hidden && document.querySelector('#status').textContent.includes('已驗證')",40)
   pdf=download/"combined-tracking-sheets.pdf"
   deadline=time.monotonic()+20
   while time.monotonic()<deadline and not pdf.exists():time.sleep(.2)
   checks["pdfByteExact"]=pdf.exists() and hashlib.sha256(pdf.read_bytes()).hexdigest()==json.loads((ROOT/"private-data/cloudflare-split-report.json").read_text(encoding="utf8"))["oversizePdf"]["sha256"]
'''
 s=s[:a]+n+s[b:]
 s=s.replace('"qa-live-release.json" if len(sys.argv)>1 else "qa-local-release.json"','"private-data/qa-cloudflare-split.json"')
 sys.argv=[str(R/"qa_release.py"),URL["main"]]
 exec(compile(s,str(R/"qa_release.py"),"exec"),{"__file__":str(R/"qa_release.py"),"__name__":"__main__"})
finally:
 for p in reversed(procs):
  if p.poll() is None:
   subprocess.run(["taskkill","/PID",str(p.pid),"/T","/F"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
   p.wait(timeout=10)
 for f in logs:f.close()
 tls.cleanup()
