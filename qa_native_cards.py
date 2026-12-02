"""Native card maker: local icons, search, card creation, storage and exported JSON."""
from pathlib import Path
R=Path(__file__).resolve().parent
s=(R/"qa_shared_glossary.py").read_text(encoding="utf8")
a=s.index('  cases=[');b=s.index('  ws.close()',a)
new=r'''
  import os
  blocked=[]
  nav("makecards.html")
  checks["cards:loaded"]=wait("document.querySelectorAll('#wrp_config .cards__btn-choose-icon').length===7",20)
  checks["cards:localIcons"]=wait("Array.from(document.querySelectorAll('#wrp_config .cards__disp-btn-icon')).every(x=>getComputedStyle(x).backgroundImage.includes('/card-icons/'))")
  checks["cards:iconIndex"]=ev("icon_names.length===4113 && fiveRCardIconNames.has('magic-swirl')") is True
  checks["cards:defaultIconFiles"]=ev("Promise.all(['imp-laugh','crossed-swords','magic-swirl','family-tree','farmer','mighty-force','checkbox-tree','perspective-dice-six-faces-random'].map(n=>new Promise(ok=>{let i=new Image;i.onload=()=>ok(i.naturalWidth>0);i.onerror=()=>ok(false);i.src='card-icons/'+n+'.svg'}))).then(xs=>xs.every(Boolean))") is True
  ev("document.querySelectorAll('#wrp_config .cards__btn-choose-icon')[2].click()")
  checks["cards:iconPicker"]=wait("!!document.querySelector('img[title=crossed-swords]')",20)
  ev("document.querySelector('img[title=crossed-swords]')?.closest('button')?.click()")
  ev("Array.from(document.querySelectorAll('button')).find(b=>b.innerText==='Confirm'&&b.getClientRects().length)?.click()")
  checks["cards:iconChanged"]=wait("getComputedStyle(document.querySelectorAll('#wrp_config .cards__disp-btn-icon')[2]).backgroundImage.includes('/crossed-swords.svg')")
  ev("Array.from(document.querySelectorAll('#wrp_main button')).find(b=>b.innerText.trim()==='Add')?.click()")
  checks["cards:searchMenu"]=wait("Array.from(document.querySelectorAll('a,button,div')).some(x=>x.children.length===0&&x.innerText==='Search for Spell'&&x.getClientRects().length)")
  ev("Array.from(document.querySelectorAll('a,button,div')).find(x=>x.children.length===0&&x.innerText==='Search for Spell'&&x.getClientRects().length)?.click()")
  checks["cards:spellSearch"]=wait("!!document.querySelector('.ve-ui-search__ipt-search')",20)
  if checks["cards:spellSearch"]:
   input_text(".ve-ui-search__ipt-search","Fire Bolt")
   checks["cards:result"]=wait("Array.from(document.querySelectorAll('.ve-ui-search__row')).some(x=>x.innerText.includes('Fire Bolt')&&x.innerText.includes('PHB')&&x.innerText.includes('24'))",15)
   ev("Array.from(document.querySelectorAll('.ve-ui-search__row')).find(x=>x.innerText.includes('Fire Bolt')&&x.innerText.includes('PHB')&&x.innerText.includes('24'))?.click()")
  checks["cards:added"]=wait("!!document.querySelector('#wrp_main button[title^=\"Copy JSON\"]') && document.querySelector('#wrp_main').innerText.includes('Fire Bolt')",15)
  if checks["cards:added"]:
   dl=Path(profile)/"downloads";dl.mkdir()
   call("Browser.setDownloadBehavior",{"behavior":"allow","downloadPath":str(dl)})
   ev("Array.from(document.querySelectorAll('#wrp_main button')).find(b=>b.innerText.includes('Export JSON'))?.click()")
   for _ in range(70):
    fs=list(dl.glob("*.json"))
    if fs:break
    time.sleep(.15)
   checks["cards:export"]=bool(fs)
   if fs:
    x=json.loads(fs[0].read_text(encoding="utf-8-sig"))
    checks["cards:exportIdentity"]=len(x)==1 and "Fire Bolt" in x[0]["title"] and x[0]["icon"]=="crossed-swords" and isinstance(x[0]["contents"],list)
   time.sleep(1)
   call("Page.reload",{"ignoreCache":True})
   checks["cards:reload"]=wait("document.querySelector('#wrp_main')?.innerText.includes('Fire Bolt') && !!document.querySelector('#wrp_main button[title^=\"Copy JSON\"]')",20)
  detail["cardVisibleText"]=ev("document.body.innerText.slice(-1500)")
'''
s=s[:a]+new+s[b:]
import os
if os.environ.get("FIVER_QA_EDITION")=="5E_2014":
 s=s.replace("&&x.innerText.includes('24')","&&x.innerText.includes('14 p')")
 s=s.replace('P/"qa-shared-glossary.json"','P/"qa-native-cards-2014.json"')
else:
 s=s.replace('P/"qa-shared-glossary.json"','P/"qa-native-cards.json"')
# Capture CSP failures too; no network resource should be blocked by the offline UI.
s=s.replace('if m.get("method")=="Network.responseReceived"', 'if m.get("method")=="Network.loadingFailed" and m["params"].get("blockedReason"):bad.append("blocked:"+m["params"]["blockedReason"])\n    if m.get("method")=="Network.responseReceived"')
exec(compile(s,str(R/"qa_shared_glossary.py"),"exec"),{"__file__":str(R/"qa_shared_glossary.py"),"__name__":"__main__"})
