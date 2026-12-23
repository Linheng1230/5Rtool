"""Public 5R SRD ability quick-reference notes; no private references consulted.

Derived from System Reference Document 5.2.1 by Wizards of the Coast LLC, CC BY 4.0,
https://www.dndbeyond.com/srd
https://creativecommons.org/licenses/by/4.0/
Additional source pages 264–272, 276–277, 291–295, 318–320, 324–326, 340–341. Additional source pages 260–261, 272–275, 277–278, 281, 289–290, 297, 300–301, 303–306, 311–313, 329, 333–335, 343–344. Additional source pages 259–260, 263–264, 266, 268–270, 275–276, 279, 285, 290–291, 293–294, 306–307, 318–319, 323–325, 339–340, 343. Additional source pages 298, 308, 316, 321, 327, 344, 346–357, 359–360, 363–364. Additional source pages 258–259, 265–266, 272–275, 280, 284, 288, 292–293, 296, 305–306, 311–314, 320, 323, 332, 337, 341–342, 353. Additional source pages 266, 275, 282, 284, 286, 295, 297, 302, 305, 313–314, 316, 321–323, 329, 336–337, 341. Additional source pages 262, 282–283, 284–285, 309, 313, 326, 333, 339, 342, 343–344. Additional source pages 286–287, 295, 301, 307–308, 317, 343. Additional source pages 263, 271, 281, 289–290, 296, 302, 307, 312, 322, 329. Source pages 259, 261–262, 272, 278–279, 287–288, 290, 293, 297, 299, 309, 312, 320–321, 326–327, 342–343, 345–347, 351–352, 354, 357–358, 364:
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
    ("Basilisk", "action", "Bite"):(
        "c4f0ad251119867e969643fb90a17e672d7100373f615028a2ac0026005e2d9f",
        "啃咬：近戰攻擊+5，觸及5呎；命中造成2d6+3（平均10）穿刺傷害及2d6（平均7）毒素傷害。"
    ),
    ("Basilisk", "bonus", "Petrifying Gaze {@recharge 4}"):(
        "248bb835a72728c6f3fb2c61fa6b19f498133b3e2fa3f5e8ade2175338109e48",
        "石化凝視（重充4–6）：以附贈動作使30呎錐形範圍內每名生物進行體質豁免 DC12，若石化蜥蜴看見範圍內自己的倒影，也須豁免。首次失敗陷入束縛，若仍束縛，於自己下回合結束時重擲，成功解除；第二次失敗改為石化。"
    ),
    ("Earth Elemental", "trait", "Earth Glide"):(
        "5f3809b70b31b34012a6e81d9203f1da88b303f74270900f7a5d3e7e47607556",
        "穿土：可在未經加工的非魔法土石中掘穴移動，不會擾動穿過的物質。"
    ),
    ("Earth Elemental", "trait", "Siege Monster"):(
        "8a43ae07f48e81145e5eeba3cf933c12bc5b09320425650738c2a4603fbf6d26",
        "攻城怪物：對物件或結構造成雙倍傷害。"
    ),
    ("Earth Elemental", "action", "Multiattack"):(
        "70024eba2336ecd4fd7362a8b30d398007687c51b1d33120c733502a437a9c95",
        "多重攻擊：猛擊與投石任意搭配，總共攻擊兩次。"
    ),
    ("Earth Elemental", "action", "Slam"):(
        "44219a1d5eac28cbe2afdcf9137c1b3b5292c33d772f76dc2c7e47f1f1c6adfe",
        "猛擊：近戰攻擊+8，觸及10呎；命中造成2d8+5（平均14）鈍擊傷害。"
    ),
    ("Earth Elemental", "action", "Rock Launch"):(
        "7f1732e4494e2ec1589f31ab145e20f9af931ed8092e8d27aa0bce4a71acffc1",
        "投石：遠程攻擊+8，射程60呎；命中造成1d6+5（平均8）鈍擊傷害，大型或更小生物直接陷入倒地。"
    ),
    ("Fire Elemental", "trait", "Fire Aura"):(
        "8cc3a3df0d43b2c09352e198b94f8de5bf5e827dab63d30f0a6d92d67bb4b4d7",
        "火焰光環：火元素每次自己回合結束時，周圍10呎光環內每名生物受到1d10（平均5）火焰傷害，範圍內生物與可燃物開始燃燒。"
    ),
    ("Fire Elemental", "trait", "Fire Form"):(
        "81e2c768d50f0b5c6218e5e8af12283e513451d6202c9c82fef8286c00655267",
        "火焰形態：可通過狹至1吋的空間而不額外消耗移動距離，可進入其他生物的空間並停留。每回合首次進入某生物空間時，該生物受到1d10（平均5）火焰傷害。"
    ),
    ("Fire Elemental", "trait", "Illumination"):(
        "74a56890aa63bea7b2952d38c7c1e8c226e992e65c864f0966097291f207f784",
        "照明：散發半徑30呎的明亮光照，向外再延伸30呎微光光照。"
    ),
    ("Fire Elemental", "trait", "Water Susceptibility"):(
        "83ce9d156e262b59c447c60ce89e0b9c8f34b875d2d8b747f6f95bd655d0e4e5",
        "畏水：每在水中移動5呎，或每被潑到1加侖的水，火元素受到1d6（平均3）寒冷傷害。"
    ),
    ("Fire Elemental", "action", "Multiattack"):(
        "d2fc56de49fa4fc6d1777d627e9b3fa1333467d39e638fb9d3f25722c54824c5",
        "多重攻擊：進行兩次灼燒攻擊。"
    ),
    ("Fire Elemental", "action", "Burn"):(
        "a3c1bf28bacfdb882df948993a37cd01ba0d82eb5604d5f11a22d9cdc6df57dc",
        "灼燒：近戰攻擊+6，觸及5呎；命中造成2d6+3（平均10）火焰傷害。若目標為生物或可燃物件，它開始燃燒。"
    ),
    ("Minotaur of Baphomet", "action", "Abyssal Glaive"):(
        "821e40f3c4e566c209ee442ee33c239e4ba0c97f245952625142362fbbfacd18",
        "深淵長柄刀：近戰攻擊+6，觸及10呎；命中造成1d12+4（平均10）揮砍傷害及3d6（平均10）暗蝕傷害。"
    ),
    ("Minotaur of Baphomet", "action", "Gore {@recharge 5}"):(
        "c3bd54a3e8cfa3bb4c67518d54362b286f907b4023518b7ade4d48925475eca6",
        "角撞（重充5–6）：近戰攻擊+6，觸及5呎；命中造成4d6+4（平均18）穿刺傷害。若目標為大型或更小生物，且牛頭人命中前剛沿直線朝它移動至少10呎，額外造成3d6（平均10）穿刺傷害並使其倒地。"
    ),
    ("Minotaur Skeleton", "action", "Gore"):(
        "b55fb4584774ed612e7eee94ffc7ef8c1787b2dc2916dbca4bcf8e716c405167",
        "角撞：近戰攻擊+6，觸及5呎；命中造成2d6+4（平均11）穿刺傷害。若目標為大型或更小生物，且骷髏命中前剛沿直線朝它移動至少20呎，額外造成2d8（平均9）穿刺傷害並使其倒地。"
    ),
    ("Minotaur Skeleton", "action", "Slam"):(
        "ab16bbfe899dbaa02ade24bb8cdbbe90f0bdd8c67a3718176959caf0b7cb72a3",
        "猛擊：近戰攻擊+6，觸及5呎；命中造成2d10+4（平均15）鈍擊傷害。"
    ),
    ("Ogre Zombie", "trait", "Undead Fortitude"):(
        "b1137188667849787b697c988a55054463ec380b495d7119dc52349492db49a1",
        "不死堅韌：因傷害降至0生命值時，若非光耀傷害或重擊，進行體質豁免（DC＝5＋本次所受傷害），成功時生命值改為1。光耀傷害或重擊不會觸發。"
    ),
    ("Ogre Zombie", "action", "Slam"):(
        "a9e8277ef11444b29e12eb5cb882707e6f8ca3b774f263161e9b39ac502b50eb",
        "猛擊：近戰攻擊+6，觸及5呎；命中造成2d8+4（平均13）鈍擊傷害。"
    ),
    ("Owlbear", "action", "Multiattack"):(
        "1b1b0bd2fe7243e4dc40969711b43dda2aaf59e937f6873cf9a1db0f73c80e4f",
        "多重攻擊：進行兩次撕裂攻擊。"
    ),
    ("Owlbear", "action", "Rend"):(
        "5601c61afd0416db364b1a75bf8050caaba5d426983b8d52337fbb11ee058ce3",
        "撕裂：近戰攻擊+7，觸及5呎；命中造成2d8+5（平均14）揮砍傷害。"
    ),
    ("Troll", "trait", "Loathsome Limbs (4/Day)"):(
        "2f3a8cef34a72da7c5889db922aa5a982034ecb6ab6d3cee3ecb61fb355c89bc",
        "駭人斷肢（每日4次）：任一回合結束時，巨魔若處於重傷且該回合受到至少15點揮砍傷害，便失去一肢，落在其空間並變成巨魔肢體（Troll Limb），於巨魔回合後立即行動。巨魔每缺一肢便承受1級力竭，下次恢復生命值時長出替代肢體。"
    ),
    ("Troll", "trait", "Regeneration"):(
        "d1c66c72c913a2730b0a02d651ebcf102d2f8e950e438fd0e1f8f7cbf1883a32",
        "再生：每次自己回合開始時恢復15生命值。受到酸蝕或火焰傷害後，下次自己的回合此特性失效。只有在自己回合開始時生命值為0且沒有再生時，巨魔才死亡。"
    ),
    ("Troll", "action", "Multiattack"):(
        "8cd08e612631efb7d7851e0e81bb038456ea98160fcfd8932b1ddbcd96d86bda",
        "多重攻擊：進行三次撕裂攻擊。"
    ),
    ("Troll", "action", "Rend"):(
        "b8207d7824d85affc57461958bc24cf6cee8dfd9d8726b26515bbe23ffe14b83",
        "撕裂：近戰攻擊+7，觸及10呎；命中造成2d6+4（平均11）揮砍傷害。"
    ),
    ("Troll", "bonus", "Charge"):(
        "dea22aea4ab6a33a9dee8ab531988d83e6c3a6b417403b775821947d9c685da6",
        "衝鋒：以附贈動作沿直線朝可見的敵人移動，最多自身速度的一半。"
    ),
    ("Werewolf", "trait", "Pack Tactics"):(
        "67cfb90d95ceb1f7bfbb41c84ee4faa2bd6b4ba99bf141851b2bb4a297f4da93",
        "集群戰術：若至少一名狼人的盟友位於目標5呎內，而且該盟友未陷入失能，狼人對該目標的攻擊檢定具有優勢。"
    ),
    ("Werewolf", "action", "Multiattack"):(
        "221da3d8cb9d1ac4dbcfa080b3b1e0522b53be565d11ca62d6b77e372ecab2e6",
        "多重攻擊：抓擊或長弓任意搭配，總共攻擊兩次；可將其中一次替換為啃咬，仍須符合形態限制。"
    ),
    ("Werewolf", "action", "Bite (Wolf or Hybrid Form Only)"):(
        "b977412c7e676991bf57a4616a8b9c6ca984b3ed123f384e53cf05f34a614d38",
        "啃咬（僅狼形或混合形態）：近戰攻擊+5，觸及5呎；命中造成2d8+3（平均12）穿刺傷害。若目標為類人生物，須進行體質豁免 DC12；失敗受到詛咒。受詛咒者若生命值降至0，改為變成由DM控制的狼人，生命值為10。豁免成功後24小時內免疫這隻狼人的詛咒。"
    ),
    ("Werewolf", "action", "Scratch"):(
        "285231276f9544d52ece6426dd55b8e0a5ee8bb4763c7741d0ec79e9743749a3",
        "抓擊：近戰攻擊+5，觸及5呎；命中造成2d6+3（平均10）揮砍傷害。"
    ),
    ("Werewolf", "action", "Longbow (Humanoid or Hybrid Form Only)"):(
        "0def8b78cc2356977ec7778aca6ed8bc43d137b915a14fa5c8cf2cf73fb8e386",
        "長弓（僅類人或混合形態）：遠程攻擊+4，射程150/600呎；命中造成2d8+2（平均11）穿刺傷害。"
    ),
    ("Werewolf", "bonus", "Shape-Shift"):(
        "da35feb59abb664b93c4db29f2b53cb28f4fdb57debabfbf94eaf14cb571f329",
        "變形：以附贈動作變成大型狼人混合形態、中型狼形態或恢復原本類人形態；除體型外數據不變，穿戴及攜帶裝備不變形。"
    ),
    ("Winter Wolf", "trait", "Pack Tactics"):(
        "893e09b8b985a598191cb36d9f3999b0a2bf3d47624228f19b397518865148e7",
        "集群戰術：若至少一名冬狼的盟友位於目標5呎內，而且該盟友未陷入失能，冬狼對該目標的攻擊檢定具有優勢。"
    ),
    ("Winter Wolf", "action", "Bite"):(
        "276409b665af309d2dd8d1294b64ac253fca98cf796a971c5f552a9539c7ccfc",
        "啃咬：近戰攻擊+6，觸及5呎；命中造成2d6+4（平均11）穿刺傷害。大型或更小生物直接陷入倒地。"
    ),
    ("Winter Wolf", "action", "Cold Breath {@recharge 5}"):(
        "ce236fdd9aab59ebdf1b9bdfc3df98384b84cc32cf138cb4c403f5c94b974ca6",
        "寒冷吐息（重充5–6）：15呎錐形範圍內每名生物進行體質豁免 DC12；失敗受到4d8（平均18）寒冷傷害，成功傷害減半。"
    ),
    ("Blink Dog", "action", "Bite"):(
        "bcb58c8f8fc1427247f8ec72642e32ede60b2b186e669d6c0e632d49719ee490",
        "咬擊：近戰攻擊+5，觸及5呎；命中1d4+3（平均5）穿刺傷害。"
    ),
    ("Blink Dog", "bonus", "Teleport {@recharge 4}"):(
        "99e9965bcb38f56661249256e43146fe3a185a7cfb7dc23d7c9ace57e0de8000",
        "傳送（充能4–6）：附贈動作，傳送至40呎內可見且無生物占據的空間。"
    ),
    ("Cockatrice", "action", "Petrifying Bite"):(
        "ed82887b92bb4275c257ad06663670acde7f3a2a1945e9571c21f1cd10e43b9c",
        "石化咬擊：近戰攻擊+3，觸及5呎；命中1d4+1（平均3）穿刺傷害。生物須體質豁免 DC11，首次失敗陷入束縛；若下個回合結束時仍束縛，重擲豁免，成功解除，第二次失敗改為石化24小時。"
    ),
    ("Druid", "action", "Multiattack"):(
        "a484a310ac50cc7cd0c4387ceb1c012e367d66f6a5407707f851a2e7f710454e",
        "多重攻擊：進行兩次藤杖或翠光攻擊，可任意搭配。"
    ),
    ("Druid", "action", "Vine Staff"):(
        "7fc640328807df1684c8fa7998afc12f80f8f48c5a85bbe38db42173229f3057",
        "藤杖：近戰攻擊+5，觸及5呎；命中1d8+3（平均7）鈍擊及1d4（平均2）毒素傷害。"
    ),
    ("Druid", "action", "Verdant Wisp"):(
        "9525cafa30da2189f6e70b2a530ed9a112f83b63f8a4638135c61c220d5f7dd1",
        "翠光：遠程攻擊+5，射程90呎；命中3d6（平均10）光耀傷害。"
    ),
    ("Druid", "spellcasting", "Spellcasting"):(
        "be6c61d060ec926850fe7049337016c56f8e51626a57a283d74e9fdf7a67da49",
        "施法：以感知施法，豁免DC13；隨意施展 Druidcraft、Speak with Animals；每天各2次 Entangle、Thunderwave；每天各1次 Animal Messenger、Longstrider、Moonbeam。"
    ),
    ("Dryad", "trait", "Magic Resistance"):(
        "16611033c86b7592618b6eb24ed9416ea75ded6e0e92ad9e8be0eb7f134ff483",
        "魔法抗性：對抗法術及其他魔法效果的豁免具有優勢。"
    ),
    ("Dryad", "trait", "Speak with Beasts and Plants"):(
        "8bd10dc703fd5fd9c9560e6b73421331fe026b38cc200f8fe9912adbe595e44b",
        "與野獸及植物交談：如同使用共同語言般與野獸、植物溝通。"
    ),
    ("Dryad", "action", "Multiattack"):(
        "47df92b333553f293f14959487f5fdd90b95b25a4165f88215fdca2033808b9c",
        "多重攻擊：進行一次藤鞭或棘刺攻擊，並可使用施法能力施展 Charm Monster。"
    ),
    ("Dryad", "action", "Vine Lash"):(
        "eb58c1af3eb7581218d75adc7ffa3273adb5a0012ab10d28ced053965377a6f3",
        "藤鞭：近戰攻擊+6，觸及10呎；命中1d8+4（平均8）揮砍傷害。"
    ),
    ("Dryad", "action", "Thorn Burst"):(
        "d2021722f2023672d653ac890cfcf5fcc40f75f5d06978c10afbcbc0de0d82d4",
        "棘刺：遠程攻擊+6，射程60呎；命中1d6+4（平均7）穿刺傷害。"
    ),
    ("Dryad", "bonus", "Tree Stride"):(
        "b4cea3f92a8b603cb7c105cc81cbaefadacdc2528b9ae9e0cddd7f027dbd79d1",
        "樹間穿行：在大型或更大樹木5呎內時，可傳送至距該樹60呎內的另一棵大型或更大樹木5呎內的無生物占據空間。"
    ),
    ("Dryad", "spellcasting", "Spellcasting"):(
        "3f47a202398f59b80d9e720e6667c8d80bbb122107be8e6ae52a4bb1601092d6",
        "施法：以魅力施法，豁免DC14，無須材料成分；隨意施展 Animal Friendship、Charm Monster（24小時，重施提前結束）、Druidcraft；每天各1次 Entangle、Pass without Trace。"
    ),
    ("Ettercap", "trait", "Spider Climb"):(
        "6a2d3938c201c6de8180b01860980bc265bd29ef8e5cebac24f52cb0e4176306",
        "蛛行：攀爬困難表面或天花板時無須屬性檢定。"
    ),
    ("Ettercap", "trait", "Web Walker"):(
        "80a80cfcb589acffe5971aeccc18d76cc7adbc3a9e851e0ebe0c0b37a55c0738",
        "蛛網行者：無視蛛網造成的移動限制，得知接觸同一蛛網的其他生物位置。"
    ),
    ("Ettercap", "action", "Multiattack"):(
        "66a1ac03d45a8b7ffd23541f3ada9e02d4323566551bf99b54cf6c63810bac67",
        "多重攻擊：進行一次咬擊與一次爪擊。"
    ),
    ("Ettercap", "action", "Bite"):(
        "f41e27abb2fa92a77a789d13d9e2217e56a8e5d3377bc97da06c48ec6391f7fd",
        "咬擊：近戰攻擊+4，觸及5呎；命中1d6+2（平均5）穿刺及1d4（平均2）毒素傷害，目標中毒至怪物下個回合開始。"
    ),
    ("Ettercap", "action", "Claw"):(
        "d3708be82f8c1c949597f3c38a8e1024ddcd7718b45ffb75934d22f42a03cff2",
        "爪擊：近戰攻擊+4，觸及5呎；命中2d4+2（平均7）揮砍傷害。"
    ),
    ("Ettercap", "action", "Web Strand {@recharge 5}"):(
        "47ef4b8aa2b2f0b5b13c5503a13061a8401c1733e065c206a94f1d136a577d18",
        "蛛絲（充能5–6）：選30呎內一名可見的大型或更小生物，敏捷豁免 DC12；失敗束縛至蛛網摧毀（AC10、HP5、火焰易傷，免疫鈍擊、毒素、心靈傷害）。"
    ),
    ("Ettercap", "bonus", "Reel"):(
        "e6a9cc6af22aada897958d3e5956fb66e05accb7f356b3098f50713fff4d9d67",
        "收絲：將30呎內一名被自己蛛絲束縛的生物直線拉近至多25呎。"
    ),
    ("Green Hag", "trait", "Amphibious"):(
        "5e902f20bc3587976c83bbbffdaaab094cd5c97f4f0cb92eea6a15e800881c81",
        "兩棲：可在空氣和水中呼吸。"
    ),
    ("Green Hag", "trait", "Mimicry"):(
        "8879aa514bd80355d57827538c32d99cda96d5a13affbbbe31958d8f28007139",
        "模仿：可模仿動物叫聲及類人生物語音；聽者須通過感知（洞悉）DC14才辨認是模仿。"
    ),
    ("Green Hag", "action", "Multiattack"):(
        "3ccc91ecb3226c51df5c933ae0b5a2a0e9e230c7a4412961b592e103a7c0d926",
        "多重攻擊：進行兩次爪擊。"
    ),
    ("Green Hag", "action", "Claw"):(
        "1aa67dbaf149b7ab0427c9e590de038fae39f7dd3c79b23b0ade88138a4f7cfa",
        "爪擊：近戰攻擊+6，觸及5呎；命中1d8+4（平均8）揮砍及1d6（平均3）毒素傷害。"
    ),
    ("Green Hag", "spellcasting", "Coven Magic"):(
        "b96c0e00338823c84205ed060bcdb3869181aa8fe8f911851b2ce9313a472600",
        "鬼婆集會魔法：在至少兩名鬼婆盟友30呎內，無須材料，以智力（DC11）按正常施法時間施展 Augury、Find Familiar、Identify、Locate Object、Scrying、Unseen Servant；同一法術再用須長休。"
    ),
    ("Green Hag", "spellcasting", "Spellcasting"):(
        "a9b238b077901c5d57c0f7617c3113edb48864927c89da9dfa05952847c51a58",
        "施法：以感知施法，DC12、法術攻擊+4，無須材料；隨意施展 Dancing Lights、Disguise Self（24小時）、Invisibility（僅自身，隱形時不留痕跡）、Minor Illusion、Ray of Sickness（3環版）。"
    ),
    ("Griffon", "action", "Multiattack"):(
        "a6946a858f148e68d1f8bd5604d69b55f76988ddf86eaa92d105b134093260da",
        "多重攻擊：進行兩次撕裂。"
    ),
    ("Griffon", "action", "Rend"):(
        "28e79dd8c22c1fc8edceb3c247d5b30410cebd04acb4a34ffb2dbda55dc2fcf2",
        "撕裂：近戰攻擊+6，觸及5呎；命中1d8+4（平均8）穿刺傷害。中型或更小生物被兩隻前爪擒抱（逃脫DC14）。"
    ),
    ("Hell Hound", "trait", "Pack Tactics"):(
        "370b99f1bd2864251dcd6be6111d66fb12d550183e6387dfdd55571271232483",
        "集群戰術：目標5呎內有至少一名未失能的盟友時，對目標攻擊檢定具優勢。"
    ),
    ("Hell Hound", "action", "Multiattack"):(
        "5e6de43ab632a966dec793caa2a6386511715107ee8690c48d8eb2e85f5980d9",
        "多重攻擊：進行兩次咬擊。"
    ),
    ("Hell Hound", "action", "Bite"):(
        "8927c41570f3cf9700de9fd2a4b86a7cc612e3b4e45bd52ff9020597757e69a4",
        "咬擊：近戰攻擊+5，觸及5呎；命中1d8+3（平均7）穿刺及1d6（平均3）火焰傷害。"
    ),
    ("Hell Hound", "action", "Fire Breath {@recharge 5}"):(
        "9497aa8e469d6c989a0d295b5156a67f5c948782913d2a0c1589c5b16f9556fb",
        "烈焰吐息（充能5–6）：15呎錐形範圍內每個生物敏捷豁免 DC12；失敗5d6（平均17）火焰傷害，成功半傷。"
    ),
    ("Kobold Warrior", "trait", "Pack Tactics"):(
        "d71a787bc2d8bb964f5472442dbc866ae1a07dd93cf1c611395dbb6fe8e38650",
        "集群戰術：目標5呎內有至少一名未失能的盟友時，對目標攻擊檢定具優勢。"
    ),
    ("Kobold Warrior", "trait", "Sunlight Sensitivity"):(
        "7b6e0bd183b10ceea91817e1bf061b763754b23e66cb67ebfa8ec809061f9713",
        "日照敏感：處於日光時，屬性檢定和攻擊檢定具有劣勢。"
    ),
    ("Kobold Warrior", "action", "Dagger"):(
        "72a1b2f4f0d06270222bb3a353e554252273264ed445cb0f4bb172a5d66b2c1f",
        "匕首：近戰或遠程攻擊+4，觸及5呎或射程20/60呎；命中1d4+2（平均4）穿刺傷害。"
    ),
    ("Mage", "action", "Multiattack"):(
        "9350b511b4ceb0af1356f951a99da68969709480e3479e073d6285bb7d65ee16",
        "多重攻擊：進行三次奧術爆發攻擊。"
    ),
    ("Mage", "action", "Arcane Burst"):(
        "72358352d74835219da631e193d7db4b9b688caede959fce6f899d61924fab58",
        "奧術爆發：近戰或遠程攻擊+6，觸及5呎或射程120呎；命中3d8+3（平均16）力場傷害。"
    ),
    ("Mage", "spellcasting", "Spellcasting"):(
        "58910b27565917d5a0bfac4d379d95ad4eda11855090cf00b5db9b3c50a8348c",
        "施法：以智力施法，DC14；隨意施展 Detect Magic、Light、Mage Armor（已計入AC）、Mage Hand、Prestidigitation；每天各2次 Fireball（4環版）、Invisibility；每天各1次 Cone of Cold、Fly。"
    ),
    ("Mage", "spellcasting", "Misty Step (3/Day)"):(
        "b43887bf275d940ad0d25191a2e1859cbf69ccd442f8240a3e2384789da47820",
        "迷蹤步（每天3次）：附贈動作施展 Misty Step，沿用智力施法。"
    ),
    ("Mage", "spellcasting", "Protective Magic (3/Day)"):(
        "9aee5839027004d826ae193ea493d93613e945000b61f172105512f9c343d17b",
        "防護魔法（每天共3次）：符合相應施法觸發條件時以反應施展 Counterspell 或 Shield，沿用智力施法。"
    ),
    ("Phase Spider", "trait", "Ethereal Sight"):(
        "4c1975938c5a6b8edd1bf056b14c187bd4fd2e01b841bbe6ebfecfa3e90ccadf",
        "靈界視覺：在物質位面時可看入靈界60呎，反之亦然。"
    ),
    ("Phase Spider", "trait", "Spider Climb"):(
        "90ec836be94f47d6770ee04fa425402b7a5cf6d50945d1840e34347d1c1188be",
        "蛛行：攀爬困難表面或天花板時無須屬性檢定。"
    ),
    ("Phase Spider", "trait", "Web Walker"):(
        "69575bf4f2b428a266328777dd4d4a3d3c67e70e8b912a1572aeee081366994f",
        "蛛網行者：無視蛛網造成的移動限制，得知接觸同一蛛網的其他生物位置。"
    ),
    ("Phase Spider", "action", "Multiattack"):(
        "b9ec3e4c4a166ea2917afce77449729bb8578e78875b6db68aeb7a29c735ae53",
        "多重攻擊：進行兩次咬擊。"
    ),
    ("Phase Spider", "action", "Bite"):(
        "74a2f5e2f1a5e8c1d369ab631f776733f764180ddd79e1229ccecf0ee66e6ec4",
        "咬擊：近戰攻擊+5，觸及5呎；命中1d10+3（平均8）穿刺及2d8（平均9）毒素傷害。若此傷害使目標HP降至0，目標穩定並中毒1小時；中毒期間同時麻痺。"
    ),
    ("Phase Spider", "bonus", "Ethereal Jaunt"):(
        "0ba8e71e0bb61edbd37f9783cde164e7b4c926d2caf9903b7590aee0b7447ac1",
        "靈界穿行：附贈動作在物質位面與靈界之間傳送。"
    ),
    ("Priest", "action", "Multiattack"):(
        "7107cfaef4556863960222eb989f5a3ce289ec7906428453641e669e19138477",
        "多重攻擊：進行兩次硬頭錘或光焰攻擊，可任意搭配。"
    ),
    ("Priest", "action", "Mace"):(
        "0e90658c3069621ff93e1aebbc61831d86f04c430b33bf963e63e7e7970f9b8b",
        "硬頭錘：近戰攻擊+5，觸及5呎；命中1d6+3（平均6）鈍擊及2d4（平均5）光耀傷害。"
    ),
    ("Priest", "action", "Radiant Flame"):(
        "db5b7e2ed6f541363246e4e4c6f854cec68d4a60822cf09249dc605dd1cfe12b",
        "光焰：遠程攻擊+5，射程60呎；命中2d10（平均11）光耀傷害。"
    ),
    ("Priest", "spellcasting", "Spellcasting"):(
        "c310ceed5e296cac3f881d25b7ceb4ff17dfaab98cd436bf0560059a5b160d2d",
        "施法：以感知施法；隨意施展 Light、Thaumaturgy；每天1次 Spirit Guardians。"
    ),
    ("Priest", "spellcasting", "Divine Aid (3/Day)"):(
        "c50d93260ac1c1a6181635c85720b4e56ec368ca54600565570bd4a068c2ceb2",
        "神聖支援（每天共3次）：附贈動作施展 Bless、Dispel Magic、Healing Word 或 Lesser Restoration，沿用感知施法。"
    ),
    ("Priest Acolyte", "action", "Mace"):(
        "f221fe5bf8e4f7e78016dfded178f8ce436d543d251ddfab5bc6b5b48a5da1d9",
        "硬頭錘：近戰攻擊+4，觸及5呎；命中1d6+2（平均5）鈍擊及1d4（平均2）光耀傷害。"
    ),
    ("Priest Acolyte", "action", "Radiant Flame"):(
        "16b5053bd2e3a0b4874c029b1a4cb3b850f33f6980b25cab4d2ecb78d3e4efdf",
        "光焰：遠程攻擊+4，射程60呎；命中2d6（平均7）光耀傷害。"
    ),
    ("Priest Acolyte", "spellcasting", "Spellcasting"):(
        "f833345838d6e10cf50ced3cbeb2f0f11a3ea760d5396ac4567b762200bd8800",
        "施法：以感知施法；隨意施展 Light、Thaumaturgy。"
    ),
    ("Priest Acolyte", "spellcasting", "Divine Aid (1/Day)"):(
        "72f4a3cc635a5db3c4825e51b39544b47a799ded3d0bdb56940d0d14d4ee40cf",
        "神聖支援（每天共1次）：附贈動作施展 Bless、Healing Word 或 Sanctuary，沿用感知施法。"
    ),
    ("Satyr", "trait", "Magic Resistance"):(
        "3916fe9696c700fb9857276a5c45bb2aa6efc346de98dc18bb94c5649e552c89",
        "魔法抗性：對抗法術及其他魔法效果的豁免具有優勢。"
    ),
    ("Satyr", "action", "Hooves"):(
        "44814c19aab26b53cf0525c9668d0653f5d305710d78ef57d82999360513aa0a",
        "蹄擊：近戰攻擊+5，觸及5呎；命中1d4+3（平均5）鈍擊傷害，若為中型或更小生物，將目標直線推離至多10呎。"
    ),
    ("Satyr", "action", "Mockery"):(
        "fba17c46fd334a5968c13daa4f6cf9a3c5d8ee638274871878f9ea8891929065",
        "嘲弄：選90呎內一名可見生物，感知豁免DC12；失敗1d6+2（平均5）心靈傷害。"
    ),
    ("Sea Hag", "trait", "Amphibious"):(
        "5e902f20bc3587976c83bbbffdaaab094cd5c97f4f0cb92eea6a15e800881c81",
        "兩棲：可在空氣和水中呼吸。"
    ),
    ("Sea Hag", "trait", "Vile Appearance"):(
        "9aa89dae8e85ef1430d1920d222fb5c756250adf535fc3902e9d72ed020e4668",
        "駭人外貌：野獸或類人生物在鬼婆30呎內開始回合且看見其真貌，須感知豁免DC11；失敗恐懼至自己下回合開始；成功後24小時免疫這隻鬼婆的外貌能力。"
    ),
    ("Sea Hag", "action", "Claw"):(
        "285231276f9544d52ece6426dd55b8e0a5ee8bb4763c7741d0ec79e9743749a3",
        "爪擊：近戰攻擊+5，觸及5呎；命中2d6+3（平均10）揮砍傷害。"
    ),
    ("Sea Hag", "action", "Death Glare {@recharge 5}"):(
        "d6fa34a3367b1bf1b3047e046e129226bc59acb2e6b92d07a74a9b11f4e30f95",
        "死亡凝視（充能5–6）：選30呎內一名可見且恐懼的生物，感知豁免DC11；失敗且HP不超過20時直接降至0，否則受3d8（平均13）心靈傷害。"
    ),
    ("Sea Hag", "spellcasting", "Coven Magic"):(
        "b96c0e00338823c84205ed060bcdb3869181aa8fe8f911851b2ce9313a472600",
        "鬼婆集會魔法：在至少兩名鬼婆盟友30呎內，無須材料，以智力（DC11）按正常施法時間施展 Augury、Find Familiar、Identify、Locate Object、Scrying、Unseen Servant；同一法術再用須長休。"
    ),
    ("Sea Hag", "spellcasting", "Illusory Appearance"):(
        "26efc08d985ed22c86d40653e09dca99ec262f9960dfdddf8254bfcc8f45d91e",
        "幻象外貌：以體質施法（DC13）施展 Disguise Self，持續24小時。"
    ),
    ("Shadow", "trait", "Amorphous"):(
        "f1f03a6459bfbc5c07da7e281dce8369e0264382abe378309bd4fe18118b7c3e",
        "無定形：可通過窄至1吋的空間，無須額外移動力。"
    ),
    ("Shadow", "trait", "Sunlight Weakness"):(
        "8cba53b3d8168637e154db4bb88e59a84632b4bc826f6382fc50cea21e462fcc",
        "日光弱點：處於日光時所有D20檢定具劣勢。"
    ),
    ("Shadow", "action", "Draining Swipe"):(
        "e55954169f1e54e700bd058792d6457e825acec69f38b672ff7517f81138b40b",
        "吸取爪擊：近戰攻擊+4，觸及5呎；命中1d6+2（平均5）暗蝕傷害且力量值降低1d4；力量因此降至0即死亡。若類人生物被此攻擊殺死，1d4小時後屍體升起一道陰影。"
    ),
    ("Shadow", "bonus", "Shadow Stealth"):(
        "2d4a3a986d5758e7a3302cf6f15396dc13ff666915c20cce00c8e8380d0868a4",
        "暗影潛行：處於微光或黑暗時，可用附贈動作躲藏。"
    ),
    ("Shrieker Fungus", "reaction", "Shriek"):(
        "8556ad40d111510472c9180d433785e01162aff43bf8a2cb5af7198d2662548d",
        "尖叫：生物或明亮光源移動至30呎內時，以反應尖叫，300呎內可聽見，持續1分鐘或直到自身死亡。"
    ),
    ("Violet Fungus", "action", "Multiattack"):(
        "fabba982644ae463d545f84b8f6df76a467b027962ddfe9dd996b7334bad9cb0",
        "多重攻擊：進行兩次腐敗觸碰。"
    ),
    ("Violet Fungus", "action", "Rotting Touch"):(
        "4dff4432407f018d51c44a361ed4700f582130b7a5b0dd361e5cdad25aa21439",
        "腐敗觸碰：近戰攻擊+2，觸及10呎；命中1d8（平均4）暗蝕傷害。"
    ),
    ("Sprite", "action", "Needle Sword"):(
        "6e577fbf53e5fd2d1d8c4e6205b22bb3caff3a2a187642473863f115f7262c1f",
        "針劍：近戰攻擊+6，觸及5呎；命中1d4+4（平均6）穿刺傷害。"
    ),
    ("Sprite", "action", "Enchanting Bow"):(
        "1e45d86f40ed5e30ff6a586f445467e751a7d9c855be4839d36328b7bfd812f2",
        "魅惑弓：遠程攻擊+6，射程40/160呎；命中1點穿刺傷害，目標魅惑至精靈下個回合開始。"
    ),
    ("Sprite", "action", "Heart Sight"):(
        "e471761b2122aa9027ffc37c3c8f75f59fe98aa0ce3f3eff3c1bce45f342baf7",
        "窺心：選5呎內一名可見生物，魅力豁免DC10；天界生物、邪魔、不死生物自動失敗；失敗則精靈得知該生物的情緒與陣營。"
    ),
    ("Sprite", "spellcasting", "Invisibility"):(
        "e39aeab6f443274ea4185dec5581ab8abd7bec6a29bd9781624de7ab5f814d38",
        "隱形：以魅力施法，無須任何施法成分，只對自身施展 Invisibility。"
    ),
    ("Warrior Infantry", "trait", "Pack Tactics"):(
        "5ae8a44e0d6ac64d1b7b3811f206a68583a316f022927faaea04d40a894b362a",
        "集群戰術：目標5呎內有至少一名未失能的盟友時，對目標攻擊檢定具優勢。"
    ),
    ("Warrior Infantry", "action", "Spear"):(
        "84ae4215454b20b8a8902619962b743d7bbc19b0091543ccf28febdc570a7466",
        "長矛：近戰或遠程攻擊+3，觸及5呎或射程20/60呎；命中1d6+1（平均4）穿刺傷害。"
    ),
    ("Warrior Veteran", "action", "Multiattack"):(
        "10fc1e04156431a30bf19d95baa81708ac7f4bb7521ffb64e242f95a518243b7",
        "多重攻擊：進行兩次巨劍或重弩攻擊。"
    ),
    ("Warrior Veteran", "action", "Greatsword"):(
        "285231276f9544d52ece6426dd55b8e0a5ee8bb4763c7741d0ec79e9743749a3",
        "巨劍：近戰攻擊+5，觸及5呎；命中2d6+3（平均10）揮砍傷害。"
    ),
    ("Warrior Veteran", "action", "Heavy Crossbow"):(
        "7071531159fc3f3fb3084704f3d50d4bb010dc55dc961be1e36f7df184026526",
        "重弩：遠程攻擊+3，射程100/400呎；命中2d10+1（平均12）穿刺傷害。"
    ),
    ("Warrior Veteran", "reaction", "Parry"):(
        "2d09ccb752efaffd96f8d6e913b568f5ea5ec33460168c6f70b93e6933d640a3",
        "格擋：持武器時被近戰攻擊檢定命中，可用反應讓自己對該次攻擊的AC+2，可能令其未命中。"
    ),
    ("Wight", "trait", "Sunlight Sensitivity"):(
        "b1ba6c8a2958a957e121a58c1a8acc83a4ad9cbc972124f2d85258929267c1dd",
        "日照敏感：處於日光時，屬性檢定與攻擊檢定具有劣勢。"
    ),
    ("Wight", "action", "Multiattack"):(
        "b70537bc4cdef07bb86fcc007fe050969b57f39cba20227ca5ac497d422175d4",
        "多重攻擊：進行兩次暗蝕劍或暗蝕弓攻擊，可任意搭配；其中一次可替換為吸取生命。"
    ),
    ("Wight", "action", "Necrotic Sword"):(
        "1b9f477d86b570c10ce6ac23c17072fc573b80738fb364c2698663acfe4eeba5",
        "暗蝕劍：近戰攻擊+4，觸及5呎；命中1d8+2（平均6）揮砍及1d8（平均4）暗蝕傷害。"
    ),
    ("Wight", "action", "Necrotic Bow"):(
        "853906465ad78d4fba03d46ba049331d7da6769c0c544d3fcdc725ae5742ef61",
        "暗蝕弓：遠程攻擊+4，射程150/600呎；命中1d8+2（平均6）穿刺及1d8（平均4）暗蝕傷害。"
    ),
    ("Wight", "action", "Life Drain"):(
        "612d65dddfffb27917f2e939667d4d7126b740b5c61738a13990b8181abdde64",
        "吸取生命：5呎內一名生物體質豁免DC13；失敗1d8+2（平均6）暗蝕傷害且生命值上限減少同等數值。被此攻擊殺死的類人生物24小時後化為受其控制的殭屍，除非復活或屍體被摧毀；同時最多控制12隻殭屍。"
    ),
    ("Air Elemental", "trait", "Air Form"):(
        "08e6f21e4f539b4dffb382f98d4f94a322864a6b7d026dabee7760e1c4b83af6",
        "氣態：可進入生物所在空間並停留；通過窄至1吋的空間不需額外移動力。"
    ),
    ("Air Elemental", "action", "Multiattack"):(
        "a6ffba21e5c01b6fa38b6b4477d6d087b2940c9c05bb2c3245e169234551770f",
        "多重攻擊：進行兩次雷鳴重擊。"
    ),
    ("Air Elemental", "action", "Thunderous Slam"):(
        "a5992f3001e89cbecb460b2809cdd53c1731d1322a6cb72be3906ef48f2e7469",
        "雷鳴重擊：近戰攻擊+8，觸及10呎；命中2d8+5（平均14）雷鳴傷害。"
    ),
    ("Air Elemental", "action", "Whirlwind {@recharge 4}"):(
        "150ed20337645e12d373b3b231d63bbb2daa8cad8497a58c6932094672b9e595",
        "旋風（充能4–6）：選自身空間內一名中型或更小生物，力量豁免DC13；失敗4d10+2（平均24）雷鳴傷害、直線推離至多20呎並倒地；成功僅半傷。"
    ),
    ("Black Pudding", "trait", "Amorphous"):(
        "fe4ca68697facb53b680a5978569e8435c31558a11d54f40a8d502a4a227b3c0",
        "無定形：通過窄至1吋的空間不需額外移動力。"
    ),
    ("Black Pudding", "trait", "Corrosive Form"):(
        "a414b38ec9158b70e9c2b4a7a9c8249dfe104ecda2bfa08978a43e81ebc472ce",
        "腐蝕形態：以近戰攻擊命中者受1d8（平均4）酸蝕傷害；造成傷害的非魔法彈藥立即毀壞。非魔法武器造成傷害且接觸本體後，攻擊檢定累積−1，達−5即摧毀；修補術可移除減值。1分鐘可腐蝕2呎非魔法木材或金屬。"
    ),
    ("Black Pudding", "trait", "Spider Climb"):(
        "1d8b11a71f0e7868d7170c25fd8531b7c9193e02ac9bc2c72cd7bf3f7207ac67",
        "蛛行：攀爬困難表面或天花板無需屬性檢定。"
    ),
    ("Black Pudding", "action", "Dissolving Pseudopod"):(
        "226d27b34d3888284bf7f452a96d3b8e239d291e0d2c07f430764c16f22d714e",
        "溶解偽足：近戰攻擊+5，觸及10呎；命中4d6+3（平均17）酸蝕傷害。目標穿戴的非魔法護甲提供AC減1，降至10即摧毀；修補術可移除減值。"
    ),
    ("Black Pudding", "reaction", "Split"):(
        "b8ace2a1f109c56d0a6c7f8940fc2680d099510351f1ba5f7259d6634f9e1e83",
        "分裂：大型或中型且HP至少10時，陷入重傷（Bloodied）狀態或受到閃電、揮砍傷害可用反應分裂成兩個小一級的黑布丁怪，各分原HP一半（向下取整），沿用其先攻。"
    ),
    ("Bulette", "action", "Multiattack"):(
        "8975b52d7dccb7227638bafaef11373cc40685ba5a218b391da7417e6281526a",
        "多重攻擊：進行兩次咬擊。"
    ),
    ("Bulette", "action", "Bite"):(
        "531504e4e3d13245005b1021450365a9116e368ea12180b0c86f914b296752c6",
        "咬擊：近戰攻擊+7，觸及5呎；命中2d12+4（平均17）穿刺傷害。"
    ),
    ("Bulette", "action", "Deadly Leap"):(
        "1510e649b4b2ee4e7c1e6d36172cb21480b093d0e8b7e0e5889eb5241659fd3c",
        "致命跳躍：花費5呎移動力，跳至15呎內有一名以上大型或更小生物的空間；該空間內每名生物敏捷豁免DC15。失敗3d12（平均19）鈍擊傷害並倒地；成功半傷，並被直線推離5呎。"
    ),
    ("Bulette", "bonus", "Leap"):(
        "3a5f5cae610c96203bafe41e26aa3d82b2f3dfeeb753d51cf10cd3008cb7a9f6",
        "跳躍：花費10呎移動力，跳至多30呎。"
    ),
    ("Chuul", "trait", "Amphibious"):(
        "d5fdacbd9759da138a5155bf654cb0b074f01bc4558884c364d0ec49807a7829",
        "兩棲：可在空氣與水中呼吸。"
    ),
    ("Chuul", "trait", "Sense Magic"):(
        "bca2a20c2c6680fdeeadfa6d6133fdec37da694847df2fdc8cc3504a4d9ae5d0",
        "感知魔法：偵測自身120呎內的魔法，其餘依 Detect Magic 法術運作，但此特性本身不是魔法。"
    ),
    ("Chuul", "action", "Multiattack"):(
        "a439243e5efbd9d11fe51d7ac21de80bf880dacd0777f75f0147bab0edbe4873",
        "多重攻擊：進行兩次鉗擊，並使用麻痺觸鬚。"
    ),
    ("Chuul", "action", "Pincer"):(
        "5f63b3bd8b00962b3d16f3fc66132c289e4ed8280458f027d0c319f1cdc0328f",
        "鉗擊：近戰攻擊+6，觸及10呎；命中1d10+4（平均9）鈍擊傷害。大型或更小生物被其中一隻鉗擒抱（逃脫DC14）。"
    ),
    ("Chuul", "action", "Paralyzing Tentacles"):(
        "54a420346fc15196ef2648c4b384752bee07e3e5e77bc84de306b63a05ac88f4",
        "麻痺觸鬚：選一名被自身擒抱的生物，體質豁免DC13；失敗中毒並麻痺，每回合結束重擲，成功解除，1分鐘後自動成功。"
    ),
    ("Commoner", "trait", "Training"):(
        "0ad7fcaa472cfec6d1b8da23d572000d80cfb91edc11ec01519a9cdda48d122f",
        "訓練：由GM選一項技能熟練；使用該技能的屬性檢定具有優勢。"
    ),
    ("Commoner", "action", "Club"):(
        "f62c965edba19ae96c9a5724774077731b9a0a8dc6e05350b158b455bf3f6e39",
        "木棒：近戰攻擊+2，觸及5呎；命中1d4（平均2）鈍擊傷害。"
    ),
    ("Doppelganger", "action", "Multiattack"):(
        "1c08dab097119228f9264aaf19d9105a48dce2c6219120f0244707380743f329",
        "多重攻擊：進行兩次重擊，若可使用則另用駭人面貌。"
    ),
    ("Doppelganger", "action", "Slam"):(
        "a65bdbf811fd774887f06dc66d4353ef45c468de25730c381ec22a59ee48b250",
        "重擊：近戰攻擊+6，觸及5呎；每場戰鬥第一輪的此攻擊具優勢；命中2d6+4（平均11）鈍擊傷害。"
    ),
    ("Doppelganger", "action", "Unsettling Visage {@recharge}"):(
        "52f1c7a5fc022d7c806a434ef912bcb4b387a65e560d0881cda785227c650e99",
        "駭人面貌（充能6）：自身15呎光環內能看見它的每名生物感知豁免DC12；失敗陷入恐懼，每回合結束重擲，成功解除，1分鐘後自動成功。"
    ),
    ("Doppelganger", "bonus", "Shape-Shift"):(
        "fa65e3f8d9b67d0065b53d14079c108d7d59a42cb576b31a779eea2b6ed883be",
        "變形：化為中型或小型類人生物，或恢復真身；除體型外數值不變，穿戴及攜帶裝備不變形。"
    ),
    ("Doppelganger", "spellcasting", "Read Thoughts"):(
        "10f9e0bc0c6b70b1b02e8037dff0b8394b319c5c964ac0aa9891eb3701b2db41",
        "讀心：以魅力施展 Detect Thoughts（DC12），不需任何施法成分。"
    ),
    ("Ettin", "action", "Multiattack"):(
        "075549c19a1588c1f0a0776509ade5e3c8047df6e57aa9c6b48becd3d7494ec7",
        "多重攻擊：進行一次戰斧攻擊及一次晨星錘攻擊。"
    ),
    ("Ettin", "action", "Battleaxe"):(
        "7fb3c3841bc4301fd0df7e07bc727eb40aef5d077010fec8cada75ad3670a14f",
        "戰斧：近戰攻擊+7，觸及5呎；命中2d8+5（平均14）揮砍傷害。大型或更小生物倒地。"
    ),
    ("Ettin", "action", "Morningstar"):(
        "dfb1515cad77a9a7a9f5a19b9742a4ca570d2638e7f1b4bfda7a516263a4638d",
        "晨星錘：近戰攻擊+7，觸及5呎；命中2d8+5（平均14）穿刺傷害；目標在自己下回合結束前的下一次攻擊檢定具劣勢。"
    ),
    ("Giant Scorpion", "action", "Multiattack"):(
        "f5e7456e580e53bcf19b83c16119ebccc75a8443b3f06fd8a43f567cae3549e8",
        "多重攻擊：進行兩次鉗擊與一次螫刺。"
    ),
    ("Giant Scorpion", "action", "Claw"):(
        "dc1c18245115869290686558e917d703fe35603d87cf6d6903aa8a81e4447151",
        "鉗擊：近戰攻擊+5，觸及5呎；命中1d6+3（平均6）鈍擊傷害，大型或更小生物被其中一隻鉗擒抱（逃脫DC13）。"
    ),
    ("Giant Scorpion", "action", "Sting"):(
        "cfee2aa93b5a951b54dbbd1809d6cecad413f0a040eb69fae17cc1e8cada8526",
        "螫刺：近戰攻擊+5，觸及5呎；命中1d8+3（平均7）穿刺及2d10（平均11）毒素傷害。"
    ),
    ("Gibbering Mouther", "trait", "Aberrant Ground"):(
        "a3cc1aae2916c54ccebdf819c2e37aad8488d418ce61e78ceec47935a1637c5b",
        "異常地面：以自身為中心的10呎光環內地面為困難地形。"
    ),
    ("Gibbering Mouther", "trait", "Gibbering"):(
        "163dec50924825ac210c160148d7c3b6ed7bc04547d551323b5ec80673b3daf8",
        "胡言亂語：未失能時喋喋不休；生物在其20呎內開始回合且它正在說話，感知豁免DC10。失敗擲1d8決定當回合：1–4無所作為；5–6不能用動作或附贈動作，將所有移動力用於隨機方向移動；7–8隨機近戰攻擊觸及內一名生物，無法攻擊則無所作為。"
    ),
    ("Gibbering Mouther", "action", "Bite"):(
        "6d74950e9af38f2c6e8a39fa7934859273637ad17eb1a922af361537fd6520fa",
        "咬擊：近戰攻擊+2，觸及5呎；命中2d6（平均7）穿刺傷害，中型或更小生物倒地。被這次攻擊降至0HP即死亡，屍體被吸收，僅留裝備。"
    ),
    ("Gibbering Mouther", "action", "Blinding Spittle {@recharge 5}"):(
        "29ace7b6ce29165b35c8f378e2028cf16a31297576ff5b3fa97564931d834b6f",
        "致盲唾液（充能5–6）：以30呎內一點為中心、半徑10呎球形範圍每名生物敏捷豁免DC10；失敗2d6（平均7）光耀傷害並目盲至怪物下個回合結束。"
    ),
    ("Gorgon", "action", "Gore"):(
        "fb3f2bfc29c93a35e39ea49a0d96f8edb2714cd44b40ad649e88e18214ed4a56",
        "角撞：近戰攻擊+8，觸及5呎；命中2d12+5（平均18）穿刺傷害。如果目標大型或更小，且命中前立即直線靠近至少20呎，目標倒地。"
    ),
    ("Gorgon", "action", "Petrifying Breath {@recharge 5}"):(
        "5a923e75fa85fd9fa13672fc8b233babafeb53c862486e5339531c4655b0988b",
        "石化吐息（充能5–6）：30呎錐形內每名生物體質豁免DC15；首次失敗束縛，下回合結束時仍束縛則重擲，成功解除，第二次失敗改成石化。"
    ),
    ("Gorgon", "bonus", "Trample"):(
        "618b7505d27e0ef9cb65d0486ef2c8cf1463e972cfbf83cc376663ca8550c408",
        "踐踏：5呎內一名倒地生物敏捷豁免DC16；失敗2d10+5（平均16）鈍擊傷害，成功半傷。"
    ),
    ("Grimlock", "action", "Bone Cudgel"):(
        "5ee4e3f85b277d998a2038a3ba188faa6ea5f562b42eef04713435898e8df68d",
        "骨棒：近戰攻擊+5，觸及5呎；命中1d6+3（平均6）鈍擊及1d4（平均2）心靈傷害。"
    ),
    ("Magmin", "trait", "Death Burst"):(
        "8d866fc25ab2961239f9bce3bc144300cef76150e959c982e428c0f62fb21a87",
        "死亡爆炸：死亡時自身10呎光環內每名生物敏捷豁免DC11，失敗2d6（平均7）火焰傷害，成功半傷。"
    ),
    ("Magmin", "action", "Touch"):(
        "052c7789bb01c15fe6c9f31d48296ec350c71ac14427ac5946295a3584e359ae",
        "灼熱觸碰：近戰攻擊+4，觸及5呎；命中2d4+2（平均7）火焰傷害；若目標為生物或未穿戴、未攜帶的可燃物，開始燃燒。"
    ),
    ("Magmin", "bonus", "Ignited Illumination"):(
        "ab4f1764e28bc9ed8cbaeebc3165727de43e502d551f458073b946cf86df81b5",
        "燃燒照明：可點燃自身或熄火；燃燒時半徑10呎明亮光照、再向外10呎微光。"
    ),
    ("Manticore", "action", "Multiattack"):(
        "8e13d2ef238ddf934654c128421cefa951c2dc5f3e66bf3b50036691c3b98359",
        "多重攻擊：進行三次撕裂或尾刺攻擊，可任意搭配。"
    ),
    ("Manticore", "action", "Rend"):(
        "6f5ca28da6e8504862afca529039f1ee1ea211d35a97dd756d020ae75880c5c4",
        "撕裂：近戰攻擊+5，觸及5呎；命中1d8+3（平均7）揮砍傷害。"
    ),
    ("Manticore", "action", "Tail Spike"):(
        "94fde8c601eb17ed8a212a3be31a0f9c5ab28e5652abeb2e5c7198f7120413d2",
        "尾刺：遠程攻擊+5，射程100/200呎；命中1d8+3（平均7）穿刺傷害。"
    ),
    ("Nightmare", "trait", "Confer Fire Resistance"):(
        "35093f090ab484e10f33e2f44060375b2448da3840ae1028ee4340e66ed5b038",
        "賦予火焰抗性：可讓騎乘自身的騎手獲得火焰傷害抗性。"
    ),
    ("Nightmare", "trait", "Illumination"):(
        "ad926b48196e89689792c76c5ee2a9ae204701d1838589d2f44db60715f6693e",
        "照明：半徑10呎明亮光照、再向外10呎微光。"
    ),
    ("Nightmare", "action", "Hooves"):(
        "30e250f1174c588b75b65e8172cfb7e25861cf41471d41d4a1747495d158866a",
        "蹄擊：近戰攻擊+6，觸及5呎；命中2d8+4（平均13）鈍擊及3d6（平均10）火焰傷害。"
    ),
    ("Nightmare", "action", "Ethereal Stride"):(
        "8ca311a506e6f19b7e124bbfa36e69061edb8e402bb73568eb2adbe7c6234bf3",
        "靈界穿行：自身和5呎內至多三名自願生物從物質位面傳送至靈界，或反向傳送。"
    ),
    ("Noble", "action", "Rapier"):(
        "a8dd743aadabf06e8aefedaee7915154396c34d056e2d1a5546b76f1e8bcf367",
        "刺劍：近戰攻擊+3，觸及5呎；命中1d8+1（平均5）穿刺傷害。"
    ),
    ("Noble", "reaction", "Parry"):(
        "2e31b6ec4a8e81875d6f6efba5b643df6bd95d00c7ecf1e96ac24dbfd7df02a4",
        "格擋：持武器時被近戰攻擊檢定命中，可用反應使對該次攻擊AC+2，可能使其未命中。"
    ),
    ("Otyugh", "action", "Multiattack"):(
        "0fb3d8998be0362a6a22ad87a81146aee7a132f1aacc36e5467cce4aa7691c4d",
        "多重攻擊：進行一次咬擊及兩次觸手攻擊。"
    ),
    ("Otyugh", "action", "Bite"):(
        "0948664909eddb0a158b7a051f3dc1c21eccbdf1885ce19250aecd0aac93ee38",
        "咬擊：近戰攻擊+6，觸及5呎；命中2d8+3（平均12）穿刺傷害並中毒。中毒目標每完成長休進行體質豁免DC15；失敗生命值上限減少1d10（平均5），中毒解除前不恢復；成功解除中毒。"
    ),
    ("Otyugh", "action", "Tentacle"):(
        "97f73b7922a20080c22be3188babf5945d98c9cb5e4256db7223e01e306eb260",
        "觸手：近戰攻擊+6，觸及10呎；命中2d8+3（平均12）穿刺傷害，中型或更小生物被兩條觸手中的一條擒抱（逃脫DC13）。"
    ),
    ("Otyugh", "action", "Tentacle Slam"):(
        "1522739f83b859451459780c4c3f2038b47a80739b0ec0a11dc8fd45874a432d",
        "觸手摔擊：每名被自身擒抱的生物進行體質豁免DC14；失敗3d8+3（平均16）鈍擊傷害並震懾至怪物下回合開始；成功僅半傷。"
    ),
    ("Pirate", "action", "Multiattack"):(
        "11b081e3f888dfaab0e792848a7783309a9004c8efcd0ff565b46dcbf31a7d6e",
        "多重攻擊：進行兩次匕首攻擊，其中一次可換成魅力風采。"
    ),
    ("Pirate", "action", "Dagger"):(
        "e89f38007ab44c2b47b5038ffe4f4b596667eb7a09e04fac2fa68b7b91c09911",
        "匕首：近戰或遠程攻擊+5，觸及5呎或射程20/60呎；命中1d4+3（平均5）穿刺傷害。"
    ),
    ("Pirate", "action", "Enthralling Panache"):(
        "39e96bbba29b70b74b7ea45bb7f4fb419d22e4d911c4fd837fd1b0f46cc5f5ce",
        "魅力風采：選30呎內一名可見生物，感知豁免DC12；失敗魅惑至海盜下回合開始。"
    ),
    ("Pirate Captain", "action", "Multiattack"):(
        "e48a44efc93af00cd5fa84710ab8fcac0d1087d809ea8bd374d7ccb40d50e3e6",
        "多重攻擊：進行三次刺劍或手槍攻擊，可任意搭配。"
    ),
    ("Pirate Captain", "action", "Rapier"):(
        "b21e0e1d7585145f5d9a85f029d3baa7e1fc0512dcfb67949f47ed46be2824ba",
        "刺劍：近戰攻擊+7，觸及5呎；命中2d8+4（平均13）穿刺傷害，海盜本回合結束前的下一次攻擊檢定具優勢。"
    ),
    ("Pirate Captain", "action", "Pistol"):(
        "ea332d943914efd517efe61dbb36a2116a6178fec6f901a76e6614ea1f129123",
        "手槍：遠程攻擊+7，射程30/90呎；命中2d10+4（平均15）穿刺傷害。"
    ),
    ("Pirate Captain", "bonus", "Captain's Charm"):(
        "e446501e1434fc2f197db602ad8000336e9cdca7e3a51f63da45597734c5f366",
        "船長魅惑：選30呎內一名可見生物，感知豁免DC14；失敗魅惑至船長下回合開始。"
    ),
    ("Pirate Captain", "reaction", "Riposte"):(
        "d8c8e4c3bd742a41fbe9c3a59e8013b3543a24573ed4128934921e6f8f8ce88d",
        "格擋反擊：持武器時被近戰攻擊檢定命中，用反應讓對該次攻擊AC+3，若使攻擊未命中且攻擊者在觸及內，以刺劍反擊一次。"
    ),
    ("Roper", "trait", "Spider Climb"):(
        "86af97df6ebc689eae25b3724591c0414a78e918ccd9ade4cf5faa991425707d",
        "蛛行：攀爬困難表面或天花板無需屬性檢定。"
    ),
    ("Roper", "action", "Multiattack"):(
        "930fc4580529630aff12afccf2bb684673e791de4a809a790542a00f8e71fe01",
        "多重攻擊：進行兩次觸手攻擊，使用收卷，再進行兩次咬擊。"
    ),
    ("Roper", "action", "Bite"):(
        "39ce177d5c0362a0487ddd42cda3ecad4941161581a52db4cb446977277f559e",
        "咬擊：近戰攻擊+7，觸及5呎；命中3d8+4（平均17）穿刺傷害。"
    ),
    ("Roper", "action", "Tentacle"):(
        "b438d04f1832f7115031ed7f608937344256e06ef80c8eefb294f15bb3904822",
        "觸手：近戰攻擊+7，觸及60呎；命中則被六條觸手之一擒抱（逃脫DC14），擒抱期間中毒。觸手可被摧毀（AC20、HP10、免疫毒素和心靈），摧毀即釋放目標，不傷本體，下回合開始時再生。"
    ),
    ("Roper", "action", "Reel"):(
        "59d9ed3d0d20c6d3e4718f2b27fa48ba73c79d3bd324c21f54cba256aa873ce0",
        "收卷：將每個被自身擒抱的生物直線拉近至多30呎。"
    ),
    ("Shambling Mound", "trait", "Lightning Absorption"):(
        "dfff7a7d6c77fbd485d01b8b346246f72d777654c617ab2fe6c6c154f58b20c6",
        "閃電吸收：受到閃電傷害時恢復等於該傷害量的生命值。"
    ),
    ("Shambling Mound", "action", "Multiattack"):(
        "b2e6ff9c13c50d5fe8bc9dad7f50fdf7d2cb561f42138df430f1597ece16baff",
        "多重攻擊：進行三次帶電藤鬚攻擊，可替換其中一次為吞噬。"
    ),
    ("Shambling Mound", "action", "Charged Tendril"):(
        "d834d51cc4cd5ab022264ec56e3e26f3fda434914f2bda57b2c056bf8bffa644",
        "帶電藤鬚：近戰攻擊+7，觸及10呎；命中1d6+4（平均7）鈍擊及2d4（平均5）閃電傷害，中型或更小生物直線被拉近5呎。"
    ),
    ("Shambling Mound", "action", "Engulf"):(
        "c7941bbadd26617e70dd59bd08438900912af211866d89ff82a991a28e444072",
        "吞噬：5呎內一名中型或更小生物力量豁免DC15；失敗拉入自身空間並擒抱（逃脫DC14），期間目盲、束縛且目標每回合開始受3d6（平均10）閃電傷害；自身移動時帶著目標不需額外移動力，最多擒抱一人。"
    ),
    ("Tough", "trait", "Pack Tactics"):(
        "71f6eaab3b8ee05e0993de226a890a0a6d5dd3e095a6c20c92bcb2c508abc6ae",
        "集群戰術：目標5呎內有至少一名未失能盟友時，對目標攻擊檢定具優勢。"
    ),
    ("Tough", "action", "Mace"):(
        "f0d7539856b762b005dee6be860c6c77724d70af421b95c39b4efca609511fa8",
        "硬頭錘：近戰攻擊+4，觸及5呎；命中1d6+2（平均5）鈍擊傷害。"
    ),
    ("Tough", "action", "Heavy Crossbow"):(
        "e6bbb523b5acd79a06db3e61260e887dee030956daf6747f5537d7ba0f801063",
        "重弩：遠程攻擊+3，射程100/400呎；命中1d10+1（平均6）穿刺傷害。"
    ),
    ("Tough Boss", "trait", "Pack Tactics"):(
        "71f6eaab3b8ee05e0993de226a890a0a6d5dd3e095a6c20c92bcb2c508abc6ae",
        "集群戰術：目標5呎內有至少一名未失能盟友時，對目標攻擊檢定具優勢。"
    ),
    ("Tough Boss", "action", "Multiattack"):(
        "aef1128f8f49280244c35f56eebf0e559fe243a579198d3a20a136df97608f54",
        "多重攻擊：進行兩次戰錘或重弩攻擊，可任意搭配。"
    ),
    ("Tough Boss", "action", "Warhammer"):(
        "b5d0edf0d9562c3270069d82916176b577d34a85cb60f191f22935223e82ddb1",
        "戰錘：近戰攻擊+5，觸及5呎；命中2d8+3（平均12）鈍擊傷害；大型或更小生物被直線推離至多10呎。"
    ),
    ("Tough Boss", "action", "Heavy Crossbow"):(
        "456e7b87f99cb986989127e867ebc8b45a196c3d4b769826fe0bf66f2fc15321",
        "重弩：遠程攻擊+4，射程100/400呎；命中2d10+2（平均13）穿刺傷害。"
    ),
    ("Water Elemental", "trait", "Freeze"):(
        "c672d661cc10038c5947b1862da2d187f773e006bbbaff27d209e10b3914763f",
        "凝凍：受到寒冷傷害時，速度下降20呎至自身下回合結束。"
    ),
    ("Water Elemental", "trait", "Water Form"):(
        "499c00019a4e1f87354c3c709d031e0330e0a7eccb6c554e50d5246dd872bdde",
        "水態：可進入敵人空間並停留；通過窄至1吋的空間無需額外移動力。"
    ),
    ("Water Elemental", "action", "Multiattack"):(
        "8db66d5f0238f492de10a25bda660844c96ca29a2c63bc793cbf44914ef8cca3",
        "多重攻擊：進行兩次重擊。"
    ),
    ("Water Elemental", "action", "Slam"):(
        "e9f6c3dfd551b600d2999d354751564a88265808872d09ed1a7d9c3004f3a5eb",
        "重擊：近戰攻擊+7，觸及5呎；命中2d8+4（平均13）鈍擊傷害；中型或更小生物倒地。"
    ),
    ("Water Elemental", "action", "Whelm {@recharge 4}"):(
        "18bc044e75331baefa5770f1a2adbfc8565b98cc404faad2dfb3be40d420c3e1",
        "淹沒（充能4–6）：自身空間內每名生物力量豁免DC15；失敗4d8+4（平均22）鈍擊傷害，大型或更小生物被擒抱（逃脫DC14）。期間束縛、不能水下呼吸者窒息，在元素每回合開始時，受困者受到2d8（平均9）鈍擊傷害；最多一名大型或兩名中型及更小。5呎內生物可用動作進行力量（運動）DC14拉出一名受困者。成功僅半傷。"
    ),
    ("Will-o'-Wisp", "trait", "Ephemeral"):(
        "918f1df6b3c53fbaa9380a9067a2f84cbe6755b447f731781a8c9d9fb1eebe2f",
        "虛無：無法穿戴或攜帶物品。"
    ),
    ("Will-o'-Wisp", "trait", "Illumination"):(
        "7427d7ca98b19b205128fe2ec5872203d8744ee9d8f3467cf187faee14a18f1f",
        "照明：半徑20呎明亮光照、再向外20呎微光。"
    ),
    ("Will-o'-Wisp", "trait", "Incorporeal Movement"):(
        "a2f9276d6ef2d8e28b11b40db86a63e6be61d2f7ff90bcf0c6c98e7d2ab4523a",
        "無形移動：穿過生物和物體時視為困難地形；回合結束時在物體內，自己受1d10（平均5）力場傷害。"
    ),
    ("Will-o'-Wisp", "action", "Shock"):(
        "0e5f61b25ac4838e8e5ae5b9fedcab38c1ba428edee38bc2f0b638394dca420b",
        "電擊：近戰攻擊+4，觸及5呎；命中2d8+2（平均11）閃電傷害。"
    ),
    ("Will-o'-Wisp", "bonus", "Consume Life"):(
        "7c6898cec8f9fa296ac116539b56e45a0b1317f9a4eb8ae74ef65e34a466a4cf",
        "吞噬生命：選5呎內一名可見且HP為0的活生物，體質豁免DC10；失敗死亡，鬼火恢復3d6（平均10）生命值。"
    ),
    ("Will-o'-Wisp", "bonus", "Vanish"):(
        "c1282d10ee364562bf57860a4709de33af7cc5091d437ba720de4d068bb72e11",
        "消失：鬼火及其光變為隱形至專注結束；攻擊檢定或使用吞噬生命後立即提前結束。"
    ),
    ("Allosaurus", "action", "Bite"):(
        "84a73918e28e14a7762d5db6cffe50aaaf200975244f2030939b415ab7d648e5",
        "咬擊：近戰攻擊+6，觸及5呎；命中2d10+4（平均15）穿刺傷害。"
    ),
    ("Allosaurus", "action", "Claws"):(
        "23d476f23904d77b4534096dc6948c5b22a821737f412d5925c5db9d7440a68b",
        "爪擊：近戰攻擊+6，觸及5呎；命中1d8+4（平均8）揮砍傷害。若命中大型或更小生物前立即直線靠近至少30呎，目標倒地，異特龍可對它再咬擊一次。"
    ),
    ("Ankylosaurus", "action", "Multiattack"):(
        "84201f9d83d329138e02d72668f38993d19ee072df1231c602de8c35174f6bce",
        "多重攻擊：進行兩次尾擊。"
    ),
    ("Ankylosaurus", "action", "Tail"):(
        "cb8f350425e31b27496c1faa9506c4ec831a26d1d07b92c59a80efde30e2cc51",
        "尾擊：近戰攻擊+6，觸及10呎；命中1d10+4（平均9）鈍擊傷害；巨型或更小生物倒地。"
    ),
    ("Ape", "action", "Multiattack"):(
        "7eef526c03638d0a3184fb5a5dc8354012f2b3310e7c106c004f4c4ca1679b38",
        "多重攻擊：進行兩次拳擊。"
    ),
    ("Ape", "action", "Fist"):(
        "3df74cd7b820ac38b41aae5c9d8db3e5bbbec34b2054486e3428f678c58de163",
        "拳擊：近戰攻擊+5，觸及5呎；命中1d4+3（平均5）鈍擊傷害。"
    ),
    ("Ape", "action", "Rock {@recharge}"):(
        "b388d557bb5993bbcce7d66be051a7e72357fcb4387535d58dd955d67324cbed",
        "投石（充能6）：遠程攻擊+5，射程25/50呎；命中2d6+3（平均10）鈍擊傷害。"
    ),
    ("Boar", "trait", "Bloodied Fury"):(
        "ccaa7c35ac4f8ee7914b57ea16c262fe83eabacfb5d44813deab95a77cef9d94",
        "重傷狂怒：重傷時（HP不超過上限一半），攻擊檢定具優勢。"
    ),
    ("Boar", "action", "Gore"):(
        "3c3d15055bd8b202bc4caa8f84ce0054a87f2d06f4275edab5a3da2d33f4810a",
        "獠牙撞擊：近戰攻擊+3，觸及5呎；命中1d6+1（平均4）穿刺傷害。若命中中型或更小生物前立即直線靠近至少20呎，再受1d6（平均3）穿刺傷害且倒地。"
    ),
    ("Crocodile", "trait", "Hold Breath"):(
        "2b72a865b561b24a45c3971d8f04b3bc6a96ac2e6da56773ecf38f42478f05af",
        "閉氣：可閉氣1小時。"
    ),
    ("Crocodile", "action", "Bite"):(
        "f7eca1a1b3a1ed0ebc53e3ef5f4c70cc480836d0a8d5747b09aaf7b7569cd79b",
        "咬擊：近戰攻擊+4，觸及5呎；命中1d8+2（平均6）穿刺傷害；中型或更小生物被擒抱（逃脫DC12），期間同時束縛。"
    ),
    ("Elephant", "action", "Multiattack"):(
        "99dcbd830f28ac8886ef9ac3c25706c643f418e26280d0de033288d258790bb6",
        "多重攻擊：進行兩次獠牙撞擊。"
    ),
    ("Elephant", "action", "Gore"):(
        "cdf3c67f92a59a9ad91e7b1c0513769e1f4923d822a19853b296aaee105c3dee",
        "獠牙撞擊：近戰攻擊+8，觸及5呎；命中2d8+6（平均15）穿刺傷害。若命中巨型或更小生物前立即直線靠近至少20呎，目標倒地。"
    ),
    ("Elephant", "bonus", "Trample"):(
        "125c83ad8ca6418cefa1b68c8dee19245174e2e613f083cbc3417a5052056c86",
        "踐踏：5呎內一名倒地生物敏捷豁免DC16；失敗2d10+6（平均17）鈍擊傷害，成功半傷。"
    ),
    ("Flying Snake", "trait", "Flyby"):(
        "bdf47f6c3752b6a7ae67da9e47fe2b6a3db3b57ac91860bd426b4f5d304a59a8",
        "掠飛：飛離敵人觸及時不觸發藉機攻擊。"
    ),
    ("Flying Snake", "action", "Bite"):(
        "abbb338e04f39a97551a20bea9c7a81ec5c082228e0e0dfb636e407fe74194d5",
        "咬擊：近戰攻擊+4，觸及5呎；命中1點穿刺及2d4（平均5）毒素傷害。"
    ),
    ("Giant Ape", "action", "Multiattack"):(
        "7eef526c03638d0a3184fb5a5dc8354012f2b3310e7c106c004f4c4ca1679b38",
        "多重攻擊：進行兩次拳擊。"
    ),
    ("Giant Ape", "action", "Fist"):(
        "51ede8c9e99971572736d9afb9601b912473cb7e692564a1966fc0bf394e3147",
        "拳擊：近戰攻擊+9，觸及10呎；命中3d10+6（平均22）鈍擊傷害。"
    ),
    ("Giant Ape", "action", "Boulder Toss {@recharge}"):(
        "8b12d7fdaf11042ece72e71c6a320bde5bbf8e53723e4fb4cb9df7895ffcfc02",
        "投擲巨石（充能6）：選90呎內可見一點，該點為中心的半徑5呎球狀範圍內每名生物敏捷豁免DC17；失敗7d6（平均24）鈍擊傷害，大型或更小生物並倒地；成功僅半傷。"
    ),
    ("Giant Ape", "bonus", "Leap"):(
        "c8bb7d63c89e5cd42d92d609c60204e1af59a0b66e493cad036fbbf0e210cfae",
        "跳躍：花10呎移動力可跳至多30呎。"
    ),
    ("Giant Badger", "action", "Bite"):(
        "80dee0d0ca37e06cb5634c38e6e05ced2c00a23af76f5228b80cdf531d0e8a61",
        "咬擊：近戰攻擊+3，觸及5呎；命中2d4+1（平均6）穿刺傷害。"
    ),
    ("Giant Bat", "action", "Bite"):(
        "d9a9118e6022504ccd07d872abe2894a4d8a53943fbfd828c17a4241b0ca1ddd",
        "咬擊：近戰攻擊+5，觸及5呎；命中1d6+3（平均6）穿刺傷害。"
    ),
    ("Giant Boar", "trait", "Bloodied Fury"):(
        "bbe53759d07ff6780bbaa002e120fae51a7a00e2489d1ae5fafae306d56f91f7",
        "重傷狂怒：重傷時（HP不超過上限一半），近戰攻擊檢定具優勢。"
    ),
    ("Giant Boar", "action", "Gore"):(
        "df5ff435bb1afc4a0c240e6d81916e16b1094995d469136344bf4f1f84eadbcb",
        "獠牙撞擊：近戰攻擊+5，觸及5呎；命中2d6+3（平均10）穿刺傷害。若命中大型或更小生物前立即直線靠近至少20呎，再受2d6（平均7）穿刺傷害且倒地。"
    ),
    ("Giant Centipede", "action", "Bite"):(
        "43bc5c7e26ccc009b2e746c17bd4829b3096908c82a9cd66eb7db05eee884b04",
        "咬擊：近戰攻擊+4，觸及5呎；命中1d4+2（平均4）穿刺傷害，並中毒至蜈蚣下回合開始。"
    ),
    ("Giant Constrictor Snake", "action", "Multiattack"):(
        "142e153816f72cc793a2319d321fad81d7bdc996f5775d6a8e1c6721a7a12b5f",
        "多重攻擊：進行一次咬擊及一次絞纏。"
    ),
    ("Giant Constrictor Snake", "action", "Bite"):(
        "1845703edfbd901a143c7fbc21538896a8b826fd1fc21b6839647f9cbe6e6688",
        "咬擊：近戰攻擊+6，觸及10呎；命中2d6+4（平均11）穿刺傷害。"
    ),
    ("Giant Constrictor Snake", "action", "Constrict"):(
        "b5eeb2533317a769e7059dabbb6f0f0f50e8d44d5e96011f566696e86e49dc54",
        "絞纏：10呎內一名可見的大型或更小生物力量豁免DC14；失敗2d8+4（平均13）鈍擊傷害並擒抱（逃脫DC14）。"
    ),
    ("Giant Crocodile", "trait", "Hold Breath"):(
        "2b72a865b561b24a45c3971d8f04b3bc6a96ac2e6da56773ecf38f42478f05af",
        "閉氣：可閉氣1小時。"
    ),
    ("Giant Crocodile", "action", "Multiattack"):(
        "422f3dd7e60de250abac99583e1d078b458cb2e248f67ba85adf270919d8a271",
        "多重攻擊：進行一次咬擊及一次尾擊。"
    ),
    ("Giant Crocodile", "action", "Bite"):(
        "1f1e0d0f1440b261e8acd79a57d434c91cc72727ccdee0c01982058dfa53e819",
        "咬擊：近戰攻擊+8，觸及5呎；命中3d10+5（平均21）穿刺傷害；大型或更小生物被擒抱（逃脫DC15），期間同時束縛，且不能成為鱷魚尾擊目標。"
    ),
    ("Giant Crocodile", "action", "Tail"):(
        "7f81b4a75005d97bc74fb3e45acb85d8a9ab998290d6f79cd07183a701e8f2fc",
        "尾擊：近戰攻擊+8，觸及10呎；命中3d8+5（平均18）鈍擊傷害；大型或更小生物倒地。"
    ),
    ("Giant Eagle", "action", "Multiattack"):(
        "58979a232df2dbca239ebaca5de8627f72f36b622912e04400c2174b1ec4b0d1",
        "多重攻擊：進行兩次撕裂。"
    ),
    ("Giant Eagle", "action", "Rend"):(
        "7dc1a32a41ddbb3cfe9892d4f71411cb2a907cfe7c4f4229dfb4ad9ede2a457f",
        "撕裂：近戰攻擊+5，觸及5呎；命中1d4+3（平均5）揮砍及1d6（平均3）光耀傷害。"
    ),
    ("Giant Elk", "action", "Ram"):(
        "ae110c2feae79ab76373da80be6979154b0ddc64eb957774293161bb452c0cd5",
        "衝撞：近戰攻擊+6，觸及10呎；命中2d6+4（平均11）鈍擊及2d4（平均5）光耀傷害。若命中巨型或更小生物前立即直線靠近至少20呎，再受2d4（平均5）鈍擊傷害且倒地。"
    ),
    ("Giant Hyena", "action", "Bite"):(
        "51633b55aaee846431ffcdd348bc2dd16e27e195334f70ff641c620b12e2a0ce",
        "咬擊：近戰攻擊+5，觸及5呎；命中2d6+3（平均10）穿刺傷害。"
    ),
    ("Giant Hyena", "bonus", "Rampage (1/Day)"):(
        "7b576f4a3d2e949f33c0872493f3394741ffad3beb1045b7c2e7fca4bc51e5db",
        "狂暴追擊（每天1次）：對原本已重傷（HP不超過上限一半）的生物造成傷害後立即使用，移動至多自身速度的一半並進行一次咬擊。"
    ),
    ("Giant Lizard", "trait", "Spider Climb"):(
        "ff736e0f4ad10fae3ec6aec2d641f58008b45d70d3d07579c76a7082b42ec05f",
        "蛛行：攀爬困難表面或天花板無需屬性檢定。"
    ),
    ("Giant Lizard", "action", "Bite"):(
        "20d8b175770f13ba8f40f69e1571f6cfb69afc303a73cdc48ccc80f47f28de82",
        "咬擊：近戰攻擊+4，觸及5呎；命中1d8+2（平均6）穿刺傷害。"
    ),
    ("Giant Owl", "trait", "Flyby"):(
        "7335db91cebb201ac9ed2aac0ed183a1a0b1faefa08665918e527ff3362b5f01",
        "掠飛：飛離敵人觸及時不觸發藉機攻擊。"
    ),
    ("Giant Owl", "action", "Talons"):(
        "4322a93c8a7d62d91ff0d9b97038db441a27124eb83a0d745235f571ab5f739d",
        "利爪：近戰攻擊+4，觸及5呎；命中1d10+2（平均7）揮砍傷害。"
    ),
    ("Giant Owl", "spellcasting", "Spellcasting"):(
        "b4df7e2202597071fa06c09791dd4a6495aa9165dd528e9284308b164056a1c4",
        "施法：以感知施法，不需任何成分；隨意施展 Detect Evil and Good、Detect Magic，每天1次 Clairvoyance。"
    ),
    ("Giant Rat", "trait", "Pack Tactics"):(
        "e781447f21ad12e2977e05c1fd7ca0c0053a5a084adaf84976b650ae17d9805d",
        "集群戰術：目標5呎內有至少一名未失能盟友時，對目標攻擊檢定具優勢。"
    ),
    ("Giant Rat", "action", "Bite"):(
        "a766d54ab8c874c5387d5a9ef71d59bfcfff27720598c88481b4fd64dca05351",
        "咬擊：近戰攻擊+5，觸及5呎；命中1d4+3（平均5）穿刺傷害。"
    ),
    ("Giant Shark", "trait", "Water Breathing"):(
        "12e5bdf914f2dbf76a2c7ce2fb1e814bcfc3ea2faa673569379642f54af3707c",
        "水下呼吸：只能在水中呼吸。"
    ),
    ("Giant Shark", "action", "Multiattack"):(
        "f7c0115633284b524e77cf5440e970eb5004cd63829c047f2746c0cefb0149f3",
        "多重攻擊：進行兩次咬擊。"
    ),
    ("Giant Shark", "action", "Bite"):(
        "22f8481048824aaa681b5cec7d4a0f9ade626465bc62ec6dffd61d450bb7cb76",
        "咬擊：近戰攻擊+9，觸及5呎；若目標HP未滿則攻擊具優勢；命中3d10+6（平均22）穿刺傷害。"
    ),
    ("Giant Wasp", "trait", "Flyby"):(
        "699b88d2f111285c8be6c49a30f594a916df6cdf0b7f6294807ec2cfd60a83c6",
        "掠飛：飛離敵人觸及時不觸發藉機攻擊。"
    ),
    ("Giant Wasp", "action", "Sting"):(
        "8443cf8e1b41c21220b024d8e0fcd43b9938e754de87979a1a14e4ed09b7a282",
        "螫刺：近戰攻擊+4，觸及5呎；命中1d6+2（平均5）穿刺及2d4（平均5）毒素傷害。"
    ),
    ("Giant Wolf Spider", "trait", "Spider Climb"):(
        "90ec836be94f47d6770ee04fa425402b7a5cf6d50945d1840e34347d1c1188be",
        "蛛行：攀爬困難表面或天花板無需屬性檢定。"
    ),
    ("Giant Wolf Spider", "action", "Bite"):(
        "219a671e6967b7ba2a1f97b2a67bcb3245a1d8ee7b5f7d7692e3f2b23edfea4f",
        "咬擊：近戰攻擊+5，觸及5呎；命中1d4+3（平均5）穿刺及2d4（平均5）毒素傷害。"
    ),
    ("Hippogriff", "trait", "Flyby"):(
        "5aa4ddeb1a40d3a686fe294d6d6b7c1c8533899f292a9305985138357eb7890f",
        "掠飛：飛離敵人觸及時不觸發藉機攻擊。"
    ),
    ("Hippogriff", "action", "Multiattack"):(
        "463b6b77bfbe8f4869aa2ad37b97933c4fd8c760ff72c766c925d392d037d29a",
        "多重攻擊：進行兩次撕裂。"
    ),
    ("Hippogriff", "action", "Rend"):(
        "6f5ca28da6e8504862afca529039f1ee1ea211d35a97dd756d020ae75880c5c4",
        "撕裂：近戰攻擊+5，觸及5呎；命中1d8+3（平均7）揮砍傷害。"
    ),
    ("Hunter Shark", "trait", "Water Breathing"):(
        "12e5bdf914f2dbf76a2c7ce2fb1e814bcfc3ea2faa673569379642f54af3707c",
        "水下呼吸：只能在水中呼吸。"
    ),
    ("Hunter Shark", "action", "Bite"):(
        "ec3dfd8372f7e019733e863f49d8920e036c12c0851c9ca0c791897074b0db40",
        "咬擊：近戰攻擊+6，觸及5呎；若目標HP未滿則攻擊具優勢；命中3d6+4（平均14）穿刺傷害。"
    ),
    ("Killer Whale", "trait", "Hold Breath"):(
        "a3d1c36a91195642bc0a0fbebf7f29f93d5827fb975f31f395c6bf7425785816",
        "閉氣：可閉氣30分鐘。"
    ),
    ("Killer Whale", "action", "Bite"):(
        "403f8df9a6e289250314e7ddaab2b052f4555b0ddacec9263379e287c52f45e4",
        "咬擊：近戰攻擊+6，觸及5呎；命中5d6+4（平均21）穿刺傷害。"
    ),
    ("Merrow", "trait", "Amphibious"):(
        "9e297fd2a97fe622850258970e796029e8dafbe83a2994d6398c1cac6bf90b9e",
        "兩棲：可在空氣和水中呼吸。"
    ),
    ("Merrow", "action", "Multiattack"):(
        "58467b936a97bd9e48f6406598c137d1cb40e8c0cec88ec7d1fa97ecf63ae261",
        "多重攻擊：進行兩次咬擊、爪擊或魚叉攻擊，可任意搭配。"
    ),
    ("Merrow", "action", "Bite"):(
        "3513596c9eeef6b089146703ddb9760823c9d7429008350b290ad0967f745be4",
        "咬擊：近戰攻擊+6，觸及5呎；命中1d4+4（平均6）穿刺傷害；目標中毒至怪物下回合結束。"
    ),
    ("Merrow", "action", "Claw"):(
        "f650dcfbd8ae1cc0cb826e9fd064de1300c944fcf829385bd5bfb35382314792",
        "爪擊：近戰攻擊+6，觸及5呎；命中2d4+4（平均9）揮砍傷害。"
    ),
    ("Merrow", "action", "Harpoon"):(
        "ba6f74856b0e5f63de36baaf5d7ae21c0e5f9c31d8669c39c97ebff46366c461",
        "魚叉：近戰或遠程攻擊+6，觸及5呎或射程20/60呎；命中2d6+4（平均11）穿刺傷害，大型或更小生物直線被拉近至多15呎。"
    ),
    ("Octopus", "trait", "Compression"):(
        "1d9e3809c8120e562d142f76323b27136c49d39a96f85673f9f4a323cacf82e2",
        "壓縮：通過窄至1吋的空間無需額外移動力。"
    ),
    ("Octopus", "trait", "Water Breathing"):(
        "857b097d84f0815ee9b17821ea61ca999bb45241a81a544c6887ba5a2c4c9b5a",
        "水下呼吸：只能在水中呼吸。"
    ),
    ("Octopus", "action", "Tentacles"):(
        "bc2780fcdc54af2fbfab2dfcfb889151456ba4c72d22f061de47b7d6c11c4420",
        "觸手：近戰攻擊+4，觸及5呎；命中1點鈍擊傷害。"
    ),
    ("Octopus", "reaction", "Ink Cloud (1/Day)"):(
        "ed2b5a824f07fcd3493ef63061b11dcd93a584a55724a2ec20c0e0e572cdbda8",
        "墨雲（每天1次）：水下生物在自身5呎內結束回合時，以反應釋放墨汁，形成以章魚為中心、邊長5呎的立方範圍，並可移動至多自身游泳速度。範圍重度遮蔽1分鐘，強水流等可提前驅散墨汁。"
    ),
    ("Polar Bear", "action", "Multiattack"):(
        "27b18ee3379722911ec2271311d7ba39047651529e62f919cc11f13be7a2fad5",
        "多重攻擊：進行兩次撕裂。"
    ),
    ("Polar Bear", "action", "Rend"):(
        "54a478e3515f48f5835e89247137c5843b3e75259386b2c208059e1833d5934c",
        "撕裂：近戰攻擊+7，觸及5呎；命中1d8+5（平均9）揮砍傷害。"
    ),
    ("Pseudodragon", "trait", "Magic Resistance"):(
        "85824b625e61ef7746a018194e6e4d9531fe6b8e8aac443858acdf2fd0888770",
        "魔法抗性：對抗法術及其他魔法效果的豁免具優勢。"
    ),
    ("Pseudodragon", "action", "Multiattack"):(
        "154e61a918f86024ed07ba9439b1a8a6d7bd7dc058e0f94aac125cae7cf71e54",
        "多重攻擊：進行兩次咬擊。"
    ),
    ("Pseudodragon", "action", "Bite"):(
        "c70fabb90926bdbfb3fee9b0b634c8875aef9dd39d1ed0cef03972c20bd8585c",
        "咬擊：近戰攻擊+4，觸及5呎；命中1d4+2（平均4）穿刺傷害。"
    ),
    ("Pseudodragon", "action", "Sting"):(
        "fe5e7e0e05c1cc4cdb3e7129b0b9d678552bc5fa641740ac8ebff3950f9abf39",
        "螫刺：5呎內一名可見生物體質豁免DC12；失敗2d4（平均5）毒素傷害並中毒1小時。中毒期間同時昏迷；受傷或5呎內生物以動作喚醒可提前結束昏迷。"
    ),
    ("Pteranodon", "trait", "Flyby"):(
        "5165dd0b609ddfa2b7cce6734445e0e22dd69419a7e00d683a7b70951a7c3c40",
        "掠飛：飛離敵人觸及時不觸發藉機攻擊。"
    ),
    ("Pteranodon", "action", "Bite"):(
        "20d8b175770f13ba8f40f69e1571f6cfb69afc303a73cdc48ccc80f47f28de82",
        "咬擊：近戰攻擊+4，觸及5呎；命中1d8+2（平均6）穿刺傷害。"
    ),
    ("Reef Shark", "trait", "Pack Tactics"):(
        "dc18bc34aed62f694138adf1398c8d7b62ad0195d8fbb1568c2f2c1feaf9b665",
        "集群戰術：目標5呎內有至少一名未失能盟友時，對目標攻擊檢定具優勢。"
    ),
    ("Reef Shark", "trait", "Water Breathing"):(
        "12e5bdf914f2dbf76a2c7ce2fb1e814bcfc3ea2faa673569379642f54af3707c",
        "水下呼吸：只能在水中呼吸。"
    ),
    ("Reef Shark", "action", "Bite"):(
        "6549767bebdd64d6d5c5e4eeec7e546654711cf50acb0a9cdc6c18d3ae60c295",
        "咬擊：近戰攻擊+4，觸及5呎；命中2d4+2（平均7）穿刺傷害。"
    ),
    ("Rhinoceros", "action", "Gore"):(
        "df924b060b022e76cf265f64a4b772efca2db6735a54f7e67260ea4eaa286342",
        "角撞：近戰攻擊+7，觸及5呎；命中2d8+5（平均14）穿刺傷害。若命中大型或更小生物前立即直線靠近至少20呎，再受2d8（平均9）穿刺傷害且倒地。"
    ),
    ("Saber-Toothed Tiger", "trait", "Running Leap"):(
        "ab25cac09199f47a42a18ed7f2bf12a63f3b296be5ec83ff3cb7946e6b22fc77",
        "助跑跳躍：助跑10呎後可跳遠至多25呎。"
    ),
    ("Saber-Toothed Tiger", "action", "Multiattack"):(
        "b235d90cc3de55f1e7d0ff75243b4fe31a0f8aea8e5f6a16c9ec253447abf9f9",
        "多重攻擊：進行兩次撕裂。"
    ),
    ("Saber-Toothed Tiger", "action", "Rend"):(
        "e572f012d42dd0e9cd0b4a8713843960f7dd78458c9e4ab363391fbca4006a41",
        "撕裂：近戰攻擊+6，觸及5呎；命中2d6+4（平均11）揮砍傷害。"
    ),
    ("Saber-Toothed Tiger", "bonus", "Nimble Escape"):(
        "e95d858717b54bd4c01fd06ca221912104ef97cac22fa6218eaf7f351de72eba",
        "靈巧脫身：以附贈動作撤離或躲藏。"
    ),
    ("Sahuagin Warrior", "trait", "Blood Frenzy"):(
        "9527ab35e48bb2b99eae890db570cc040f98d5c81006e15ccc5642d0dc2a6035",
        "嗜血狂熱：對HP未滿的生物進行攻擊檢定具優勢。"
    ),
    ("Sahuagin Warrior", "trait", "Limited Amphibiousness"):(
        "d7db8786412f4225be194458729fcd2f55338d6bf279d35b678f23ed15c007ec",
        "有限兩棲：可在空氣及水中呼吸，但至少每4小時須浸入水中一次，否則離水窒息。"
    ),
    ("Sahuagin Warrior", "trait", "Shark Telepathy"):(
        "a4417a9fd1ffd46abf71a11fdc6417a41fc9fb3cf22159271992775e22f67653",
        "鯊魚心靈感應：以特殊心靈感應魔法控制120呎內鯊魚。"
    ),
    ("Sahuagin Warrior", "action", "Multiattack"):(
        "7423cadc60ca0f9d1819fc2dd8496496ef5cf339bfcb03ddd4fc5f2aaf6288ae",
        "多重攻擊：進行兩次爪擊。"
    ),
    ("Sahuagin Warrior", "action", "Claw"):(
        "3cae3bb781f473a8aec997d06dcf08cac0fee77619418bd2ca7852a661df1b9d",
        "爪擊：近戰攻擊+3，觸及5呎；命中1d6+1（平均4）揮砍傷害。"
    ),
    ("Sahuagin Warrior", "bonus", "Aquatic Charge"):(
        "8b9170635c63989d29fd89b703f22b60c4ab0e38606f693ef55a214d2c375db1",
        "水中衝鋒：游向一名可見敵人，直線移動至多自身游泳速度。"
    ),
    ("Sphinx of Wonder", "trait", "Magic Resistance"):(
        "b93ac2f35b4e988ddb610c2e908f54ce99b5cb76739468854d6acf82a044c98a",
        "魔法抗性：對抗法術及其他魔法效果的豁免具優勢。"
    ),
    ("Sphinx of Wonder", "action", "Rend"):(
        "eb1b154a8131af606fcd94ddd697bc73ce43354a0b64e5d98fd8144f1f0ac4a1",
        "撕裂：近戰攻擊+5，觸及5呎；命中1d4+3（平均5）揮砍及2d6（平均7）光耀傷害。"
    ),
    ("Sphinx of Wonder", "reaction", "Burst of Ingenuity (2/Day)"):(
        "b558a6f22eed0703b42e1632ebed01952ec32eef9650d262f6c4c624821b3603",
        "靈光一現（每天2次）：自身或30呎內另一名生物進行屬性檢定或豁免時，以反應讓該次擲骰結果+2。"
    ),
    ("Tiger", "action", "Rend"):(
        "c9295d8a60bc020268d01849072fb10bb764f65df8a5c59961376f2db2149e66",
        "撕裂：近戰攻擊+5，觸及5呎；命中2d6+3（平均10）揮砍傷害；大型或更小生物倒地。"
    ),
    ("Tiger", "bonus", "Nimble Escape"):(
        "e95d858717b54bd4c01fd06ca221912104ef97cac22fa6218eaf7f351de72eba",
        "靈巧脫身：以附贈動作撤離或躲藏。"
    ),
    ("Triceratops", "action", "Multiattack"):(
        "2a4b65a2035b4f3f4a6a5496bb8e34d353f8f9f169d255e46b1e1dfa8c839a0f",
        "多重攻擊：進行兩次角撞。"
    ),
    ("Triceratops", "action", "Gore"):(
        "acf21f9de95545b3aafe1945fae9d0898403cc1f66bed461f024ac6c507ef583",
        "角撞：近戰攻擊+9，觸及5呎；命中2d12+6（平均19）穿刺傷害。若命中巨型或更小生物前立即直線靠近至少20呎，再受2d8（平均9）穿刺傷害且倒地。"
    ),
    ("Tyrannosaurus Rex", "action", "Multiattack"):(
        "64fe1ab4a88a28b613f55419ed1aa09c3afeb8bbbf7adaa675ef65b7ab317d21",
        "多重攻擊：進行一次咬擊及一次尾擊。"
    ),
    ("Tyrannosaurus Rex", "action", "Bite"):(
        "4788498b38d48b859ee40c7968da1cf47aa2a15208aee6ef143c5c77565b7cd9",
        "咬擊：近戰攻擊+10，觸及10呎；命中4d12+7（平均33）穿刺傷害；大型或更小生物被擒抱（逃脫DC17），期間同時束縛且不能成為其尾擊目標。"
    ),
    ("Tyrannosaurus Rex", "action", "Tail"):(
        "49a6dc1814d81e7f953dbf41fe8b80c64b7853cfcf93acf2361bd0b94e005a18",
        "尾擊：近戰攻擊+10，觸及15呎；命中4d8+7（平均25）鈍擊傷害；巨型或更小生物倒地。"
    ),
    ("Animated Flying Sword", "action", "Slash"):(
        "bc4e756d3e9268d8b6399736f9954396badbd0432e660826b80199c5cb81525e",
        "劈砍：近戰攻擊+4，觸及5呎；命中1d8+2（平均6）揮砍傷害。"
    ),
    ("Animated Rug of Smothering", "action", "Smother"):(
        "a949b4c9a7aefcb6ea5f652a0bc60fa839377f5bf15c78923b340d2a0d966d73",
        "窒息纏裹：近戰攻擊+5，觸及5呎；命中2d6+3（平均10）鈍擊傷害。可改為擒抱中型或更小生物（逃脫DC13）而不造成傷害；期間目盲、束縛、窒息，目標每回合開始受2d6+3（平均10）鈍擊傷害。最多纏住一名生物，擒抱期間不能再用此動作，地毯受到傷害減半（向下取整），被擒抱者承受相同數值傷害。"
    ),
    ("Awakened Shrub", "action", "Rake"):(
        "59121e5ba5e5e3e7870c13c9306c559409ee5c8ae591f2ac631ce4949d58db9e",
        "抓刮：近戰攻擊+1，觸及5呎；命中1點揮砍傷害。"
    ),
    ("Awakened Tree", "action", "Slam"):(
        "1c3f67af0e96ef5e3d0a22ab14b59a79febfd92cbd5bc17b72c2f1db266394f3",
        "重擊：近戰攻擊+6，觸及10呎；命中2d8+4（平均13）鈍擊傷害。"
    ),
    ("Death Dog", "action", "Multiattack"):(
        "84843341f05264163d54a63e7b1044fa50ed48d59ff9dac8cbfc34fbc37612e1",
        "多重攻擊：進行兩次咬擊。"
    ),
    ("Death Dog", "action", "Bite"):(
        "cdbc0a414d8141e202c1a0b1d542f18478c1ed6bca863a20fedd848e7ce4c8fe",
        "咬擊：近戰攻擊+4，觸及5呎；命中1d4+2（平均4）穿刺傷害。若為生物須體質豁免DC12，首次失敗中毒；中毒期間長休無法使HP上限恢復正常，每經過24小時重擲，成功解除中毒；後續每次失敗生命值上限減少1d10（平均5）。"
    ),
    ("Flesh Golem", "trait", "Aversion to Fire"):(
        "95767e0430e295694b38aaecb2ce528e1b4c07695363d20156d09aebdd436e3f",
        "畏火：受到火焰傷害後，攻擊檢定及屬性檢定具劣勢至自身下回合結束。"
    ),
    ("Flesh Golem", "trait", "Berserk"):(
        "a71ada473d6d56e78b62b6734bfd1b3c7fb6ccb4948b402c7c58ce81119b3f63",
        "失控狂暴：重傷（HP不超過上限一半）時開始回合擲1d6，擲6陷入失控；每回合攻擊最近的可見生物，若無可移動至並攻擊的生物則攻擊物件，直至被摧毀或不再重傷。60呎內且能讓魔像聽見的創造者可用動作進行魅力（說服）DC15，成功安撫至魔像下回合開始；屆時仍重傷則再次擲骰。"
    ),
    ("Flesh Golem", "trait", "Immutable Form"):(
        "31775da3f79a8735d0e030c50cd5cc308fa3cac0e652c977e70090fa148e523e",
        "不變形態：不能變形。"
    ),
    ("Flesh Golem", "trait", "Lightning Absorption"):(
        "6dc6ad971cf9a8830a8950d8dc21742ba090f022a74cba89d7a19c54c53e4990",
        "閃電吸收：受到閃電傷害時回復等於該傷害量的生命值。"
    ),
    ("Flesh Golem", "trait", "Magic Resistance"):(
        "a4aa4a5402e70715c2135b9e02bef36b19df5cc2e493cb30cc8c76547ad6040b",
        "魔法抗性：對抗法術及其他魔法效果的豁免具優勢。"
    ),
    ("Flesh Golem", "action", "Multiattack"):(
        "168874f79dc95b488f6a0ef0b4d15d8e5eb773419d5c6ca23372200a8923eb96",
        "多重攻擊：進行兩次重擊。"
    ),
    ("Flesh Golem", "action", "Slam"):(
        "80ce9e662d0d03132f1111861a08f50bd51853ea18a9a42949163a44922dcd93",
        "重擊：近戰攻擊+7，觸及5呎；命中2d8+4（平均13）鈍擊及1d8（平均4）閃電傷害。"
    ),
    ("Medusa", "action", "Multiattack"):(
        "159019bbac8b74a6ae16839397192cfc1f9b2ce239e1dd644c62f315bf8aa044",
        "多重攻擊：進行兩次爪擊及一次蛇髮咬擊，或三次毒素射線攻擊。"
    ),
    ("Medusa", "action", "Claw"):(
        "17cc3d835afe4f82625463ac245c6f8fd3b714a3c3515b26094ec82579f676f9",
        "爪擊：近戰攻擊+6，觸及5呎；命中2d6+3（平均10）揮砍傷害。"
    ),
    ("Medusa", "action", "Snake Hair"):(
        "8eebc259f208bbc6ba56598d1fd77c9f5174260441a343c310f28c0637256c49",
        "蛇髮咬擊：近戰攻擊+6，觸及5呎；命中1d4+3（平均5）穿刺及4d6（平均14）毒素傷害。"
    ),
    ("Medusa", "action", "Poison Ray"):(
        "69ffe6f288d58bef3d996cece9491152d9bfb9eaea4b5e2d672a5ed194ee69a6",
        "毒素射線：遠程攻擊+5，射程150呎；命中2d8+2（平均11）毒素傷害。"
    ),
    ("Medusa", "bonus", "Petrifying Gaze {@recharge 5}"):(
        "e85fc607f4cc82aea1c1017577b81355e8f90689dd80f869f8cdbaf553892a1c",
        "石化凝視（充能5–6）：30呎錐形範圍內每名生物體質豁免DC13；若自身在範圍內看見倒影也須豁免。首次失敗束縛；若目標下回合結束仍束縛則重擲，成功解除，第二次失敗以石化取代束縛。"
    ),
    ("Shield Guardian", "trait", "Bound"):(
        "92784f1298763b5b939847c1c7aee9e4b6e4fc0a28a48b31900d6442b5d3ce6f",
        "魔法連結：與護符魔法連結；處於同一存在位面時，佩戴者可用心靈感應召喚守衛，守衛知道護符的距離和方向。守衛在佩戴者60呎內時，佩戴者所受傷害的一半（向上取整）轉移給守衛。"
    ),
    ("Shield Guardian", "trait", "Regeneration"):(
        "d3f9043402d534db8ad27e28ef4f45a7dae39438cbdef0f4dbbf0229b656df0c",
        "再生：自身每回合開始時若至少有1HP則回復10HP。"
    ),
    ("Shield Guardian", "trait", "Spell Storing"):(
        "28304e4fd62d2b7ee0a774f01d09a831ac58115d1d03205b79c7af0380bee670",
        "儲存法術：護符佩戴者若為施法者，可在守衛5呎內對其施放一個4環以下（含4環）法術來儲存；法術不立即生效，新法術替換舊法術。守衛可依原施法者指定參數、使用其施法屬性施展儲存法術，無需任何施法成分，施展後法術從儲存中消失。"
    ),
    ("Shield Guardian", "action", "Multiattack"):(
        "392a71fd7fa8fed4c45bc8913eb3dceea2ac5acd6755732c7a71239549fbbc77",
        "多重攻擊：進行兩次拳擊。"
    ),
    ("Shield Guardian", "action", "Fist"):(
        "7a2a242a9761b831209f3ef254dcd7085afaee1b1e9ab0d9cb62816cbbed921f",
        "拳擊：近戰攻擊+7，觸及10呎；命中2d6+4（平均11）鈍擊及2d6（平均7）力場傷害。"
    ),
    ("Shield Guardian", "reaction", "Protection"):(
        "7abd6946eb1108af2bd052fb58d5f2e994879fe0c9e8631405e618883ef3a305",
        "保護：5呎內的護符佩戴者被攻擊檢定命中時，用反應使佩戴者AC+5至守衛下回合開始，包括觸發攻擊，可能使其未命中。"
    ),
    ("Wyvern", "action", "Multiattack"):(
        "a0fc63a8f4947f34f133cd1e86504df3e4567f42164ff4c004ff07b465702c07",
        "多重攻擊：進行一次咬擊與一次螫刺。"
    ),
    ("Wyvern", "action", "Bite"):(
        "0d75a402c4b9bbe70b353a9e14e6a5ca794461a42b2022b10ab6e9d7c774eed1",
        "咬擊：近戰攻擊+7，觸及5呎；命中2d8+4（平均13）穿刺傷害。"
    ),
    ("Wyvern", "action", "Sting"):(
        "c06ec824631a42e80a03099e24ed217fead2f82c808937e892261adc2aa29bf3",
        "螫刺：近戰攻擊+7，觸及10呎；命中2d6+4（平均11）穿刺及7d6（平均24）毒素傷害，並中毒至雙足飛龍下回合開始。"
    ),
    ("Black Dragon Wyrmling", "trait", "Amphibious"):(
        "dbedd7007057387dbcfdd120949d9208f0ef051568e4a6e971afa00bd32e1523",
        "兩棲：可在空氣與水中呼吸。"
    ),
    ("Black Dragon Wyrmling", "action", "Multiattack"):(
        "a096a64340fe9f8b8594de722b3a7ddadaded56ee29d77cdc161ff6b7d054392",
        "多重攻擊：進行兩次撕裂。"
    ),
    ("Black Dragon Wyrmling", "action", "Rend"):(
        "335aac00ca9ec9bf647ac7908f0bac0f26ec390aee0c0b37889262ac120cb2f2",
        "撕裂：近戰攻擊+4，觸及5呎；命中1d6+2（平均5）揮砍及1d4（平均2）酸蝕傷害。"
    ),
    ("Black Dragon Wyrmling", "action", "Acid Breath {@recharge 5}"):(
        "77bc433749ca8e4cb72d2c09e68b9ab1db7f4e61dab915943bbaf78873d099c3",
        "酸蝕吐息（充能5–6）：長15呎、寬5呎直線範圍內每名生物敏捷豁免DC11；失敗5d8（平均22）酸蝕傷害，成功半傷。"
    ),
    ("Blue Dragon Wyrmling", "action", "Multiattack"):(
        "a096a64340fe9f8b8594de722b3a7ddadaded56ee29d77cdc161ff6b7d054392",
        "多重攻擊：進行兩次撕裂。"
    ),
    ("Blue Dragon Wyrmling", "action", "Rend"):(
        "361ea1e539934d8471f8a8dea9c4a44c47850c5d3134e04436d095a92ffe8a94",
        "撕裂：近戰攻擊+5，觸及5呎；命中1d10+3（平均8）揮砍及1d6（平均3）閃電傷害。"
    ),
    ("Blue Dragon Wyrmling", "action", "Lightning Breath {@recharge 5}"):(
        "57852b4e30a97338653e16632e9418562f9d0b503c21d173a8192cc41b643333",
        "閃電吐息（充能5–6）：長30呎、寬5呎直線範圍內每名生物敏捷豁免DC12；失敗6d6（平均21）閃電傷害，成功半傷。"
    ),
    ("Brass Dragon Wyrmling", "action", "Rend"):(
        "4322a93c8a7d62d91ff0d9b97038db441a27124eb83a0d745235f571ab5f739d",
        "撕裂：近戰攻擊+4，觸及5呎；命中1d10+2（平均7）揮砍傷害。"
    ),
    ("Brass Dragon Wyrmling", "action", "Fire Breath {@recharge 5}"):(
        "b5b6259fdfec9a7839fb2fbd914a9683c557579cb76871abe33deb0cae854c29",
        "火焰吐息（充能5–6）：長20呎、寬5呎直線範圍內每名生物敏捷豁免DC11；失敗4d6（平均14）火焰傷害，成功半傷。"
    ),
    ("Brass Dragon Wyrmling", "action", "Sleep Breath"):(
        "7d116305f2b7d342a63e7ad5d801ba26ed0065efb90330c4040e8af24de5fab4",
        "睡眠吐息：15呎錐形範圍內每名生物體質豁免DC11；首次失敗失能至自己下回合結束，屆時重擲；第二次失敗昏迷1分鐘。受到傷害或5呎內生物以動作喚醒時提前解除。"
    ),
    ("Bronze Dragon Wyrmling", "trait", "Amphibious"):(
        "dbedd7007057387dbcfdd120949d9208f0ef051568e4a6e971afa00bd32e1523",
        "兩棲：可在空氣與水中呼吸。"
    ),
    ("Bronze Dragon Wyrmling", "action", "Multiattack"):(
        "a096a64340fe9f8b8594de722b3a7ddadaded56ee29d77cdc161ff6b7d054392",
        "多重攻擊：進行兩次撕裂。"
    ),
    ("Bronze Dragon Wyrmling", "action", "Rend"):(
        "827f7a315b77737cd8d66fff51c942328cdbd8a39adcc6d28541792669820df5",
        "撕裂：近戰攻擊+5，觸及5呎；命中1d10+3（平均8）揮砍傷害。"
    ),
    ("Bronze Dragon Wyrmling", "action", "Lightning Breath {@recharge 5}"):(
        "f682fd11644dc9057f1c8c461ce6bd29c47634835f223218dc46040ccbc3299a",
        "閃電吐息（充能5–6）：長40呎、寬5呎直線範圍內每名生物敏捷豁免DC12；失敗3d10（平均16）閃電傷害，成功半傷。"
    ),
    ("Bronze Dragon Wyrmling", "action", "Repulsion Breath"):(
        "793f0d136421feb2a8befcda5c205288e1ae1469c03367eb60c566b49b2c55ec",
        "推斥吐息：30呎錐形範圍內每名生物力量豁免DC12；失敗被直線推離至多30呎且倒地。"
    ),
    ("Copper Dragon Wyrmling", "action", "Rend"):(
        "4322a93c8a7d62d91ff0d9b97038db441a27124eb83a0d745235f571ab5f739d",
        "撕裂：近戰攻擊+4，觸及5呎；命中1d10+2（平均7）揮砍傷害。"
    ),
    ("Copper Dragon Wyrmling", "action", "Acid Breath {@recharge 5}"):(
        "d80ad6ab94ba23213a36cc7eaf83f22b1788001ff9074955fbeb2d702ac21e27",
        "酸蝕吐息（充能5–6）：長20呎、寬5呎直線範圍內每名生物敏捷豁免DC11；失敗4d8（平均18）酸蝕傷害，成功半傷。"
    ),
    ("Copper Dragon Wyrmling", "action", "Slowing Breath"):(
        "408b0ad0f371eb175f030222784c4949079bec117de5d40f1cb1e7b24018f258",
        "遲緩吐息：15呎錐形範圍內每名生物體質豁免DC11；失敗至自己下回合結束前不能用反應、速度減半、各回合只能使用動作或附贈動作其一。"
    ),
    ("Gold Dragon Wyrmling", "trait", "Amphibious"):(
        "dbedd7007057387dbcfdd120949d9208f0ef051568e4a6e971afa00bd32e1523",
        "兩棲：可在空氣與水中呼吸。"
    ),
    ("Gold Dragon Wyrmling", "action", "Multiattack"):(
        "a096a64340fe9f8b8594de722b3a7ddadaded56ee29d77cdc161ff6b7d054392",
        "多重攻擊：進行兩次撕裂。"
    ),
    ("Gold Dragon Wyrmling", "action", "Rend"):(
        "592df2bc53cb984143f128dde680c8b555acaf49afd07ddb2227c76932908b4a",
        "撕裂：近戰攻擊+6，觸及5呎；命中1d10+4（平均9）揮砍傷害。"
    ),
    ("Gold Dragon Wyrmling", "action", "Fire Breath {@recharge 5}"):(
        "e00125ebee024201756131b022e5d9c778cbb6125d3da1fea648283c0dd71dce",
        "火焰吐息（充能5–6）：15呎錐形範圍內每名生物敏捷豁免DC13；失敗4d10（平均22）火焰傷害，成功半傷。"
    ),
    ("Gold Dragon Wyrmling", "action", "Weakening Breath"):(
        "c736861653fa008422c7e91e7cba7afa4216cc08d46b5a0206c3b4ef9860c9ba",
        "衰弱吐息：15呎錐形範圍內每名尚未受此吐息影響的生物力量豁免DC13；失敗力量型D20檢定具劣勢，傷害擲骰減去1d4（平均2）。每回合結束重擲，成功解除，1分鐘後自動成功。"
    ),
    ("Green Dragon Wyrmling", "trait", "Amphibious"):(
        "dbedd7007057387dbcfdd120949d9208f0ef051568e4a6e971afa00bd32e1523",
        "兩棲：可在空氣與水中呼吸。"
    ),
    ("Green Dragon Wyrmling", "action", "Multiattack"):(
        "a096a64340fe9f8b8594de722b3a7ddadaded56ee29d77cdc161ff6b7d054392",
        "多重攻擊：進行兩次撕裂。"
    ),
    ("Green Dragon Wyrmling", "action", "Rend"):(
        "5ac310d6332c620e541b6c83a262121504c3870bb6010aab38c89ea72cc42ab1",
        "撕裂：近戰攻擊+4，觸及5呎；命中1d10+2（平均7）揮砍及1d6（平均3）毒素傷害。"
    ),
    ("Green Dragon Wyrmling", "action", "Poison Breath {@recharge 5}"):(
        "e0876849bbcda66cae0d695972b61774a9daae6239fe8e034b9b18d2b23c9810",
        "毒素吐息（充能5–6）：15呎錐形範圍內每名生物體質豁免DC11；失敗6d6（平均21）毒素傷害，成功半傷。"
    ),
    ("Red Dragon Wyrmling", "action", "Multiattack"):(
        "a096a64340fe9f8b8594de722b3a7ddadaded56ee29d77cdc161ff6b7d054392",
        "多重攻擊：進行兩次撕裂。"
    ),
    ("Red Dragon Wyrmling", "action", "Rend"):(
        "4fc9bb6c9f4aefc2ad011c1e40aa3e7bdd57ccb36507c5eec193875914b1712f",
        "撕裂：近戰攻擊+6，觸及5呎；命中1d10+4（平均9）揮砍及1d6（平均3）火焰傷害。"
    ),
    ("Red Dragon Wyrmling", "action", "Fire Breath {@recharge 5}"):(
        "d80e292d64c1da7b9a196e9694eaa1e20bbc7f6ffec3e6bc1ce5e4d99e91b781",
        "火焰吐息（充能5–6）：15呎錐形範圍內每名生物敏捷豁免DC13；失敗7d6（平均24）火焰傷害，成功半傷。"
    ),
    ("Silver Dragon Wyrmling", "action", "Multiattack"):(
        "a096a64340fe9f8b8594de722b3a7ddadaded56ee29d77cdc161ff6b7d054392",
        "多重攻擊：進行兩次撕裂。"
    ),
    ("Silver Dragon Wyrmling", "action", "Rend"):(
        "a0158615893c950e39d5ee4a120b2961b691f81247d8e6e09e1f13fa22686b0d",
        "撕裂：近戰攻擊+6，觸及5呎；命中1d10+4（平均9）穿刺傷害。"
    ),
    ("Silver Dragon Wyrmling", "action", "Cold Breath {@recharge 5}"):(
        "15244c69182574742217389eac2160669213c2db65fb1a82685931c4b7a71b69",
        "寒冷吐息（充能5–6）：15呎錐形範圍內每名生物體質豁免DC13；失敗4d8（平均18）寒冷傷害，成功半傷。"
    ),
    ("Silver Dragon Wyrmling", "action", "Paralyzing Breath"):(
        "6e4fef254d5b60d0c3796fa148996a8fca70a7d817f09bab5fbfa2d96416d1d2",
        "麻痺吐息：15呎錐形範圍內每名生物體質豁免DC13；首次失敗失能至自己下回合結束，屆時重擲；第二次失敗麻痺，每回合結束重擲，成功解除，1分鐘後自動成功。"
    ),
    ("White Dragon Wyrmling", "trait", "Ice Walk"):(
        "c088f42448c89348387d923b3508836dc90d308cd199f099ffae8a0508e198d2",
        "冰行：可在結冰表面移動及攀爬，不需屬性檢定；冰雪造成的困難地形不需額外移動力。"
    ),
    ("White Dragon Wyrmling", "action", "Multiattack"):(
        "a096a64340fe9f8b8594de722b3a7ddadaded56ee29d77cdc161ff6b7d054392",
        "多重攻擊：進行兩次撕裂。"
    ),
    ("White Dragon Wyrmling", "action", "Rend"):(
        "00c1411cb328a9a898488ca92c0319d0063b22ef3f362d4059d3a9a8929b4a05",
        "撕裂：近戰攻擊+4，觸及5呎；命中1d8+2（平均6）揮砍及1d4（平均2）寒冷傷害。"
    ),
    ("White Dragon Wyrmling", "action", "Cold Breath {@recharge 5}"):(
        "1634c391135d2560745abe67608382aa70ea267175fa9379cf2b98d8451d30be",
        "寒冷吐息（充能5–6）：15呎錐形範圍內每名生物體質豁免DC12；失敗5d8（平均22）寒冷傷害，成功半傷。"
    ),
    ("Young Black Dragon", "trait", "Amphibious"):(
        "dbedd7007057387dbcfdd120949d9208f0ef051568e4a6e971afa00bd32e1523",
        "兩棲：可在空氣與水中呼吸。"
    ),
    ("Young Black Dragon", "action", "Multiattack"):(
        "064de79198c2046ae61e3aa38c0a9a60518bdf2f9852db4a4b8fc588b502d518",
        "多重攻擊：進行三次撕裂。"
    ),
    ("Young Black Dragon", "action", "Rend"):(
        "5b70cf2b9a2bd2740158f03e57902d27efc956cbd7aefd1a5caceb741f7898fa",
        "撕裂：近戰攻擊+7，觸及10呎；命中2d4+4（平均9）揮砍及1d6（平均3）酸蝕傷害。"
    ),
    ("Young Black Dragon", "action", "Acid Breath {@recharge 5}"):(
        "0846e3cccb8cb223dc683230bd62485cb99fce03be8cd9ca618bb5f88aa3cfb0",
        "酸蝕吐息（充能5–6）：長30呎、寬5呎直線範圍內每名生物敏捷豁免DC14；失敗14d6（平均49）酸蝕傷害，成功半傷。"
    ),
    ("Young Blue Dragon", "action", "Multiattack"):(
        "064de79198c2046ae61e3aa38c0a9a60518bdf2f9852db4a4b8fc588b502d518",
        "多重攻擊：進行三次撕裂。"
    ),
    ("Young Blue Dragon", "action", "Rend"):(
        "fc5bda771d02e7089b02c58d849224569f92a3e979b112ddb95e322bfe50914e",
        "撕裂：近戰攻擊+9，觸及10呎；命中2d6+5（平均12）揮砍及1d10（平均5）閃電傷害。"
    ),
    ("Young Blue Dragon", "action", "Lightning Breath {@recharge 5}"):(
        "131a3aedd4ed522cab93cc95e5c1e20a1417e42f2abfb2c75a20e0686b57d8de",
        "閃電吐息（充能5–6）：長60呎、寬5呎直線範圍內每名生物敏捷豁免DC16；失敗10d10（平均55）閃電傷害，成功半傷。"
    ),
    ("Young Brass Dragon", "action", "Multiattack"):(
        "fd05a3c64e24d261c753964f955b9af241ce9e4472aee1e301924434d2220522",
        "多重攻擊：進行三次撕裂。可將兩次攻擊替換為睡眠吐息。"
    ),
    ("Young Brass Dragon", "action", "Rend"):(
        "8b835d540b28dca12f23dc71fd8e3f56e3f07f372fe9cdf008bcd66cff6c1cc1",
        "撕裂：近戰攻擊+7，觸及10呎；命中2d10+4（平均15）揮砍傷害。"
    ),
    ("Young Brass Dragon", "action", "Fire Breath {@recharge 5}"):(
        "144bdf029bb71de3bb8cfcbde54b40752223b4f1c0bf6780cbbeb47d0e834f52",
        "火焰吐息（充能5–6）：長40呎、寬5呎直線範圍內每名生物敏捷豁免DC14；失敗11d6（平均38）火焰傷害，成功半傷。"
    ),
    ("Young Brass Dragon", "action", "Sleep Breath"):(
        "b4f3e5a7b0962cfd45158745d1f8ada78761980b45b2977a8949146ba51fea86",
        "睡眠吐息：30呎錐形範圍內每名生物體質豁免DC14；首次失敗失能至自己下回合結束，屆時重擲；第二次失敗昏迷1分鐘。受到傷害或5呎內生物以動作喚醒時提前解除。"
    ),
    ("Young Bronze Dragon", "trait", "Amphibious"):(
        "dbedd7007057387dbcfdd120949d9208f0ef051568e4a6e971afa00bd32e1523",
        "兩棲：可在空氣與水中呼吸。"
    ),
    ("Young Bronze Dragon", "action", "Multiattack"):(
        "ad691c5261cff13631d52528d4a7ec42d7cc8ff1813144312e3a6fe7db57d3cc",
        "多重攻擊：進行三次撕裂。可將一次攻擊替換為推斥吐息。"
    ),
    ("Young Bronze Dragon", "action", "Rend"):(
        "cb81c32566fa36348d565b67cbf020bf25ae3c3ff512da5150c106534eab7682",
        "撕裂：近戰攻擊+8，觸及10呎；命中2d10+5（平均16）揮砍傷害。"
    ),
    ("Young Bronze Dragon", "action", "Lightning Breath {@recharge 5}"):(
        "bc082fb3509a42ea1ead344365b73e238dec7140fc4248c9c8d326e4a06c288b",
        "閃電吐息（充能5–6）：長60呎、寬5呎直線範圍內每名生物敏捷豁免DC15；失敗9d10（平均49）閃電傷害，成功半傷。"
    ),
    ("Young Bronze Dragon", "action", "Repulsion Breath"):(
        "b67974261227c7717ed25a890561656902c4ceeebe3aec0e0e955ff66efe9220",
        "推斥吐息：30呎錐形範圍內每名生物力量豁免DC15；失敗被直線推離至多40呎且倒地。"
    ),
    ("Young Copper Dragon", "action", "Multiattack"):(
        "e195730105ad8a2ee1a6c09e01f9ca2f33d2722a9c323bf0f0cf08072f0ec406",
        "多重攻擊：進行三次撕裂。可將一次攻擊替換為遲緩吐息。"
    ),
    ("Young Copper Dragon", "action", "Rend"):(
        "8b835d540b28dca12f23dc71fd8e3f56e3f07f372fe9cdf008bcd66cff6c1cc1",
        "撕裂：近戰攻擊+7，觸及10呎；命中2d10+4（平均15）揮砍傷害。"
    ),
    ("Young Copper Dragon", "action", "Acid Breath {@recharge 5}"):(
        "81bd5d1a328ceb6f044c705255ffd5e95614f5dc6b076e011bb7901afaee6e2a",
        "酸蝕吐息（充能5–6）：長40呎、寬5呎直線範圍內每名生物敏捷豁免DC14；失敗9d8（平均40）酸蝕傷害，成功半傷。"
    ),
    ("Young Copper Dragon", "action", "Slowing Breath"):(
        "d05df6c15e594d1a4e85b79c5db339c2c1f0f5dff388ae493e62c14d7709943c",
        "遲緩吐息：30呎錐形範圍內每名生物體質豁免DC14；失敗至自己下回合結束前不能用反應、速度減半、各回合只能使用動作或附贈動作其一。"
    ),
    ("Young Gold Dragon", "trait", "Amphibious"):(
        "dbedd7007057387dbcfdd120949d9208f0ef051568e4a6e971afa00bd32e1523",
        "兩棲：可在空氣與水中呼吸。"
    ),
    ("Young Gold Dragon", "action", "Multiattack"):(
        "912b6076d92b8f304dad60fb5f4bc8c98925c361286997d88bd5931eabc778c6",
        "多重攻擊：進行三次撕裂。可將一次攻擊替換為衰弱吐息。"
    ),
    ("Young Gold Dragon", "action", "Rend"):(
        "455dad00c79586d816a2b262e88393f1d243ff1c6319274053395739265c5f04",
        "撕裂：近戰攻擊+10，觸及10呎；命中2d10+6（平均17）揮砍傷害。"
    ),
    ("Young Gold Dragon", "action", "Fire Breath {@recharge 5}"):(
        "b79de8019377a5eec14a6e40792a18751683acd36dfda0a1deefb6ea80e86b22",
        "火焰吐息（充能5–6）：30呎錐形範圍內每名生物敏捷豁免DC17；失敗10d10（平均55）火焰傷害，成功半傷。"
    ),
    ("Young Gold Dragon", "action", "Weakening Breath"):(
        "d749957cf6d199b8746373ba11cf9658279883c600dda80954cefa6ac6327c9e",
        "衰弱吐息：30呎錐形範圍內每名尚未受此吐息影響的生物力量豁免DC17；失敗力量型D20檢定具劣勢，傷害擲骰減去1d6（平均3）。每回合結束重擲，成功解除，1分鐘後自動成功。"
    ),
    ("Young Green Dragon", "trait", "Amphibious"):(
        "dbedd7007057387dbcfdd120949d9208f0ef051568e4a6e971afa00bd32e1523",
        "兩棲：可在空氣與水中呼吸。"
    ),
    ("Young Green Dragon", "action", "Multiattack"):(
        "064de79198c2046ae61e3aa38c0a9a60518bdf2f9852db4a4b8fc588b502d518",
        "多重攻擊：進行三次撕裂。"
    ),
    ("Young Green Dragon", "action", "Rend"):(
        "b468959df0eec8495d885632b6d048f8436027ceefa44b2fd4231848320a1982",
        "撕裂：近戰攻擊+7，觸及10呎；命中2d6+4（平均11）揮砍及2d6（平均7）毒素傷害。"
    ),
    ("Young Green Dragon", "action", "Poison Breath {@recharge 5}"):(
        "bfd819eb4efa12b8bce2ee091df7cf0800d8f0dcc816f27c751b8cef1b55200b",
        "毒素吐息（充能5–6）：30呎錐形範圍內每名生物體質豁免DC14；失敗12d6（平均42）毒素傷害，成功半傷。"
    ),
    ("Young Red Dragon", "action", "Multiattack"):(
        "064de79198c2046ae61e3aa38c0a9a60518bdf2f9852db4a4b8fc588b502d518",
        "多重攻擊：進行三次撕裂。"
    ),
    ("Young Red Dragon", "action", "Rend"):(
        "c125d7b40be03f6b16cffaa8d494c7fb340232395836cc3204f0290264501046",
        "撕裂：近戰攻擊+10，觸及10呎；命中2d6+6（平均13）揮砍及1d6（平均3）火焰傷害。"
    ),
    ("Young Red Dragon", "action", "Fire Breath {@recharge 5}"):(
        "27e6e3539d9dbd2346e49076e274736257ebc0e724cd10c30c84c25202ed38dc",
        "火焰吐息（充能5–6）：30呎錐形範圍內每名生物敏捷豁免DC17；失敗16d6（平均56）火焰傷害，成功半傷。"
    ),
    ("Young Silver Dragon", "action", "Multiattack"):(
        "81edcc34f2444e255cae36ae677d3115f8198b5e9fd0db17a3a7ad3018e75810",
        "多重攻擊：進行三次撕裂。可將一次攻擊替換為麻痺吐息。"
    ),
    ("Young Silver Dragon", "action", "Rend"):(
        "a95b3c525d89cc81b19c83d0dca9303d374d6166fc94d48b0d2c9cb7ab132cac",
        "撕裂：近戰攻擊+10，觸及10呎；命中2d8+6（平均15）揮砍傷害。"
    ),
    ("Young Silver Dragon", "action", "Cold Breath {@recharge 5}"):(
        "c6ae5e91d9a7a8cd44f54cb0fab94a26541487e955ad69455784d578584e3452",
        "寒冷吐息（充能5–6）：30呎錐形範圍內每名生物體質豁免DC17；失敗11d8（平均49）寒冷傷害，成功半傷。"
    ),
    ("Young Silver Dragon", "action", "Paralyzing Breath"):(
        "9173842534ab06c2f6493e0c48d7f243fd73d97f2486e5d6f2376c4fd120e948",
        "麻痺吐息：30呎錐形範圍內每名生物體質豁免DC17；首次失敗失能至自己下回合結束，屆時重擲；第二次失敗麻痺，每回合結束重擲，成功解除，1分鐘後自動成功。"
    ),
    ("Young White Dragon", "trait", "Ice Walk"):(
        "c088f42448c89348387d923b3508836dc90d308cd199f099ffae8a0508e198d2",
        "冰行：可在結冰表面移動及攀爬，不需屬性檢定；冰雪造成的困難地形不需額外移動力。"
    ),
    ("Young White Dragon", "action", "Multiattack"):(
        "064de79198c2046ae61e3aa38c0a9a60518bdf2f9852db4a4b8fc588b502d518",
        "多重攻擊：進行三次撕裂。"
    ),
    ("Young White Dragon", "action", "Rend"):(
        "babba9911ae4433f9e784827729a893870c4d053eb0908013aeac599ecb0a64b",
        "撕裂：近戰攻擊+7，觸及10呎；命中2d4+4（平均9）揮砍及1d4（平均2）寒冷傷害。"
    ),
    ("Young White Dragon", "action", "Cold Breath {@recharge 5}"):(
        "edae756c4c9fa6f10cb1dcd14b592618082dad8cd76d6eccf38e5fa2b544c8ba",
        "寒冷吐息（充能5–6）：30呎錐形範圍內每名生物體質豁免DC15；失敗9d8（平均40）寒冷傷害，成功半傷。"
    ),
    ("Archmage", "trait", "Magic Resistance"):(
        "732f1dda1d6be5dee549349abaa910edbafddcef04e10c6f8dcfc9eb0709ef9f",
        "魔法抗性：對抗法術及其他魔法效果的豁免具優勢。"
    ),
    ("Archmage", "action", "Multiattack"):(
        "9dd58e90241015c85297f759cfe379bc52881a7966afdb21e55e7aa27ec1dc30",
        "多重攻擊：進行四次奧術爆發。"
    ),
    ("Archmage", "action", "Arcane Burst"):(
        "167b07407ebfc61c4151ab09cc2a490573a919cebf6e01bd6bf8f1f33395b3ce",
        "奧術爆發：近戰或遠程攻擊+9，觸及5呎或射程150呎；命中4d10+5（平均27）力場傷害。"
    ),
    ("Archmage", "spellcasting", "Spellcasting"):(
        "da13de01533c40491fd3ceb519cd86914b6318c8680675e59b1d038a4e04e198",
        "施法：以智力施法（DC17）；隨意 Detect Magic、Detect Thoughts、Disguise Self、Invisibility、Light、Mage Armor（已計入AC）、Mage Hand、Prestidigitation；每天各2次 Fly、Lightning Bolt（7環版）；每天各1次 Cone of Cold（9環版）、Mind Blank（戰前施放）、Scrying、Teleport。"
    ),
    ("Archmage", "spellcasting", "Misty Step (3/Day)"):(
        "b43887bf275d940ad0d25191a2e1859cbf69ccd442f8240a3e2384789da47820",
        "迷蹤步（每天3次）：附贈動作施展 Misty Step，沿用智力施法。"
    ),
    ("Archmage", "spellcasting", "Protective Magic (3/Day)"):(
        "ff1eb4710e30220b5e51f054a69d3b6d498d139a94c6d7ce948556028b1844f7",
        "防護魔法（每天共3次）：符合相應法術觸發時以反應施展 Counterspell 或 Shield，沿用智力施法。"
    ),
    ("Assassin", "trait", "Evasion"):(
        "1b2815a05c791ae428b4cbe29cac3af813b1f719aadf9e178065dd1f14a82c49",
        "反射閃避：遇到敏捷豁免成功可半傷的效果，改為成功無傷、失敗半傷；失能時無法使用。"
    ),
    ("Assassin", "action", "Multiattack"):(
        "bb3cd8681b9e11a2ef5199a2c947dfa76d9fb9707014ee0f2eeaf2e1aead2c7c",
        "多重攻擊：進行三次短劍或輕弩攻擊，可任意搭配。"
    ),
    ("Assassin", "action", "Shortsword"):(
        "674d16006f385ae8ed2ad166a7e62fe7079e3d9d5e54793825d69fc00ec9fbbc",
        "短劍：近戰攻擊+7，觸及5呎；命中1d6+4（平均7）穿刺及5d6（平均17）毒素傷害，並中毒至刺客下回合開始。"
    ),
    ("Assassin", "action", "Light Crossbow"):(
        "d4a6797d9411602bde8202b029b33bea6666474b66b12621f132b1f40bd8d446",
        "輕弩：遠程攻擊+7，射程80/320呎；命中1d8+4（平均8）穿刺及6d6（平均21）毒素傷害。"
    ),
    ("Assassin", "bonus", "Cunning Action"):(
        "185f4876bdc0b9e44346dc963bb91ab9d6763fa60e0f309578a8065915b31508",
        "靈巧動作：附贈動作疾走、撤離或躲藏。"
    ),
    ("Centaur Trooper", "action", "Multiattack"):(
        "38b10016ee85dc688802e366ca3fdb573ab38fc7fe995ed4e99be918adfab99b",
        "多重攻擊：進行兩次長槍或長弓攻擊，可任意搭配。"
    ),
    ("Centaur Trooper", "action", "Pike"):(
        "acc2bda746c8ea48f8da24838d05339688ff8e8dbbb91e780bf6ac8f33790fb5",
        "長槍：近戰攻擊+6，觸及10呎；命中1d10+4（平均9）穿刺傷害。"
    ),
    ("Centaur Trooper", "action", "Longbow"):(
        "9d3fcf574994cd7da0905a16f3e2c8b074d35fcc7f1b987a55afa41d7888f9d1",
        "長弓：遠程攻擊+4，射程150/600呎；命中1d8+2（平均6）穿刺傷害。"
    ),
    ("Centaur Trooper", "bonus", "Trampling Charge {@recharge 5}"):(
        "efe20bcc3ed4e9f64412d18a860f76351b80cf14864f7b27097a9718cbdb3933",
        "踐踏衝鋒（充能5–6）：移動至多自身速度，不引發藉機攻擊，可穿過中型或更小生物的空間；進入的每名生物空間各觸發一次力量豁免DC14，失敗1d6+4（平均7）鈍擊傷害並倒地。"
    ),
    ("Chimera", "action", "Multiattack"):(
        "b134a18dd524e39b6c09b5445a88bea3c302aef179559835b04091560e0fe48f",
        "多重攻擊：進行一次衝撞、咬擊及爪擊；若烈焰吐息可用，可替換爪擊。"
    ),
    ("Chimera", "action", "Bite"):(
        "53e6efc7c47868c6bb03a47b5caf22e6e027b57f3597490d61fb1fd5761f7000",
        "咬擊：近戰攻擊+7，觸及5呎；命中2d6+4（平均11）穿刺傷害，若攻擊檢定具優勢則改為4d6+4（平均18）穿刺。"
    ),
    ("Chimera", "action", "Claw"):(
        "4b0c49ed0b79f6d7dbbd23d0da89cbe0e52bef307e409d2617823c58b841035f",
        "爪擊：近戰攻擊+7，觸及5呎；命中1d6+4（平均7）揮砍傷害。"
    ),
    ("Chimera", "action", "Ram"):(
        "60852498444bef2938fedfd3b5b463c12003c3345159f99ea23877673cf8ec50",
        "衝撞：近戰攻擊+7，觸及5呎；命中1d12+4（平均10）鈍擊傷害，中型或更小生物倒地。"
    ),
    ("Chimera", "action", "Fire Breath {@recharge 5}"):(
        "6b5ca8dc4edef89f1b79289bca673bbd40d9dafa07adb532a2bef71dff1f8b81",
        "火焰吐息（充能5–6）：15呎錐形範圍內每名生物敏捷豁免DC15；失敗7d8（平均31）火焰傷害，成功半傷。"
    ),
    ("Clay Golem", "trait", "Acid Absorption"):(
        "af2226746cc16a5afb8c422d4012a728a57be3141c279cb970066e325aaa44f1",
        "酸蝕吸收：不承受酸蝕傷害，改為回復等同該傷害量的HP。"
    ),
    ("Clay Golem", "trait", "Berserk"):(
        "699d58c78aa5eb636a4cde8eaf70134373f75b73684756967268e5630e471774",
        "失控狂暴：重傷時（HP不超過上限一半）開始回合擲1d6，擲6即失控；每回合攻擊最近的可見生物，若無可移動至並攻擊的生物則攻擊物件，直到被摧毀或不再重傷。"
    ),
    ("Clay Golem", "trait", "Immutable Form"):(
        "31775da3f79a8735d0e030c50cd5cc308fa3cac0e652c977e70090fa148e523e",
        "不變形態：不能變形。"
    ),
    ("Clay Golem", "trait", "Magic Resistance"):(
        "a4aa4a5402e70715c2135b9e02bef36b19df5cc2e493cb30cc8c76547ad6040b",
        "魔法抗性：對抗法術及其他魔法效果的豁免具優勢。"
    ),
    ("Clay Golem", "action", "Multiattack"):(
        "34d45af0759377d4ae1a8eb3cde35c563333bd44bc0e21f3d4985244b1af8d61",
        "多重攻擊：進行兩次重擊；若本回合使用加速則進行三次。"
    ),
    ("Clay Golem", "action", "Slam"):(
        "b83de4486ce4105626b77f701bcdef5214ab8c79a69a31754d8088c971a6a431",
        "重擊：近戰攻擊+9，觸及5呎；命中1d10+5（平均10）鈍擊及1d12（平均6）酸蝕傷害；生命值上限減少等於實際受到的酸蝕傷害量。"
    ),
    ("Clay Golem", "bonus", "Hasten {@recharge 5}"):(
        "c1e4ff75517f493876c529a18030bb807134434948f8c325c039f61217f56ae6",
        "加速（充能5–6）：以附贈動作同時執行疾走和撤離。"
    ),
    ("Cloaker", "trait", "Light Sensitivity"):(
        "5ee419ff82b1e4f1221903326450ec6151a1c11d634df686aa3c9cb7348275f0",
        "畏光：處於明亮光照時攻擊檢定具劣勢。"
    ),
    ("Cloaker", "action", "Multiattack"):(
        "e46c00a85852bd3285315e2285ddc53cc1c9bc4668e1b95e9dcbaf5466c89be9",
        "多重攻擊：進行一次附著及兩次尾擊。"
    ),
    ("Cloaker", "action", "Attach"):(
        "6d2b650e0b01fa1f0c9c67033ffed35298e931d5ebd210dbd8de4b3e5dfa5caf",
        "附著：近戰攻擊+6，觸及5呎；命中3d6+3（平均13）穿刺傷害。大型或更小生物被附著並目盲；期間怪物不能對其他目標附著，所受傷害減半（向下取整），目標承受相同數值。怪物可花5呎移動力脫離；目標或其5呎內生物可用動作力量（運動）DC14，成功分離。"
    ),
    ("Cloaker", "action", "Tail"):(
        "ab08e1cbb22993824f28c50d5ac0ace5ab44e7396cd15d5e0e3f79566def3064",
        "尾擊：近戰攻擊+6，觸及10呎；命中1d10+3（平均8）揮砍傷害。"
    ),
    ("Cloaker", "bonus", "Moan"):(
        "fcefaa8d11e1f6b9be04745b3a49d1c3f71d943c1e748ce84ff20eaf363ee482",
        "哀鳴：自身60呎光環內每名生物感知豁免DC13；失敗恐懼至怪物下回合結束，成功後24小時免疫此怪物的哀鳴。"
    ),
    ("Cloaker", "spellcasting", "Phantasms (Recharge after a Short or Long Rest)"):(
        "b79abb35b19c21648dbff71aeb47ef98663fc9b9bd893b892f49b8c926e500bf",
        "幻影（短休或長休恢復）：附贈動作以感知、不需任何施法成分施展 Mirror Image；在明亮光照開始或結束回合時法術提前結束。"
    ),
    ("Couatl", "trait", "Shielded Mind"):(
        "6319a5b03020842ae7eefa0e3958714f52e2deed9b027d30971002e407f2d949",
        "心智屏障：任何方式均無法讀取其思想；除非其允許，其他生物無法與它心靈溝通。"
    ),
    ("Couatl", "action", "Bite"):(
        "d974b2b38bf0ded10f281e443e15858773dca46fd6c44474b4c954cd720dcc7a",
        "咬擊：近戰攻擊+7，觸及5呎；命中1d12+5（平均11）穿刺傷害，並中毒至羽蛇下回合結束。"
    ),
    ("Couatl", "action", "Constrict"):(
        "d59c2e8552077088ef3f0e34a601f9e1c73ea4f04a4dd8997f3ccbc9e81e2b22",
        "絞纏：5呎內一名可見的中型或更小生物力量豁免DC15；失敗1d6+5（平均8）鈍擊傷害並擒抱（逃脫DC13），期間束縛。"
    ),
    ("Couatl", "spellcasting", "Spellcasting"):(
        "56c1c6ab7f0bb16b118004352545272f6969aa5dda24cc2344f27a1b54103e50",
        "施法：以感知施法（DC15），無需任何施法成分；隨意 Detect Evil and Good、Detect Magic、Detect Thoughts、Shapechange（限野獸或類人生物形態，不獲臨時HP，維持無需專注或臨時HP）；每天各1次 Create Food and Water、Dream、Greater Restoration、Scrying、Sleep。"
    ),
    ("Couatl", "spellcasting", "Divine Aid (2/Day)"):(
        "447f5d939759a1e3f67cc5572f83fb203b6a18de5735860968a89e4dcb73e003",
        "神聖支援（每天共2次）：附贈動作施展 Bless、Lesser Restoration 或 Sanctuary，無需任何施法成分，沿用感知施法。"
    ),
    ("Drider", "trait", "Spider Climb"):(
        "186ff22afd4bc709338a854fa293fd9013807319ccd5a8aa457109cf6ed0b52d",
        "蛛行：攀爬困難表面或天花板不需屬性檢定。"
    ),
    ("Drider", "trait", "Sunlight Sensitivity"):(
        "cf7b51848f538654d4133021a6309e632116e15c1c0017460692f12ca85034d0",
        "日照敏感：處於日光時屬性檢定及攻擊檢定具劣勢。"
    ),
    ("Drider", "trait", "Web Walker"):(
        "958e14eb82cc199c2eff8be3d44a792ea8c5168f8f2f714b5e1ee7e0eeadefb8",
        "蛛網行者：無視蛛網造成的移動限制，得知接觸同一蛛網的其他生物位置。"
    ),
    ("Drider", "action", "Multiattack"):(
        "74486e17bfc8361f1d8f15d8554d3f727794163f215423b3ac4b528757a6290d",
        "多重攻擊：進行三次前肢或毒素爆發攻擊，可任意搭配。"
    ),
    ("Drider", "action", "Foreleg"):(
        "699d7e6c96263cf5d4acc038909b7f2527630d9a15ea9c1dc5be159aabe6902c",
        "前肢：近戰攻擊+7，觸及10呎；命中2d8+4（平均13）穿刺傷害。"
    ),
    ("Drider", "action", "Poison Burst"):(
        "5accd6ac53fda7d13d1d655008f5132451670dfa9457c656391e076ab2d635f2",
        "毒素爆發：遠程攻擊+6，射程120呎；命中3d6+3（平均13）毒素傷害。"
    ),
    ("Drider", "spellcasting", "Magic of the Spider Queen {@recharge 5}"):(
        "47b0920bd3dcdadce3633830aed28d541053f0c52b7b084339167f46df46753c",
        "蛛后魔法（充能5–6）：附贈動作施展 Darkness、Faerie Fire 或 Web；以感知施法（DC14），不需材料成分。"
    ),
    ("Gladiator", "action", "Multiattack"):(
        "4f99eed18e5db5f3313bc499b22ffdde01b3571ee037d38dab0f7e32330a5939",
        "多重攻擊：進行三次長矛攻擊，其中一次可替換為盾擊。"
    ),
    ("Gladiator", "action", "Spear"):(
        "94bd33bafdcaf4482dcf2eabcfd877389f0bff07691203f535cf403f84790796",
        "長矛：近戰或遠程攻擊+7，觸及5呎或射程20/60呎；命中2d6+4（平均11）穿刺傷害。"
    ),
    ("Gladiator", "action", "Shield Bash"):(
        "62d7155d8435ebed7c91f8d848896bb385a0115b0abef1d4d88c2e36cffdfa6b",
        "盾擊：5呎內一名可見生物力量豁免DC15；失敗2d4+4（平均9）鈍擊傷害，中型或更小生物並倒地。"
    ),
    ("Gladiator", "reaction", "Parry"):(
        "115feae80c65597f59cf1b4ed90a8c171b05125abcde3f36d71260af8661d8cd",
        "格擋：持武器時被近戰攻擊檢定命中，用反應使對該次攻擊AC+3，可能使其未命中。"
    ),
    ("Half-Dragon", "trait", "Draconic Origin"):(
        "c8e4831eab2fca1f130a6d3a026b7d7a4971b0ad1f77bf6ad77eb08b8fa9ee4e",
        "龍族源流：GM從酸蝕、寒冷、火焰、閃電、毒素選一種關聯龍種的傷害類型，該選擇會影響數值卡其餘相關部分。"
    ),
    ("Half-Dragon", "action", "Multiattack"):(
        "0170a403de68bb21a34073e0f480b49bf613a10b4d32dfbfca051b6e803650a9",
        "多重攻擊：進行兩次爪擊。"
    ),
    ("Half-Dragon", "action", "Claw"):(
        "905737b78ae5b60665a08888a17ba6d655bef66f6802470fac87f6312cbc24f8",
        "爪擊：近戰攻擊+7，觸及10呎；命中1d4+4（平均6）揮砍及2d6（平均7）龍族源流所選類型的傷害。"
    ),
    ("Half-Dragon", "action", "Dragon's Breath {@recharge 5}"):(
        "7e025fac5b316510d351a90896375372d545992e17c8867a7d1b6efa5d895e34",
        "龍息（充能5–6）：30呎錐形範圍每名生物敏捷豁免DC14；失敗8d6（平均28）龍族源流所選類型傷害，成功半傷。"
    ),
    ("Half-Dragon", "bonus", "Leap"):(
        "9e78307cb0baf7b5a7348c3a84fa0404b1b0dda961d984eb3d00f4aaba06e294",
        "跳躍：花10呎移動力跳至多30呎。"
    ),
    ("Hydra", "trait", "Hold Breath"):(
        "87038e7c4257b712cdaa9ff6dbef5ad16df8c92b31287a0bee6fd81ecaf43478",
        "閉氣：可閉氣1小時。"
    ),
    ("Hydra", "trait", "Multiple Heads"):(
        "1bdac43ae781bf4b201fc94a6064a283896e29a01de2a18f0ea12f0e117cb7ac",
        "多頭：初始五顆頭；單一回合累計受到25點以上傷害時一顆頭死亡，全部頭死亡則自身死亡。在自己每回合結束仍有活頭時，若自上回合以來沒受火焰傷害，每顆死亡頭長出兩顆新頭，長出新頭時回復20HP。"
    ),
    ("Hydra", "trait", "Reactive Heads"):(
        "3bc4f4273d248817f49e00356dad073ac200f336f47abcd29ad9684bf7bec102",
        "反應多頭：超過第一顆頭的每一顆頭各提供額外一次反應，僅可用於藉機攻擊。"
    ),
    ("Hydra", "action", "Multiattack"):(
        "f5924c2ec412dc8f898d9c3d157dd3fedaa3df8c648ac1e0b8661f7901269b05",
        "多重攻擊：咬擊次數等於頭的數量。"
    ),
    ("Hydra", "action", "Bite"):(
        "d0bf2b04af3d17496379284ae995d3d6d120f7f0f1ecf915c29a56e2decee44d",
        "咬擊：近戰攻擊+8，觸及10呎；命中1d10+5（平均10）穿刺傷害。"
    ),
    ("Invisible Stalker", "trait", "Air Form"):(
        "969417aa893d5145614a5dde7dde43e9e01ba91881686c816955e18a37680899",
        "氣態：可進入敵人空間並停留；通過窄至1吋的空間無需額外移動力。"
    ),
    ("Invisible Stalker", "trait", "Invisibility"):(
        "e44acaf43c92d4235ae84da124dfff621b98aa1f958305858c10a6b6b1ffa8da",
        "隱形：自身具有隱形狀態。"
    ),
    ("Invisible Stalker", "action", "Multiattack"):(
        "33db17b70f57a981e8aaafe9dc20e5ea24373e86ef5bfa4f2e38a4f942594957",
        "多重攻擊：進行三次風刃攻擊，其中一次可替換為漩渦。"
    ),
    ("Invisible Stalker", "action", "Wind Swipe"):(
        "9207b51f581cd2766ff934fb5a89fa1b8e3f16a350b0bd009b895f747bb9e752",
        "風刃：近戰攻擊+7，觸及5呎；命中2d6+4（平均11）力場傷害。"
    ),
    ("Invisible Stalker", "action", "Vortex"):(
        "ff8f0a47a0242acede6da5c971bdd2b11d4efe2f0466b7728fdd792eddcfc81e",
        "漩渦：自身空間內一名大型或更小生物體質豁免DC14；失敗1d8+3（平均7）雷鳴傷害並擒抱（逃脫DC13）。期間不能施展具有語言成分的法術，且怪物每回合開始時目標受2d6（平均7）雷鳴傷害。"
    ),
    ("Lamia", "action", "Multiattack"):(
        "bcf98b721444645b6f50cefaa215c416c41ed5ba36a251ca2c2c0c023bfaa2ba",
        "多重攻擊：進行兩次爪擊，其中一次可替換為腐化觸碰。"
    ),
    ("Lamia", "action", "Claw"):(
        "f2aec293800f4ca467f4b43605ba2c6598e6b1c225455a9c1c27de31df2f4012",
        "爪擊：近戰攻擊+5，觸及5呎；命中1d8+3（平均7）揮砍及2d6（平均7）心靈傷害。"
    ),
    ("Lamia", "action", "Corrupting Touch"):(
        "c93bc30d1a8a6b90f959cc0831cef90ae4370e5d11bd875d55bf8a6c093550a8",
        "腐化觸碰：5呎內一名可見生物感知豁免DC13；失敗3d8（平均13）心靈傷害並受詛咒1小時，期間同時魅惑及中毒。"
    ),
    ("Lamia", "bonus", "Leap"):(
        "a16614cbb3e2060d1018153962b60d71ef4e85334418a0f43db3a5fca8f2e20c",
        "跳躍：花10呎移動力跳至多30呎。"
    ),
    ("Lamia", "spellcasting", "Spellcasting"):(
        "fb014e0a190aa2fb9b6e081883dd178d2dc4776fab9740ee30982b50e1d74852",
        "施法：以魅力施法（DC13），不需材料成分；隨意 Disguise Self（可呈大型或中型兩足生物外貌）、Minor Illusion；每天各1次 Geas、Major Image、Scrying。"
    ),
    ("Night Hag", "trait", "Magic Resistance"):(
        "c35b85eb46a9c5bc5f196e1b29a2dab7289a089bbd58c6a915a1f2c144d05975",
        "魔法抗性：對抗法術及其他魔法效果的豁免具優勢。"
    ),
    ("Night Hag", "trait", "Soul Bag"):(
        "1cb3411be6198ee3c2cd0e0521c429ecf3b16291d20c1a0749990712ec589013",
        "靈魂袋：持有或攜帶時可以使用夢魘侵擾。袋AC15、HP20、所有傷害抗性；HP歸0化為灰塵，袋毀則釋放其中靈魂；7天後可做新袋。"
    ),
    ("Night Hag", "action", "Multiattack"):(
        "3ccc91ecb3226c51df5c933ae0b5a2a0e9e230c7a4412961b592e103a7c0d926",
        "多重攻擊：進行兩次爪擊。"
    ),
    ("Night Hag", "action", "Claw"):(
        "a466571e9d9ac75c82121cb5832b67b748289b30396e016f927473de4f8140c5",
        "爪擊：近戰攻擊+7，觸及5呎；命中2d8+4（平均13）揮砍傷害。"
    ),
    ("Night Hag", "bonus", "Shape-Shift"):(
        "d747b6f6bbaed5d3a2995509d9dfc66fb5429720d6eda9d09a13cf73d964e92a",
        "變形：化為小型或中型類人生物，或恢復真身；除體型外數值不變，穿戴及攜帶裝備不變形。"
    ),
    ("Night Hag", "spellcasting", "Coven Magic"):(
        "e108fe9b9be80123341d11b3bf58342534afb021c54c365fd00bce2b3733851a",
        "鬼婆集會魔法：至少兩名鬼婆盟友在30呎內，無需材料，以智力（DC14）按正常施法時間施展 Augury、Find Familiar、Identify、Locate Object、Scrying、Unseen Servant；同一法術再用須長休。"
    ),
    ("Night Hag", "spellcasting", "Spellcasting"):(
        "4dc99324b9ebc4125a0abbe2eb59f8df8c4f0792d4fa6354ba2a694769f77b66",
        "施法：以智力（DC14）施法，不需材料；隨意 Detect Magic、Etherealness、Magic Missile（4環版）；每天各2次 Phantasmal Killer、Plane Shift（僅自身）。"
    ),
    ("Night Hag", "spellcasting", "Nightmare Haunting (1/Day; Requires Soul Bag)"):(
        "e196a849c7723305027393730b03e38a4b8c7e66437bc76dc805cd084f7c7d63",
        "夢魘侵擾（每天1次，需要靈魂袋）：在靈界施展 Dream，沿用智力施法；鬼婆必須是傳訊者，目標為可見且在物質位面的生物。若目標受 Protection from Evil and Good 或 Magic Circle 保護，法術失敗且消耗使用次數。目標因 Dream 受傷時HP上限減少等量；若因此死亡，靈魂困於袋內，釋放前無法復活。"
    ),
    ("Oni", "trait", "Regeneration"):(
        "7af8d727a43f1eca78bbdbe4056522e64670713bc10cfbd89b21eb6991e11894",
        "再生：自身每回合開始時若至少有1HP則回復10HP。"
    ),
    ("Oni", "action", "Multiattack"):(
        "3ef6df837e7291a2e78b01323fc7c4b009060f8f686a22998f1e7694afe4c34f",
        "多重攻擊：進行兩次爪擊或夢魘射線攻擊，其中一次可替換為施法。"
    ),
    ("Oni", "action", "Claw"):(
        "fe0a08e049f60a9d031f13130130817e15b7fc4e7609b181f0759692f7a51ad6",
        "爪擊：近戰攻擊+7，觸及10呎；命中1d12+4（平均10）揮砍及2d8（平均9）暗蝕傷害。"
    ),
    ("Oni", "action", "Nightmare Ray"):(
        "28090142c073dba12bb9d5a92510ad0eb67db29afe65ff00f949068c8363a0db",
        "夢魘射線：遠程攻擊+5，射程60呎；命中2d6+2（平均9）心靈傷害，並恐懼至鬼怪下回合開始。"
    ),
    ("Oni", "action", "Shape-Shift"):(
        "67e5df97585a0346ff05bb30a53429d5dd2a50461864a70d8d23d2696917f6c1",
        "變形：化為小型或中型類人生物或大型巨人，或恢復真身；除體型外數值不變，穿戴及攜帶裝備不變形。"
    ),
    ("Oni", "spellcasting", "Spellcasting"):(
        "6e7a1c45a0f7bbe2764345e3c89a6f3a6c448c3deeb3d1bb0e29c6816f7bd6e3",
        "施法：以魅力（DC13）施法，不需材料；每天各1次 Charm Person（2環版）、Darkness、Gaseous Form、Sleep。"
    ),
    ("Oni", "spellcasting", "Invisibility"):(
        "fa035cf7f615c11c1a3f7ee263ef9df31a19c7bb1064a1f669f5210daa551f2c",
        "隱形：附贈動作對自身施展 Invisibility，無需任何施法成分，沿用魅力施法。"
    ),
    ("Spirit Naga", "trait", "Fiendish Restoration"):(
        "668214e5b6b68a3003b307fa78884359bc6cf6a970742a31946780e073dd6e6e",
        "邪魔重生：死亡後1d6天復活並回滿HP，只有 Wish 能阻止。"
    ),
    ("Spirit Naga", "action", "Multiattack"):(
        "d9838924c18b12ebcb31800f6af2bdbbe130ece1b6df18e89e4723a6bd1bf2f7",
        "多重攻擊：進行三次咬擊或暗蝕射線，可任意搭配。"
    ),
    ("Spirit Naga", "action", "Bite"):(
        "f6bf94cba3d72b729a2ebd1105d16e94551a260c8abf18d8bf90a9becfa6ee79",
        "咬擊：近戰攻擊+7，觸及10呎；命中1d6+4（平均7）穿刺及4d6（平均14）毒素傷害。"
    ),
    ("Spirit Naga", "action", "Necrotic Ray"):(
        "0ce673566620f1decbfa5c651a3ad193069fa03324979d346a80bd30b587a825",
        "暗蝕射線：遠程攻擊+6，射程60呎；命中6d6（平均21）暗蝕傷害。"
    ),
    ("Spirit Naga", "spellcasting", "Spellcasting"):(
        "5519d938ac55a19e0c030236941bb928600804eea655c90c43558e93dd3c47c1",
        "施法：以智力（DC14）施法，不需姿勢及材料成分；隨意 Detect Magic、Mage Hand、Minor Illusion、Water Breathing；每天各2次 Detect Thoughts、Dimension Door、Hold Person（3環版）、Lightning Bolt（4環版）。"
    ),
    ("Troll Limb", "trait", "Regeneration"):(
        "4adce05f3379980eb217fa1b45cb876c6ac8a268115bc9b43a40f16796b94a60",
        "再生：每回合開始回復5HP；受酸蝕或火焰傷害後自身下回合不發動。僅在回合開始時HP為0且未再生才死亡。"
    ),
    ("Troll Limb", "trait", "Troll Spawn"):(
        "5358a9d22702f95eab644b3c819c824738eea4e422097011c54690b4a7734899",
        "巨魔分生：斷肢與完整巨魔感官相同；若24小時內未被摧毀，擲1d12，擲12變成巨魔，否則枯萎。"
    ),
    ("Troll Limb", "action", "Rend"):(
        "f650dcfbd8ae1cc0cb826e9fd064de1300c944fcf829385bd5bfb35382314792",
        "撕裂：近戰攻擊+6，觸及5呎；命中2d4+4（平均9）揮砍傷害。"
    ),
    ("Unicorn", "trait", "Legendary Resistance (3/Day)"):(
        "4a2ea21feaead017e1a6f588dd63ac4a9fd14fdc8739593dc3ab91d3a334c6ec",
        "傳奇抗性（每天3次）：豁免失敗時可選擇改為成功。"
    ),
    ("Unicorn", "trait", "Magic Resistance"):(
        "a2ba2172ec42d03af3c0e4f2473b15317d994962f4dca539033e5cdf3ba29a94",
        "魔法抗性：對抗法術及其他魔法效果的豁免具優勢。"
    ),
    ("Unicorn", "action", "Multiattack"):(
        "c98f00fa03d0fc7e65c5752536d81d8e2152148a2df93068da7671339db48a3b",
        "多重攻擊：進行一次蹄擊及一次光耀角擊。"
    ),
    ("Unicorn", "action", "Hooves"):(
        "7b03adb62ccf607761912364b2e294f3db0834e26245e0d038a60a139ee97db8",
        "蹄擊：近戰攻擊+7，觸及5呎；命中2d6+4（平均11）鈍擊傷害。"
    ),
    ("Unicorn", "action", "Radiant Horn"):(
        "2e32e36f44e9a384ce05aa3abe7d0226fa2b94af57147cf1fe7dfeab5aac8334",
        "光耀角擊：近戰攻擊+7，觸及5呎；命中1d10+4（平均9）光耀傷害。"
    ),
    ("Unicorn", "spellcasting", "Spellcasting"):(
        "18c210f714d56b12a4ea3d122b57571bef483c2300fe5c9563dae861356c1434",
        "施法：以魅力（DC14）施法，無需任何施法成分；隨意 Detect Evil and Good、Druidcraft；每天各1次 Calm Emotions、Dispel Evil and Good、Entangle、Pass without Trace、Word of Recall。"
    ),
    ("Unicorn", "spellcasting", "Unicorn's Blessing (3/Day)"):(
        "9c1787fea95a86bfe00b15f9397f8af9a416c9992c1f7d8df335b535c2cf3c5e",
        "獨角獸祝福（每天共3次）：附贈動作用角碰觸另一名生物並對它施展 Cure Wounds 或 Lesser Restoration，沿用魅力施法。"
    ),
    ("Vampire Familiar", "trait", "Vampiric Connection"):(
        "be9c66c207462f23274f89b95ee78c2f1f44ac9ab6c1aecc5a3eae7cd29eba88",
        "吸血鬼連結：與吸血鬼主人在同一存在位面時，主人可心靈溝通及透過使役者感官感知。"
    ),
    ("Vampire Familiar", "action", "Multiattack"):(
        "cf7657cce512684dbab2e66088b396749340dd0379b4af574c4eb4c0ec29760f",
        "多重攻擊：進行兩次暗影匕首攻擊。"
    ),
    ("Vampire Familiar", "action", "Umbral Dagger"):(
        "1718ac99d2ea7fbc683fec81e2573e66dd6cf3ef2891acfebd1c4ad0257e20c6",
        "暗影匕首：近戰或遠程攻擊+5，觸及5呎或射程20/60呎；命中1d4+3（平均5）穿刺及3d4（平均7）暗蝕傷害；若此攻擊將目標降至0HP，目標穩定但中毒1小時，中毒期間麻痺。"
    ),
    ("Vampire Familiar", "bonus", "Deathless Agility"):(
        "4e821945f520ad79ea418f449aada30b89b494db19809f2d776d54031b4fd143",
        "不死敏捷：附贈動作疾走或撤離。"
    ),
    ("Vampire Spawn", "trait", "Spider Climb"):(
        "4c69c3d1a129d7c8d627902afd1be599f9816b9d3d9fd3b4c411f5442ec5b2a7",
        "蛛行：攀爬困難表面或天花板不需屬性檢定。"
    ),
    ("Vampire Spawn", "trait", "Vampire Weakness"):(
        "00a984bf9b4e9504d5ebb31ae07e6d9a47a6fda7a226eea64a0b73c2ad8067ab",
        "吸血鬼弱點：住處沒有住客邀請則不可進入；流水中結束回合受20酸蝕；失能時心臟被穿刺傷害武器刺入即摧毀；日光中開始回合受20光耀，在日光中攻擊及屬性檢定具劣勢。"
    ),
    ("Vampire Spawn", "action", "Multiattack"):(
        "c67b293ea8bd851e7ca049ba3470a499f0c5d4ba7d586860a3c0adcc94580556",
        "多重攻擊：進行兩次爪擊及使用一次咬擊。"
    ),
    ("Vampire Spawn", "action", "Claw"):(
        "e3c3aff77663ab2d303d3dc70ac912a3def3da3698f649df2b49ab51d7609bca",
        "爪擊：近戰攻擊+6，觸及5呎；命中2d4+3（平均8）揮砍傷害，中型或更小生物被其中一爪擒抱（逃脫DC13）。"
    ),
    ("Vampire Spawn", "action", "Bite"):(
        "893b22961ac8b4027851829cba098025418f9cd7c8bb11a9d736d6b443bcb1e1",
        "咬擊：5呎內一名自願、被擒抱、失能或束縛的生物體質豁免DC14；失敗1d4+3（平均5）穿刺及3d6（平均10）暗蝕傷害，目標HP上限降低等於實際暗蝕傷害，吸血鬼回復相同數值HP。"
    ),
    ("Vampire Spawn", "bonus", "Deathless Agility"):(
        "356df60800f2995ba18614a33a6a16e4bfdd30e5d8fc65fc2b9a4af839281474",
        "不死敏捷：附贈動作疾走或撤離。"
    ),
    ("Xorn", "trait", "Earth Glide"):(
        "40af99404cb1255e08b0b37f4b56a72cfdb5b9de451c84400434d916ec0f16bb",
        "遁地：可挖掘穿越非魔法、未加工土壤和石頭，不擾動材料。"
    ),
    ("Xorn", "trait", "Treasure Sense"):(
        "4f1a24c3de0b8accdd5fc38bcd2cbfd1dd0bd795a50ac9f281d0fb2d20d06d46",
        "寶物感應：可精確定位60呎內貴金屬及寶石。"
    ),
    ("Xorn", "action", "Multiattack"):(
        "ddfa50f058671014ddd0cd95d7083d624655c5472f03c4be3c0641b73dfcde58",
        "多重攻擊：進行一次咬擊及三次爪擊。"
    ),
    ("Xorn", "action", "Bite"):(
        "bbaacbd2765bf099756103d052a825eaa96a2704d7b798315ac8ca6f933c6d84",
        "咬擊：近戰攻擊+6，觸及5呎；命中4d6+3（平均17）穿刺傷害。"
    ),
    ("Xorn", "action", "Claw"):(
        "ef6b3beb788606ef90dc703748a44c7ab265b7eafde4480f36365ed79dda4f21",
        "爪擊：近戰攻擊+6，觸及5呎；命中1d10+3（平均8）揮砍傷害。"
    ),
    ("Xorn", "bonus", "Charge"):(
        "7c13f18f024b2c6ee7de8861488408cdf67d6e20538e6cecba0470cbe2c387cc",
        "衝鋒：直線朝可感知的敵人移動至多自身速度或掘穴速度。"
    ),
    ("Adult Black Dragon", "trait", "Amphibious"):(
        "dbedd7007057387dbcfdd120949d9208f0ef051568e4a6e971afa00bd32e1523",
        "兩棲：可在空氣與水中呼吸。"
    ),
    ("Adult Black Dragon", "trait", "Legendary Resistance (3/Day, or 4/Day in Lair)"):(
        "bc65ccee75ec6c912a531d7d190a3ee4c0598179d7722362a2ba591ba6b74375",
        "傳奇抗性：每天3次，巢穴內則每天4次；豁免失敗時可以選擇改為成功。"
    ),
    ("Adult Black Dragon", "action", "Multiattack"):(
        "f0151bdfd0dd44498d54a9b112fd56d714b6b3e6e9acb23b093f6770aa5e5a86",
        "多重攻擊：進行三次撕裂。可將一次攻擊替換為使用施法能力施展 Acid Arrow（3環版）。"
    ),
    ("Adult Black Dragon", "action", "Rend"):(
        "2ae60f93309f32d8256fcc0fafbdea5866feec6e2d33f22a85c0b4e479bc911c",
        "撕裂：近戰攻擊+11，觸及10呎；命中2d6+6（平均13）揮砍及1d8（平均4）酸蝕傷害。"
    ),
    ("Adult Black Dragon", "action", "Acid Breath {@recharge 5}"):(
        "8d867e177bfb86fdda73354b89278bbb2e1d5ba777c61fcfa7526dbbe0333975",
        "酸蝕吐息（充能5–6）：長60呎、寬5呎直線範圍內每名生物敏捷豁免DC18；失敗12d8（平均54）酸蝕傷害，成功半傷。"
    ),
    ("Adult Black Dragon", "spellcasting", "Spellcasting"):(
        "8d7d77ab28e8ee2beed8dc415e795068b9fa8b412a17c00c0a0184104807ecef",
        "施法：以魅力施法（DC17、法術攻擊+9），無需材料成分；隨意 Detect Magic、Fear、Acid Arrow（3環版）；每天各1次 Speak with Dead、Vitriolic Sphere。"
    ),
    ("Adult Blue Dragon", "trait", "Legendary Resistance (3/Day, or 4/Day in Lair)"):(
        "bc65ccee75ec6c912a531d7d190a3ee4c0598179d7722362a2ba591ba6b74375",
        "傳奇抗性：每天3次，巢穴內則每天4次；豁免失敗時可以選擇改為成功。"
    ),
    ("Adult Blue Dragon", "action", "Multiattack"):(
        "4328dda90dba19b122bb4abd1206e3f8ca796ee224869a0d5f529a6647fa1595",
        "多重攻擊：進行三次撕裂。可將一次攻擊替換為使用施法能力施展 Shatter。"
    ),
    ("Adult Blue Dragon", "action", "Rend"):(
        "e8c2aeaa2ea5404f6aed616faafdf5e7a312251a9df4f3535cb4309174340349",
        "撕裂：近戰攻擊+12，觸及10呎；命中2d8+7（平均16）揮砍及1d10（平均5）閃電傷害。"
    ),
    ("Adult Blue Dragon", "action", "Lightning Breath {@recharge 5}"):(
        "0b5e7f23bc4d4cde7a14055aca0d1330450f0a189eb7546373c4dee30eca6a28",
        "閃電吐息（充能5–6）：長90呎、寬5呎直線範圍內每名生物敏捷豁免DC19；失敗11d10（平均60）閃電傷害，成功半傷。"
    ),
    ("Adult Blue Dragon", "spellcasting", "Spellcasting"):(
        "ab8ad0a6d97cb5dfab8a0f7606c6f8578bce4831796fb335c304b0caddf3550f",
        "施法：以魅力施法（DC18），無需材料成分；隨意 Detect Magic、Invisibility、Mage Hand、Shatter；每天各1次 Scrying、Sending。"
    ),
    ("Adult Brass Dragon", "trait", "Legendary Resistance (3/Day, or 4/Day in Lair)"):(
        "bc65ccee75ec6c912a531d7d190a3ee4c0598179d7722362a2ba591ba6b74375",
        "傳奇抗性：每天3次，巢穴內則每天4次；豁免失敗時可以選擇改為成功。"
    ),
    ("Adult Brass Dragon", "action", "Multiattack"):(
        "80a7b7cc6f136b9e30b6760b42cd9d0e10b6e27c6e9dd41a0543b3ea32585a07",
        "多重攻擊：進行三次撕裂。可將一次攻擊替換為睡眠吐息或使用施法能力施展 Scorching Ray。"
    ),
    ("Adult Brass Dragon", "action", "Rend"):(
        "6cbf11c506da986f447ac072038bef4414b618de9f1aed249f46d558397df815",
        "撕裂：近戰攻擊+11，觸及10呎；命中2d10+6（平均17）揮砍及1d8（平均4）火焰傷害。"
    ),
    ("Adult Brass Dragon", "action", "Fire Breath {@recharge 5}"):(
        "e478c32dc02747ef75077591cf92c697910c34ac520246be0a53858ab6df7114",
        "火焰吐息（充能5–6）：長60呎、寬5呎直線範圍內每名生物敏捷豁免DC18；失敗10d8（平均45）火焰傷害，成功半傷。"
    ),
    ("Adult Brass Dragon", "action", "Sleep Breath"):(
        "ad83f35c66c50bd449760eff2fea18cfe6a66abee478294d8b79b77bc9b63d26",
        "睡眠吐息：60呎錐形範圍內每名生物體質豁免DC18；首次失敗失能至自己下回合結束，屆時重擲；第二次失敗昏迷10分鐘。受到傷害或5呎內生物以動作喚醒時提前解除。"
    ),
    ("Adult Brass Dragon", "spellcasting", "Spellcasting"):(
        "f34684df77be9f1e31bc0c3b492716e0d9aea118a9d3e58c5d8886979d0950b4",
        "施法：以魅力施法（DC16），無需材料成分；隨意 Detect Magic、Minor Illusion、Scorching Ray、Shapechange（限野獸或類人生物形態，不獲臨時HP，維持無需專注或臨時HP）、Speak with Animals；每天各1次 Detect Thoughts、Control Weather。"
    ),
    ("Adult Bronze Dragon", "trait", "Amphibious"):(
        "dbedd7007057387dbcfdd120949d9208f0ef051568e4a6e971afa00bd32e1523",
        "兩棲：可在空氣與水中呼吸。"
    ),
    ("Adult Bronze Dragon", "trait", "Legendary Resistance (3/Day, or 4/Day in Lair)"):(
        "bc65ccee75ec6c912a531d7d190a3ee4c0598179d7722362a2ba591ba6b74375",
        "傳奇抗性：每天3次，巢穴內則每天4次；豁免失敗時可以選擇改為成功。"
    ),
    ("Adult Bronze Dragon", "action", "Multiattack"):(
        "bb20ad1178764b6474792ae8b4351810cc122b263ab5c994bea1939bc1410db5",
        "多重攻擊：進行三次撕裂。可將一次攻擊替換為推斥吐息或使用施法能力施展 Guiding Bolt（2環版）。"
    ),
    ("Adult Bronze Dragon", "action", "Rend"):(
        "e8c2aeaa2ea5404f6aed616faafdf5e7a312251a9df4f3535cb4309174340349",
        "撕裂：近戰攻擊+12，觸及10呎；命中2d8+7（平均16）揮砍及1d10（平均5）閃電傷害。"
    ),
    ("Adult Bronze Dragon", "action", "Lightning Breath {@recharge 5}"):(
        "24c2d1cc60c2fea329c6a3fbe6a9a3fdbf6b23ff9fd93a356a908ca118cbb015",
        "閃電吐息（充能5–6）：長90呎、寬5呎直線範圍內每名生物敏捷豁免DC19；失敗10d10（平均55）閃電傷害，成功半傷。"
    ),
    ("Adult Bronze Dragon", "action", "Repulsion Breath"):(
        "f8ef70ae54ed0ab6a9f757fb47649433f2de7bd560ecf91bd5bf7185f2cac8c9",
        "推斥吐息：30呎錐形範圍內每名生物力量豁免DC19；失敗被直線推離至多60呎且倒地。"
    ),
    ("Adult Bronze Dragon", "spellcasting", "Spellcasting"):(
        "55322a6d93034c75c948e2af5fc26e699c549144738b39cb44aeec4d9948c4d4",
        "施法：以魅力施法（DC17、法術攻擊+10），無需材料成分；隨意 Detect Magic、Guiding Bolt（2環版）、Shapechange（限野獸或類人生物形態，不獲臨時HP，維持無需專注或臨時HP）、Speak with Animals、Thaumaturgy；每天各1次 Detect Thoughts、Water Breathing。"
    ),
    ("Adult Copper Dragon", "trait", "Legendary Resistance (3/Day, or 4/Day in Lair)"):(
        "bc65ccee75ec6c912a531d7d190a3ee4c0598179d7722362a2ba591ba6b74375",
        "傳奇抗性：每天3次，巢穴內則每天4次；豁免失敗時可以選擇改為成功。"
    ),
    ("Adult Copper Dragon", "action", "Multiattack"):(
        "ddfdd6b51a55464635dc53e613723eff2b081c0b49b63f841d7aeb0d68fd48e8",
        "多重攻擊：進行三次撕裂。可將一次攻擊替換為遲緩吐息或使用施法能力施展 Mind Spike（4環版）。"
    ),
    ("Adult Copper Dragon", "action", "Rend"):(
        "4ffecb609d7ca4f32aff5626f571ba2989d7ed71477f891705a2980aa470ed87",
        "撕裂：近戰攻擊+11，觸及10呎；命中2d10+6（平均17）揮砍及1d8（平均4）酸蝕傷害。"
    ),
    ("Adult Copper Dragon", "action", "Acid Breath {@recharge 5}"):(
        "e442bdc60183b7d034666eba888a96dadc934c82ebeb8d33c11daff60e579e5e",
        "酸蝕吐息（充能5–6）：長60呎、寬5呎直線範圍內每名生物敏捷豁免DC18；失敗12d8（平均54）酸蝕傷害，成功半傷。"
    ),
    ("Adult Copper Dragon", "action", "Slowing Breath"):(
        "33f7ea68db46f3398d709e62f45fdeacf9523971159af9e0d545ee06064d920b",
        "遲緩吐息：60呎錐形範圍內每名生物體質豁免DC18；失敗至自己下回合結束前不能用反應、速度減半、各回合只能使用動作或附贈動作其一。"
    ),
    ("Adult Copper Dragon", "spellcasting", "Spellcasting"):(
        "bb02cab013ff83bee5826a4760a0dc13d2a9eca93d49ecd788da0b7b8e634227",
        "施法：以魅力施法（DC17），無需材料成分；隨意 Detect Magic、Mind Spike（4環版）、Minor Illusion、Shapechange（限野獸或類人生物形態，不獲臨時HP，維持無需專注或臨時HP）；每天各1次 Greater Restoration、Major Image。"
    ),
    ("Adult Gold Dragon", "trait", "Amphibious"):(
        "dbedd7007057387dbcfdd120949d9208f0ef051568e4a6e971afa00bd32e1523",
        "兩棲：可在空氣與水中呼吸。"
    ),
    ("Adult Gold Dragon", "trait", "Legendary Resistance (3/Day, or 4/Day in Lair)"):(
        "bc65ccee75ec6c912a531d7d190a3ee4c0598179d7722362a2ba591ba6b74375",
        "傳奇抗性：每天3次，巢穴內則每天4次；豁免失敗時可以選擇改為成功。"
    ),
    ("Adult Gold Dragon", "action", "Multiattack"):(
        "c07a4da637adcaf20fce7ee0738ba94d23b288170bf749b4b361e7e42711cf87",
        "多重攻擊：進行三次撕裂。可將一次攻擊替換為使用施法能力施展 Guiding Bolt（2環版）或衰弱吐息。"
    ),
    ("Adult Gold Dragon", "action", "Rend"):(
        "02bf6df1e615f4b96b4a1170617cdb0b10a23a38eb771deaeb3012aa7826dcee",
        "撕裂：近戰攻擊+14，觸及10呎；命中2d8+8（平均17）揮砍及1d8（平均4）火焰傷害。"
    ),
    ("Adult Gold Dragon", "action", "Fire Breath {@recharge 5}"):(
        "2761be50360c440449b969d33dfb1cacad734d68f5d710917d5c0d7148c8d8c1",
        "火焰吐息（充能5–6）：60呎錐形範圍內每名生物敏捷豁免DC21；失敗12d10（平均66）火焰傷害，成功半傷。"
    ),
    ("Adult Gold Dragon", "action", "Weakening Breath"):(
        "d2f24e6701455b8fac7e1d495da2dd8337194d3c20559a01973e60ef93c9e02f",
        "衰弱吐息：60呎錐形範圍內每名尚未受此吐息影響的生物力量豁免DC21；失敗力量型D20檢定具劣勢，傷害擲骰減去1d6（平均3）。每回合結束重擲，成功解除，1分鐘後自動成功。"
    ),
    ("Adult Gold Dragon", "spellcasting", "Spellcasting"):(
        "eebfc58b2b76d975e2bf65d22d8c65b77b74cbe134b95326561ede4a70a448f1",
        "施法：以魅力施法（DC21、法術攻擊+13），無需材料成分；隨意 Detect Magic、Guiding Bolt（2環版）、Shapechange（限野獸或類人生物形態，不獲臨時HP，維持無需專注或臨時HP）；每天各1次 Flame Strike、Zone of Truth。"
    ),
    ("Adult Green Dragon", "trait", "Amphibious"):(
        "dbedd7007057387dbcfdd120949d9208f0ef051568e4a6e971afa00bd32e1523",
        "兩棲：可在空氣與水中呼吸。"
    ),
    ("Adult Green Dragon", "trait", "Legendary Resistance (3/Day, or 4/Day in Lair)"):(
        "bc65ccee75ec6c912a531d7d190a3ee4c0598179d7722362a2ba591ba6b74375",
        "傳奇抗性：每天3次，巢穴內則每天4次；豁免失敗時可以選擇改為成功。"
    ),
    ("Adult Green Dragon", "action", "Multiattack"):(
        "6ae6eb640162e289d2da45f6f218b6f29181c85e399a3cec3e1492f96cdd921c",
        "多重攻擊：進行三次撕裂。可將一次攻擊替換為使用施法能力施展 Mind Spike（3環版）。"
    ),
    ("Adult Green Dragon", "action", "Rend"):(
        "c0a1c6435fa2c70c818bb98834392f4f6f0122d1a866a36b7f7079800c396be3",
        "撕裂：近戰攻擊+11，觸及10呎；命中2d8+6（平均15）揮砍及2d6（平均7）毒素傷害。"
    ),
    ("Adult Green Dragon", "action", "Poison Breath {@recharge 5}"):(
        "b6fac7b1eee3f136fe4ad550d387d493737ee85f76874186e9f234ba53ec00c9",
        "毒素吐息（充能5–6）：60呎錐形範圍內每名生物體質豁免DC18；失敗16d6（平均56）毒素傷害，成功半傷。"
    ),
    ("Adult Green Dragon", "spellcasting", "Spellcasting"):(
        "3f355888c6383a305766c0318d453a2add81168f136b1238ea73eed976fd5490",
        "施法：以魅力施法（DC17），無需材料成分；隨意 Detect Magic、Mind Spike（3環版）；每天1次 Geas。"
    ),
    ("Adult Red Dragon", "trait", "Legendary Resistance (3/Day, or 4/Day in Lair)"):(
        "bc65ccee75ec6c912a531d7d190a3ee4c0598179d7722362a2ba591ba6b74375",
        "傳奇抗性：每天3次，巢穴內則每天4次；豁免失敗時可以選擇改為成功。"
    ),
    ("Adult Red Dragon", "action", "Multiattack"):(
        "f7d87eb3a1d4ad176e5c7246a7c85e0b5e860d5151ac8625c8278bce3925dab7",
        "多重攻擊：進行三次撕裂。可將一次攻擊替換為使用施法能力施展 Scorching Ray。"
    ),
    ("Adult Red Dragon", "action", "Rend"):(
        "99a8fb5df60adc1c876dc1b8e82225064401e79f812af698a332d43b67797df6",
        "撕裂：近戰攻擊+14，觸及10呎；命中1d10+8（平均13）揮砍及2d4（平均5）火焰傷害。"
    ),
    ("Adult Red Dragon", "action", "Fire Breath {@recharge 5}"):(
        "1a25ef092afb818eb8aacc4af995b114f607f5ed84778d9882296e32f86c8a84",
        "火焰吐息（充能5–6）：60呎錐形範圍內每名生物敏捷豁免DC21；失敗17d6（平均59）火焰傷害，成功半傷。"
    ),
    ("Adult Red Dragon", "spellcasting", "Spellcasting"):(
        "2791cdf2209973c6d05ba2140d1330556cdd3e04dff3438339b7f2c319cdb269",
        "施法：以魅力施法（DC20、法術攻擊+12），無需材料成分；隨意 Command（2環版）、Detect Magic、Scorching Ray；每天1次 Fireball。"
    ),
    ("Adult Silver Dragon", "trait", "Legendary Resistance (3/Day, or 4/Day in Lair)"):(
        "bc65ccee75ec6c912a531d7d190a3ee4c0598179d7722362a2ba591ba6b74375",
        "傳奇抗性：每天3次，巢穴內則每天4次；豁免失敗時可以選擇改為成功。"
    ),
    ("Adult Silver Dragon", "action", "Multiattack"):(
        "5c06c5cc5a2bc580614ad43e9b499536efd286ea8e72af0b922ca5509653573d",
        "多重攻擊：進行三次撕裂。可將一次攻擊替換為麻痺吐息或使用施法能力施展 Ice Knife。"
    ),
    ("Adult Silver Dragon", "action", "Rend"):(
        "e91713ea741e4b22eda7809ddf8ea06aa4d022aba73db079e18b51beb667f2a8",
        "撕裂：近戰攻擊+13，觸及10呎；命中2d8+8（平均17）揮砍及1d8（平均4）寒冷傷害。"
    ),
    ("Adult Silver Dragon", "action", "Cold Breath {@recharge 5}"):(
        "8a25542cc600931d3b5eff1a9cec4c19e829a1f959e0733641126b7864cb1863",
        "寒冷吐息（充能5–6）：60呎錐形範圍內每名生物體質豁免DC20；失敗12d8（平均54）寒冷傷害，成功半傷。"
    ),
    ("Adult Silver Dragon", "action", "Paralyzing Breath"):(
        "c2ff3efa170b6b20beebefcddf66c97d38784c4874044674e2bba8bef6a731f5",
        "麻痺吐息：60呎錐形範圍內每名生物體質豁免DC20；首次失敗失能至自己下回合結束，屆時重擲；第二次失敗麻痺，每回合結束重擲，成功解除，1分鐘後自動成功。"
    ),
    ("Adult Silver Dragon", "spellcasting", "Spellcasting"):(
        "e58b076e53d46d8e50754ce8c18cced655a340b33b0756270a17252beef7bd77",
        "施法：以魅力施法（DC19、法術攻擊+11），無需材料成分；隨意 Detect Magic、Hold Monster、Ice Knife、Shapechange（限野獸或類人生物形態，不獲臨時HP，維持無需專注或臨時HP）；每天各1次 Ice Storm（5環版）、Zone of Truth。"
    ),
    ("Adult White Dragon", "trait", "Ice Walk"):(
        "c088f42448c89348387d923b3508836dc90d308cd199f099ffae8a0508e198d2",
        "冰行：可在結冰表面移動及攀爬，不需屬性檢定；冰雪困難地形不需額外移動力。"
    ),
    ("Adult White Dragon", "trait", "Legendary Resistance (3/Day, or 4/Day in Lair)"):(
        "bc65ccee75ec6c912a531d7d190a3ee4c0598179d7722362a2ba591ba6b74375",
        "傳奇抗性：每天3次，巢穴內則每天4次；豁免失敗時可以選擇改為成功。"
    ),
    ("Adult White Dragon", "action", "Multiattack"):(
        "064de79198c2046ae61e3aa38c0a9a60518bdf2f9852db4a4b8fc588b502d518",
        "多重攻擊：進行三次撕裂。"
    ),
    ("Adult White Dragon", "action", "Rend"):(
        "8200dcdceb36704a0ac9bf8fa908f1a0528d0dbcc696c020a9220ffec57ff577",
        "撕裂：近戰攻擊+11，觸及10呎；命中2d6+6（平均13）揮砍及1d8（平均4）寒冷傷害。"
    ),
    ("Adult White Dragon", "action", "Cold Breath {@recharge 5}"):(
        "be49ea648bd5ab57dce55ad8e6cbebd83901d5e765a112fd3c64bb41c1731ef0",
        "寒冷吐息（充能5–6）：60呎錐形範圍內每名生物體質豁免DC19；失敗12d8（平均54）寒冷傷害，成功半傷。"
    ),
    ("Ancient Black Dragon", "trait", "Amphibious"):(
        "dbedd7007057387dbcfdd120949d9208f0ef051568e4a6e971afa00bd32e1523",
        "兩棲：可在空氣與水中呼吸。"
    ),
    ("Ancient Black Dragon", "trait", "Legendary Resistance (4/Day, or 5/Day in Lair)"):(
        "bc65ccee75ec6c912a531d7d190a3ee4c0598179d7722362a2ba591ba6b74375",
        "傳奇抗性：每天4次，巢穴內則每天5次；豁免失敗時可以選擇改為成功。"
    ),
    ("Ancient Black Dragon", "action", "Multiattack"):(
        "dda2c414730faa3014101907fa0bd3da80ccc1f2a356cfe9a40c86bc9c83c447",
        "多重攻擊：進行三次撕裂。可將一次攻擊替換為使用施法能力施展 Acid Arrow（4環版）。"
    ),
    ("Ancient Black Dragon", "action", "Rend"):(
        "ec7cdeae308be2ff9f4c00e5070c9ecaedb70e07bff15590f415308df9cf5cae",
        "撕裂：近戰攻擊+15，觸及15呎；命中2d8+8（平均17）揮砍及2d8（平均9）酸蝕傷害。"
    ),
    ("Ancient Black Dragon", "action", "Acid Breath {@recharge 5}"):(
        "4930dd3c388fa248b3341cd81cf19bf0789e9036190f40ac792693110c27fee5",
        "酸蝕吐息（充能5–6）：長90呎、寬10呎直線範圍內每名生物敏捷豁免DC22；失敗15d8（平均67）酸蝕傷害，成功半傷。"
    ),
    ("Ancient Black Dragon", "spellcasting", "Spellcasting"):(
        "b91f8c10445f8313ab291b077355a1efcb4f96f91c777a894f554b5a06032fcc",
        "施法：以魅力施法（DC21、法術攻擊+13），無需材料成分；隨意 Detect Magic、Fear、Acid Arrow（4環版）；每天各1次 Create Undead、Speak with Dead、Vitriolic Sphere（5環版）。"
    ),
    ("Ancient Blue Dragon", "trait", "Legendary Resistance (4/Day, or 5/Day in Lair)"):(
        "bc65ccee75ec6c912a531d7d190a3ee4c0598179d7722362a2ba591ba6b74375",
        "傳奇抗性：每天4次，巢穴內則每天5次；豁免失敗時可以選擇改為成功。"
    ),
    ("Ancient Blue Dragon", "action", "Multiattack"):(
        "a08c6384f78efb30a15e92663d55128ffe41fa6fb2150d60a783d5a19a1a33ca",
        "多重攻擊：進行三次撕裂。可將一次攻擊替換為使用施法能力施展 Shatter（3環版）。"
    ),
    ("Ancient Blue Dragon", "action", "Rend"):(
        "2414c15afc8879777d10169ba9da8dae4341649ff71ea0c66d1d72d3066264f1",
        "撕裂：近戰攻擊+16，觸及15呎；命中2d8+9（平均18）揮砍及2d10（平均11）閃電傷害。"
    ),
    ("Ancient Blue Dragon", "action", "Lightning Breath {@recharge 5}"):(
        "d8dbaf71c7722581f0812bc50adbd0eb1f116fa568581162e3af5f71b3c230e6",
        "閃電吐息（充能5–6）：長120呎、寬10呎直線範圍內每名生物敏捷豁免DC23；失敗16d10（平均88）閃電傷害，成功半傷。"
    ),
    ("Ancient Blue Dragon", "spellcasting", "Spellcasting"):(
        "397f678ba9cbcc9ee5658e37872cbcaf41eadd921c1e704c4dbd04c7a9ecc676",
        "施法：以魅力施法（DC22），無需材料成分；隨意 Detect Magic、Invisibility、Mage Hand、Shatter（3環版）；每天各1次 Scrying、Sending。"
    ),
    ("Ancient Brass Dragon", "trait", "Legendary Resistance (4/Day, or 5/Day in Lair)"):(
        "bc65ccee75ec6c912a531d7d190a3ee4c0598179d7722362a2ba591ba6b74375",
        "傳奇抗性：每天4次，巢穴內則每天5次；豁免失敗時可以選擇改為成功。"
    ),
    ("Ancient Brass Dragon", "action", "Multiattack"):(
        "4129947a5af5cdf6ef2ad98582778ef3522007561b70719cbdba1564d3ce5897",
        "多重攻擊：進行三次撕裂。可將一次攻擊替換為睡眠吐息或使用施法能力施展 Scorching Ray（3環版）。"
    ),
    ("Ancient Brass Dragon", "action", "Rend"):(
        "8f65222e0bf0cedca226f15bdd27c3bea02eb7b5ba695e751a7a45f70bbf9fb1",
        "撕裂：近戰攻擊+14，觸及15呎；命中2d10+8（平均19）揮砍及2d6（平均7）火焰傷害。"
    ),
    ("Ancient Brass Dragon", "action", "Fire Breath {@recharge 5}"):(
        "b1eecc7072bb561bc817bcaf34f742895c12b27b5416cbeee248f8e5bec7dc3e",
        "火焰吐息（充能5–6）：長90呎、寬5呎直線範圍內每名生物敏捷豁免DC21；失敗13d8（平均58）火焰傷害，成功半傷。"
    ),
    ("Ancient Brass Dragon", "action", "Sleep Breath"):(
        "b25c67eb28df21a68b855d4c98842ea606cb6d9e1833d11e9315a551ed84db42",
        "睡眠吐息：90呎錐形範圍內每名生物體質豁免DC21；首次失敗失能至自己下回合結束，屆時重擲；第二次失敗昏迷10分鐘。受到傷害或5呎內生物以動作喚醒時提前解除。"
    ),
    ("Ancient Brass Dragon", "spellcasting", "Spellcasting"):(
        "0b8040d991774751bf5a71a2ce1ac186344cd6d1f18ff3c024919b4243762ee7",
        "施法：以魅力施法（DC20），無需材料成分；隨意 Detect Magic、Minor Illusion、Scorching Ray（3環版）、Shapechange（限野獸或類人生物形態，不獲臨時HP，維持無需專注或臨時HP）、Speak with Animals；每天各1次 Control Weather、Detect Thoughts。"
    ),
    ("Ancient Bronze Dragon", "trait", "Amphibious"):(
        "dbedd7007057387dbcfdd120949d9208f0ef051568e4a6e971afa00bd32e1523",
        "兩棲：可在空氣與水中呼吸。"
    ),
    ("Ancient Bronze Dragon", "trait", "Legendary Resistance (4/Day, or 5/Day in Lair)"):(
        "bc65ccee75ec6c912a531d7d190a3ee4c0598179d7722362a2ba591ba6b74375",
        "傳奇抗性：每天4次，巢穴內則每天5次；豁免失敗時可以選擇改為成功。"
    ),
    ("Ancient Bronze Dragon", "action", "Multiattack"):(
        "bb20ad1178764b6474792ae8b4351810cc122b263ab5c994bea1939bc1410db5",
        "多重攻擊：進行三次撕裂。可將一次攻擊替換為推斥吐息或使用施法能力施展 Guiding Bolt（2環版）。"
    ),
    ("Ancient Bronze Dragon", "action", "Rend"):(
        "bc68e3ca2717dff70f9a62e35174b59241b7f2888b3ca14df870285476380e05",
        "撕裂：近戰攻擊+16，觸及15呎；命中2d8+9（平均18）揮砍及2d8（平均9）閃電傷害。"
    ),
    ("Ancient Bronze Dragon", "action", "Lightning Breath {@recharge 5}"):(
        "33bf928212d5f291a9328f4cddf46481435d9a6b115821e6932a2031b9422e25",
        "閃電吐息（充能5–6）：長120呎、寬10呎直線範圍內每名生物敏捷豁免DC23；失敗15d10（平均82）閃電傷害，成功半傷。"
    ),
    ("Ancient Bronze Dragon", "action", "Repulsion Breath"):(
        "6fe9a67b38ae4f59a21e09d0be32325370c36b009707ba2d07d18f7b0f2d3287",
        "推斥吐息：30呎錐形範圍內每名生物力量豁免DC23；失敗被直線推離至多60呎且倒地。"
    ),
    ("Ancient Bronze Dragon", "spellcasting", "Spellcasting"):(
        "b58a0ffed0792d52abe5b3042e9b99be13a73a2c2a7e66072cf2d99565bf12fc",
        "施法：以魅力施法（DC22、法術攻擊+14），無需材料成分；隨意 Detect Magic、Guiding Bolt（2環版）、Shapechange（限野獸或類人生物形態，不獲臨時HP，維持無需專注或臨時HP）、Speak with Animals、Thaumaturgy；每天各1次 Detect Thoughts、Control Water、Scrying、Water Breathing。"
    ),
    ("Ancient Copper Dragon", "trait", "Legendary Resistance (4/Day, or 5/Day in Lair)"):(
        "bc65ccee75ec6c912a531d7d190a3ee4c0598179d7722362a2ba591ba6b74375",
        "傳奇抗性：每天4次，巢穴內則每天5次；豁免失敗時可以選擇改為成功。"
    ),
    ("Ancient Copper Dragon", "action", "Multiattack"):(
        "daa6db62a76fab2714f2d56ef4fc6ab8fcd6f9bfb0715237d2e46ddb8eb144df",
        "多重攻擊：進行三次撕裂。可將一次攻擊替換為遲緩吐息或使用施法能力施展 Mind Spike（5環版）。"
    ),
    ("Ancient Copper Dragon", "action", "Rend"):(
        "5fd4cdc1b8952e2de4331f32ed68edac33c37fa6128fcaccdf6360aae29d4d29",
        "撕裂：近戰攻擊+15，觸及15呎；命中2d10+8（平均19）揮砍及2d8（平均9）酸蝕傷害。"
    ),
    ("Ancient Copper Dragon", "action", "Acid Breath {@recharge 5}"):(
        "77fcad5eca06173e6fc3b19829c1692f7f4b5e0d05e47114fdf1c4c2054aff9b",
        "酸蝕吐息（充能5–6）：長90呎、寬10呎直線範圍內每名生物敏捷豁免DC22；失敗14d8（平均63）酸蝕傷害，成功半傷。"
    ),
    ("Ancient Copper Dragon", "action", "Slowing Breath"):(
        "432e3486f5760e16504ae226cbf8381d2ddde4370320b3291b6950934ff81c85",
        "遲緩吐息：90呎錐形範圍內每名生物體質豁免DC22；失敗至自己下回合結束前不能用反應、速度減半、各回合只能使用動作或附贈動作其一。"
    ),
    ("Ancient Copper Dragon", "spellcasting", "Spellcasting"):(
        "0ab19da358bfb767beecf89c596bbbc32306592d5dc1c64b6ebbad729c908247",
        "施法：以魅力施法（DC21），無需材料成分；隨意 Detect Magic、Mind Spike（5環版）、Minor Illusion、Shapechange（限野獸或類人生物形態，不獲臨時HP，維持無需專注或臨時HP）；每天各1次 Greater Restoration、Major Image、Project Image。"
    ),
    ("Ancient Gold Dragon", "trait", "Amphibious"):(
        "dbedd7007057387dbcfdd120949d9208f0ef051568e4a6e971afa00bd32e1523",
        "兩棲：可在空氣與水中呼吸。"
    ),
    ("Ancient Gold Dragon", "trait", "Legendary Resistance (4/Day, or 5/Day in Lair)"):(
        "bc65ccee75ec6c912a531d7d190a3ee4c0598179d7722362a2ba591ba6b74375",
        "傳奇抗性：每天4次，巢穴內則每天5次；豁免失敗時可以選擇改為成功。"
    ),
    ("Ancient Gold Dragon", "action", "Multiattack"):(
        "08a4f0d1f230aed8cb4a891eb3cc1af1dac86e8474da40e6a5aa6582cd559b65",
        "多重攻擊：進行三次撕裂。可將一次攻擊替換為使用施法能力施展 Guiding Bolt（4環版）或衰弱吐息。"
    ),
    ("Ancient Gold Dragon", "action", "Rend"):(
        "966d2cd57466c2ac2b68e6b9bc0e7d7c27275fe9812b700a1e94b7ff4a33696e",
        "撕裂：近戰攻擊+17，觸及15呎；命中2d8+10（平均19）揮砍及2d8（平均9）火焰傷害。"
    ),
    ("Ancient Gold Dragon", "action", "Fire Breath {@recharge 5}"):(
        "1a2eba1abd349d35e3b4bc67d7b0704ab5df06711ca50244dd0cc896dec0885b",
        "火焰吐息（充能5–6）：90呎錐形範圍內每名生物敏捷豁免DC24；失敗13d10（平均71）火焰傷害，成功半傷。"
    ),
    ("Ancient Gold Dragon", "action", "Weakening Breath"):(
        "7c2541e0953b34f19420016763ba4e7cefb7ba142f2175f4d2d78dcc880b2803",
        "衰弱吐息：90呎錐形範圍內每名尚未受此吐息影響的生物力量豁免DC24；失敗力量型D20檢定具劣勢，傷害擲骰減去1d10（平均5）。每回合結束重擲，成功解除，1分鐘後自動成功。"
    ),
    ("Ancient Gold Dragon", "spellcasting", "Spellcasting"):(
        "c14dd34038af39c93a18d78cb2774c8244f1a8fe78eb2e9f137ac286f6daccd0",
        "施法：以魅力施法（DC24、法術攻擊+16），無需材料成分；隨意 Detect Magic、Guiding Bolt（4環版）、Shapechange（限野獸或類人生物形態，不獲臨時HP，維持無需專注或臨時HP）；每天各1次 Flame Strike（6環版）、Word of Recall、Zone of Truth。"
    ),
    ("Ancient Green Dragon", "trait", "Amphibious"):(
        "dbedd7007057387dbcfdd120949d9208f0ef051568e4a6e971afa00bd32e1523",
        "兩棲：可在空氣與水中呼吸。"
    ),
    ("Ancient Green Dragon", "trait", "Legendary Resistance (4/Day, or 5/Day in Lair)"):(
        "bc65ccee75ec6c912a531d7d190a3ee4c0598179d7722362a2ba591ba6b74375",
        "傳奇抗性：每天4次，巢穴內則每天5次；豁免失敗時可以選擇改為成功。"
    ),
    ("Ancient Green Dragon", "action", "Multiattack"):(
        "e8a36ba312a4791d7323021d495573414faf824102ffab8b121117b4d3bff450",
        "多重攻擊：進行三次撕裂。可將一次攻擊替換為使用施法能力施展 Mind Spike（5環版）。"
    ),
    ("Ancient Green Dragon", "action", "Rend"):(
        "85d834bdc4b736019e6233dcc8046a6b6c5a82a345f5bb14913659b1db72452d",
        "撕裂：近戰攻擊+15，觸及15呎；命中2d8+8（平均17）揮砍及3d6（平均10）毒素傷害。"
    ),
    ("Ancient Green Dragon", "action", "Poison Breath {@recharge 5}"):(
        "d35a536ee76929fd82ef01d6b90cb701fedd8b752befb985a1152ff08070a61e",
        "毒素吐息（充能5–6）：90呎錐形範圍內每名生物體質豁免DC22；失敗22d6（平均77）毒素傷害，成功半傷。"
    ),
    ("Ancient Green Dragon", "spellcasting", "Spellcasting"):(
        "e64f988e652210494d52a29638e8ddb234dc3d2498248c27958eff380dd6b368",
        "施法：以魅力施法（DC21），無需材料成分；隨意 Detect Magic、Mind Spike（5環版）；每天各1次 Geas、Modify Memory。"
    ),
    ("Ancient Red Dragon", "trait", "Legendary Resistance (4/Day, or 5/Day in Lair)"):(
        "bc65ccee75ec6c912a531d7d190a3ee4c0598179d7722362a2ba591ba6b74375",
        "傳奇抗性：每天4次，巢穴內則每天5次；豁免失敗時可以選擇改為成功。"
    ),
    ("Ancient Red Dragon", "action", "Multiattack"):(
        "d66741f0223d3f485de94108fdf2e1a7367e04b6bf9c71acd0f38f3c062be1f8",
        "多重攻擊：進行三次撕裂。可將一次攻擊替換為使用施法能力施展 Scorching Ray（3環版）。"
    ),
    ("Ancient Red Dragon", "action", "Rend"):(
        "849a324b461baadc6e76dc7f4a55d69beaa1e1da3d73ff7e440879a18b8f97dc",
        "撕裂：近戰攻擊+17，觸及15呎；命中2d8+10（平均19）揮砍及3d6（平均10）火焰傷害。"
    ),
    ("Ancient Red Dragon", "action", "Fire Breath {@recharge 5}"):(
        "b6b97aba7af06e9840e66b312b8ed53f65ac17855a4cbea64a8d26a635aaab73",
        "火焰吐息（充能5–6）：90呎錐形範圍內每名生物敏捷豁免DC24；失敗26d6（平均91）火焰傷害，成功半傷。"
    ),
    ("Ancient Red Dragon", "spellcasting", "Spellcasting"):(
        "cee1cc8d182eda1aa336ae6c8b1299dd22cc2c6d7ff3bb5e79f0a08db62ed3df",
        "施法：以魅力施法（DC23、法術攻擊+15），無需材料成分；隨意 Command（2環版）、Detect Magic、Scorching Ray（3環版）；每天各1次 Fireball（6環版）、Scrying。"
    ),
    ("Ancient Silver Dragon", "trait", "Legendary Resistance (4/Day, or 5/Day in Lair)"):(
        "bc65ccee75ec6c912a531d7d190a3ee4c0598179d7722362a2ba591ba6b74375",
        "傳奇抗性：每天4次，巢穴內則每天5次；豁免失敗時可以選擇改為成功。"
    ),
    ("Ancient Silver Dragon", "action", "Multiattack"):(
        "d4716fe81bf2484922ae17a32b6636a364c66a8ee779edd8d4f7b10306d49f1b",
        "多重攻擊：進行三次撕裂。可將一次攻擊替換為麻痺吐息或使用施法能力施展 Ice Knife（2環版）。"
    ),
    ("Ancient Silver Dragon", "action", "Rend"):(
        "4b21bfe8c58693e31becf208bc00e8c064822a17111c443055ba5169e59b823a",
        "撕裂：近戰攻擊+17，觸及15呎；命中2d8+10（平均19）揮砍及2d8（平均9）寒冷傷害。"
    ),
    ("Ancient Silver Dragon", "action", "Cold Breath {@recharge 5}"):(
        "c34d31132a8f196ae3ed9287c8da558f154cb2585aa0745697c88f640813e7f7",
        "寒冷吐息（充能5–6）：90呎錐形範圍內每名生物體質豁免DC24；失敗15d8（平均67）寒冷傷害，成功半傷。"
    ),
    ("Ancient Silver Dragon", "action", "Paralyzing Breath"):(
        "722721f5f8204fd053878a215a50946e40c5a4d3155015d4a8703bfea8c628e3",
        "麻痺吐息：90呎錐形範圍內每名生物體質豁免DC24；首次失敗失能至自己下回合結束，屆時重擲；第二次失敗麻痺，每回合結束重擲，成功解除，1分鐘後自動成功。"
    ),
    ("Ancient Silver Dragon", "spellcasting", "Spellcasting"):(
        "7256290f19c9583493f6a2cf4abebdf5505074511cfd89dbcba11c6d05715110",
        "施法：以魅力施法（DC23、法術攻擊+15），無需材料成分；隨意 Detect Magic、Hold Monster、Ice Knife（2環版）、Shapechange（限野獸或類人生物形態，不獲臨時HP，維持無需專注或臨時HP）；每天各1次 Control Weather、Ice Storm（7環版）、Teleport、Zone of Truth。"
    ),
    ("Ancient White Dragon", "trait", "Ice Walk"):(
        "c088f42448c89348387d923b3508836dc90d308cd199f099ffae8a0508e198d2",
        "冰行：可在結冰表面移動及攀爬，不需屬性檢定；冰雪困難地形不需額外移動力。"
    ),
    ("Ancient White Dragon", "trait", "Legendary Resistance (4/Day, or 5/Day in Lair)"):(
        "bc65ccee75ec6c912a531d7d190a3ee4c0598179d7722362a2ba591ba6b74375",
        "傳奇抗性：每天4次，巢穴內則每天5次；豁免失敗時可以選擇改為成功。"
    ),
    ("Ancient White Dragon", "action", "Multiattack"):(
        "064de79198c2046ae61e3aa38c0a9a60518bdf2f9852db4a4b8fc588b502d518",
        "多重攻擊：進行三次撕裂。"
    ),
    ("Ancient White Dragon", "action", "Rend"):(
        "da7d3f7b1cc95e3cfb28c7875bf165bcb035f99a0c3daa741afc0b10f87c8a93",
        "撕裂：近戰攻擊+14，觸及15呎；命中2d8+8（平均17）揮砍及2d6（平均7）寒冷傷害。"
    ),
    ("Ancient White Dragon", "action", "Cold Breath {@recharge 5}"):(
        "05150911e44fc57fd88af506790b12c6a4a8a4c69222502992ba429f3d7ce893",
        "寒冷吐息（充能5–6）：90呎錐形範圍內每名生物體質豁免DC22；失敗14d8（平均63）寒冷傷害，成功半傷。"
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
