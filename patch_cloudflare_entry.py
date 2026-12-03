"""Promote the verified Cloudflare rules site from the old GitHub Pages portal.
Retain every previous route and data file; this is a link, not a forced redirect.
"""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parent
P=R/"release"
URL="https://5rtool-tw.pages.dev/"
def apply():
 m=json.loads((P/"release-manifest.json").read_text(encoding="utf8"))
 assert all(hashlib.sha256((P/k).read_bytes()).hexdigest()==h for k,h in m.items())
 q=R/"private-data/qa-cloudflare-full-rules-live.json"
 report=json.loads(q.read_text(encoding="utf8"))
 assert report["base"]==URL and report["pass"] and len(report["checks"])==21
 note='<div id="cloudflare-primary" class="container ve-my-3 ve-p-3" style="border:1px solid #aab6be;border-radius:4px"><strong>完整原生規則版已搬遷至 Cloudflare</strong> ｜ <a href="'+URL+'">開啟 5Rtool 完整規則版</a><p class="ve-small ve-mb-0">61 本規則書、98 部冒險；部分正文仍為英文，未發布圖資另有提示。本頁及舊規則連結繼續保留。</p></div>'
 for k in ("index.html","5rtools.html"):
  p=P/k;s=p.read_text(encoding="utf8")
  assert s.count('<main class=')==1 and 'id="cloudflare-primary"' not in s
  s=s.replace('<main class=',note+'\n<main class=',1)
  p.write_text(s,encoding="utf8",newline="\n");m[k]=hashlib.sha256(p.read_bytes()).hexdigest()
 p=P/"release-info.json";d=json.loads(p.read_text(encoding="utf8"));d["primaryRulesSite"]=URL
 p.write_text(json.dumps(d,ensure_ascii=False,separators=(",",":")),encoding="utf8",newline="\n");m["release-info.json"]=hashlib.sha256(p.read_bytes()).hexdigest()
 (P/"release-manifest.json").write_text(json.dumps(m,indent=2),encoding="utf8",newline="\n")
if __name__=="__main__":apply()
