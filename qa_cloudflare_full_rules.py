"""Test the rights-scoped full native rules site with real Chrome.
The explicit unavailable-art view is not an art, map, audio or PDF PASS.
"""
from pathlib import Path
import json,sys,subprocess,os,time,urllib.request,socket
R=Path(__file__).resolve().parent
P=R/"private-data"
OUT=Path(os.environ.get("QA_FULL_RULES_DIR",str(P/"cloudflare-full-rules-release")))
proc=None;log=None
live=len(sys.argv)>1
base=sys.argv[1].rstrip("/")+"/" if live else "http://127.0.0.1:17942/"
try:
 if not live:
  with socket.socket() as s:s.bind(("127.0.0.1",17942))
  log=(P/"wrangler-full-rules-qa.log").open("wb")
  proc=subprocess.Popen(["cmd.exe","/d","/c","npx.cmd","--offline","--yes","--package=wrangler@4.170.0","--","wrangler","pages","dev",str(OUT),"--ip","127.0.0.1","--port","17942"],cwd=R,stdout=log,stderr=subprocess.STDOUT,env=dict(os.environ,WRANGLER_SEND_METRICS="false"))
  for i in range(90):
   if proc.poll() is not None:raise RuntimeError("Wrangler exited")
   try:
    with urllib.request.urlopen(base+"release-info.json",timeout=3) as r:
     if r.status==200:break
   except OSError:time.sleep(.5)
  else:raise RuntimeError("Wrangler not ready")
 src=(R/"qa_release.py").read_text(encoding="utf8").replace('OUT=ROOT/"release"','OUT=ROOT/"private-data/cloudflare-full-rules-release"')
 a=src.index('   call("Page.navigate",{"url":base})');b=src.index('   result["errors"]=errors',a)
 n=r'''
   def nav(path,expr,t=20):
    call("Page.navigate",{"url":base+path})
    p="/"+path.split("#")[0].split("?")[0]
    choices=[p,p.removesuffix(".html")]
    return wait("location.origin==="+json.dumps(base.rstrip("/"))+" && "+json.dumps(choices)+".includes(location.pathname)&&document.readyState==='complete'&&("+expr+")",t)
   checks["home"]=nav("5rtools.html","!!document.querySelector('#reference-native-home') && !!document.querySelector('#publication-scope')")
   checks["icons"]=ev("Array.from(document.querySelectorAll('#reference-native-home .home__icn-page')).filter(x=>x.getClientRects().length).every(x=>getComputedStyle(x,'::before').content!=='none'&&getComputedStyle(x).fontFamily.includes('Font Awesome 6 Free'))") is True
   checks["books"]=nav("books.html","document.querySelectorAll('a[href^=\"book.html#\"]').length>=61")
   checks["adventures"]=nav("adventures.html","document.querySelectorAll('a[href^=\"adventure.html#\"]').length>=98")
   for code in ("xphb","xdmg","xmm","xge","tce","fraif","frhof","efa"):
    checks["book:"+code]=nav("book.html#"+code+",0","document.querySelector('#pagecontent')?.innerText.length>100")
   checks["spell391"]=nav("spells.html#fire%20bolt_xphb","document.querySelector('#pagecontent')?.innerText.includes('1d10') && Array.from(document.querySelectorAll('#listcontainer a')).filter(a=>a.getAttribute('href')?.toLowerCase().endsWith('_xphb')).length===391",25)
   checks['trueStrike']=nav('spells.html#true%20strike_xphb','document.body.innerText.includes("克敵機先")',25)
   checks['thunderwave']=nav('spells.html#thunderwave_xphb','document.body.innerText.includes("起點位於立方體其中一面")',25)
   checks["loot"]=nav("lootgen.html","Array.from(document.querySelectorAll('button')).some(b=>b.innerText==='擲骰產生戰利品')")
   checks["classes"]=nav("classes.html","document.body.innerText.includes('Fighter') && document.body.innerText.includes('Wizard')")
   checks["monster"]=nav("bestiary.html#aboleth_xmm","document.querySelector('#pagecontent')?.innerText.includes('Aboleth')")
   checks["harpyZh"]=nav("bestiary.html#harpy_xmm","document.querySelector('#pagecontent')?.innerText.includes('繁中速查（SRD 5.2.1）｜誘惑之歌')",25)
   checks["rustMonsterZh"]=nav("bestiary.html#rust%20monster_xmm","['觸鬚','摧毀金屬','反射觸鬚'].every(x=>document.querySelector('#pagecontent')?.innerText.includes('繁中速查（SRD 5.2.1）｜'+x))",25)
   checks["mummyZh"]=nav("bestiary.html#mummy_xmm","document.querySelector('#pagecontent')?.innerText.includes('繁中速查（SRD 5.2.1）｜腐朽之拳')",25)
   checks['wolfZh']=nav('bestiary.html#wolf_xmm',"['集群戰術', '啃咬'].every(x=>document.querySelector('#pagecontent')?.innerText.includes('繁中速查（SRD 5.2.1）｜'+x))",25)
   checks['goblinWarriorZh']=nav('bestiary.html#goblin%20warrior_xmm',"['彎刀', '短弓', '靈活退避'].every(x=>document.querySelector('#pagecontent')?.innerText.includes('繁中速查（SRD 5.2.1）｜'+x))",25)
   checks['goblinBossZh']=nav('bestiary.html#goblin%20boss_xmm',"['多重攻擊', '轉移攻擊'].every(x=>document.querySelector('#pagecontent')?.innerText.includes('繁中速查（SRD 5.2.1）｜'+x))",25)
   checks['hobgoblinWarriorZh']=nav('bestiary.html#hobgoblin%20warrior_xmm',"['集群戰術', '長劍', '長弓'].every(x=>document.querySelector('#pagecontent')?.innerText.includes('繁中速查（SRD 5.2.1）｜'+x))",25)
   checks['hobgoblinCaptainZh']=nav('bestiary.html#hobgoblin%20captain_xmm',"['領導光環'].every(x=>document.querySelector('#pagecontent')?.innerText.includes('繁中速查（SRD 5.2.1）｜'+x))",25)
   checks['bugbearWarriorZh']=nav('bestiary.html#bugbear%20warrior_xmm',"['挾持', '抓捕', '輕錘'].every(x=>document.querySelector('#pagecontent')?.innerText.includes('繁中速查（SRD 5.2.1）｜'+x))",25)
   checks['zombieZh']=nav('bestiary.html#zombie_xmm',"['不死堅韌'].every(x=>document.querySelector('#pagecontent')?.innerText.includes('繁中速查（SRD 5.2.1）｜'+x))",25)
   checks['BanditZh']=nav('bestiary.html#bandit_xmm','["彎刀", "輕弩"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['Bandit CaptainZh']=nav('bestiary.html#bandit%20captain_xmm','["多重攻擊", "彎刀", "手槍", "格擋"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['CultistZh']=nav('bestiary.html#cultist_xmm','["祭儀鐮刀"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['Cultist FanaticZh']=nav('bestiary.html#cultist%20fanatic_xmm','["契約之刃", "施法", "靈體武器（每日2次）"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['GhostZh']=nav('bestiary.html#ghost_xmm','["以太視覺", "無形移動", "多重攻擊", "枯萎之觸", "恐怖面容", "附身（重充6）", "以太化"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['GhoulZh']=nav('bestiary.html#ghoul_xmm','["多重攻擊", "啃咬", "爪擊"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['SkeletonZh']=nav('bestiary.html#skeleton_xmm','["短劍", "短弓"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['SpecterZh']=nav('bestiary.html#specter_xmm','["日光敏感", "生命汲取"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['WorgZh']=nav('bestiary.html#worg_xmm','["啃咬"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['Animated ArmorZh']=nav('bestiary.html#animated%20armor_xmm','["多重攻擊", "猛擊"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['AnkhegZh']=nav('bestiary.html#ankheg_xmm','["掘隧道", "啃咬", "酸液噴射（重充6）"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['Azer SentinelZh']=nav('bestiary.html#azer%20sentinel_xmm','["火焰光環", "照明", "燃燒之錘"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['DarkmantleZh']=nav('bestiary.html#darkmantle_xmm','["壓碎", "黑暗光環（每日1次）"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['Gelatinous CubeZh']=nav('bestiary.html#gelatinous%20cube_xmm','["凝膠方塊", "透明", "偽足", "吞噬"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['Gray OozeZh']=nav('bestiary.html#gray%20ooze_xmm','["無定形", "腐蝕形態", "偽足"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['MimicZh']=nav('bestiary.html#mimic_xmm','["黏著（僅物品形態）", "啃咬", "偽足", "變形"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['Ochre JellyZh']=nav('bestiary.html#ochre%20jelly_xmm','["無定形", "蛛行", "偽足", "分裂"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['Black BearZh']=nav('bestiary.html#black%20bear_xmm','["多重攻擊", "撕裂"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['Brown BearZh']=nav('bestiary.html#brown%20bear_xmm','["多重攻擊", "啃咬", "爪擊"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['Constrictor SnakeZh']=nav('bestiary.html#constrictor%20snake_xmm','["啃咬", "纏繞"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['Dire WolfZh']=nav('bestiary.html#dire%20wolf_xmm','["集群戰術", "啃咬"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['Giant FrogZh']=nav('bestiary.html#giant%20frog_xmm','["兩棲", "立定跳躍", "啃咬", "吞嚥"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['Giant OctopusZh']=nav('bestiary.html#giant%20octopus_xmm','["水中呼吸", "觸手", "墨汁雲（每日1次）"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['Giant SpiderZh']=nav('bestiary.html#giant%20spider_xmm','["蛛行", "蛛網行者", "啃咬", "蛛網（重充5–6）"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['Giant ToadZh']=nav('bestiary.html#giant%20toad_xmm','["兩棲", "立定跳躍", "啃咬", "吞嚥"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['Giant Venomous SnakeZh']=nav('bestiary.html#giant%20venomous%20snake_xmm','["啃咬"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['LionZh']=nav('bestiary.html#lion_xmm','["集群戰術", "助跑跳躍", "多重攻擊", "撕裂", "咆哮"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['PantherZh']=nav('bestiary.html#panther_xmm','["撕裂", "靈活退避"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['WarhorseZh']=nav('bestiary.html#warhorse_xmm','["馬蹄"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks["acidTerminology"]=nav("bestiary.html#ankheg_xmm","document.querySelector('#pagecontent')?.innerText.includes('酸蝕傷害') && !document.querySelector('#pagecontent')?.innerText.includes('強酸傷害')",25)
   checks['BerserkerZh']=nav('bestiary.html#berserker_xmm','["重傷狂怒", "巨斧"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['Bugbear StalkerZh']=nav('bestiary.html#bugbear%20stalker_xmm','["挾持", "多重攻擊", "標槍", "晨星錘", "快速擒抱"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['Goblin MinionZh']=nav('bestiary.html#goblin%20minion_xmm','["匕首", "靈活退避"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['GuardZh']=nav('bestiary.html#guard_xmm','["長矛"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['Guard CaptainZh']=nav('bestiary.html#guard%20captain_xmm','["多重攻擊", "標槍", "長劍"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['ScoutZh']=nav('bestiary.html#scout_xmm','["多重攻擊", "短劍", "長弓"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['SpyZh']=nav('bestiary.html#spy_xmm','["短劍", "手弩", "靈巧動作"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['KnightZh']=nav('bestiary.html#knight_xmm','["多重攻擊", "巨劍", "重弩", "格擋"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['OgreZh']=nav('bestiary.html#ogre_xmm','["巨棒", "標槍"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['Gnoll WarriorZh']=nav('bestiary.html#gnoll%20warrior_xmm','["撕裂", "骨弓", "暴走（每日1次）"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['DretchZh']=nav('bestiary.html#dretch_xmm','["撕裂", "惡臭雲（每日1次）"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['Magma MephitZh']=nav('bestiary.html#magma%20mephit_xmm','["死亡爆裂", "爪擊", "火焰吐息（重充6）"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['GhastZh']=nav('bestiary.html#ghast_xmm','["惡臭", "啃咬", "爪擊"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['ImpZh']=nav('bestiary.html#imp_xmm','["魔法抗性", "螫刺", "變形", "隱形術"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['QuasitZh']=nav('bestiary.html#quasit_xmm','["魔法抗性", "撕裂", "驚嚇（每日1次）", "變形", "隱形術"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['Ice MephitZh']=nav('bestiary.html#ice%20mephit_xmm','["死亡爆裂", "爪擊", "寒霜吐息（重充6）", "雲霧術（每日1次）"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['Dust MephitZh']=nav('bestiary.html#dust%20mephit_xmm','["死亡爆裂", "爪擊", "致盲吐息（重充6）", "睡眠術（每日1次）"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['Steam MephitZh']=nav('bestiary.html#steam%20mephit_xmm','["模糊形態", "死亡爆裂", "爪擊", "蒸汽吐息（重充6）"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['GargoyleZh']=nav('bestiary.html#gargoyle_xmm','["飛越", "多重攻擊", "爪擊"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['GrickZh']=nav('bestiary.html#grick_xmm','["多重攻擊", "喙擊", "觸手"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['WraithZh']=nav('bestiary.html#wraith_xmm','["無形移動", "日光敏感", "生命汲取", "創造惡靈"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['BasiliskZh']=nav('bestiary.html#basilisk_xmm','["啃咬", "石化凝視（重充4–6）"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['Earth ElementalZh']=nav('bestiary.html#earth%20elemental_xmm','["穿土", "攻城怪物", "多重攻擊", "猛擊", "投石"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['Fire ElementalZh']=nav('bestiary.html#fire%20elemental_xmm','["火焰光環", "火焰形態", "照明", "畏水", "多重攻擊", "灼燒"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['Minotaur of BaphometZh']=nav('bestiary.html#minotaur%20of%20baphomet_xmm','["深淵長柄刀", "角撞（重充5–6）"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['Minotaur SkeletonZh']=nav('bestiary.html#minotaur%20skeleton_xmm','["角撞", "猛擊"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['Ogre ZombieZh']=nav('bestiary.html#ogre%20zombie_xmm','["不死堅韌", "猛擊"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['OwlbearZh']=nav('bestiary.html#owlbear_xmm','["多重攻擊", "撕裂"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['TrollZh']=nav('bestiary.html#troll_xmm','["駭人斷肢（每日4次）", "再生", "多重攻擊", "撕裂", "衝鋒"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['WerewolfZh']=nav('bestiary.html#werewolf_xmm','["集群戰術", "多重攻擊", "啃咬（僅狼形或混合形態）", "抓擊", "長弓（僅類人或混合形態）", "變形"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['Winter WolfZh']=nav('bestiary.html#winter%20wolf_xmm','["集群戰術", "啃咬", "寒冷吐息（重充5–6）"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['Blink DogZh']=nav('bestiary.html#blink%20dog_xmm','["咬擊", "傳送（充能4–6）"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['CockatriceZh']=nav('bestiary.html#cockatrice_xmm','["石化咬擊"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['DruidZh']=nav('bestiary.html#druid_xmm','["多重攻擊", "藤杖", "翠光", "施法"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['DryadZh']=nav('bestiary.html#dryad_xmm','["魔法抗性", "與野獸及植物交談", "多重攻擊", "藤鞭", "棘刺", "樹間穿行", "施法"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['EttercapZh']=nav('bestiary.html#ettercap_xmm','["蛛行", "蛛網行者", "多重攻擊", "咬擊", "爪擊", "蛛絲（充能5–6）", "收絲"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['Green HagZh']=nav('bestiary.html#green%20hag_xmm','["兩棲", "模仿", "多重攻擊", "爪擊", "鬼婆集會魔法", "施法"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['GriffonZh']=nav('bestiary.html#griffon_xmm','["多重攻擊", "撕裂"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['Hell HoundZh']=nav('bestiary.html#hell%20hound_xmm','["集群戰術", "多重攻擊", "咬擊", "烈焰吐息（充能5–6）"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['Kobold WarriorZh']=nav('bestiary.html#kobold%20warrior_xmm','["集群戰術", "日照敏感", "匕首"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['MageZh']=nav('bestiary.html#mage_xmm','["多重攻擊", "奧術爆發", "施法", "迷蹤步（每天3次）", "防護魔法（每天共3次）"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['Phase SpiderZh']=nav('bestiary.html#phase%20spider_xmm','["靈界視覺", "蛛行", "蛛網行者", "多重攻擊", "咬擊", "靈界穿行"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['PriestZh']=nav('bestiary.html#priest_xmm','["多重攻擊", "硬頭錘", "光焰", "施法", "神聖支援（每天共3次）"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['Priest AcolyteZh']=nav('bestiary.html#priest%20acolyte_xmm','["硬頭錘", "光焰", "施法", "神聖支援（每天共1次）"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['SatyrZh']=nav('bestiary.html#satyr_xmm','["魔法抗性", "蹄擊", "嘲弄"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['Sea HagZh']=nav('bestiary.html#sea%20hag_xmm','["兩棲", "駭人外貌", "爪擊", "死亡凝視（充能5–6）", "鬼婆集會魔法", "幻象外貌"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['ShadowZh']=nav('bestiary.html#shadow_xmm','["無定形", "日光弱點", "吸取爪擊", "暗影潛行"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['Shrieker FungusZh']=nav('bestiary.html#shrieker%20fungus_xmm','["尖叫"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['Violet FungusZh']=nav('bestiary.html#violet%20fungus_xmm','["多重攻擊", "腐敗觸碰"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['SpriteZh']=nav('bestiary.html#sprite_xmm','["針劍", "魅惑弓", "窺心", "隱形"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['Warrior InfantryZh']=nav('bestiary.html#warrior%20infantry_xmm','["集群戰術", "長矛"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['Warrior VeteranZh']=nav('bestiary.html#warrior%20veteran_xmm','["多重攻擊", "巨劍", "重弩", "格擋"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks['WightZh']=nav('bestiary.html#wight_xmm','["日照敏感", "多重攻擊", "暗蝕劍", "暗蝕弓", "吸取生命"].every(x=>document.querySelector(\'#pagecontent\')?.innerText.includes(\'繁中速查（SRD 5.2.1）｜\'+x))',25)
   checks["placeholder"]=ev("new Promise(ok=>{const i=new Image;i.onload=()=>ok(i.naturalWidth>0);i.onerror=()=>ok(false);i.src='img/covers/XPHB.webp'})") is True
   checks["allRuleLinks"]=ev("fetch('rule-links.json').then(r=>r.json()).then(m=>Object.keys(m.entries).length===391)") is True
   call("Page.navigate",{"url":base+"rules-link.html?edition=2024&kind=spell&id=fire-bolt"})
   checks["nativeResolver"]=wait("location.hash.toLowerCase()==='#fire%20bolt_xphb' && document.querySelector('#pagecontent')?.innerText.includes('1d10')",20)
   checks["sharedContract"]=ev("fetch('shared-rules/manifest.json').then(r=>r.json()).then(async m=>{const c=await (await import('./shared-rules/client.mjs')).loadSpellContract(new URL('shared-rules/',location.href),m.revision);return c.get('fire-bolt')?.source==='XPHB'})") is True
   checks["mediaHold"]=nav("asset-unavailable.html","document.body.innerText.includes('素材尚未發布')")
   result["assetScope"]="Original artwork, maps, PDF, audio and third-party reference overlays held; not tested as available."
'''
 src=src[:a]+n+src[b:]
 target="private-data/qa-cloudflare-full-rules-"+("live" if live else "local")+".json"
 src=src.replace('"qa-live-release.json" if len(sys.argv)>1 else "qa-local-release.json"',repr(target))
 sys.argv=[str(R/"qa_release.py"),base]
 exec(compile(src,str(R/"qa_release.py"),"exec"),{"__file__":str(R/"qa_release.py"),"__name__":"__main__"})
finally:
 if proc and proc.poll() is None:
  subprocess.run(["taskkill","/PID",str(proc.pid),"/T","/F"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);proc.wait(timeout=10)
 if log:log.close()
