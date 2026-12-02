from pathlib import Path
R=Path(__file__).resolve().parent
s=(R/"qa_shared_glossary.py").read_text(encoding="utf8")
a=s.index('  cases=[');b=s.index('  ws.close()',a)
new=r'''
  nav("classes.html#fighter_xphb")
  checks["class:original"]=wait("document.body.innerText.includes('Second Wind')",15)
  checks["class:context"]=wait("Array.from(document.querySelectorAll('.five-r-context-entry summary')).some(x=>x.textContent.includes('Second Wind'))",15)
  ev("Array.from(document.querySelectorAll('.five-r-context-reference')).find(x=>x.textContent.includes('Second Wind')||x.querySelector('.five-r-context-entry summary')?.textContent.includes('Second Wind'))?.querySelector('summary')?.click()")
  ev("Array.from(document.querySelectorAll('.five-r-context-entry summary')).find(x=>x.textContent.includes('Second Wind'))?.click()")
  checks["class:body"]=wait("Array.from(document.querySelectorAll('.five-r-context-entry[open]')).some(x=>x.textContent.includes('Second Wind') && /[\\u3400-\\u9fff]/.test(x.innerText) && x.innerText.length>40)")
  ev("Array.from(document.querySelectorAll('button')).find(x=>x.innerText.includes('Champion'))?.click()")
  checks["subclass:context"]=wait("Array.from(document.querySelectorAll('.five-r-context-entry summary')).some(x=>x.closest('.five-r-context-reference').getClientRects().length&&x.textContent.includes('Improved Critical'))",15)
  nav("classes.html#paladin_xphb")
  checks["class:paladin"]=wait("Array.from(document.querySelectorAll('.five-r-context-entry summary')).some(x=>x.textContent.includes('Lay on Hands'))",15)
  checks["class:noFighterLeak"]=ev("!Array.from(document.querySelectorAll('.five-r-context-entry summary')).some(x=>x.textContent.includes('Second Wind'))") is True
'''
s=s[:a]+new+s[b:]
s=s.replace('P/"qa-shared-glossary.json"','P/"qa-class-context.json"')
exec(compile(s,str(R/"qa_shared_glossary.py"),"exec"),{"__file__":str(R/"qa_shared_glossary.py"),"__name__":"__main__"})
