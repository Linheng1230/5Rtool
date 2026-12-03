"""Browser acceptance for the whole new public native batch, no local source selection."""
from pathlib import Path
import sys
R=Path(__file__).resolve().parent
s=(R/"qa_release.py").read_text(encoding="utf8")
s=s.replace('OUT=ROOT/"release"','OUT=ROOT/"private-data/public-native-batch"')
a=s.index('   call("Page.navigate",{"url":base})')
b=s.index('   result["errors"]=errors',a)
new=r'''
   def nav(path):
    call("Page.navigate",{"url":base+path})
    return wait("document.readyState==='complete'&&location.href.startsWith("+json.dumps(base+path.split("#")[0])+")")
   def ready(key,expr,t=12):
    checks[key]=wait(expr,t)
    if not checks[key]:
     result.setdefault("diagnostics",{})[key]=ev("({url:location.href,text:document.body?.innerText.slice(0,1200),rows:document.querySelectorAll('#listcontainer a').length})")
     print("FAIL",key,flush=True)
   nav("")
   ready("home:direct","!!document.querySelector('a[href=\"bestiary.html\"]') && !!document.querySelector('a[href=\"classes.html\"]') && !!document.querySelector('a[href=\"books.html\"]') && !document.querySelector('#native-installation')")
   for page in ("bestiary","classes","books","actions","conditionsdiseases","variantrules","tables","languages"):
    checks[page+":route"]=nav(page+".html")
    ready(page+":noindex","document.querySelector('meta[name=robots]')?.content.includes('noindex')")
    if page=="books":
     ready("books:list","Array.from(document.querySelectorAll('a')).some(a=>a.getAttribute('href')?.toLowerCase()==='book.html#srd52')")
    elif page=="classes":
     ready("classes:list","Array.from(document.querySelectorAll('#listcontainer a,.cls-lst__row a,.ve-lst__row-inner')).some(a=>a.textContent.includes('Fighter'))",18)
    else:
     ready(page+":list","document.querySelectorAll('#listcontainer a,.ve-lst__row-inner').length>0",18)
   nav("book.html#srd52,1")
   ready("book:reader","document.querySelector('#pagecontent')?.innerText.includes('Playing the Game')",20)
   nav("book.html#srd52,3")
   ready("book:chapter","document.querySelector('#pagecontent')?.innerText.includes('Fighter')",20)
   nav("classes.html#fighter_srd52")
   ready("fighter:feature","document.body.innerText.includes('Second Wind')",20)
   nav("bestiary.html#aboleth_srd52")
   ready("monster:stats","document.querySelector('#pagecontent')?.innerText.includes('Aboleth')&&document.querySelector('#pagecontent')?.innerText.includes('150')",20)
   ready("monster:count","document.querySelectorAll('#listcontainer a.ve-lst__row-inner').length===330")
   ev("Array.from(document.querySelectorAll('button')).find(b=>b.textContent.trim()==='Encounter Builder')?.click()")
   ready("encounter:open","location.hash.includes('encounterbuilder:true')")
   ev("Array.from(document.querySelectorAll('#listcontainer a.ve-lst__row-inner')).find(a=>a.getAttribute('href').includes('aboleth_srd52'))?.querySelector('button.ve-btn-success')?.click()")
   ready("encounter:added","Array.from(document.querySelectorAll('#sublistcontainer .ve-lst__row, #sublist .ve-lst__row')).some(x=>x.textContent.includes('Aboleth'))",10)
   result["encounterState"]=ev("document.body.innerText.slice(-2200)")
   for i in range(16):
    nav("book.html#srd52,"+str(i))
    ready("book:chapter:"+str(i),"document.querySelector('#pagecontent')?.innerText.length>100",10)
   for name in ("barbarian","bard","cleric","druid","fighter","monk","paladin","ranger","rogue","sorcerer","warlock","wizard"):
    nav("classes.html#"+name+"_srd52")
    ready("class:"+name,"Array.from(document.querySelectorAll('.cls-main__linked-titles,.cls-main__h-name')).length>0 && document.body.innerText.toLowerCase().includes("+json.dumps(name)+")",10)
   nav("actions.html#attack_srd52")
   ready("action:detail","document.querySelector('#pagecontent')?.innerText.includes('Attack')")
   nav("conditionsdiseases.html#blinded_srd52")
   ready("condition:detail","document.querySelector('#pagecontent')?.innerText.includes('Blinded')")
   nav("variantrules.html#ability%20check_srd52")
   ready("rules:detail","document.querySelector('#pagecontent')?.innerText.includes('Ability Check')")
   nav("spells.html#fire%20bolt_xphb")
   ready("legacy:spell","document.querySelector('#pagecontent')?.innerText.includes('1d10')&&document.querySelectorAll('#listcontainer a').length===339")
   print("BATCH CHECKS",sum(checks.values()),len(checks),flush=True)
'''
s=s[:a]+new+s[b:]
s=s.replace('"qa-live-release.json" if len(sys.argv)>1 else "qa-local-release.json"','"private-data/qa-public-native-batch-live.json" if len(sys.argv)>1 else "private-data/qa-public-native-batch-local.json"')
exec(compile(s,str(R/"qa_release.py"),"exec"),{"__file__":str(R/"qa_release.py"),"__name__":"__main__"})
