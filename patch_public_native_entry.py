"""Expose the existing native installation by explicit top-level links only.

No remote data requests, local service discovery, iframe or cross-origin bridge.
The public SRD release stays intact. Each player needs their own local setup.
"""
from pathlib import Path
import json,hashlib
ROOT=Path(__file__).resolve().parent
HTML='''<section id="native-installation" class="ve-my-3 ve-p-3" style="border:1px solid currentColor;border-radius:8px">
<h3>完整原生版（本機書庫）</h3>
<p>保留原版規則書、怪物圖鑑、遭遇、戰利品、DM 帷幕與其他工具。既有繁中資料仍在整合中。</p>
<p><strong>使用前請先啟動自己電腦的 5Rtool 本機版本。</strong> 此入口不會下載或讀取私人書庫，也不代表公開網站已提供完整規則書。尚未安裝的玩家仍可使用本站公開 SRD 資料。</p>
<div class="ve-flex ve-flex-wrap"><a class="ve-btn ve-btn-default ve-p-2" href="http://127.0.0.1:17824/" target="_blank" rel="noopener noreferrer">開啟本機 2024（5R）</a><a class="ve-btn ve-btn-default ve-p-2" href="http://127.0.0.1:17214/" target="_blank" rel="noopener noreferrer">開啟本機 2014（5E）</a></div>
<p id="native-setup-download"><a class="ve-btn ve-btn-primary ve-p-2" href="https://github.com/Linheng1230/5Rtool/releases/download/native-setup-v1.0.0/5Rtool-local-setup.zip" target="_blank" rel="noopener noreferrer">下載 Windows 本機啟動包（約 4.2 MB）</a> <a href="https://github.com/Linheng1230/5Rtool/blob/main/PLAYER-SETUP.md" target="_blank" rel="noopener noreferrer">安裝說明</a></p>
<p class="ve-small">需 Python 3.10 以上及自己有權使用的原生資料夾。解壓後執行 START-5RTOOL.cmd，首次選擇版次與來源；啟動包不含規則書或私人譯文。已設定 GM 本機版者仍可沿用 OPEN-5RTOOL-NATIVE.cmd。</p>
</section>
'''
def add_entry(s):
 if 'id="native-installation"' in s:
  import re
  pattern=r'<section id="native-installation"[^>]*>.*?</section>'
  s,n=re.subn(pattern,lambda m:HTML.rstrip(),s,count=1,flags=re.S)
  assert n==1
  return s
 marker='<hr><section id="license">'
 assert s.count(marker)==1
 return s.replace(marker,HTML+marker,1)
def apply(out):
 p=out/"index.html";old=p.read_text(encoding="utf8")
 p.write_text(add_entry(old),encoding="utf8",newline="\n")
if __name__=="__main__":
 out=ROOT/"release";apply(out)
 p=out/"release-manifest.json";manifest=json.loads(p.read_text(encoding="utf8"))
 manifest["index.html"]=hashlib.sha256((out/"index.html").read_bytes()).hexdigest()
 p.write_text(json.dumps(manifest,indent=2),encoding="utf8",newline="\n")
