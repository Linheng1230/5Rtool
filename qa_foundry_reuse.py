"""Use the existing native browser harness, with targeted reference reuse checks."""
from pathlib import Path
R=Path(__file__).resolve().parent
s=(R/"qa_shared_glossary.py").read_text(encoding="utf8")
anchor='  ws.close()'
assert s.count(anchor)==1
new=r'''
  # Real new label, list filtering, and native detail headers.
  for page,file,kind,name,source in [("items","items-base.json","baseitem","War Pick","XPHB"),("items","items.json","item","Bullseye Lantern","XPHB"),("bestiary","bestiary/bestiary-xmm.json","monster","Goblin Warrior","XMM")]:
   r=rec(file,kind,name,source);zh=r["nameZh"];key="reuse:"+name
   h=quote(name.lower(),safe="!'()*~-._")+"_"+source.lower()
   nav(page+".html#"+h)
   wait("document.readyState==='complete' && !!document.querySelector('#lst__search') && document.querySelectorAll('a.ve-lst__row-inner').length>0",15)
   input_text("#lst__search","")
   expr="Array.from(document.querySelectorAll('a.ve-lst__row-inner')).some(a=>a.getAttribute('href')?.toLowerCase()==="+json.dumps("#"+h)+" && a.innerText.includes("+json.dumps(zh)+"))"
   checks[key+":label"]=wait(expr,15)
   checks[key+":detail"]=wait("document.querySelector('.ve-stats__h-name')?.innerText.includes("+json.dumps(zh)+")")
   input_text("#lst__search",zh)
   checks[key+":search"]=wait("("+expr+") && Array.from(document.querySelectorAll('a.ve-lst__row-inner')).filter(a=>a.getClientRects().length).length<30",15)
  # Candidate bodies are separate opt-in read-only references, not replacement rules.
  for page,file,kind,name,source in [("items","items.json","item","Bullseye Lantern","XPHB"),("items","items.json","item","Cloak of Protection","XDMG"),("feats","feats.json","feat","Alert","XPHB")]:
   r=rec(file,kind,name,source)
   assert r["foundryReferenceZh"]
   h=quote(name.lower(),safe="!'()*~-._")+"_"+source.lower()
   nav(page+".html#"+h)
   checks["reference:"+name+":closed"]=wait("!!document.querySelector('#pagecontent .five-r-foundry-reference:not([open])')",15)
   ev("document.querySelector('#pagecontent .five-r-foundry-reference summary')?.click()")
   checks["reference:"+name+":text"]=wait("document.querySelector('#pagecontent .five-r-foundry-reference[open]')?.innerText.includes("+json.dumps(r["foundryReferenceZh"].splitlines()[0][:25])+")")
   checks["reference:"+name+":original"]=ev("document.querySelector('#pagecontent')?.innerText.includes("+json.dumps(name)+") && !document.querySelector('#pagecontent .five-r-foundry-reference')?.innerText.includes('Foundry Note')") is True
  nav("index.html")
  wait("!!document.querySelector('input.omni__input')",8)
  input_text("input.omni__input",rec("bestiary/bestiary-xmm.json","monster","Goblin Warrior","XMM")["nameZh"])
  checks["reuse:globalMonster"]=wait("Array.from(document.querySelectorAll('a')).some(a=>a.href.includes('bestiary.html#goblin%20warrior_xmm')&&/[\\u3400-\\u9fff]/.test(a.innerText))",15)
'''
s=s.replace(anchor,new+anchor)
s=s.replace('P/"qa-shared-glossary.json"','P/"qa-foundry-reuse.json"')
exec(compile(s,str(R/"qa_shared_glossary.py"),"exec"),{"__file__":str(R/"qa_shared_glossary.py"),"__name__":"__main__"})
