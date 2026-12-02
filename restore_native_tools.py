"""Restore native pages using minimal local-only compatibility changes."""
from pathlib import Path
R=Path(__file__).resolve().parent
C=R/"private-data/native-candidates/5R_2024"
p=C/"js/tablepage.js";s=p.read_text(encoding="utf8")
old='\tasync _pOnLoad_pInitPrimaryLists () { /* No-op */ }'
new='\tasync _pOnLoad_pBookView () { /* These grouped roll-table pages have no book-view button or sublist manager. */ }\n'+old
if new not in s:
 assert s.count(old)==1
 p.write_text(s.replace(old,new,1),encoding="utf8",newline="\n")
# Keep the upstream navigation; add direct entry points for the main DM tools.
p=C/"index.html";s=p.read_text(encoding="utf8")
if 'id="five-r-native-tools"' not in s:
 import re
 bar='<nav id="five-r-native-tools" aria-label="原版工具" style="display:flex;flex-wrap:wrap;gap:12px;padding:12px 16px;border-bottom:1px solid #888">'
 for href,label in [("classes.html","職業"),("bestiary.html","怪物圖鑑與遭遇建構"),("tables.html","擲骰表"),("encountergen.html","遭遇生成器"),("lootgen.html","戰利品生成器"),("dmscreen.html","DM 帷幕"),("statgen.html","屬性生成器"),("maps.html","地圖"),("managebrew.html","本機自訂資料")]:
  bar+=f'<a href="{href}">{label}</a>'
 bar+='</nav>'
 assert re.search(r'<body\b[^>]*>',s)
 s=re.sub(r'<body\b[^>]*>',lambda m:m[0]+bar,s,count=1)
 p.write_text(s,encoding="utf8",newline="\n")
print("Native roll-table initialization fixed, local original tool shortcuts enabled.")
