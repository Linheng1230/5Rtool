"""Portable source-only setup: mount a player's own locally acquired native edition.
No download of rule books, no uploads, no modification of the supplied source.
Python 3.10+; standard library only. Use trusted, authorized local sources.
"""
from pathlib import Path
import argparse,json,re,shutil,threading,webbrowser,hashlib,sys
from build_native_programs import inventory,sha
from native_http import create_handler,ThreadingHTTPServer
from localize import html,labels
VERSIONS={"5R_2024":"2.28.1","5E_2014":"1.217.1"}
PORTS={"5R_2024":17824,"5E_2014":17214}
def identify(source):
 source=Path(source).resolve()
 version=json.loads((source/"package.json").read_text(encoding="utf8"))["version"]
 ed=next((k for k,v in VERSIONS.items() if v==version),None)
 if not ed:raise ValueError("Unsupported native version: "+version)
 for f in ("index.html","js/render.js","data/books.json","data/adventures.json","search/index.json","data/spells/"+("spells-xphb.json" if ed=="5R_2024" else "spells-phb.json")):
  if not (source/f).is_file():raise ValueError("Missing native file: "+f)
 return ed
def prepare(source,base,images=None,icons=None):
 source=Path(source).resolve();base=Path(base).resolve()
 ed=identify(source)
 if base.is_relative_to(source) or source.is_relative_to(base):raise ValueError("Use a separate application directory")
 program=base/"program"/ed
 generated=base/"local-indexes"/ed
 files=inventory(ed,source)
 # Dedicated generated program directory; reject unrecognized existing files.
 if program.exists():
  existing={p.relative_to(program).as_posix() for p in program.rglob("*") if p.is_file()}
  if not existing<=set(files)|{"sw-injector.js"}:raise ValueError("Unexpected files in program directory; choose a new app directory")
 for rel,p in files.items():
  dest=program/rel;dest.parent.mkdir(parents=True,exist_ok=True)
  if p.suffix==".html":
   s=p.read_text(encoding="utf8")
   if "zh-Hant-TW" not in s:s=html(s)
   if not re.search(r'<meta\s+name="robots"',s,re.I):s=re.sub(r"<head>",'<head><meta name="robots" content="noindex, nofollow, noarchive">',s,count=1,flags=re.I)
   if rel=="index.html" and 'id="five-r-edition-bar"' not in s:
    label="2024 (5R)" if ed=="5R_2024" else "2014 (5E)"
    other=next(k for k in PORTS if k!=ed)
    bar=f'<div id="five-r-edition-bar" style="padding:12px;background:#21364a;color:white">5Rtool | {label} | <a style="color:white" href="books.html">規則書庫</a> | <a style="color:white" href="spells.html">法術資料庫</a> | <a style="color:white" href="http://127.0.0.1:{PORTS[other]}/">切換版本（需啟動）</a></div>'
    s=re.sub(r"<body\b[^>]*>",lambda m:m[0]+bar,s,count=1)
   if rel=="makecards.html" and icons and (Path(icons)/"icons.js").is_file():
    s=s.replace('src="https://rpg-cards.vercel.app/js/icons.js"','src="card-icons/icons.js"')
   dest.write_text(s,encoding="utf8",newline="\n")
  elif rel=="sw-injector.js":dest.write_text("// Local-only: no service worker.\n",encoding="utf8")
  elif rel in ("js/navigation.js","js/utils.js","js/makecards.js","js/tablepage.js"):
   s=p.read_text(encoding="utf8")
   if rel=="js/navigation.js":
    for en,zh in labels.items():s=re.sub(r'(\b(?:aText|html):\s*")'+re.escape(en)+r'(")',lambda m:m[1]+zh+m[2],s)
   elif rel=="js/utils.js":
    for k,v in (("VeCt.URL_ROOT_BREW","homebrew/"),("VeCt.URL_ROOT_PRERELEASE","prerelease/")):s=s.replace("new _DataUtilBrewHelper({defaultUrlRoot: "+k+"})",'new _DataUtilBrewHelper({defaultUrlRoot: "'+v+'"})')
   elif rel=="js/makecards.js" and icons and (Path(icons)/"icons.js").is_file() and "fiveRCardIconNames" not in s:
    a=s.index("\tstatic _getIconPath (iconName) {");b=s.index("\n\tstatic _pGetUserIcon",a)
    s=s[:a]+'''\tstatic _getIconPath (iconName) {
		const safeName = fiveRCardIconNames.has(iconName) ? iconName : "perspective-dice-six-faces-random";
		return "card-icons/" + safeName + ".svg";
	}
'''+s[b:]
   elif rel=="js/tablepage.js" and "These grouped roll-table pages" not in s:
    anchor="\tasync _pOnLoad_pInitPrimaryLists () { /* No-op */ }"
    if anchor in s:s=s.replace(anchor,"\tasync _pOnLoad_pBookView () { /* Grouped roll-table pages have no book-view controls. */ }\n"+anchor,1)
   dest.write_text(s,encoding="utf8",newline="\n")
  elif not dest.exists() or sha(dest)!=sha(p):shutil.copy2(p,dest)
 # Original archives may reference a generated service-worker injector which is absent.
 # A local no-op preserves the page dependency without registering any worker.
 (program/"sw-injector.js").write_text("// Local-only: no service worker.\n",encoding="utf8")
 # No external homebrew catalog is configured. These are empty catalogs, not rule substitutes.
 mounts={}
 for folder in ("homebrew","prerelease"):
  local=source/folder
  if (local/"_generated/index-sources.json").is_file():mounts[folder]=local;continue
  path=generated/folder;(path/"_generated").mkdir(parents=True,exist_ok=True)
  for n in ("sources","props","meta","timestamps","adventure-book-ids"):
   (path/"_generated"/("index-"+n+".json")).write_text("{}",encoding="utf8")
  (path/"index.json").write_text("{}",encoding="utf8")
  mounts[folder]=path
 # image root is the parent of img, not a directory that gets recursively copied.
 image_root=Path(images).resolve() if images else source
 if images and not (image_root/"img").is_dir():raise ValueError("Select image directory containing img/")
 icon_root=Path(icons).resolve() if icons else source/"card-icons"
 return ed,create_handler(source,program,image_root,icon_root,mounts),{"edition":ed,"programFiles":len(files),"pages":len(list(program.glob("*.html"))),"images":(image_root/"img").is_dir(),"localIcons":(icon_root/"icons.js").is_file(),"existingLocalizedSource":'five-r-edition-bar' in (source/"index.html").read_text(encoding="utf8")}
def main():
 p=argparse.ArgumentParser(description="5Rtool local native launcher")
 p.add_argument("--source",type=Path,action="append");p.add_argument("--app-dir",type=Path,default=Path.home()/".5rtool-native");p.add_argument("--images-2024",type=Path);p.add_argument("--images-2014",type=Path);p.add_argument("--icons",type=Path);p.add_argument("--no-browser",action="store_true");p.add_argument("--configure",action="store_true")
 a=p.parse_args()
 config=a.app_dir/"sources.json"
 if not a.source:
  if config.is_file() and not a.configure:
   d=json.loads(config.read_text(encoding="utf8"))
   a.source=[Path(x) for x in d["source"]]
   a.images_2024=Path(d["images_2024"]) if d.get("images_2024") else None
   a.images_2014=Path(d["images_2014"]) if d.get("images_2014") else None
  else:
   from tkinter import Tk,filedialog,messagebox
   r=Tk();r.withdraw()
   a.source=[]
   messagebox.showinfo("5Rtool","請選擇你已合法取得並解壓縮的原生網站資料夾（含 package.json、data、js）。不會下載規則書或上傳本機資料。")
   try:
    while len(a.source)<2:
     chosen=filedialog.askdirectory(title="選擇原生網站資料夾")
     if not chosen:break
     src=Path(chosen)
     try:ed=identify(src)
     except (ValueError,OSError,KeyError) as exc:
      messagebox.showerror("無法辨識資料夾",str(exc));continue
     if ed in {identify(x) for x in a.source}:
      messagebox.showerror("版本重複","同一版次只需要一份來源。");continue
     a.source.append(src)
     if not (src/"img").is_dir() and messagebox.askyesno("圖片來源","是否另外選擇已有的圖片資料夾（包含 img/）？"):
      image=filedialog.askdirectory(title="選擇含 img 的上層資料夾")
      if image:setattr(a,"images_2024" if ed=="5R_2024" else "images_2014",Path(image))
     if len(a.source)==2 or not messagebox.askyesno("另一個版次","是否也設定另一個規則版次？"):break
   finally:r.destroy()
   if not a.source:return 0
   a.app_dir.mkdir(parents=True,exist_ok=True)
   config.write_text(json.dumps({"source":[str(x.resolve()) for x in a.source],"images_2024":str(a.images_2024.resolve()) if a.images_2024 else None,"images_2014":str(a.images_2014.resolve()) if a.images_2014 else None},indent=2),encoding="utf8")
 if len(a.source)!=len({identify(x) for x in a.source}):raise ValueError("Duplicate native edition")
 if a.icons is None:
  bundled=Path(__file__).resolve().parent/"card-icons"
  if (bundled/"icons.js").is_file():a.icons=bundled
 servers=[]
 try:
  for src in a.source:
   ed=identify(src);img=a.images_2024 if ed=="5R_2024" else a.images_2014
   ed,h,report=prepare(src,a.app_dir,img,a.icons)
   server=ThreadingHTTPServer(("127.0.0.1",PORTS[ed]),h);servers.append(server)
   threading.Thread(target=server.serve_forever,daemon=True).start()
   report["url"]=f"http://127.0.0.1:{PORTS[ed]}/";print(json.dumps(report,ensure_ascii=True),flush=True)
   if not a.no_browser:webbrowser.open(report["url"],new=2)
  print("5Rtool running. Close this console or press Ctrl+C to stop.",flush=True)
  threading.Event().wait()
 except KeyboardInterrupt:pass
 finally:
  for s in servers:s.shutdown();s.server_close()
 return 0
if __name__=="__main__":sys.exit(main())
