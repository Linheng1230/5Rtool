from pathlib import Path
import re, json
ROOT=Path(__file__).resolve().parent/"upstream-local"
labels={
"Home":"首頁","Rules":"規則","Books":"規則書","Player":"玩家","Dungeon Master":"地下城主","Adventures":"冒險","References":"資料百科","Utilities":"實用工具","Settings":"設定","Preload Data":"預載資料","Menu":"選單","Rules Glossary":"規則詞彙表","Tables":"擲骰表","View All/Homebrew":"全部／自訂內容","Quick Reference (5e/2014)":"規則速查（5E／2014）","Classes":"職業","Backgrounds":"背景","Feats":"專長","Species":"物種","Other Character Creation Options":"其他創角選項","Other Options & Features":"其他選項與特性","Stat Generator":"屬性產生器","Statgen":"屬性產生器","This Is Your Life":"人生經歷","Names":"姓名","DM Screen":"DM 帷幕","Cults & Supernatural Boons":"教派與超自然恩賜","Objects":"物體","Traps & Hazards":"陷阱與危害","CR Calculator (5e/2014)":"挑戰等級計算（5E／2014）","Encounter Generator":"遭遇生成器","Loot Generator":"戰利品生成器","Maps":"地圖","Actions":"動作","Bastions":"堡壘","Bestiary":"怪物圖鑑","Conditions & Diseases":"狀態與疾病","Conditions":"狀態","Decks":"牌組","Deities":"神祇","Items":"物品","Languages":"語言","Supernatural Gifts & Rewards":"超自然贈禮與獎勵","Psionics":"靈能","Spells":"法術","Vehicles":"載具","Recipes":"配方","Home Crafts":"家園製作","Search":"搜尋","Content Blocklist":"內容封鎖清單","Prerelease Content Manager":"預覽內容管理","Homebrew Manager":"自訂內容管理","Load All Partnered Content":"載入全部合作內容","Initiative Tracker Player View":"先攻追蹤器（玩家）","Renderer Demo":"呈現範例","Homebrew Builder":"自訂內容建立器","RPG Cards JSON Builder":"RPG 卡牌 JSON 建立器","Text Converter":"文字轉換器","Changelog":"更新紀錄","Page Help":"頁面說明","Privacy Policy":"隱私權政策","Preferences":"偏好設定","Save State to File":"將狀態儲存成檔案","Load State from File":"從檔案載入狀態","Add as App":"加入為應用程式","Help":"說明","Reset":"重設","Filter":"篩選","Name":"名稱","Level":"環階","Time":"施法時間","School":"學派","Range":"射程","Source":"來源","Concentration":"專注","Options<br>&amp; Features":"選項<br>與特性","Stat<br>Generator":"屬性<br>產生器","Rules<br>Glossary":"規則<br>詞彙表","Loot<br>Generator":"戰利品<br>生成器","CR<br>Calculator":"挑戰等級<br>計算器","Search by name on the left, click a name to display on the right.":"在左側搜尋名稱，點選後於右側查看詳細資訊。","Change method on the left, refer to method that appears on the right.":"在左側選擇方式，於右側查看結果。","A suite of tools for 5th Edition Dungeons &amp; Dragons players and Dungeon Masters.":"D&D 5R 玩家與 DM 的繁體中文規則工具。"}
robots='<meta name="robots" content="noindex, nofollow, noarchive">'
def write(path,text):
    path.write_text(text,encoding="utf-8",newline="\n")
def html(text):
    text=re.sub(r'<html lang="en">','<html lang="zh-Hant-TW">',text)
    if not re.search(r'<meta\s+name="robots"',text,re.I):
        text=text.replace('<meta charset="utf-8">','<meta charset="utf-8">\n\t'+robots,1)
    text=re.sub(r'(<title>)(.*?)(</title>)',lambda m:m[1]+labels.get(m[2].split(" - ")[0],m[2].split(" - ")[0]).replace("5etools","5Rtool")+(" - 5Rtool" if " - " in m[2] else "")+m[3],text)
    text=text.replace('content="5etools"','content="5Rtool"').replace('title="Search 5etools"','title="搜尋 5Rtool"')
    text=text.replace('5e<span>tools</span>','5R<span>tool</span>')
    for en,zh in labels.items():
        text=text.replace(">"+en+"<",">"+zh+"<")
    return text
def main():
    files=list(ROOT.glob("*.html"))
    for f in files:
        write(f,html(f.read_text(encoding="utf-8")))
    nav=ROOT/"js/navigation.js"
    text=nav.read_text(encoding="utf-8")
    # Only UI labels; do not change internal category keys, links or stored IDs.
    for en,zh in labels.items():
        text=re.sub(r'(\b(?:aText|html):\s*")'+re.escape(en)+r'(")',lambda m:m[1]+zh+m[2],text)
        text=re.sub(r'(static _CAT_[A-Z_]+ = ")'+re.escape(en)+r'(")',lambda m:m[1]+zh+m[2],text)
    text=text.replace('btnShowHide.innerHTML = "Menu"','btnShowHide.innerHTML = "選單"')
    write(nav,text)
    manifest=ROOT/"manifest.webmanifest"
    data=json.loads(manifest.read_text(encoding="utf-8"))
    data.update(name="5Rtool",short_name="5Rtool",default_locale="zh-TW",lang="zh-Hant-TW",description="D&D 5R 玩家與 DM 的繁體中文規則工具")
    write(manifest,json.dumps(data,ensure_ascii=False,indent=2)+"\n")
    assert all(robots in f.read_text(encoding="utf-8") for f in files)
    assert all('lang="zh-Hant-TW"' in f.read_text(encoding="utf-8") for f in files)
    assert "aText: \"法術\"" in text
    print(json.dumps({"html":len(files),"noindex":len(files),"nav_labels":"patched","manifest":"5Rtool","status":"LOCAL_ONLY"},ensure_ascii=False))

if __name__=="__main__":main()
