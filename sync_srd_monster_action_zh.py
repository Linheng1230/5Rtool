"""Public 5R SRD ability quick-reference notes; no private references consulted.

Derived from System Reference Document 5.2.1 by Wizards of the Coast LLC, CC BY 4.0,
https://www.dndbeyond.com/srd
https://creativecommons.org/licenses/by/4.0/
Additional source pages 286–287, 295, 301, 307–308, 317, 343. Additional source pages 263, 271, 281, 289–290, 296, 302, 307, 312, 322, 329. Source pages 259, 261–262, 272, 278–279, 287–288, 290, 293, 297, 299, 309, 312, 320–321, 326–327, 342–343, 345–347, 351–352, 354, 357–358, 364:
https://media.dndbeyond.com/compendium-images/srd/5.2/SRD_CC_v5.2.1.pdf
Chinese summaries are original adaptations; original action name, English entries,
roll tags, numeric fields and source identities are retained.
"""
import hashlib
import json

NOTES = {
    ("Harpy","action","Luring Song"):(
        "cb4f48119240f1e4718e70cc7f31730876bb17a8ed6a464be0f20630a19a0f21",
        "誘惑之歌：歌聲持續至專注結束。開始時，鳥妖周圍300呎光環範圍內的每個類人生物與巨人進行感知豁免 DC11。失敗者陷入魅惑及失能，忽略其他鳥妖的歌聲；若距離超過5呎，須在自己回合沿最直接路線靠近，直到進入5呎內。不迴避藉機攻擊；進入會受傷的地形之前、受到鳥妖以外來源的傷害時，以及每次自己回合結束時，重新豁免。成功後解除魅惑，且24小時內免疫這隻鳥妖的歌聲。"
    ),
    ("Mummy","action","Rotting Fist"):(
        "04bb908845dcacafda4d5c0c72df80a98ae217558d80fb4a3b233607bbac8c72",
        "腐朽之拳：近戰攻擊+5，觸及5呎；命中造成1d10+3（平均8）鈍擊及3d6（平均10）暗蝕傷害。命中生物後，該生物受到詛咒：無法恢復生命值，長休不會恢復其生命值上限，每經過24小時上限降低3d6（平均10）。若這次攻擊使目標生命值降至0，目標死亡並化為灰燼。"
    ),
    ("Rust Monster","action","Antennae"):(
        "3b6815a55e7dd1bf48d9f4bb55db25403ac4d753042d4175d55b6d805bda4bd8",
        "觸鬚：選擇5呎內生物穿戴或攜帶的非魔法金屬護甲或武器，持有者進行敏捷豁免 DC11。失敗時護甲提供的AC降低1，或武器的攻擊檢定承受−1減值（不是傷害減值）。護甲AC降至10、武器減值達−5時即被摧毀；施展修補術（Mending）可消除尚未摧毀物品的減值。"
    ),
    ("Rust Monster","action","Destroy Metal"):(
        "24bec72e7e92ccec75b46e530eb33b61660e5eabb3c986eb60b66dda4672ea4f",
        "摧毀金屬：碰觸5呎內未被穿戴或攜帶的非魔法金屬物件，摧毀其每邊長1呎的立方體部分。"
    ),
    ("Rust Monster","reaction","Reflexive Antennae"):(
        "75dbdf9b11207310f3416fae0b9318687a71977c24140b00def9a8524d9a797d",
        "反射觸鬚：當攻擊檢定命中鏽蝕怪時，牠可用此反應再使用一次觸鬚能力；仍依觸鬚能力的目標與敏捷豁免限制處理。"
    ),
    ("Wolf", "trait", "Pack Tactics"):(
        "8c59c3ca8859a20b8fbabda9c7cbaec5cadcaee251852ecca59789aaf0bc986a",
        "集群戰術：若至少一名狼的盟友位於目標5呎內，而且該盟友未陷入失能，狼對這名目標的攻擊檢定具有優勢。"
    ),
    ("Wolf", "action", "Bite"):(
        "f79356d19b8b99fda5fd3e8bcc3828358e6d06a51c5acb617e03c1694abc7511",
        "啃咬：近戰攻擊+4，觸及5呎；命中造成1d6+2（平均5）穿刺傷害。若目標為中型或更小的生物，直接陷入倒地，不需再進行豁免。"
    ),
    ("Goblin Warrior", "action", "Scimitar"):(
        "0e1f2482e91f21dd05d309b2a51e21fec17286cdfa4a0e6e2e015eba4dfaf689",
        "彎刀：近戰攻擊+4，觸及5呎；命中造成1d6+2（平均5）揮砍傷害。若本次攻擊檢定具有優勢，額外造成1d4（平均2）揮砍傷害。"
    ),
    ("Goblin Warrior", "action", "Shortbow"):(
        "ba4946807203e7cf8314bdca60d7a8ad88cc9d6ae7c16ae0d91a86a3ad7e6512",
        "短弓：遠程攻擊+4，射程80/320呎；命中造成1d6+2（平均5）穿刺傷害。若本次攻擊檢定具有優勢，額外造成1d4（平均2）穿刺傷害。"
    ),
    ("Goblin Warrior", "bonus", "Nimble Escape"):(
        "00bf2d03e41de493096f704803e1508d002630fab507b5479f849229ff94945c",
        "靈活退避：以附贈動作執行撤離或躲藏動作，仍須符合該動作的條件。"
    ),
    ("Goblin Boss", "action", "Multiattack"):(
        "02cf8f9b8251e7ca3a1cdc9e1783b13d35345e01f68f32573ae6ae618dfe640f",
        "多重攻擊：一個動作共攻擊兩次，彎刀與短弓可任意搭配；總計兩次，不是每種武器各兩次。"
    ),
    ("Goblin Boss", "reaction", "Redirect Attack"):(
        "6729991c55d19c741835c6d185e86c7eebbb98ae0d69939488fbf9661163fac5",
        "轉移攻擊：當可見生物對地精頭目進行攻擊檢定時，牠可選擇自身5呎內一名小型或中型盟友。雙方互換位置，該盟友改為本次攻擊目標。"
    ),
    ("Hobgoblin Warrior", "trait", "Pack Tactics"):(
        "882a6aee3f8c8b7cd8ab751fc67f7c10924b1dd6465e050620ede077eb879d3d",
        "集群戰術：若至少一名大地精的盟友位於目標5呎內，而且該盟友未陷入失能，大地精對該目標的攻擊檢定具有優勢。"
    ),
    ("Hobgoblin Warrior", "action", "Longsword"):(
        "9d29a7646a392365b033051f812b2a766deb4a3de0ef9ce2780277ab08f1af71",
        "長劍：近戰攻擊+3，觸及5呎；命中造成2d10+1（平均12）揮砍傷害。使用此怪物卡的傷害骰，而非玩家長劍的基本傷害骰。"
    ),
    ("Hobgoblin Warrior", "action", "Longbow"):(
        "60a27ff922e270ac1488def9112be0471d699d37535cb7158d9b87c7bd20dbb9",
        "長弓：遠程攻擊+3，射程150/600呎；命中造成1d8+1（平均5）穿刺傷害及3d4（平均7）毒素傷害。"
    ),
    ("Hobgoblin Captain", "trait", "Aura of Authority"):(
        "90fe53827fa9b3c3c9187400cc8e1587ea6566db201a7dbf6ed16884cd0003eb",
        "領導光環：只要大地精長官未陷入失能，在牠周圍10呎光環範圍內，牠自己及盟友的攻擊檢定和豁免檢定均具有優勢。"
    ),
    ("Bugbear Warrior", "trait", "Abduct"):(
        "9a8e85d7e29366bb2c63defd488d603c0ca071a3d94bf854eea3365c9ab9040a",
        "挾持：移動被此熊地精擒抱的生物時，不必額外消耗移動距離。"
    ),
    ("Bugbear Warrior", "action", "Grab"):(
        "9f1aed9745eae8db2b4987915daf801e424e37ede4b2faad91c71b51fca7c14d",
        "抓捕：近戰攻擊+4，觸及10呎；命中造成2d6+2（平均9）鈍擊傷害。若目標為中型或更小的生物，直接陷入擒抱；逃脫 DC12。"
    ),
    ("Bugbear Warrior", "action", "Light Hammer"):(
        "4640afc556a2380e8f42fad2ed228917613217292e49ff5d23144ff43e743d41",
        "輕錘：近戰或遠程攻擊+4，觸及10呎或射程20/60呎；命中造成3d4+2（平均9）鈍擊傷害。若目標正被此熊地精擒抱，該次攻擊檢定具有優勢。"
    ),
    ("Zombie", "trait", "Undead Fortitude"):(
        "b1137188667849787b697c988a55054463ec380b495d7119dc52349492db49a1",
        "不死堅韌：因傷害降至0生命值時，若不是光耀傷害或重擊，進行體質豁免（DC＝5＋本次所受傷害）；成功時生命值改為1。光耀傷害或重擊則不能觸發此能力。"
    ),
    ("Bandit", "action", "Scimitar"):(
        "3cae3bb781f473a8aec997d06dcf08cac0fee77619418bd2ca7852a661df1b9d",
        "彎刀：近戰攻擊+3，觸及5呎；命中造成1d6+1（平均4）揮砍傷害。"
    ),
    ("Bandit", "action", "Light Crossbow"):(
        "3f1dc03e18c766d97e01c0149dd745226d70a44bc503c1bda1d42462ae71785f",
        "輕弩：遠程攻擊+3，射程80/320呎；命中造成1d8+1（平均5）穿刺傷害。"
    ),
    ("Bandit Captain", "action", "Multiattack"):(
        "83c96c9ac54233f465c291a0cb50b78f22dc54a2df4d5e21d839909dc57872f0",
        "多重攻擊：以彎刀和手槍任意搭配，總共攻擊兩次。"
    ),
    ("Bandit Captain", "action", "Scimitar"):(
        "95918267d820b9008c0e888c1ac77d6fe5a5f46084ad674a83af3c9708e3a863",
        "彎刀：近戰攻擊+5，觸及5呎；命中造成1d6+3（平均6）揮砍傷害。"
    ),
    ("Bandit Captain", "action", "Pistol"):(
        "3b27b6028baed02a7012442a223438a9816ae29cda1b190e85f9f369a656697e",
        "手槍：遠程攻擊+5，射程30/90呎；命中造成1d10+3（平均8）穿刺傷害。"
    ),
    ("Bandit Captain", "reaction", "Parry"):(
        "4dd65c7e7c75eec4a1c15143479d3b5dc6e66510bfa895d423cdf7e10b69832a",
        "格擋：手持武器時被近戰攻擊檢定命中，可消耗反應使本次攻擊的AC提高2，可能使該攻擊未命中。"
    ),
    ("Cultist", "action", "Ritual Sickle"):(
        "8352bccf6c540cddd3cf49fe54cb6e2be943f700e6bc2776cb580a8d664c9ef7",
        "祭儀鐮刀：近戰攻擊+3，觸及5呎；命中造成1d4+1（平均3）揮砍傷害及1點暗蝕傷害。"
    ),
    ("Cultist Fanatic", "action", "Pact Blade"):(
        "4227dc6b24f096a6d0ad2fb94120e2268e4eb1cfe005a4d68cdacc48c978fb51",
        "契約之刃：近戰攻擊+4，觸及5呎；命中造成1d8+2（平均6）揮砍傷害及2d6（平均7）暗蝕傷害。"
    ),
    ("Cultist Fanatic", "spellcasting", "Spellcasting"):(
        "70d1326aadf0821aad054e496a50293b9c37650095fbd0327f28462a10b1b6f1",
        "施法：以感知施法，法術豁免 DC12、法術攻擊+4。不限次數：光亮術（Light）、奇術（Thaumaturgy）；每日2次：命令術（Command）；每日1次：定身類人（Hold Person）。"
    ),
    ("Cultist Fanatic", "spellcasting", "Spiritual Weapon (2/Day)"):(
        "5f0d8f4c845f0d4d70b051bc1acf284b9b16cde449e69cadb6566f92d22d06b5",
        "靈體武器（每日2次）：以附贈動作施展靈體武器（Spiritual Weapon），沿用施法能力的感知、法術豁免 DC12 及法術攻擊+4。"
    ),
    ("Ghost", "trait", "Ethereal Sight"):(
        "1702ef198f515124605257b4e91f350b87c2a56a077a8b64ab17d265129eb18b",
        "以太視覺：幽魂位於物質位面時，可以看見以太位面中60呎內的事物。"
    ),
    ("Ghost", "trait", "Incorporeal Movement"):(
        "922ec15458e6869053772f485f4bca2a2d743300b29a642310d59551f0d1f40d",
        "無形移動：幽魂可以穿過其他生物及物件，將其視為困難地形；若在物件內結束自己的回合，受到1d10（平均5）力場傷害。"
    ),
    ("Ghost", "action", "Multiattack"):(
        "53f47aef3b4edb3d9e82ed9c51a76172f8366aab9d95bef6e6de830efee3d1da",
        "多重攻擊：進行兩次枯萎之觸攻擊。"
    ),
    ("Ghost", "action", "Withering Touch"):(
        "ff704f9ddbb6de54d9048d20050127422e73c701c005630c232291647e2e9d9d",
        "枯萎之觸：近戰攻擊+5，觸及5呎；命中造成3d10+3（平均19）暗蝕傷害。"
    ),
    ("Ghost", "action", "Horrific Visage"):(
        "9f3ec79dac965e47eceba2551ba4c99ff8ccb02e6560dd98a0e039c040ae57ff",
        "恐怖面容：60呎錐形範圍內，每名能看見幽魂且非不死生物的目標進行感知豁免 DC13。失敗時承受2d6+3（平均10）心靈傷害，並陷入恐懼（Frightened）直到幽魂下回合開始；成功時24小時內免疫這隻幽魂的恐怖面容。"
    ),
    ("Ghost", "action", "Possession {@recharge}"):(
        "dbcf487a6dc1dde990aa55f60bb8d422bf620260aba58666e200b2ef07ef008a",
        "附身（重充6）：5呎內一名可見類人生物進行魅力豁免 DC13。失敗時幽魂消失，目標陷入失能並喪失身體控制權，但仍保有意識；幽魂控制身體，仍使用自身數據，僅替換為目標的移動速度與力量、敏捷、體質調整值。除專門指定不死生物的效果外，幽魂無法被指定為目標。持續到宿主生命值降至0，或幽魂以附贈動作離開；結束時幽魂出現在目標5呎內未被佔據的空間。豁免成功或附身結束後，24小時內免疫這隻幽魂的附身。"
    ),
    ("Ghost", "spellcasting", "Etherealness"):(
        "0a2f53af685cb96e0273fd71117242cba8e693223a802fdde50c5ca0aed83300",
        "以太化：施展以太化（Etherealness），不需要任何施法成分，以魅力施法。幽魂在邊界以太位面時，物質位面仍可看見牠，反之亦然；但彼此位於不同位面時互不影響。"
    ),
    ("Ghoul", "action", "Multiattack"):(
        "d66d12b3a2ee88e4eefa5d70172d55603baa00b82fb142564ed6145057ecf131",
        "多重攻擊：進行兩次啃咬攻擊，不是一次啃咬加一次爪擊。"
    ),
    ("Ghoul", "action", "Bite"):(
        "b1d4ee2828ac6e869f2420a02445a04e7c339d43a59062d17910fd894e45f7b1",
        "啃咬：近戰攻擊+4，觸及5呎；命中造成1d6+2（平均5）穿刺傷害及1d6（平均3）暗蝕傷害。"
    ),
    ("Ghoul", "action", "Claw"):(
        "14488daa83c89330111172bb1534a797cca7527efa7e465d7c4d6bcf8352b2b5",
        "爪擊：近戰攻擊+4，觸及5呎；命中造成1d4+2（平均4）揮砍傷害。目標若為不死生物或精靈以外的生物，須進行體質豁免 DC10；失敗時陷入麻痺直到其自己下回合結束。"
    ),
    ("Skeleton", "action", "Shortsword"):(
        "d9a9118e6022504ccd07d872abe2894a4d8a53943fbfd828c17a4241b0ca1ddd",
        "短劍：近戰攻擊+5，觸及5呎；命中造成1d6+3（平均6）穿刺傷害。"
    ),
    ("Skeleton", "action", "Shortbow"):(
        "ae3c5061cf3da6551b124ad986653082f2e05e60bf2c805e0a09d663843d5317",
        "短弓：遠程攻擊+5，射程80/320呎；命中造成1d6+3（平均6）穿刺傷害。"
    ),
    ("Specter", "trait", "Sunlight Sensitivity"):(
        "51e3d02461453e8a5ed70a4679278d533355307d26385b9d993d985a489cf418",
        "日光敏感：身處日光時，所有屬性檢定及攻擊檢定均具有劣勢。"
    ),
    ("Specter", "action", "Life Drain"):(
        "be22a1aee9ed1c4a5824a3edf901fb5394d7a3cbb46a1e1b77074bec879944d8",
        "生命汲取：近戰攻擊+4，觸及5呎；命中造成2d6（平均7）暗蝕傷害。若目標為生物，其生命值上限降低等同實際受到的傷害，不需另作豁免。"
    ),
    ("Worg", "action", "Bite"):(
        "988fc2d796da4e55d9f1bf59468ab417ef6e86606a87891cadf5f74e370d8832",
        "啃咬：近戰攻擊+5，觸及5呎；命中造成1d8+3（平均7）穿刺傷害。直到座狼下回合開始前，下一次對該目標的攻擊檢定具有優勢。只影響下一次攻擊，不是整輪所有攻擊。"
    ),
    ("Animated Armor", "action", "Multiattack"):(
        "226709a29d220ffad75db3887233c561ec484be28e5b726df0f41a6bce10d282",
        "多重攻擊：進行兩次猛擊攻擊。"
    ),
    ("Animated Armor", "action", "Slam"):(
        "f0d7539856b762b005dee6be860c6c77724d70af421b95c39b4efca609511fa8",
        "猛擊：近戰攻擊+4，觸及5呎；命中造成1d6+2（平均5）鈍擊傷害。"
    ),
    ("Ankheg", "trait", "Tunneler"):(
        "2e0747aac2f0af9e00e3c8ad456272085b42cfdd43133b75ad74e081f5e94a76",
        "掘隧道：可用一半掘穴速度穿過堅硬岩石，並在身後留下直徑10呎的隧道。"
    ),
    ("Ankheg", "action", "Bite"):(
        "9b278cca46a07d4c375ac0b9835154669c92ea2cc0018efc1cc4fa0bcaf1c3bb",
        "啃咬：近戰攻擊+5，觸及5呎；命中造成2d6+3（平均10）揮砍傷害及1d6（平均3）酸蝕傷害。若目標為大型或更小的生物，直接陷入擒抱（逃脫 DC13）。若目標已被這隻掘地蟲擒抱，該次攻擊檢定具有優勢。"
    ),
    ("Ankheg", "action", "Acid Spray {@recharge}"):(
        "0f2cf324be3288bfcee960e2be3141824385c3b73f620a9b6bc9fd9d7c60b07d",
        "酸液噴射（重充6）：30呎長、5呎寬的直線範圍內每名生物進行敏捷豁免 DC12；失敗受到4d6（平均14）酸蝕傷害，成功傷害減半。"
    ),
    ("Azer Sentinel", "trait", "Fire Aura"):(
        "b37dd9a9d86e2a5ed0fc1f053b5223206ede722f1fd0d565e33a479e7d9bdc3b",
        "火焰光環：火矮人哨兵每次自己回合結束時，若未陷入失能，其周圍5呎光環範圍內由牠選定的每名生物受到1d10（平均5）火焰傷害。不需豁免。"
    ),
    ("Azer Sentinel", "trait", "Illumination"):(
        "92b2e1bf7b3865e4afcc38aff6a9950459a4c610866fb089cf249464a69485bc",
        "照明：散發半徑10呎的明亮光照，向外再延伸10呎的微光光照。"
    ),
    ("Azer Sentinel", "action", "Burning Hammer"):(
        "6d99b3d9f9277c9aee5abdd342cfc2e4b97f9a11bad84b4fd2fd8701235b4e36",
        "燃燒之錘：近戰攻擊+5，觸及5呎；命中造成1d10+3（平均8）鈍擊傷害及1d6（平均3）火焰傷害。"
    ),
    ("Darkmantle", "action", "Crush"):(
        "4db61b2b86e038dc459335b36a72befc89f1ef2049f6f76849f40a6d60708b53",
        "壓碎：近戰攻擊+5，觸及5呎；命中造成1d6+3（平均6）鈍擊傷害並附著目標。若目標為中型或更小的生物，且本次攻擊具有優勢，暗幕魔獸會罩住目標，使其附著期間陷入目盲及窒息。附著期間牠只能攻擊該目標，且具有攻擊優勢；速度降至0且不受速度加值影響，跟隨目標移動。被附著者可用動作做力量（運動）檢定 DC13，成功卸下；暗幕魔獸也可在自己回合消耗5呎移動力主動脫離。"
    ),
    ("Darkmantle", "action", "Darkness Aura (1/Day)"):(
        "2e6a6ede442e32cfb06070ad75d79c4041b5b2b4567d20249abea903826bc001",
        "黑暗光環（每日1次）：暗幕魔獸周圍15呎光環範圍內形成魔法黑暗，需維持專注，最多10分鐘。黑暗視覺無法穿透，任何光源都無法照亮其中。"
    ),
    ("Gelatinous Cube", "trait", "Ooze Cube"):(
        "502c1abef8bcad93a329935a877be3c3acf18137690cf92e7d47f0fffa87bc35",
        "凝膠方塊：透明且充滿自身空間。其他生物可進入，但會觸發吞噬並以劣勢進行豁免。方塊可容納1名大型或最多4名中型／小型生物；其中生物具有全掩護。方塊5呎內的生物可用動作進行力量（運動）檢定 DC12，成功拉出一名生物或一件物品，拉出者受到3d6（平均10）酸蝕傷害。"
    ),
    ("Gelatinous Cube", "trait", "Transparent"):(
        "9c154c7cdd999e390892cd74f0642778c252a47710e57e8c6a53cff08472e5fa",
        "透明：若尚未目睹凝膠方塊移動或採取行動，即使它就在視線內，也必須成功通過感知（察覺）檢定 DC15 才能發現它。"
    ),
    ("Gelatinous Cube", "action", "Pseudopod"):(
        "2d6cfff3ad2eaab6c2fa19d1cad4bda5e27a3e1f65bdc7d0f99565521cb5130e",
        "偽足：近戰攻擊+4，觸及5呎；命中造成3d6+2（平均12）酸蝕傷害。"
    ),
    ("Gelatinous Cube", "action", "Engulf"):(
        "ca3c61e94fc2dfdcdcbc756335fb0f314bf580db0d5172baef1028832436ece5",
        "吞噬：凝膠方塊可移動至其速度上限，不觸發藉機攻擊；有容納空間時可穿過大型或更小生物的空間。此次移動中首次被方塊進入空間的每名生物進行敏捷豁免 DC12。失敗受到3d6（平均10）酸蝕傷害並被吞噬；被吞噬期間窒息、束縛、不能施展有聲語成分的法術，且在方塊每回合開始時再受到3d6（平均10）酸蝕傷害，隨方塊移動。可用動作進行力量（運動）檢定 DC12，成功逃至最近未被佔據的空間。豁免成功傷害減半並移至方塊5呎內未被佔據的空間；若沒有空間，視為豁免失敗。"
    ),
    ("Gray Ooze", "trait", "Amorphous"):(
        "a803261fc4b920878db632847e043278a98eaab543daf612f9f2107fd0fe9594",
        "無定形：可穿過狹至1吋的空間，不必額外消耗移動距離。"
    ),
    ("Gray Ooze", "trait", "Corrosive Form"):(
        "2aabdaa6a205e68e6029dda6c76991e742a8736945fcfd330c8dda997e35d3b6",
        "腐蝕形態：非魔法彈藥命中並造成傷害後即被摧毀；非魔法武器在造成傷害且接觸灰泥怪後，攻擊檢定累計−1（不是傷害減值），達−5即摧毀。尚未摧毀的武器可用修補術（Mending）消除減值。此外，牠可在1輪內腐蝕穿過2吋厚的非魔法金屬或木材。"
    ),
    ("Gray Ooze", "action", "Pseudopod"):(
        "f7a373f3c5fc5a6eef2cd9ccacce70d1abd726b15d189561d306aa77119cf56a",
        "偽足：近戰攻擊+3，觸及5呎；命中造成2d8+1（平均10）酸蝕傷害。目標穿戴的非魔法護甲AC降低1，降至10即摧毀；尚未摧毀的護甲可用修補術（Mending）消除減值。"
    ),
    ("Mimic", "trait", "Adhesive (Object Form Only)"):(
        "782be6486039ae01c1d7db2d6e9ac4a42186a9fe900edaa6dc0c8029de431fa5",
        "黏著（僅物品形態）：接觸擬身怪的任何東西都會被黏住，其中超大型（Huge）或更小的生物陷入擒抱，逃脫 DC13；逃脫此擒抱的屬性檢定具有劣勢。"
    ),
    ("Mimic", "action", "Bite"):(
        "4725bf78cdfb6a6641c8d04601c7191aa1080548a211be59949bc266d323bc71",
        "啃咬：近戰攻擊+5，觸及5呎；命中造成1d8+3（平均7）穿刺傷害及1d8（平均4）酸蝕傷害。若目標被此擬身怪擒抱，該次攻擊具有優勢，且穿刺傷害改為2d8+3（平均12）。"
    ),
    ("Mimic", "action", "Pseudopod"):(
        "53fa711fed78137cd4e3d12665fca7d05bcbb9bac4504a4bc70796343efcd635",
        "偽足：近戰攻擊+5，觸及5呎；命中造成1d8+3（平均7）鈍擊傷害及1d8（平均4）酸蝕傷害。大型或更小的目標陷入擒抱，逃脫 DC13；逃脫此擒抱的屬性檢定具有劣勢。"
    ),
    ("Mimic", "bonus", "Shape-Shift"):(
        "fcbd9e03edd32ff4189588997b8719d227d0822c312140fc6e632246781750d0",
        "變形：以附贈動作變成中型或小型物件的外觀，或恢復原本的團塊形態；數據不變，穿戴及攜帶的裝備也不變形。"
    ),
    ("Ochre Jelly", "trait", "Amorphous"):(
        "19e3694a557bdfdc7ecb0a7e85d9f933a32153729ed5d3da86039d23c40a476c",
        "無定形：可穿過狹至1吋的空間，不必額外消耗移動距離。"
    ),
    ("Ochre Jelly", "trait", "Spider Climb"):(
        "93aef4fd409f6c4fd1dffb61f5bd36c16e07b2775b29e0115f028d438724b5e5",
        "蛛行：可以攀爬艱難表面及倒掛在天花板上，不需進行屬性檢定。"
    ),
    ("Ochre Jelly", "action", "Pseudopod"):(
        "2d6cfff3ad2eaab6c2fa19d1cad4bda5e27a3e1f65bdc7d0f99565521cb5130e",
        "偽足：近戰攻擊+4，觸及5呎；命中造成3d6+2（平均12）酸蝕傷害。"
    ),
    ("Ochre Jelly", "reaction", "Split"):(
        "2544f20b165cd7f8a1ae6cab3f2ce04bb5abb0ff05172806ff068a101d9aab15",
        "分裂：赭果凍為大型或中型且生命值至少10時，若剛進入重傷（Bloodied，生命值不超過上限的一半）或成為閃電／揮砍傷害的對象，可用反應分成兩隻赭果凍。每隻比原本小一個體型、沿用原先攻順序；原本剩餘生命值平分給兩隻，分別向下取整。"
    ),
    ("Black Bear", "action", "Multiattack"):(
        "27b18ee3379722911ec2271311d7ba39047651529e62f919cc11f13be7a2fad5",
        "多重攻擊：進行兩次撕裂攻擊。"
    ),
    ("Black Bear", "action", "Rend"):(
        "31b3f0be244946dc51213246f129bd155ff8ef3c1e576065a04ecc21abef7abd",
        "撕裂：近戰攻擊+4，觸及5呎；命中造成1d6+2（平均5）揮砍傷害。"
    ),
    ("Brown Bear", "action", "Multiattack"):(
        "86d79ab2710cd191a1c00a15a1ef0256259887bf80c4d178a1f5f2b062e152b3",
        "多重攻擊：進行一次啃咬和一次爪擊。"
    ),
    ("Brown Bear", "action", "Bite"):(
        "119152636a6492de63de7b3da1b2110ac76a7c140b655693cde28ab4d3530507",
        "啃咬：近戰攻擊+5，觸及5呎；命中造成1d8+3（平均7）穿刺傷害。"
    ),
    ("Brown Bear", "action", "Claw"):(
        "a338d7e2cae5f1cfea97dd69553d72764d4c440aadc07e459ed1c2f86977d1c6",
        "爪擊：近戰攻擊+5，觸及5呎；命中造成1d4+3（平均5）揮砍傷害。若目標為大型或更小的生物，直接陷入倒地，不需再進行豁免。"
    ),
    ("Constrictor Snake", "action", "Bite"):(
        "20d8b175770f13ba8f40f69e1571f6cfb69afc303a73cdc48ccc80f47f28de82",
        "啃咬：近戰攻擊+4，觸及5呎；命中造成1d8+2（平均6）穿刺傷害。"
    ),
    ("Constrictor Snake", "action", "Constrict"):(
        "4615905be0dd4a4b654523011b9067dbe06dd251efbd14e31bd298a445973bd2",
        "纏繞：選擇5呎內可見的一名中型或更小生物，目標進行力量豁免 DC12。失敗受到3d4（平均7）鈍擊傷害並陷入擒抱（逃脫 DC12）。"
    ),
    ("Dire Wolf", "trait", "Pack Tactics"):(
        "893e09b8b985a598191cb36d9f3999b0a2bf3d47624228f19b397518865148e7",
        "集群戰術：若至少一名恐狼的盟友位於目標5呎內，而且該盟友未陷入失能，恐狼對該目標的攻擊檢定具有優勢。"
    ),
    ("Dire Wolf", "action", "Bite"):(
        "c97fe0c47147f7758ac04b32747a7ac245bfafecde8e35382fe7e3b3a61a7ca1",
        "啃咬：近戰攻擊+5，觸及5呎；命中造成1d10+3（平均8）穿刺傷害。若目標為大型或更小的生物，直接陷入倒地，不需再進行豁免。"
    ),
    ("Giant Frog", "trait", "Amphibious"):(
        "693d51a393d1e0b1c06a0c32b3bfaa125ae5b35be54c3b35d0d9ead530ef0468",
        "兩棲：可以在空氣中與水中呼吸。"
    ),
    ("Giant Frog", "trait", "Standing Leap"):(
        "4b7a0d9d3dc7648c32ff4a4825d1be219f7051e6f0b4ded8b437257dd33194f0",
        "立定跳躍：無論有沒有助跑，跳遠最多20呎、跳高最多10呎。"
    ),
    ("Giant Frog", "action", "Bite"):(
        "efbaa4cedd56d5375f65b1b60c029922f6ae00a3594398d4c7331f92949abb2b",
        "啃咬：近戰攻擊+3，觸及5呎；命中造成1d6+2（平均5）穿刺傷害。若目標為中型或更小的生物，陷入擒抱（逃脫 DC11）。"
    ),
    ("Giant Frog", "action", "Swallow"):(
        "91037229bf60180b6f0b42ae5f4cd2ad297290a772603def1dd6f9fddd11ff67",
        "吞嚥：吞下自己已擒抱的小型或更小目標；吞下後解除擒抱，但目標陷入目盲與束縛，對蛙身外的攻擊及效果具有全掩護。吞嚥期間無法啃咬；蛙死亡時，目標解除束縛，可消耗5呎移動力離開屍體並陷入倒地。蛙下回合結束時，目標受到2d4（平均5）酸蝕傷害；若未因此死亡，巨蛙將其吐出並使其倒地。"
    ),
    ("Giant Octopus", "trait", "Water Breathing"):(
        "7d3bda3de97ec1fe37b61ebf3178167dcf4e381ae6b77558d9997cc731bf2a9f",
        "水中呼吸：只能在水中呼吸；離開水時可以閉氣1小時。"
    ),
    ("Giant Octopus", "action", "Tentacles"):(
        "97596cae3544db9ffa3a198a216d4f7d6422e90d6dfdfb447220646b21dc7aa7",
        "觸手：近戰攻擊+5，觸及10呎；命中造成2d6+3（平均10）鈍擊傷害。中型或更小的目標被八支觸手共同擒抱（逃脫 DC13），擒抱期間亦被束縛。"
    ),
    ("Giant Octopus", "reaction", "Ink Cloud (1/Day)"):(
        "7325242a1869e585a026c706347be3c966491de33929eb8b5780bd67345da28a",
        "墨汁雲（每日1次）：在水下受到傷害時可用反應，噴出墨汁填滿以自己為中心、每邊長10呎的立方體，再移動不超過自身游泳速度的距離。該區域形成重度遮蔽，持續1分鐘或直到強勁水流等效果沖散墨汁。"
    ),
    ("Giant Spider", "trait", "Spider Climb"):(
        "90ec836be94f47d6770ee04fa425402b7a5cf6d50945d1840e34347d1c1188be",
        "蛛行：可攀爬艱難表面及沿天花板移動，不需進行屬性檢定。"
    ),
    ("Giant Spider", "trait", "Web Walker"):(
        "e9af54f6db4fe0babbb56f0f26398daadb8f034253c7b410f7329eeb5731e709",
        "蛛網行者：忽略蛛網造成的移動限制，並知道接觸同一張蛛網的所有其他生物位置。"
    ),
    ("Giant Spider", "action", "Bite"):(
        "c0af5c3b72255c2d9e5074c8a910bf7a450348b3e68a39d7ddb9b29b33b4acac",
        "啃咬：近戰攻擊+5，觸及5呎；命中造成1d8+3（平均7）穿刺傷害及2d6（平均7）毒素傷害。"
    ),
    ("Giant Spider", "action", "Web {@recharge 5}"):(
        "5b197323a28c9505868b062f5432c72bb1f59e478c4ef9873cc357fa0fd238bc",
        "蛛網（重充5–6）：選擇60呎內可見的一名生物，目標進行敏捷豁免 DC13。失敗即被束縛，直到蛛網被摧毀（AC10、HP5、火焰易傷、免疫毒素及心靈傷害）。"
    ),
    ("Giant Toad", "trait", "Amphibious"):(
        "a0c07d1806ae12be4a16d4843a6d144fea67b349887de9195301875ecdb5e821",
        "兩棲：可以在空氣中與水中呼吸。"
    ),
    ("Giant Toad", "trait", "Standing Leap"):(
        "64532f14747bb6a29a98339c36c0a7107842bc576a8bc16e43ca63464e2a7a5f",
        "立定跳躍：無論有沒有助跑，跳遠最多20呎、跳高最多10呎。"
    ),
    ("Giant Toad", "action", "Bite"):(
        "d2577a1d637ebbed62e8a786fdba78e61205f213e3005dd2215d81309ae38fa1",
        "啃咬：近戰攻擊+4，觸及5呎；命中造成1d6+2（平均5）穿刺傷害及2d4（平均5）毒素傷害。若目標為中型或更小的生物，陷入擒抱（逃脫 DC12）。"
    ),
    ("Giant Toad", "action", "Swallow"):(
        "6d35b6d513fb068c3a5c134ea57a5e43aab57556e24ad46c4963c0be19773574",
        "吞嚥：吞下自己已擒抱的中型或更小目標；吞下後解除擒抱，但目標陷入目盲與束縛，對蟾蜍身外的攻擊及效果具有全掩護。蟾蜍每次自己回合結束時，目標受到3d6（平均10）酸蝕傷害。最多吞下一名目標，吞嚥期間不能啃咬。蟾蜍死亡時，目標解除束縛，可消耗5呎移動力離開屍體並陷入倒地。"
    ),
    ("Giant Venomous Snake", "action", "Bite"):(
        "9f7c2e965e769090ae40166ff61efe91afba38ad188f313aaedb2b3242a7497f",
        "啃咬：近戰攻擊+6，觸及10呎；命中造成1d4+4（平均6）穿刺傷害及1d8（平均4）毒素傷害，不需額外擲毒素豁免。"
    ),
    ("Lion", "trait", "Pack Tactics"):(
        "6e7122bcf3ad5b3847b3bc4ed2ee6c4ff03ed7f12ca07f40a7c1184131cad8a3",
        "集群戰術：若至少一名獅子的盟友位於目標5呎內，而且該盟友未陷入失能，獅子對該目標的攻擊檢定具有優勢。"
    ),
    ("Lion", "trait", "Running Leap"):(
        "60f15e544a0264559938b2959fb52d3874cbfe3eb070852c778949e4aff5b2aa",
        "助跑跳躍：助跑10呎後，跳遠最多25呎。"
    ),
    ("Lion", "action", "Multiattack"):(
        "0e1baf45170534efeb40867414975e28169e9569a8cb23f57a8c8376a6c017c4",
        "多重攻擊：通常進行兩次撕裂攻擊，也可用一次咆哮替換其中一次攻擊。"
    ),
    ("Lion", "action", "Rend"):(
        "6f5ca28da6e8504862afca529039f1ee1ea211d35a97dd756d020ae75880c5c4",
        "撕裂：近戰攻擊+5，觸及5呎；命中造成1d8+3（平均7）揮砍傷害。"
    ),
    ("Lion", "action", "Roar"):(
        "a860a426741102d338b151916f2a286c17c613ea574b35d998d0b5dc30c1d145",
        "咆哮：15呎內選定一名生物，目標進行感知豁免 DC11；失敗陷入恐懼（Frightened），直到獅子下回合開始。"
    ),
    ("Panther", "action", "Rend"):(
        "95918267d820b9008c0e888c1ac77d6fe5a5f46084ad674a83af3c9708e3a863",
        "撕裂：近戰攻擊+5，觸及5呎；命中造成1d6+3（平均6）揮砍傷害。"
    ),
    ("Panther", "bonus", "Nimble Escape"):(
        "042a54db32d1aa09812dadbf64eff94e687e75d264b0b254b5db18ada63f7efd",
        "靈活退避：以附贈動作執行撤離或躲藏動作，仍須符合該動作的條件。"
    ),
    ("Warhorse", "action", "Hooves"):(
        "c4d22a0a20e24b34a65c0930c73e36b597f6347d51c64b78ed7a465fcaad6254",
        "馬蹄：近戰攻擊+6，觸及5呎；命中造成2d4+4（平均9）鈍擊傷害。若目標為大型或更小的生物，且戰馬命中前剛朝目標直線移動至少20呎，額外造成2d4（平均5）鈍擊傷害，並使目標陷入倒地。"
    ),
    ("Berserker", "trait", "Bloodied Frenzy"):(
        "716771687f4279e5b45b699ee6ed953f092164beba05508965f93be64b060cf4",
        "重傷狂怒：處於重傷（生命值不超過上限一半）時，攻擊檢定及豁免檢定均具有優勢。"
    ),
    ("Berserker", "action", "Greataxe"):(
        "283db77261ad740c3a4cd7a4cd6acbabdc4d3ad3c3092c1e7d0a70addbb85388",
        "巨斧：近戰攻擊+5，觸及5呎；命中造成1d12+3（平均9）揮砍傷害。"
    ),
    ("Bugbear Stalker", "trait", "Abduct"):(
        "9a8e85d7e29366bb2c63defd488d603c0ca071a3d94bf854eea3365c9ab9040a",
        "挾持：移動被此熊地精擒抱的生物時，不必額外消耗移動距離。"
    ),
    ("Bugbear Stalker", "action", "Multiattack"):(
        "ad2156eed076b6cf530a6ea7f7c2b34e5cf4e86b816774c84d6534d10e0966b1",
        "多重攻擊：標槍與晨星錘任意搭配，總共攻擊兩次。"
    ),
    ("Bugbear Stalker", "action", "Javelin"):(
        "b66bca599f5e3a5a4de29785dc20331dead7070449c32ba8948d8f761c735e4d",
        "標槍：近戰或遠程攻擊+5，觸及10呎或射程30/120呎；命中造成3d6+3（平均13）穿刺傷害。"
    ),
    ("Bugbear Stalker", "action", "Morningstar"):(
        "48196b60b8ebacfe8e5c2cbd649522bccf2a6d5a53eab995dbe526524226d360",
        "晨星錘：近戰攻擊+5，觸及10呎；命中造成2d8+3（平均12）穿刺傷害。若目標正被此熊地精擒抱，攻擊檢定具有優勢。"
    ),
    ("Bugbear Stalker", "bonus", "Quick Grapple"):(
        "6c98a4aceadd2c8559f0d6b2b1eaa1ef5e5b2dbd1e1807fe9df18c8ca92cba23",
        "快速擒抱：以附贈動作選定10呎內可見的一名中型或更小生物，進行敏捷豁免 DC13；失敗陷入擒抱（逃脫 DC13）。"
    ),
    ("Goblin Minion", "action", "Dagger"):(
        "72a1b2f4f0d06270222bb3a353e554252273264ed445cb0f4bb172a5d66b2c1f",
        "匕首：近戰或遠程攻擊+4，觸及5呎或射程20/60呎；命中造成1d4+2（平均4）穿刺傷害。"
    ),
    ("Goblin Minion", "bonus", "Nimble Escape"):(
        "00bf2d03e41de493096f704803e1508d002630fab507b5479f849229ff94945c",
        "靈活退避：以附贈動作執行撤離或躲藏動作，仍須符合該動作的條件。"
    ),
    ("Guard", "action", "Spear"):(
        "84ae4215454b20b8a8902619962b743d7bbc19b0091543ccf28febdc570a7466",
        "長矛：近戰或遠程攻擊+3，觸及5呎或射程20/60呎；命中造成1d6+1（平均4）穿刺傷害。"
    ),
    ("Guard Captain", "action", "Multiattack"):(
        "b29420a7e1b0ea3a2de4f333659e9fdf28cbf85e176faf8d51da6d03c1fd0a40",
        "多重攻擊：標槍與長劍任意搭配，總共攻擊兩次。"
    ),
    ("Guard Captain", "action", "Javelin"):(
        "20373f353959d23be40422e3bf8c3c8e8ab0e234ca7c9e9da64c80fa79dc03e8",
        "標槍：近戰或遠程攻擊+6，觸及5呎或射程30/120呎；命中造成3d6+4（平均14）穿刺傷害。"
    ),
    ("Guard Captain", "action", "Longsword"):(
        "2309b44a48524c321a0649f7192fd5acfc8d25e5001b3629cd1531f8887a3eae",
        "長劍：近戰攻擊+6，觸及5呎；命中造成2d10+4（平均15）揮砍傷害。"
    ),
    ("Scout", "action", "Multiattack"):(
        "5a36c23a76d3f9eaaa033da7a23edeea5749009f7867f6a4183be8328afd1d74",
        "多重攻擊：短劍和長弓任意搭配，總共攻擊兩次。"
    ),
    ("Scout", "action", "Shortsword"):(
        "11953e043eb8d865e3573899def8cdd88774e9f68730cdd9bec11287e2778112",
        "短劍：近戰攻擊+4，觸及5呎；命中造成1d6+2（平均5）穿刺傷害。"
    ),
    ("Scout", "action", "Longbow"):(
        "9d3fcf574994cd7da0905a16f3e2c8b074d35fcc7f1b987a55afa41d7888f9d1",
        "長弓：遠程攻擊+4，射程150/600呎；命中造成1d8+2（平均6）穿刺傷害。"
    ),
    ("Spy", "action", "Shortsword"):(
        "8efb1840aa42356c5434572264f5fc7c174aeb85698bed683e2ebfa2db311117",
        "短劍：近戰攻擊+4，觸及5呎；命中造成1d6+2（平均5）穿刺傷害及2d6（平均7）毒素傷害。"
    ),
    ("Spy", "action", "Hand Crossbow"):(
        "fb2ffb90c30f516915a14e3549fb1eb317c5e5644bd107bf5df43f26e22a5a0d",
        "手弩：遠程攻擊+4，射程30/120呎；命中造成1d6+2（平均5）穿刺傷害及2d6（平均7）毒素傷害。"
    ),
    ("Spy", "bonus", "Cunning Action"):(
        "63de44ea167ff3551a6b3abda9219403b118e556c0227edfaab998f6a93938ca",
        "靈巧動作：以附贈動作執行疾走、撤離或躲藏動作之一，仍須符合該動作條件。"
    ),
    ("Knight", "action", "Multiattack"):(
        "a63ffb2e54b35a6e9f0df0c2341d5eaced94fde402aed36c1edaf5cab068dc8f",
        "多重攻擊：巨劍與重弩任意搭配，總共攻擊兩次。"
    ),
    ("Knight", "action", "Greatsword"):(
        "e8e51c5a4f418c9c27496030ad8fa6f9b3c0937452c50b7ee77d72cb51bc741f",
        "巨劍：近戰攻擊+5，觸及5呎；命中造成2d6+3（平均10）揮砍傷害及1d8（平均4）光耀傷害。"
    ),
    ("Knight", "action", "Heavy Crossbow"):(
        "4399fd9aff38fcd60119eef774fbdf4dc3c4ea95e07683af5a57408284f2be57",
        "重弩：遠程攻擊+2，射程100/400呎；命中造成2d10（平均11）穿刺傷害及1d8（平均4）光耀傷害。"
    ),
    ("Knight", "reaction", "Parry"):(
        "5fafe170a5f1b4ba4b05a3ff51d37889afdf1a282f6f777ba75a8adeb3f5a9f3",
        "格擋：手持武器時遭近戰攻擊檢定命中，可用反應使自身對本次攻擊的AC提高2，可能使該攻擊未命中。"
    ),
    ("Ogre", "action", "Greatclub"):(
        "a9e8277ef11444b29e12eb5cb882707e6f8ca3b774f263161e9b39ac502b50eb",
        "巨棒：近戰攻擊+6，觸及5呎；命中造成2d8+4（平均13）鈍擊傷害。"
    ),
    ("Ogre", "action", "Javelin"):(
        "93cc92ac52294551ff680c3e48c02016205056428bd337ee5fd546d569c244fb",
        "標槍：近戰或遠程攻擊+6，觸及5呎或射程30/120呎；命中造成2d6+4（平均11）穿刺傷害。"
    ),
    ("Gnoll Warrior", "action", "Rend"):(
        "11953e043eb8d865e3573899def8cdd88774e9f68730cdd9bec11287e2778112",
        "撕裂：近戰攻擊+4，觸及5呎；命中造成1d6+2（平均5）穿刺傷害。"
    ),
    ("Gnoll Warrior", "action", "Bone Bow"):(
        "e644f82259263ea1eb3e0a15cc8f285eccbad9e70dea5516e5e7ba6be00d2218",
        "骨弓：遠程攻擊+3，射程150/600呎；命中造成1d10+1（平均6）穿刺傷害。"
    ),
    ("Gnoll Warrior", "bonus", "Rampage (1/Day)"):(
        "67f57c1e138ce42f483057e9ded5549093e40c96dc48da75156a4f30d5bb363c",
        "暴走（每日1次）：對原本已處於重傷的生物造成傷害後，立即以附贈動作移動不超過自身速度的一半，再進行一次撕裂攻擊。"
    ),
    ("Dretch", "action", "Rend"):(
        "3cae3bb781f473a8aec997d06dcf08cac0fee77619418bd2ca7852a661df1b9d",
        "撕裂：近戰攻擊+3，觸及5呎；命中造成1d6+1（平均4）揮砍傷害。"
    ),
    ("Dretch", "action", "Fetid Cloud (1/Day)"):(
        "72905d84688a7ae6f204d097a0e9021b76223e1205f0b62998a812d1b8966212",
        "惡臭雲（每日1次）：自身周圍10呎光環範圍內每名生物進行體質豁免 DC11。失敗陷入中毒直到其下回合結束；中毒期間，目標自己的回合只能採取動作或附贈動作之一，且不能採取反應。"
    ),
    ("Magma Mephit", "trait", "Death Burst"):(
        "99a2e318bc5d1fef55bb824f0b3cd896acb718a080eff1fb4617f00fce8d6ba3",
        "死亡爆裂：死亡時爆炸，周圍5呎光環範圍內每名生物進行敏捷豁免 DC11；失敗受到2d6（平均7）火焰傷害，成功傷害減半。"
    ),
    ("Magma Mephit", "action", "Claw"):(
        "5e2ab12081152657b9b7dd1ed57b6c0a4329e08d122ad6f836f1cf3fb0deed1b",
        "爪擊：近戰攻擊+3，觸及5呎；命中造成1d4+1（平均3）揮砍傷害及1d6（平均3）火焰傷害。"
    ),
    ("Magma Mephit", "action", "Fire Breath {@recharge}"):(
        "3a7ae0fa94d2717f29397b3c5fa4f0383de46b1a64f1d9cbfe8a44c92896016f",
        "火焰吐息（重充6）：15呎錐形範圍內每名生物進行敏捷豁免 DC11，失敗受到2d6（平均7）火焰傷害，成功傷害減半。"
    ),
    ("Ghast", "trait", "Stench"):(
        "c6befa885fa47c8e56a907168b11a54aae31d5dbd854d264b06cfd720e68ea08",
        "惡臭：任何在妖鬼周圍5呎光環內開始自己回合的生物進行體質豁免 DC10；失敗陷入中毒直到自己下回合開始，成功後24小時內免疫這隻妖鬼的惡臭。"
    ),
    ("Ghast", "action", "Bite"):(
        "bd8b2af1dc66f748c23ad1d47aa9214dd070ba2d5b9109993089ec8ec1dfd4eb",
        "啃咬：近戰攻擊+5，觸及5呎；命中造成1d8+3（平均7）穿刺傷害及2d8（平均9）暗蝕傷害。"
    ),
    ("Ghast", "action", "Claw"):(
        "6608f58c6c7a8080a9058fbe6272accab1c21d4aa56b9a9e85088497ed8d2502",
        "爪擊：近戰攻擊+5，觸及5呎；命中造成2d6+3（平均10）揮砍傷害。若目標不是不死生物，須進行體質豁免 DC10；失敗陷入麻痺直到目標下回合結束。"
    ),
    ("Imp", "trait", "Magic Resistance"):(
        "3ace98118fcc22787c84a542865205df1796f5e1d0c65a547462b82eead9220a",
        "魔法抗性：對抗法術及其他魔法效果的豁免檢定具有優勢。"
    ),
    ("Imp", "action", "Sting"):(
        "c8dece9bef07767d8265d253e353c8d1d55269b3c962df0beadbd6ba58a0fa23",
        "螫刺：近戰攻擊+5，觸及5呎；命中造成1d6+3（平均6）穿刺傷害及2d6（平均7）毒素傷害。"
    ),
    ("Imp", "action", "Shape-Shift"):(
        "6466b5ca6403dd82b11ee6502e9359d3756d8c907e411a0919d19d7f38d7ba0a",
        "變形：變成老鼠（速度20呎）、渡鴉（速度20呎、飛行60呎）或蜘蛛（速度20呎、攀爬20呎）的外觀，或恢復原形。除各形態速度外，數據不變，穿戴與攜帶的裝備不會變形。"
    ),
    ("Imp", "spellcasting", "Invisibility"):(
        "87ecbb5cad8139b93ac60f4321b3e5d9525d6639477419a8475666eb8ef7dbb3",
        "隱形術：以魅力對自己施展隱形術（Invisibility），不需任何施法成分。"
    ),
    ("Quasit", "trait", "Magic Resistance"):(
        "d7f98e3373c1ccead5729b4ac707b7d13e2ee32c077e6cf339e3694fab4da9fc",
        "魔法抗性：對抗法術及其他魔法效果的豁免檢定具有優勢。"
    ),
    ("Quasit", "action", "Rend"):(
        "dd8ccabc8fa3d3cde561431219b68106e72122ab72244b98f9b3445747cbce7d",
        "撕裂：近戰攻擊+5，觸及5呎；命中造成1d4+3（平均5）揮砍傷害，目標陷入中毒直到夸塞魔下回合開始。"
    ),
    ("Quasit", "action", "Scare (1/Day)"):(
        "ffd4b8ec8bc7b27fd85280afb72e1c0a6101a7c01cf26d80719d19f744756e8a",
        "驚嚇（每日1次）：選定20呎內一名生物，進行感知豁免 DC10；失敗陷入恐懼（Frightened）。目標每次自己回合結束時重擲豁免，成功解除；經過1分鐘後自動成功。"
    ),
    ("Quasit", "action", "Shape-Shift"):(
        "c2606471a3f70c4b66d11e3d1207895efa9833941eea3736c6aa0fb5e422d3e9",
        "變形：變成蝙蝠（速度10呎、飛行40呎）、蜈蚣（速度40呎、攀爬40呎）或蟾蜍（速度40呎、游泳40呎）的外觀，或恢復原形。除速度外數據不變，穿戴與攜帶的裝備不會變形。"
    ),
    ("Quasit", "spellcasting", "Invisibility"):(
        "1923b3e0b6a4aeb1b6158d6e90383ed34177c57d93988855358f3662a01bc126",
        "隱形術：以魅力對自己施展隱形術（Invisibility），不需任何施法成分。"
    ),
    ("Ice Mephit", "trait", "Death Burst"):(
        "55d21e895e604c903406bbfd81bb24e14ba57eebe8f799ef8144ce7cd9622acf",
        "死亡爆裂：死亡時爆炸，周圍5呎光環範圍內每名生物進行體質豁免 DC10；失敗受到2d4（平均5）寒冷傷害，成功傷害減半。"
    ),
    ("Ice Mephit", "action", "Claw"):(
        "00157f7ce8b30e2bd81ba9148c7390a86d53f7a1e919ed43b501a60f9789638f",
        "爪擊：近戰攻擊+3，觸及5呎；命中造成1d4+1（平均3）揮砍傷害及1d4（平均2）寒冷傷害。"
    ),
    ("Ice Mephit", "action", "Frost Breath {@recharge}"):(
        "e0928b0fd5c63c2e20be094e484b8a366000833519c1be02d3cab5efa913e46e",
        "寒霜吐息（重充6）：15呎錐形範圍內每名生物進行體質豁免 DC10；失敗受到3d4（平均7）寒冷傷害，成功傷害減半。"
    ),
    ("Ice Mephit", "spellcasting", "Fog Cloud (1/Day)"):(
        "c07c244b686cb0d293db597d52b150df9a254ea8d6dae5df9193d07c12b61d8b",
        "雲霧術（每日1次）：以魅力施展雲霧術（Fog Cloud），不需任何施法成分。"
    ),
    ("Dust Mephit", "trait", "Death Burst"):(
        "23248b1e7cf2021f5016986b04b0a3d3b96a521776e05c4537636b036000b5c9",
        "死亡爆裂：死亡時爆炸，周圍5呎光環範圍內每名生物進行敏捷豁免 DC10；失敗受到2d4（平均5）鈍擊傷害，成功傷害減半。"
    ),
    ("Dust Mephit", "action", "Claw"):(
        "6c081f2bce65e879ae3cea090464d37a9361aca0c8434411b7e7a44cbd8e5e10",
        "爪擊：近戰攻擊+4，觸及5呎；命中造成1d4+2（平均4）揮砍傷害。"
    ),
    ("Dust Mephit", "action", "Blinding Breath {@recharge}"):(
        "c1ab18ea4b521a0c91325e79c4d8e017f00e57398e4c7ed5c1968c77334fc36b",
        "致盲吐息（重充6）：15呎錐形範圍內每名生物進行敏捷豁免 DC10；失敗陷入目盲直到塵魔蝠下回合結束。"
    ),
    ("Dust Mephit", "spellcasting", "Sleep (1/Day)"):(
        "1e82c3590e8130dd907158ae629a8d76849f9adf994e4da3690d90246cf59542",
        "睡眠術（每日1次）：以魅力施展睡眠術（Sleep），不需任何施法成分，法術豁免 DC10。"
    ),
    ("Steam Mephit", "trait", "Blurred Form"):(
        "87150843c530c92c525329e735205a215873c59e94cf9a30259f12cf8034f256",
        "模糊形態：對蒸汽魔蝠的攻擊檢定具有劣勢，除非牠陷入失能。"
    ),
    ("Steam Mephit", "trait", "Death Burst"):(
        "0891ba491484dd1ec3926a9395f89ab0f8fe9aad40bc1898c95fb0d4445eabe9",
        "死亡爆裂：死亡時爆炸，周圍5呎光環範圍內每名生物進行敏捷豁免 DC10；失敗受到2d4（平均5）火焰傷害，成功傷害減半。"
    ),
    ("Steam Mephit", "action", "Claw"):(
        "5d5c18bd8760400c1d966ee72aa283a5f42276a22f329176947f4b0575b2859c",
        "爪擊：近戰攻擊+2，觸及5呎；命中造成1d4（平均2）揮砍傷害及1d4（平均2）火焰傷害。"
    ),
    ("Steam Mephit", "action", "Steam Breath {@recharge}"):(
        "2ba640f42c1ae7fd826d44ebfad1bb17ed8ecf0c727bd38637af9ca67d9cf780",
        "蒸汽吐息（重充6）：15呎錐形範圍內每名生物進行體質豁免 DC10；失敗受到2d4（平均5）火焰傷害，速度降低10呎直到蒸汽魔蝠下回合結束。成功只受到一半傷害。無論成敗，身處水下不會因此獲得此火焰傷害的抗性。"
    ),
    ("Gargoyle", "trait", "Flyby"):(
        "7d630e805a4a5affa5b173bc5e7c17b4de740c7bc4b32f9ac730124dfab4c8ae",
        "飛越：飛離敵人的觸及範圍時，不會觸發藉機攻擊。"
    ),
    ("Gargoyle", "action", "Multiattack"):(
        "3e3a4b839897324bafa0167c40a4968634bbfec36aa843d3ea0fb4102ed4a415",
        "多重攻擊：進行兩次爪擊攻擊。"
    ),
    ("Gargoyle", "action", "Claw"):(
        "d3708be82f8c1c949597f3c38a8e1024ddcd7718b45ffb75934d22f42a03cff2",
        "爪擊：近戰攻擊+4，觸及5呎；命中造成2d4+2（平均7）揮砍傷害。"
    ),
    ("Grick", "action", "Multiattack"):(
        "a820933fab7f9f5dc05f5b3a2bf418139fd49ccc42ebdae4d44890362498dff0",
        "多重攻擊：進行一次喙擊和一次觸手攻擊。"
    ),
    ("Grick", "action", "Beak"):(
        "5d235767c3815ee3be838db980fba7e8bee4f6d153d320238c32b6611e94773e",
        "喙擊：近戰攻擊+4，觸及5呎；命中造成2d6+2（平均9）穿刺傷害。"
    ),
    ("Grick", "action", "Tentacles"):(
        "c344d8430a1131e7dbc3af8d902c09e011b1fcdc92ce2ba807f7ce4e27055bcb",
        "觸手：近戰攻擊+4，觸及5呎；命中造成1d10+2（平均7）揮砍傷害。若目標為中型或更小生物，被四支觸手共同擒抱（逃脫 DC12）。"
    ),
    ("Wraith", "trait", "Incorporeal Movement"):(
        "05b49a9afeb0334888e61f1c23f52277fa645057e7b8a6ad0449305a31278054",
        "無形移動：可穿過其他生物與物件，將其視為困難地形；若在物件內結束自己的回合，受到1d10（平均5）力場傷害。"
    ),
    ("Wraith", "trait", "Sunlight Sensitivity"):(
        "b56de834956903205a0b1897b9d60363ac4db0af3a9941543de931c617fdf709",
        "日光敏感：身處日光時，屬性檢定及攻擊檢定均具有劣勢。"
    ),
    ("Wraith", "action", "Life Drain"):(
        "91e1fd3f498c843731492720f485a1a138c14c7325ae0bf75d070be748d1115d",
        "生命汲取：近戰攻擊+6，觸及5呎；命中造成4d8+3（平均21）暗蝕傷害。若目標是生物，其生命值上限降低等同實際受到的傷害。"
    ),
    ("Wraith", "action", "Create Specter"):(
        "263b8bae3e3b6a3d04f6f2971a8be7ef880481661c221f438efb83eedffb1ed3",
        "創造惡靈：選擇10呎內死亡不超過1分鐘的類人生物屍體。其靈魂以惡靈（Specter）形態出現在屍體空間或最近未被佔據的空間，受邪靈控制；最多同時控制7隻惡靈。"
    ),
}
PREFIX = "繁中速查（SRD 5.2.1）｜"
ATTRIBUTION = """Monster ability summaries adapted into Traditional Chinese from System Reference Document 5.2.1 by Wizards of the Coast LLC (https://www.dndbeyond.com/srd), licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Original English rule entries remain unchanged. This project is not endorsed by Wizards of the Coast LLC.\n"""
def digest(entries):
    return hashlib.sha256(json.dumps(entries,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode("utf8")).hexdigest()
def project_monsters(data):
    for (name,kind,ability),(pin,summary) in NOTES.items():
        rows=[r for r in data["monster"] if (r["source"],r["name"])==("XMM",name)]
        assert len(rows)==1 and rows[0].get("srd52") is True,(name,"not an exact SRD record")
        actions=[a for a in rows[0][kind] if a["name"]==ability]
        assert len(actions)==1,(name,ability)
        action=actions[0]
        field="headerEntries" if kind=="spellcasting" else "entries"
        entries=action[field]
        def source_digest(native):
            # For spellcasting, pin the whole record, including slots and usage counts.
            return digest({**action,field:native} if kind=="spellcasting" else native)
        note=PREFIX+summary
        # Match the entire prior note, not a partial string. Canonical creator
        # damage-semantic-5r.js and resistance-reference-5r.js label Acid 酸蝕.
        legacy_note = note.replace("酸蝕傷害","強酸傷害")
        if entries and entries[-1] in (note,legacy_note):
            assert source_digest(entries[:-1])==pin,(name,ability,"upstream prose changed")
            entries[-1]=note
        else:
            assert source_digest(entries)==pin,(name,ability,"upstream prose changed")
            entries.append(note)
    return data
