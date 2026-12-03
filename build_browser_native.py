"""Build a static, source-only browser-native host. Private data is user-selected.
No full native assets, books, or translations are copied. The current shared
GitHub Pages origin is explicitly forbidden for mounting private sources.
"""
from pathlib import Path
from urllib.parse import urlsplit
import argparse,json,shutil,hashlib
from localize import labels
ROOT=Path(__file__).resolve().parent
SOURCE=ROOT/"browser-native"
OUT=ROOT/"private-data/browser-native-host"
FILES=("mount.html","mount.js","native-mount-sw.js")
EDITIONS=("5R_2024","5E_2014")
def build(edition,origin,base=None):
 assert edition in EDITIONS
 u=urlsplit(origin)
 assert u.scheme in ("http","https") and u.netloc and not u.path and not u.query and not u.fragment and not u.username and not u.password,origin
 assert u.hostname not in ("linheng1230.github.io",), "Current shared creator origin is not approved."
 if u.scheme!="https":assert u.hostname in ("127.0.0.1","localhost"),"HTTPS required"
 # One dedicated origin per edition. A subpath does not isolate local storage.
 base=base or origin+"/"
 b=urlsplit(base)
 assert b.scheme==u.scheme and b.netloc==u.netloc and b.path.endswith("/") and not b.query and not b.fragment
 out=OUT/edition;out.mkdir(parents=True,exist_ok=True)
 expected=set(FILES)|{"mount-config.js","ui-labels.js",".nojekyll","robots.txt"}
 assert {p.name for p in out.iterdir()}<=expected
 for n in FILES:shutil.copyfile(SOURCE/n,out/n)
 (out/"mount-config.js").write_text("globalThis.FIVER_NATIVE_CONFIG = "+json.dumps({"origin":origin,"base":base,"edition":edition})+";\n",encoding="utf8")
 (out/"ui-labels.js").write_text("globalThis.FIVER_UI_LABELS = "+json.dumps(labels,ensure_ascii=False)+";\n",encoding="utf8")
 (out/".nojekyll").write_text("",encoding="utf8")
 (out/"robots.txt").write_text("User-agent: *\nAllow: /\n",encoding="utf8")
 assert all(p.is_file() for p in out.iterdir())
 print(edition,len(expected),"source-only files",origin,flush=True)
 return out
if __name__=="__main__":
 p=argparse.ArgumentParser()
 p.add_argument("--edition",required=True,choices=EDITIONS);p.add_argument("--origin",required=True);p.add_argument("--base")
 a=p.parse_args();build(a.edition,a.origin,a.base)
