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
<p class="ve-small">已安裝者：執行本機 OPEN-5RTOOL-NATIVE.cmd，再點選版本。<a href="https://github.com/Linheng1230/5Rtool#現行架構2026-12-03-使用者確認" target="_blank" rel="noopener noreferrer">專案與安裝架構說明</a></p>
</section>
'''
def add_entry(s):
 if 'id="native-installation"' in s:return s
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
