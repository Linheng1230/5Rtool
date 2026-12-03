"""Stage the complete native site and assets as two static Pages projects.
No upload, no account writes. Only local copies of the known source library.
The exceptional PDF is reconstructed byte-for-byte, not recompressed or edited.
"""
from pathlib import Path
from urllib.parse import urlsplit
import argparse,hashlib,json,shutil
R=Path(__file__).resolve().parent
P=R/"private-data"
BASE=P/"full-static-candidate"
MAIN=P/"cloudflare-main-candidate"
ASSETS=P/"cloudflare-assets-candidate"
SHARED=P/"shared-rule-contract"
MAX=25*1024**2
LIMIT=20000
BIG="img/pdf/XDMG/combined-tracking-sheets.pdf"
def sha(p):
 with p.open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()
def write(root,rel,text):
 p=root/rel;p.parent.mkdir(parents=True,exist_ok=True)
 p.write_text(text,encoding="utf8",newline="\n")
def copy(src,dst):
 dst.parent.mkdir(parents=True,exist_ok=True)
 # Compare bytes on rerun, not just names or timestamps.
 if not dst.exists() or dst.stat().st_size!=src.stat().st_size or sha(dst)!=sha(src):
  shutil.copy2(src,dst)
def inventory(root):
 return {p.relative_to(root).as_posix():p for p in root.rglob("*") if p.is_file()}
def build(origin):
 u=urlsplit(origin)
 assert not u.path and not u.query and not u.fragment and not u.username and not u.password
 assert u.scheme=="https" and ((u.hostname and u.hostname.endswith(".pages.dev")) or (u.hostname=="127.0.0.1" and u.port))
 assert BASE.is_dir()
 m=json.loads((BASE/"release-manifest.json").read_text(encoding="utf8"))
 assert set(inventory(BASE))==set(m)|{"release-manifest.json"}
 assert all(sha(BASE/k)==v for k,v in m.items())
 # Only copy this exact candidate; no unrelated private data or repository files.
 MAIN.mkdir(exist_ok=True);ASSETS.mkdir(exist_ok=True)
 for rel in m:
  copy(BASE/rel,MAIN/rel)
 manifest=json.loads((SHARED/"manifest.json").read_text(encoding="utf8"))
 for rel in ("manifest.json",manifest["file"]):
  copy(SHARED/rel,MAIN/"shared-rules"/rel)
 copy(R/"shared-rules-client.mjs",MAIN/"shared-rules"/"client.mjs")
 lib=Path(next(x["root"] for x in json.loads((P/"native-image-report.json").read_text(encoding="utf8")) if x["edition"]=="5R_2024"))/"img"
 source=inventory(lib)
 excluded=[k for k in source if source[k].suffix.lower() not in {".webp",".gif",".pdf"}]
 assert set(excluded)=={k for k in source if source[k].suffix==".conf"}
 assert len(excluded)==2
 large=[k for k,v in source.items() if v.stat().st_size>MAX]
 assert large==[BIG.removeprefix("img/")],large
 expected={}
 for i,(rel,src) in enumerate(source.items()):
  if rel in excluded or rel in large:continue
  dest=ASSETS/"img"/rel
  copy(src,dest);expected["img/"+rel]=dest
  if i%4000==0:print("ASSETS",i,len(source),flush=True)
 big=lib/BIG.removeprefix("img/")
 raw=big.read_bytes()
 digest=hashlib.sha256(raw).hexdigest()
 parts=[]
 folder="img/pdf/XDMG/combined-tracking-sheets-parts/"
 for i in range(0,len(raw),24*1024**2):
  part=raw[i:i+24*1024**2]
  name=folder+f"part-{len(parts)+1:02d}.bin"
  dest=ASSETS/name;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(part)
  parts.append({"path":name,"bytes":len(part),"sha256":sha(dest)})
  expected[name]=dest
 assert hashlib.sha256(b"".join((ASSETS/x["path"]).read_bytes() for x in parts)).hexdigest()==digest
 meta={"filename":Path(BIG).name,"bytes":len(raw),"sha256":digest,"parts":parts}
 write(ASSETS,folder+"manifest.json",json.dumps(meta,separators=(",",":")))
 expected[folder+"manifest.json"]=ASSETS/(folder+"manifest.json")
 viewer=BIG.removesuffix(".pdf")+"-download.html"
 write(ASSETS,viewer,'<!doctype html><html lang="zh-Hant-TW"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow,noarchive"><title>5Rtool PDF</title><link rel="icon" href="data:,"><script defer src="combined-tracking-sheets-parts/download.js"></script></head><body><main><h1>追蹤表 PDF</h1><p>原始 PDF 超過單一靜態檔案容量限制，將在瀏覽器還原原始檔案。內容不經重新壓縮。</p><button id="download">下載原始 PDF</button><p id="status" role="status"></p><a id="ready" hidden>再次下載</a></main></body></html>')
 expected[viewer]=ASSETS/viewer
 js="""const b=document.getElementById("download"),s=document.getElementById("status"),a=document.getElementById("ready");
const hash=async x=>Array.from(new Uint8Array(await crypto.subtle.digest("SHA-256",x))).map(n=>n.toString(16).padStart(2,"0")).join("");
b.onclick=async()=>{b.disabled=true;try{s.textContent="正在讀取原始檔案";const m=await fetch("combined-tracking-sheets-parts/manifest.json").then(r=>{if(!r.ok)throw Error("manifest");return r.json()});const bytes=new Uint8Array(m.bytes);let pos=0;for(const p of m.parts){const r=await fetch("/"+p.path);if(!r.ok)throw Error("part");const d=await r.arrayBuffer();if(d.byteLength!==p.bytes||await hash(d)!==p.sha256)throw Error("integrity");bytes.set(new Uint8Array(d),pos);pos+=d.byteLength;}if(pos!==m.bytes||await hash(bytes)!==m.sha256)throw Error("integrity");if(a.href.startsWith("blob:"))URL.revokeObjectURL(a.href);a.href=URL.createObjectURL(new Blob([bytes],{type:"application/pdf"}));a.download=m.filename;a.hidden=false;s.textContent="已驗證原始 PDF，下載完成後即可開啟。";a.click();}catch(e){s.textContent="無法還原 PDF，請重試。";}finally{b.disabled=false;}};
"""
 write(ASSETS,folder+"download.js",js);expected[folder+"download.js"]=ASSETS/(folder+"download.js")
 write(MAIN,"_redirects",f"/{BIG} {origin}/{viewer} 302\n/img/* {origin}/img/:splat 302\n")
 write(MAIN,"_headers","/*\n  X-Robots-Tag: noindex, nofollow, noarchive\n  Referrer-Policy: no-referrer\n/shared-rules/*\n  Access-Control-Allow-Origin: https://linheng1230.github.io\n/shared-rules/manifest.json\n  Cache-Control: no-cache\n")
 write(ASSETS,"_headers","/*\n  X-Robots-Tag: noindex, nofollow, noarchive\n  Access-Control-Allow-Origin: *\n  Referrer-Policy: no-referrer\n  X-Content-Type-Options: nosniff\n")
 for root in (MAIN,ASSETS):
  write(root,"404.html",'<!doctype html><meta charset="utf-8"><meta name="robots" content="noindex"><title>404</title><p>找不到指定資源。</p>')
 # Existing resolver is still edition-aware. Remove only misleading private-preview display label.
 links=json.loads((MAIN/"rule-links.json").read_text(encoding="utf8"))
 for e in links["entries"].values():e["source"]="XPHB"
 write(MAIN,"rule-links.json",json.dumps(links,ensure_ascii=False,separators=(",",":")))
 assert all(sha(MAIN/k)==v for k,v in m.items() if k!="rule-links.json")
 mm=inventory(MAIN)
 manifest=json.loads((SHARED/"manifest.json").read_text(encoding="utf8"))
 expected_main=set(m)|{"_redirects","_headers","404.html","shared-rules/manifest.json","shared-rules/"+manifest["file"],"shared-rules/client.mjs"}
 assert set(mm)-{"release-manifest.json"}==expected_main,(set(mm)-expected_main,expected_main-set(mm))
 # Strict actual file counts including configuration and manifests.
 assert set(inventory(ASSETS))==set(expected)|{"_headers","404.html"}
 hashes={k:sha(v) for k,v in mm.items() if k!="release-manifest.json"}
 write(MAIN,"release-manifest.json",json.dumps(hashes,indent=2))
 report={"assetOrigin":origin,"oversizePdf":meta,"excludedNonRuntimeConf":excluded,"publication":"local candidate only","nativeDataFilesPreserved":sum(k.startswith(("data/","search/")) for k in m),"projects":{}}
 for name,root in (("main",MAIN),("assets",ASSETS)):
  fs=inventory(root);sizes=[p.stat().st_size for p in fs.values()]
  report["projects"][name]={"files":len(fs),"bytes":sum(sizes),"maxFile":max(sizes),"fits":len(fs)<=LIMIT and max(sizes)<=MAX}
 assert all(x["fits"] for x in report["projects"].values())
 (P/"cloudflare-split-report.json").write_text(json.dumps(report,indent=2),encoding="utf8")
 print(json.dumps(report,ensure_ascii=True),flush=True)
if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--asset-origin",required=True);build(p.parse_args().asset_origin)
