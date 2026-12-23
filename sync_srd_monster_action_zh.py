"""Public 5R SRD ability quick-reference notes; no private references consulted.

Derived from System Reference Document 5.2.1 by Wizards of the Coast LLC, CC BY 4.0,
https://www.dndbeyond.com/srd
https://creativecommons.org/licenses/by/4.0/
Legendary action source pages 258, 264–272, 276–277, 291–295, 303–304, 309–310, 318–320, 324–328, 331–332, 334–336, 340–341. Additional source pages 279, 296–297, 301, 326–328, 331–332, 337–339. Additional source pages 278, 290, 297, 299–300, 308–309, 313, 320, 326–327, 329, 343–364. Additional source pages 258, 263, 280–281, 283, 302–305, 309–310, 315–321, 330, 333, 335–336. Additional source pages 261–263, 267–268, 272–273, 275, 283, 285–286, 289, 298–301, 304, 306–307, 310–311, 314–315, 330–331, 336. Additional source pages 264–272, 276–277, 291–295, 318–320, 324–326, 340–341. Additional source pages 260–261, 272–275, 277–278, 281, 289–290, 297, 300–301, 303–306, 311–313, 329, 333–335, 343–344. Additional source pages 259–260, 263–264, 266, 268–270, 275–276, 279, 285, 290–291, 293–294, 306–307, 318–319, 323–325, 339–340, 343. Additional source pages 298, 308, 316, 321, 327, 344, 346–357, 359–360, 363–364. Additional source pages 258–259, 265–266, 272–275, 280, 284, 288, 292–293, 296, 305–306, 311–314, 320, 323, 332, 337, 341–342, 353. Additional source pages 266, 275, 282, 284, 286, 295, 297, 302, 305, 313–314, 316, 321–323, 329, 336–337, 341. Additional source pages 262, 282–283, 284–285, 309, 313, 326, 333, 339, 342, 343–344. Additional source pages 286–287, 295, 301, 307–308, 317, 343. Additional source pages 263, 271, 281, 289–290, 296, 302, 307, 312, 322, 329. Source pages 259, 261–262, 272, 278–279, 287–288, 290, 293, 297, 299, 309, 312, 320–321, 326–327, 342–343, 345–347, 351–352, 354, 357–358, 364:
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
    ("Balor", "trait", "Death Throes"):(
        "a46f87a7a13fa299df91d62c85af6197fc0f79e156c299209ee65932790147b0",
        "死亡爆炸：死亡時自身30呎光環每名生物敏捷豁免DC20；失敗9d6（平均31）火焰及9d6（平均31）力場傷害，成功半傷。若在無底深淵之外死亡，立即於深淵某地恢復新身體及全部HP。"
    ),
    ("Balor", "trait", "Fire Aura"):(
        "93cc386f38365f5c78279fb362ddc49ed65864d3853ccbc0736bfb387371a7d7",
        "烈焰光環：自身每回合結束時，5呎光環每名生物受3d8（平均13）火焰傷害。"
    ),
    ("Balor", "trait", "Legendary Resistance (3/Day)"):(
        "e3fda5bfe23462adddd25a083ae3f2bbe646a1ef8a5c6728af9b48f24c9cfffd",
        "傳奇抗性（每天3次）：豁免失敗時可選擇改為成功。"
    ),
    ("Balor", "action", "Multiattack"):(
        "a8053ce32542f188f28936d8525a6239fcd12649109f60cd6cd4ba24d3388c3c",
        "多重攻擊：進行一次烈焰鞭與一次閃電劍攻擊。"
    ),
    ("Balor", "action", "Flame Whip"):(
        "35ef684c8f961d5653ddf50717d1a71527aa7f12748b7b1b139326bd9b8c237a",
        "烈焰鞭：近戰攻擊+14，觸及30呎；命中3d6+8（平均18）力場及5d6（平均17）火焰傷害。巨型或更小生物被直線拉近至多25呎並倒地。"
    ),
    ("Balor", "action", "Lightning Blade"):(
        "a76d9002c0d424695adee2068859ec44eda7c1a38f4cc7d4ac11aa5e26609485",
        "閃電劍：近戰攻擊+14，觸及10呎；命中3d8+8（平均21）力場及4d10（平均22）閃電傷害，目標不能用反應至魔怪下回合開始。"
    ),
    ("Balor", "bonus", "Teleport"):(
        "6afdb794169705e13ba6f2f0cf263029b0cad38c9176faffd2885fdf4bee1842",
        "傳送：自身或10呎內另一名自願惡魔傳送至多60呎，目的地須為自身可見且無生物占據的空間。"
    ),
    ("Barbed Devil", "trait", "Barbed Hide"):(
        "5dd1df2d7d786a3ae4d6ad95fb15a0c806f8adb8c8114a382f5e3686f8135618",
        "尖刺外皮：自身每回合開始時，對它擒抱或擒抱它的任何生物造成1d10（平均5）穿刺傷害。"
    ),
    ("Barbed Devil", "action", "Multiattack"):(
        "a8cdfeb814675d6608e66516d337aef160aba8b387f5330627110cdc293769f4",
        "多重攻擊：進行一次雙爪及一次尾擊，或兩次投擲火焰。"
    ),
    ("Barbed Devil", "action", "Claws"):(
        "9bad95466b1a457094dba7686f6f0063df0747744598a5dde536116418d7f31b",
        "雙爪：近戰攻擊+6，觸及5呎；命中2d6+3（平均10）穿刺傷害，大型或更小生物被雙爪擒抱（逃脫DC13）。"
    ),
    ("Barbed Devil", "action", "Tail"):(
        "12f98ac03043645ae6b4ed23e83a6a7a6d681b1295f435f09a2f561d54302d09",
        "尾擊：近戰攻擊+6，觸及10呎；命中2d10+3（平均14）揮砍傷害。"
    ),
    ("Barbed Devil", "action", "Hurl Flame"):(
        "e3ff65cdfa46384808f68e1dd7e69806cf8d2f50b1b1925110e540537eb71198",
        "投擲火焰：遠程攻擊+5，射程150呎；命中5d6（平均17）火焰傷害，未被穿戴或攜帶的可燃物開始燃燒。"
    ),
    ("Bearded Devil", "action", "Multiattack"):(
        "7cefd8b66e9ab8931f0fbd97ac274d4ac234f3f8c89e63dab15b51c6d892fccd",
        "多重攻擊：進行一次鬍鬚與一次地獄長刀攻擊。"
    ),
    ("Bearded Devil", "action", "Beard"):(
        "c3321fc699b4b9aef829e226b0a5c91bab9f63dd63a3fa66f752c63201747af9",
        "鬍鬚：近戰攻擊+5，觸及5呎；命中1d8+3（平均7）穿刺傷害，並中毒至魔鬼下回合開始；中毒期間不能回復HP。"
    ),
    ("Bearded Devil", "action", "Infernal Glaive"):(
        "cc4407918a9016122ec17302f661cca3b6c79a10f93e6fd8f94fc8e92ad54108",
        "地獄長刀：近戰攻擊+5，觸及10呎；命中1d10+3（平均8）揮砍傷害；生物若尚無地獄創傷須體質豁免DC12，失敗受創，每回合開始失去1d10（平均5）HP。創傷於1分鐘後、法術回復目標HP時，或目標或其5呎內生物用動作通過感知（醫藥）DC12止血時閉合。"
    ),
    ("Bone Devil", "action", "Multiattack"):(
        "545de67a240c0b22ef9e69b79a135553fd3b24053b79d06d7686e758071b9c32",
        "多重攻擊：進行兩次爪擊與一次地獄螫刺。"
    ),
    ("Bone Devil", "action", "Claw"):(
        "bcecfba4f379eb176b74245569ff6c803ab6cacb13fccdc9cda0df28cf95e1cf",
        "爪擊：近戰攻擊+8，觸及10呎；命中2d8+4（平均13）揮砍傷害。"
    ),
    ("Bone Devil", "action", "Infernal Sting"):(
        "849015d565cd26b7c4d7d541ce2ba2f3f9a77f076d047d60a6ed2a555475ec86",
        "地獄螫刺：近戰攻擊+8，觸及10呎；命中2d10+4（平均15）穿刺及4d8（平均18）毒素傷害，並中毒至魔鬼下回合開始；中毒時不能回復HP。"
    ),
    ("Chain Devil", "action", "Multiattack"):(
        "4c3d3612d7540ef7de944a52ff3b65c0547a8c36965a103f8885d98d89dad0ec",
        "多重攻擊：進行兩次鎖鏈攻擊並召喚地獄鎖鏈。"
    ),
    ("Chain Devil", "action", "Chain"):(
        "0e53f506fe85cf29320f5e3404066a6d70d4ec3e84d1c538d8fecfea4f603080",
        "鎖鏈：近戰攻擊+7，觸及10呎；命中2d6+4（平均11）揮砍傷害；大型或更小生物被兩條鎖鏈之一擒抱（逃脫DC14），期間束縛。"
    ),
    ("Chain Devil", "action", "Conjure Infernal Chain"):(
        "7eee7d3543c5bb9b83e465c56c7c842e856121779fd9f807c702d73f2b4d562e",
        "召喚地獄鎖鏈：60呎內一名可見生物敏捷豁免DC15；失敗2d4+4（平均9）火焰傷害，並束縛至魔鬼下回合結束（鎖鏈消失）；大型或更小生物直線被拉近至多30呎。成功則鎖鏈消失。"
    ),
    ("Chain Devil", "reaction", "Unnerving Gaze"):(
        "cdfa149f2228022a4e90c13e43d7d3a278bda718938dafb9cdcd8c9040389efb",
        "駭人凝視：一名相互可見的生物在魔鬼30呎內開始回合時，以反應令目標感知豁免DC15；失敗恐懼至該回合結束；成功後24小時免疫這名魔鬼的凝視。"
    ),
    ("Cloud Giant", "action", "Multiattack"):(
        "968087e8cae5385f110fbf924e025472157b484502fad4fa925a9c4b871ef023",
        "多重攻擊：進行兩次雷鳴錘或雷雲攻擊，可任意搭配，並可替換其中一次為施展 Fog Cloud。"
    ),
    ("Cloud Giant", "action", "Thunderous Mace"):(
        "9f1a0a8857a24213bedb6e89a0cb0b4524f61ccf55a2734e7a366979211a4b06",
        "雷鳴錘：近戰攻擊+12，觸及10呎；命中3d8+8（平均21）鈍擊及2d6（平均7）雷鳴傷害。"
    ),
    ("Cloud Giant", "action", "Thundercloud"):(
        "209c97e853e4139574c3c5676a6a3b31c32d2f5c540c032fb57bc34b02f45361",
        "雷雲：遠程攻擊+12，射程240呎；命中3d6+8（平均18）雷鳴傷害，目標失能至自己下回合結束。"
    ),
    ("Cloud Giant", "spellcasting", "Spellcasting"):(
        "7daf4ed0721c727c1058d76f5126648d135d409eb9232bcc424bf2aa79b868e5",
        "施法：以魅力（DC15）施法，不需材料成分；隨意 Detect Magic、Fog Cloud、Light；每天各1次 Control Weather、Gaseous Form、Telekinesis。"
    ),
    ("Cloud Giant", "spellcasting", "Misty Step"):(
        "b36fce9a2784e6f66e3eed36889a65cbd6a750b9b47708f1e163ef7f48226a35",
        "迷蹤步：附贈動作施展 Misty Step，沿用魅力施法。"
    ),
    ("Erinyes", "trait", "Magic Rope"):(
        "bee9b20d7592a2f92bacfbff96a96bad288ef9085ca9eb7b04a1313ece66ea0c",
        "魔法繩索：持有時可使用纏絞繩索。繩AC20、HP90、免疫毒素及心靈傷害；HP歸0、與魔鬼相距至少5呎達1小時、或魔鬼死亡，繩化為塵土。完成短休或長休可完全修復受損或摧毀的繩。"
    ),
    ("Erinyes", "action", "Multiattack"):(
        "8ab3d79dd4a030595177f26d3bf1a60b8b7f060828f9a179569bf61a4013b428",
        "多重攻擊：進行三次枯萎劍攻擊，並可使用纏絞繩索。"
    ),
    ("Erinyes", "action", "Withering Sword"):(
        "f166fcaec9090a2937a98850dcaf5325f84cbcf3dd76f0eb5c9ba8421c55a847",
        "枯萎劍：近戰攻擊+8，觸及5呎；命中2d8+4（平均13）揮砍及2d10（平均11）暗蝕傷害。"
    ),
    ("Erinyes", "action", "Entangling Rope (Requires Magic Rope)"):(
        "9a1f9babfad14601febec512dee4774453827a6bfd1d4f7679cb34726c1f9183",
        "纏絞繩索（需魔法繩索）：120呎內一名可見生物力量豁免DC16；失敗4d6（平均14）力場傷害並束縛，直到繩索摧毀、魔鬼用附贈動作釋放或再次使用此能力。"
    ),
    ("Erinyes", "reaction", "Parry"):(
        "99356d16c17b587fd7b285c0fbba9320e548d3358e8b44e5e4398a27954c7291",
        "格擋：持武器時被近戰攻擊檢定命中，用反應使對該次攻擊的AC+4，可能使其未命中。"
    ),
    ("Fire Giant", "action", "Multiattack"):(
        "17694b5f5a2c0acf0ae2b59c2197ddbc425b231fb6bffffe93018dbf5749ef70",
        "多重攻擊：進行兩次火焰劍或投錘攻擊，可任意搭配。"
    ),
    ("Fire Giant", "action", "Flame Sword"):(
        "d1abe4a61614239a96aba9cf36e23c05b65c2ba7e8f40190c8e648d485538e16",
        "火焰劍：近戰攻擊+11，觸及10呎；命中4d6+7（平均21）揮砍及3d6（平均10）火焰傷害。"
    ),
    ("Fire Giant", "action", "Hammer Throw"):(
        "08c745c6a5afac5ca5244dfcacbf9e9531f0e575a7358a52952c85a2fc0c274e",
        "投錘：遠程攻擊+11，射程60/240呎；命中3d10+7（平均23）鈍擊及1d8（平均4）火焰傷害，目標直線被推離至多15呎，且自己下回合結束前的下一次攻擊檢定具劣勢。"
    ),
    ("Frost Giant", "action", "Multiattack"):(
        "a3df6d081d960c719349bd184db557ba37f65c49fb92624e1c0f1aedba4bb346",
        "多重攻擊：進行兩次冰霜斧或巨弓攻擊，可任意搭配。"
    ),
    ("Frost Giant", "action", "Frost Axe"):(
        "f91e2cbe8d856f66f9dfc3c93d8114b546e7d88b22495ee85af62dc7310996c4",
        "冰霜斧：近戰攻擊+9，觸及10呎；命中2d12+6（平均19）揮砍及2d8（平均9）寒冷傷害。"
    ),
    ("Frost Giant", "action", "Great Bow"):(
        "9521073c78bb6ab6618c15e40360fe2dad41ea7d680f1b163d1f3c2019184d49",
        "巨弓：遠程攻擊+9，射程150/600呎；命中2d10+6（平均17）穿刺及2d6（平均7）寒冷傷害，目標速度減少10呎至自己下回合結束。"
    ),
    ("Frost Giant", "bonus", "War Cry {@recharge 5}"):(
        "c59da11ac40b4f55a58e83e59bfde5318343a8cf4b4f58bbb3a86619749cede9",
        "戰吼（充能5–6）：自身或選一名可看見或聽見巨人的生物，獲2d10+5（平均16）臨時HP，攻擊檢定具優勢至巨人下回合開始。"
    ),
    ("Glabrezu", "action", "Multiattack"):(
        "49215b26589e260f29268b07bc7226248c8b030ead3cc40cb58de03b103ba656",
        "多重攻擊：進行兩次鉗擊並使用猛擊或施法。"
    ),
    ("Glabrezu", "action", "Pincer"):(
        "24c10a4f021763ac1da9db3ffcf05a4196dd62eacce17fb2cc043e2fa6820776",
        "鉗擊：近戰攻擊+9，觸及10呎；命中2d10+5（平均16）揮砍傷害，中型或更小生物被兩鉗之一擒抱（逃脫DC15）。"
    ),
    ("Glabrezu", "action", "Pummel"):(
        "c08ef431482dafaa914a98b3b253b8e83f0b03fe2aea072c055ad78449956e23",
        "猛擊：一名被自身擒抱的生物敏捷豁免DC17；失敗3d6+5（平均15）鈍擊傷害，成功半傷。"
    ),
    ("Glabrezu", "spellcasting", "Spellcasting"):(
        "3ee0c26c8515a129caafca0092d149aff44e25b3752cab3ab9c1595dc7e28a31",
        "施法：以智力（DC16）施法，不需材料成分；隨意 Darkness、Detect Magic、Dispel Magic；每天各1次 Confusion、Fly、Power Word Stun。"
    ),
    ("Hezrou", "trait", "Stench"):(
        "d03e4da258226c5252be5f4288a1c7c2a76156780e76da4873e4119d50560c74",
        "惡臭：在自身10呎光環內開始回合的任何生物體質豁免DC16；失敗中毒至該生物下回合開始。"
    ),
    ("Hezrou", "action", "Multiattack"):(
        "e723482d91c59ad8cbcbf22f97509fee034019b6e63352235e86756a15ce7f06",
        "多重攻擊：進行三次撕裂。"
    ),
    ("Hezrou", "action", "Rend"):(
        "e3ae52a4385bc7e67c2db7fd7e8b1f6051175be51fc9b9cf5aed14c337b2ba06",
        "撕裂：近戰攻擊+7，觸及5呎；命中1d4+4（平均6）揮砍及2d8（平均9）毒素傷害。"
    ),
    ("Hezrou", "bonus", "Leap"):(
        "71013b912cea700f8e33e9e7e3d991400ae66823748096b3cd3e520d5eca0c48",
        "跳躍：花10呎移動力跳至多30呎。"
    ),
    ("Hill Giant", "action", "Multiattack"):(
        "75d1cdd6fe80fcb6d0ddb5c88a7bb38bf5bf8b878a40918d1a28928db125f77c",
        "多重攻擊：進行兩次樹幹重棒或投擲垃圾攻擊，可任意搭配。"
    ),
    ("Hill Giant", "action", "Tree Club"):(
        "7f81b4a75005d97bc74fb3e45acb85d8a9ab998290d6f79cd07183a701e8f2fc",
        "樹幹重棒：近戰攻擊+8，觸及10呎；命中3d8+5（平均18）鈍擊傷害，大型或更小生物倒地。"
    ),
    ("Hill Giant", "action", "Trash Lob"):(
        "989b5ca9093d4366258612a8727257fd87051458c1b9b064e757296235502487",
        "投擲垃圾：遠程攻擊+8，射程60/240呎；命中2d10+5（平均16）鈍擊傷害，目標中毒至自己下回合結束。"
    ),
    ("Horned Devil", "action", "Multiattack"):(
        "2df786acb3a925fecf99e71508f1102ced1cc1786344a157aaf9d0b98bc5f9ed",
        "多重攻擊：進行三次灼熱叉或投擲火焰攻擊，可任意搭配；可替換一次為地獄尾擊。"
    ),
    ("Horned Devil", "action", "Searing Fork"):(
        "ede07691e76aacef3a2448f3159dfd898a26470fa3832d3fd366c5aa610d69f0",
        "灼熱叉：近戰攻擊+10，觸及10呎；命中2d8+6（平均15）穿刺及2d8（平均9）火焰傷害。"
    ),
    ("Horned Devil", "action", "Hurl Flame"):(
        "df25cf6a62719e00b39ac1579a58adcaeca2bcec19a08612eb0f3805f91f8a5e",
        "投擲火焰：遠程攻擊+8，射程150呎；命中5d8+4（平均26）火焰傷害，未被穿戴或攜帶的可燃物開始燃燒。"
    ),
    ("Horned Devil", "action", "Infernal Tail"):(
        "1e67321d5383db0d60b54ca3053db4c75bd222c7460e0be461ae9208367c5465",
        "地獄尾擊：10呎內一名可見生物敏捷豁免DC17；失敗1d8+6（平均10）暗蝕傷害，若無地獄創傷則受創；每回合開始失去3d6（平均10）HP。創傷於1分鐘後、法術回復目標HP時、或目標或其5呎內生物用動作感知（醫藥）DC17成功止血時閉合。"
    ),
    ("Ice Devil", "action", "Multiattack"):(
        "2a0fc0757ee4ce38cc837727db6828ce15bafcd309d2b7c7f4da8f852b4d56d6",
        "多重攻擊：進行三次冰矛攻擊，其中一次可換尾擊。"
    ),
    ("Ice Devil", "action", "Ice Spear"):(
        "2c48b817327a4fd8b65a137d9d71ed643c9db0ffa9c3b17a8d1d60f6627d2368",
        "冰矛：近戰或遠程攻擊+10，觸及5呎或射程30/120呎；命中2d8+5（平均14）穿刺及3d6（平均10）寒冷傷害。至目標下回合結束前不能用附贈動作或反應，速度減少10呎，各回合只能移動或用一個動作其一。遠程攻擊後冰矛立即魔法返回。"
    ),
    ("Ice Devil", "action", "Tail"):(
        "a304fa2ace19267b3e5bcfab1191fbd9078fb3778f8609b6412f6e75746b8880",
        "尾擊：近戰攻擊+10，觸及10呎；命中3d6+5（平均15）鈍擊及4d8（平均18）寒冷傷害。"
    ),
    ("Ice Devil", "spellcasting", "Ice Wall {@recharge}"):(
        "dea99781ad016802635afcaaa2cb7ce2b0c949f8f3b29fea651def7895b35132",
        "冰牆（充能6）：以智力（DC17）施展 Wall of Ice（8環版），不需任何施法成分。"
    ),
    ("Lemure", "trait", "Hellish Restoration"):(
        "4552a959bcd0db97222d98d9d9ae35c03638dc96b331c10fefd6eecdf798adf9",
        "地獄復生：在九層地獄死亡時，1d10天後回滿HP復活；若被受 Bless 影響的生物殺死，或遺骸被灑上聖水，則不會復生。"
    ),
    ("Lemure", "action", "Vile Slime"):(
        "028e229bc7f1e43dfbabff6652fb0a5e21eb375c03b1c2ae2680a77abf26cf0c",
        "污穢黏液：近戰攻擊+2，觸及5呎；命中1d4（平均2）毒素傷害。"
    ),
    ("Marilith", "trait", "Reactive"):(
        "97ac9a70d18b58397a9a63863e8ba9185e813fa7fcfbe55b2a5ac80a2a9bf773",
        "多重反應：戰鬥中每個回合都可用一次反應。"
    ),
    ("Marilith", "action", "Multiattack"):(
        "799c2983761401f465e01b95015fe85535858b14ae2323fc334bae8b05dca3f2",
        "多重攻擊：進行六次契約劍攻擊並使用絞纏。"
    ),
    ("Marilith", "action", "Pact Blade"):(
        "4dfb4435fc7ca68417ddd5072b7126c7568b488dd7b00a13e5987934d770f179",
        "契約劍：近戰攻擊+10，觸及5呎；命中1d10+5（平均10）揮砍及2d6（平均7）暗蝕傷害。"
    ),
    ("Marilith", "action", "Constrict"):(
        "01451d66986c1deef713b784351705ff40ecdadb91b87d33cc84507f3f00ac5a",
        "絞纏：5呎內一名可見的中型或更小生物力量豁免DC17；失敗2d10+4（平均15）鈍擊傷害並擒抱（逃脫DC14），期間束縛。"
    ),
    ("Marilith", "bonus", "Teleport {@recharge 5}"):(
        "2492d4a46620ef47b9af4151484c4c15093ed840f151482943a0260372343a33",
        "傳送（充能5–6）：傳送至多120呎，到自身可見且無生物占據的空間。"
    ),
    ("Marilith", "reaction", "Parry"):(
        "a7aaaadadea42514a1bdb57372d7c6e631c118e4004f87d4708dd0da983c15f1",
        "格擋：持武器時被近戰攻擊檢定命中，用反應使對該次攻擊AC+5，可能使其未命中。"
    ),
    ("Nalfeshnee", "action", "Multiattack"):(
        "738930d7a36bb9d1164e41a2723094e090a0c2ec97b536ea6cb11daa0914acb2",
        "多重攻擊：進行三次撕裂攻擊。"
    ),
    ("Nalfeshnee", "action", "Rend"):(
        "16c259dfd1e28d6ce4ae9dee4ca8b4a1b8c74e92fc3e63d71d9f2b892ca88a85",
        "撕裂：近戰攻擊+10，觸及10呎；命中2d10+5（平均16）揮砍及2d10（平均11）力場傷害。"
    ),
    ("Nalfeshnee", "action", "Teleport"):(
        "937d34fddf686fbb53e8259197b275716522a5bd632037756e420c7be890986a",
        "傳送：傳送至多120呎，到自身可見且無生物占據的空間。"
    ),
    ("Nalfeshnee", "bonus", "Horror Nimbus {@recharge 5}"):(
        "5e910a6aa547dfb3dd5cb9e013f624bc002430194457b62b6944a9625863384f",
        "恐懼光環（充能5–6）：自身15呎光環範圍內每名生物感知豁免DC15；失敗8d6（平均28）心靈傷害並恐懼1分鐘，受到傷害或自己回合結束時惡魔不在視線內即提前解除；成功後24小時免疫此惡魔該能力。"
    ),
    ("Nalfeshnee", "reaction", "Pursuit"):(
        "a9f55ab0eee17ac3f429deb9bc6678c742e7b4e718e84eca64ed6f9ec518a971",
        "追擊：另一名可見生物在自身120呎內結束移動時，用反應傳送，目的地須為觸發者10呎內。"
    ),
    ("Pit Fiend", "trait", "Fear Aura"):(
        "a71bef3ec7f3c8400fdbed744547caf6503cd9cffaf61eccb4953e1896aa18ca",
        "恐懼光環：未失能時自身20呎光環持續；敵人在其中開始回合感知豁免DC21；失敗恐懼至自己下回合開始，成功後24小時免疫此魔鬼光環。"
    ),
    ("Pit Fiend", "trait", "Legendary Resistance (4/Day)"):(
        "d533f4f8fa9490ea049e2c4c90e84262df1bf347eab38cf3fc88e44acb4b4d8f",
        "傳奇抗性（每天4次）：豁免失敗時可選擇改為成功。"
    ),
    ("Pit Fiend", "action", "Multiattack"):(
        "e96db4f5f654642b52e71c277e4a38e29453f6d71e1078f7ec073fee69e6b76b",
        "多重攻擊：進行一次咬擊、兩次魔鬼爪擊及一次烈焰錘。"
    ),
    ("Pit Fiend", "action", "Bite"):(
        "541248efb5afa53ca12f6343403a165d604cc0293817d68758dd8bed6b380d4d",
        "咬擊：近戰攻擊+14，觸及10呎；命中3d6+8（平均18）穿刺傷害；生物須體質豁免DC21，失敗中毒。期間不能回復HP，每回合開始受6d6（平均21）毒素傷害；每回合結束重擲，成功解除，1分鐘後自動成功。"
    ),
    ("Pit Fiend", "action", "Devilish Claw"):(
        "f2ced6791af79a6e327672c52601d1d0cfcc06cd7927add0299d5e0b52be385b",
        "魔鬼爪擊：近戰攻擊+14，觸及10呎；命中4d8+8（平均26）暗蝕傷害。"
    ),
    ("Pit Fiend", "action", "Fiery Mace"):(
        "38494eabe5b7858da6ed5746a399990ac70f38a963e8496870bbb33a589107d2",
        "烈焰錘：近戰攻擊+14，觸及10呎；命中4d6+8（平均22）力場及6d6（平均21）火焰傷害。"
    ),
    ("Pit Fiend", "spellcasting", "Hellfire Spellcasting {@recharge 4}"):(
        "ed8f2abb2702bc27dc9008639b12b6faa647f6534b520a22ebac48d1e52b73bd",
        "地獄火施法（充能4–6）：以魅力（DC21）且無需材料成分施展兩次 Fireball（5環版），可將其中一次替換為 Hold Monster（7環版）或 Wall of Fire。"
    ),
    ("Stone Giant", "action", "Multiattack"):(
        "2c5c129f56607c8841c4b0490e1c22a4adc3fab03537b296b72fcf3303485500",
        "多重攻擊：進行兩次石棍或巨石攻擊，可任意搭配。"
    ),
    ("Stone Giant", "action", "Stone Club"):(
        "1cfe0edcf9faa7a0fae818170d5fd1f901691fd612f23f8de21b24751f85087b",
        "石棍：近戰攻擊+9，觸及15呎；命中3d10+6（平均22）鈍擊傷害。"
    ),
    ("Stone Giant", "action", "Boulder"):(
        "aa4ac66d7d4ec5f32ce45c7971eafd2d5881396ff02f0ac3f1502f3b6792bbdd",
        "巨石：遠程攻擊+9，射程60/240呎；命中2d8+6（平均15）鈍擊傷害，大型或更小生物倒地。"
    ),
    ("Stone Giant", "reaction", "Deflect Missile {@recharge 5}"):(
        "876434da8872440d4adcefbefc29ca69eae2f96835e5ed301968544e89b2e0da",
        "偏轉射擊（充能5–6）：被遠程攻擊命中並受鈍擊、穿刺或揮砍傷害時，以反應減少1d10+6（平均11）傷害；若減至0，可選60呎內一名可見生物，敏捷豁免DC17，失敗1d10+6（平均11）力場傷害。"
    ),
    ("Storm Giant", "trait", "Amphibious"):(
        "de6afb4bec308a76f1c9aa6978b18f5b88ebe21bb3b2e8b01fdc426092fa477e",
        "兩棲：可在空氣及水中呼吸。"
    ),
    ("Storm Giant", "action", "Multiattack"):(
        "9faf5eb4ed093d2a68d248f111b871eecb963ae29559c198bb78c8bbfd182537",
        "多重攻擊：進行兩次風暴劍或雷電攻擊，可任意搭配。"
    ),
    ("Storm Giant", "action", "Storm Sword"):(
        "3e47900e8a8f7e81fda4101134f0f0448f0a706afa9c003e4d72766a2d516225",
        "風暴劍：近戰攻擊+14，觸及10呎；命中4d6+9（平均23）揮砍及3d8（平均13）閃電傷害。"
    ),
    ("Storm Giant", "action", "Thunderbolt"):(
        "413c3ea7ba57c49624a93f29a3cc30e12133ab69c731eaae0d68c0d1eef8c9f1",
        "雷電：遠程攻擊+14，射程500呎；命中2d12+9（平均22）閃電傷害，目標目盲、耳聾至巨人下回合開始。"
    ),
    ("Storm Giant", "action", "Lightning Storm {@recharge 5}"):(
        "a35ede635f391ff6f20e3cd4e38491989e1ffe3839ae6c73e2e7d1b4f30f69ac",
        "雷電風暴（充能5–6）：選500呎內一個可見點，以該點為起始中心、半徑10呎高40呎圓柱區域內每名生物敏捷豁免DC18；失敗10d10（平均55）閃電傷害，成功半傷。"
    ),
    ("Storm Giant", "spellcasting", "Spellcasting"):(
        "915de636e8da22bde2b909b7e9e354c1d1060c3bfb1d2f2b0b66cf509d4c8c9e",
        "施法：以感知（DC18）施法，不需材料成分；隨意 Detect Magic、Light；每天1次 Control Weather。"
    ),
    ("Vrock", "action", "Multiattack"):(
        "11f9a369409a4731fbf36a23474bf71fb7c79de09979f1adb8b5216e77f3cc29",
        "多重攻擊：進行兩次撕碎攻擊。"
    ),
    ("Vrock", "action", "Shred"):(
        "b48b068394bae610c511c251154275737283fc0a1881b533b9f1781028cf84de",
        "撕碎：近戰攻擊+6，觸及5呎；命中2d6+3（平均10）穿刺及3d6（平均10）毒素傷害。"
    ),
    ("Vrock", "action", "Spores {@recharge}"):(
        "b5d705fb1de4623bbffc38a4d32827d630d5895be579715d6bdba8a1fa9f4cc9",
        "孢子（充能6）：自身20呎光環每名生物體質豁免DC15；失敗中毒，每回合結束重擲，成功解除。中毒時每回合開始受1d10（平均5）毒素傷害；將一瓶聖水澆在目標上可提前解除。"
    ),
    ("Vrock", "action", "Stunning Screech (1/Day)"):(
        "96cbe3cf02e8f1602457ddbce60027e85639bf5607d1f1ab841db6ad2711d613",
        "震懾尖嘯（每天1次）：自身20呎光環內每名生物體質豁免DC15，惡魔自動成功；失敗3d6（平均10）雷鳴傷害且震懾至怪物下回合結束。"
    ),
    ("Balor", "trait", "Magic Resistance"):(
        "25c8a962a369ff474a3515fb34c58a690ddf2fc90aeda1aeae01a77395e8832a",
        "魔法抗性：對抗法術及其他魔法效果的豁免具優勢。"
    ),
    ("Barbed Devil", "trait", "Diabolical Restoration"):(
        "a80513b2c9e25779f87399f1dec24aca7c37f585ae46c173cbe4dc571e3f267d",
        "魔鬼復生：在九層地獄之外死亡時，身體消失於硫磺煙霧中，立即於九層地獄某地重獲身體並回滿HP復活。"
    ),
    ("Barbed Devil", "trait", "Magic Resistance"):(
        "5e395b474875a0ce6dcd4c5ef1e4fe20d2a55141993befc429caf95a9a5f6b0d",
        "魔法抗性：對抗法術及其他魔法效果的豁免具優勢。"
    ),
    ("Bearded Devil", "trait", "Magic Resistance"):(
        "5e395b474875a0ce6dcd4c5ef1e4fe20d2a55141993befc429caf95a9a5f6b0d",
        "魔法抗性：對抗法術及其他魔法效果的豁免具優勢。"
    ),
    ("Bone Devil", "trait", "Diabolical Restoration"):(
        "a80513b2c9e25779f87399f1dec24aca7c37f585ae46c173cbe4dc571e3f267d",
        "魔鬼復生：在九層地獄之外死亡時，身體消失於硫磺煙霧中，立即於九層地獄某地重獲身體並回滿HP復活。"
    ),
    ("Bone Devil", "trait", "Magic Resistance"):(
        "5e395b474875a0ce6dcd4c5ef1e4fe20d2a55141993befc429caf95a9a5f6b0d",
        "魔法抗性：對抗法術及其他魔法效果的豁免具優勢。"
    ),
    ("Chain Devil", "trait", "Diabolical Restoration"):(
        "a80513b2c9e25779f87399f1dec24aca7c37f585ae46c173cbe4dc571e3f267d",
        "魔鬼復生：在九層地獄之外死亡時，身體消失於硫磺煙霧中，立即於九層地獄某地重獲身體並回滿HP復活。"
    ),
    ("Chain Devil", "trait", "Magic Resistance"):(
        "5e395b474875a0ce6dcd4c5ef1e4fe20d2a55141993befc429caf95a9a5f6b0d",
        "魔法抗性：對抗法術及其他魔法效果的豁免具優勢。"
    ),
    ("Erinyes", "trait", "Diabolical Restoration"):(
        "4d871d66349ad83c52af3ebb75f778c493bcd0c3e07998dfab428dc69107a210",
        "魔鬼復生：在九層地獄之外死亡時，身體消失於硫磺煙霧中，立即於九層地獄某地重獲身體並回滿HP復活。"
    ),
    ("Erinyes", "trait", "Magic Resistance"):(
        "db197c3949ec483de9c01759946c5ca677da51e1523bae5618b503adde89cef4",
        "魔法抗性：對抗法術及其他魔法效果的豁免具優勢。"
    ),
    ("Glabrezu", "trait", "Demonic Restoration"):(
        "fe35c263fb5815579c3d44578db4d7c84a78d82011e344fe94d3e5e4fef3ff5a",
        "惡魔復生：在無底深淵之外死亡時，身體化為膿液，立即於無底深淵某地重獲身體並回滿HP復活。"
    ),
    ("Glabrezu", "trait", "Magic Resistance"):(
        "fe5e13046b233732aae47f56becbdd52e9e113e34ced984829dcc0c5bdf68e73",
        "魔法抗性：對抗法術及其他魔法效果的豁免具優勢。"
    ),
    ("Hezrou", "trait", "Demonic Restoration"):(
        "3a78db341e6477938af4befd20e95c19b7b5237449f956bab5840b957a1e5af2",
        "惡魔復生：在無底深淵之外死亡時，身體化為膿液，立即於無底深淵某地重獲身體並回滿HP復活。"
    ),
    ("Hezrou", "trait", "Magic Resistance"):(
        "bd292683ce3f497691419995bf3d366056ae9662c011813704d0b66f11681f2a",
        "魔法抗性：對抗法術及其他魔法效果的豁免具優勢。"
    ),
    ("Horned Devil", "trait", "Diabolical Restoration"):(
        "a80513b2c9e25779f87399f1dec24aca7c37f585ae46c173cbe4dc571e3f267d",
        "魔鬼復生：在九層地獄之外死亡時，身體消失於硫磺煙霧中，立即於九層地獄某地重獲身體並回滿HP復活。"
    ),
    ("Horned Devil", "trait", "Magic Resistance"):(
        "5e395b474875a0ce6dcd4c5ef1e4fe20d2a55141993befc429caf95a9a5f6b0d",
        "魔法抗性：對抗法術及其他魔法效果的豁免具優勢。"
    ),
    ("Ice Devil", "trait", "Diabolical Restoration"):(
        "a80513b2c9e25779f87399f1dec24aca7c37f585ae46c173cbe4dc571e3f267d",
        "魔鬼復生：在九層地獄之外死亡時，身體消失於硫磺煙霧中，立即於九層地獄某地重獲身體並回滿HP復活。"
    ),
    ("Ice Devil", "trait", "Magic Resistance"):(
        "5e395b474875a0ce6dcd4c5ef1e4fe20d2a55141993befc429caf95a9a5f6b0d",
        "魔法抗性：對抗法術及其他魔法效果的豁免具優勢。"
    ),
    ("Marilith", "trait", "Demonic Restoration"):(
        "bd642ba50ba231fff934617e40387b5b6241f7867532e42c3cd10cab1fe16a96",
        "惡魔復生：在無底深淵之外死亡時，身體化為膿液，立即於無底深淵某地重獲身體並回滿HP復活。"
    ),
    ("Marilith", "trait", "Magic Resistance"):(
        "de0d08be9e54dfad13db93366aba259e7745cc5d94391eaf953c8300b47d281a",
        "魔法抗性：對抗法術及其他魔法效果的豁免具優勢。"
    ),
    ("Nalfeshnee", "trait", "Demonic Restoration"):(
        "c11c62f7dd4c3cf95931771bb9c5c3147a1ddfd587dd93bd46055ee0965a84a2",
        "惡魔復生：在無底深淵之外死亡時，身體化為膿液，立即於無底深淵某地重獲身體並回滿HP復活。"
    ),
    ("Nalfeshnee", "trait", "Magic Resistance"):(
        "653bfc13b10b794ad5edd606580cce78c3a7c62a5d9888446146af6bc0eb6877",
        "魔法抗性：對抗法術及其他魔法效果的豁免具優勢。"
    ),
    ("Pit Fiend", "trait", "Diabolical Restoration"):(
        "5452e7bebb865249f971e459129153dcfd73c501ff261c23adf414fa35896ee7",
        "魔鬼復生：在九層地獄之外死亡時，身體消失於硫磺煙霧中，立即於九層地獄某地重獲身體並回滿HP復活。"
    ),
    ("Pit Fiend", "trait", "Magic Resistance"):(
        "149085857953e0dce269303640ae0bc0d3d2cf0ffee7f7293810c11e474a3a9e",
        "魔法抗性：對抗法術及其他魔法效果的豁免具優勢。"
    ),
    ("Vrock", "trait", "Demonic Restoration"):(
        "0332ab1a8f7b982e7d135259cebae7f9b5ca94eeba609394b9d30da1d5d9833c",
        "惡魔復生：在無底深淵之外死亡時，身體化為膿液，立即於無底深淵某地重獲身體並回滿HP復活。"
    ),
    ("Vrock", "trait", "Magic Resistance"):(
        "aaf87abb7519fef7a131bdd1542179b8e0f5d4ab9798737b2afa126e3780a76d",
        "魔法抗性：對抗法術及其他魔法效果的豁免具優勢。"
    ),
    ("Aboleth", "trait", "Amphibious"):(
        "9c4369b56eec44ea90238bcc767e253dcde62e8bb7edc4131ea4ec4058e6b39e",
        "兩棲：可在空氣及水中呼吸。"
    ),
    ("Aboleth", "trait", "Eldritch Restoration"):(
        "43d217b8193e075c6f4b92c2a0bfd9c179a4ca1741df6e7c884d9f4c21f93f0b",
        "異界復生：遭摧毀後5d10天，於遙遠國度或GM選定另一處取得新身體並回滿HP復活。"
    ),
    ("Aboleth", "trait", "Legendary Resistance (3/Day, or 4/Day in Lair)"):(
        "ba9a9afc53ad6ace82c28751e42f97533793b42ef1ac2fba94a09d49909a743e",
        "傳奇抗性：每天3次，巢穴內每天4次；豁免失敗可改為成功。"
    ),
    ("Aboleth", "trait", "Mucus Cloud"):(
        "f2437e2bd8b2a1b0c0b4b44cca7d64c26e4541a43d87ab899c0c321f501b5c34",
        "黏液雲：在水下時，自身每回合結束，5呎光環內各生物體質豁免DC14；失敗受詛咒，皮膚變黏、可在空氣及水中呼吸，但只能在水下回復HP。離開水體每過10分鐘受1d12（平均6）酸蝕傷害，若期限前使皮膚保持濕潤則免傷。"
    ),
    ("Aboleth", "trait", "Probing Telepathy"):(
        "381a165c5e0783ff2095a0e9242a14d3d7d95aa202170799c6d7d92ee766a9ce",
        "心靈探測：能看見的生物與它心靈溝通時，它得知該生物最強烈的慾望。"
    ),
    ("Aboleth", "action", "Multiattack"):(
        "33a6f7397d5028d9fdbdacdc652250c71b9ae0464227c80cdc60d75360bb16e5",
        "多重攻擊：進行兩次觸手攻擊，並使用吞噬記憶或可用的支配心智。"
    ),
    ("Aboleth", "action", "Tentacle"):(
        "f40df1e3919be14ecd692a9aa8cebc56b319af20bc2fae0fdd6bdd601d14e427",
        "觸手：近戰攻擊+9，觸及15呎；命中2d6+5（平均12）鈍擊傷害；大型或更小生物被四條觸手之一擒抱（逃脫DC14）。"
    ),
    ("Aboleth", "action", "Consume Memories"):(
        "9a060c4d8cd50dc92f76ba4725d42fe5a3d10106ee4cdeed6ac7663fc2b8ac91",
        "吞噬記憶：30呎內一名被自身魅惑或擒抱的生物智力豁免DC16；失敗3d6（平均10）心靈傷害、成功半傷。若類人生物因該能力HP歸0，自身獲其記憶。"
    ),
    ("Aboleth", "action", "Dominate Mind (2/Day)"):(
        "58adf179ef80db719accf4f7c9c6b4805355e51c974cd99b31d6f3353083395c",
        "支配心智（每天2次）：30呎內一名可見生物感知豁免DC16；失敗魅惑至自身死亡或兩者處於不同位面。期間目標視它為盟友，60呎內受其控制，雙方不限距離可心靈溝通；目標每次受傷或遠離至少1英里滿24小時重擲，成功解除。"
    ),
    ("Behir", "action", "Multiattack"):(
        "d8ce3af2158d39bd4b87e6d1cc67bc5a418f82dd410a49cfefd8ea24fa15860e",
        "多重攻擊：進行一次咬擊並使用絞纏。"
    ),
    ("Behir", "action", "Bite"):(
        "7c5c3ddd5febad3cdaff25e60776ff82a75c5ecc188ad65a84430697ddeca3f6",
        "咬擊：近戰攻擊+10，觸及10呎；命中2d12+6（平均19）穿刺及2d10（平均11）閃電傷害。"
    ),
    ("Behir", "action", "Constrict"):(
        "dc6bb2349065b8f388dde3cc5ef4a58978413812c528f194b5f938f1dee3dfe3",
        "絞纏：5呎內一名可見的大型或更小生物力量豁免DC18；失敗5d8+6（平均28）鈍擊傷害並擒抱（逃脫DC16），期間束縛。"
    ),
    ("Behir", "action", "Lightning Breath {@recharge 5}"):(
        "1cee970cf953837588612a07018d2482839ae8e9ab2b0f05f4a5855182a655be",
        "閃電吐息（充能5–6）：長90呎寬5呎直線內各生物敏捷豁免DC16；失敗12d10（平均66）閃電傷害，成功半傷。"
    ),
    ("Behir", "bonus", "Swallow"):(
        "043f0e4173333158f7734b44b606cf8a61a21dbcc6a75d61182a093d1bd78e8f",
        "吞噬：一名被自身擒抱的大型或更小生物敏捷豁免DC18；失敗吞入並解除擒抱（最多一名），期間目盲及束縛、對外部攻擊及效果具全掩護；怪物每回合開始受困者受6d6（平均21）酸蝕傷害。單回合受體內生物至少30傷害時，怪物須於該回合結束體質豁免DC14，失敗吐出至10呎內並倒地；怪物死亡解除束縛，花15呎移動力可離開並倒地。"
    ),
    ("Djinni", "trait", "Elemental Restoration"):(
        "a329f33aa7171e6196241e4d426e282175e0480c53ebb5eae6e715cec3663593",
        "元素復生：在氣元素位面外死亡時化為霧，1d4天後在氣元素位面某地獲得新身體並回滿HP復活。"
    ),
    ("Djinni", "trait", "Magic Resistance"):(
        "0688885bf2425c75bca843ee909542674a1f38d67740d17500109c816beeaef4",
        "魔法抗性：對抗法術及其他魔法效果的豁免具優勢。"
    ),
    ("Djinni", "trait", "Wishes"):(
        "9eb8ec21dcc8e2cec95a6028e40e8d7a250aaa76585fb4e84d5533bedf2f4383",
        "許願：30%機率會 Wish；若會，只能替以自身能理解方式許願的非元素精靈（genie）生物施放，不承受法術造成的壓力；施放三次後365天不可再用。"
    ),
    ("Djinni", "action", "Multiattack"):(
        "be32234e16234193d42afdc0f959426717d474596942303b12b587ca780342f6",
        "多重攻擊：進行三次風暴刃或風暴彈攻擊，可任意搭配。"
    ),
    ("Djinni", "action", "Storm Blade"):(
        "12f840cdb16003f87a04e77a9b05a3ba09406fcf4e6e717fd2dd2b2a32d39306",
        "風暴刃：近戰攻擊+9，觸及5呎；命中2d6+5（平均12）揮砍及2d6（平均7）閃電傷害。"
    ),
    ("Djinni", "action", "Storm Bolt"):(
        "cc321b6bd7c9066bdbc734b095430b5d8f2845d6c664652ccd338f91e3520adb",
        "風暴彈：遠程攻擊+9，射程120呎；命中3d8（平均13）雷鳴傷害，大型或更小生物倒地。"
    ),
    ("Djinni", "action", "Create Whirlwind"):(
        "0ef942f9b700a9de97b2548c8c18c9aa40b4d66fbe34d6fad312ff92ae22f3ef",
        "創造旋風：120呎內選一可見點，形成以該點為中心、半徑20呎高60呎圓柱，持續至專注結束；自身每回合開始可移動旋風至多20呎。旋風進入生物空間或生物進入旋風時力量豁免DC17（每回合僅一次，自身免疫），失敗在旋風內束縛且隨風移動；受困者每回合開始受6d6（平均21）雷鳴傷害，每回合結束重擲，成功解除。"
    ),
    ("Djinni", "spellcasting", "Spellcasting"):(
        "0222eb0ccd115d9a16cb7d9656d4dbc841317e34b10806b4a9d6bb47d09e0762",
        "施法：以魅力（DC17）施法，不需材料；隨意 Detect Evil and Good、Detect Magic；每天各2次 Create Food and Water（可用酒代水）、Tongues、Wind Walk；每天各1次 Creation、Gaseous Form、Invisibility、Major Image、Plane Shift。"
    ),
    ("Dragon Turtle", "trait", "Amphibious"):(
        "dbedd7007057387dbcfdd120949d9208f0ef051568e4a6e971afa00bd32e1523",
        "兩棲：可在空氣及水中呼吸。"
    ),
    ("Dragon Turtle", "action", "Multiattack"):(
        "41e09061befca8c764f92af291f980cb58458d49d38c1c5aba90c7b9c01513f8",
        "多重攻擊：進行三次咬擊，其中一次可換尾擊。"
    ),
    ("Dragon Turtle", "action", "Bite"):(
        "134591a1baab343568d35b87394d1c39952f9c26d9accaa77fd5b893259c2c87",
        "咬擊：近戰攻擊+13，觸及15呎；命中3d10+7（平均23）穿刺及2d6（平均7）火焰傷害；水下不提供對此火焰傷害的抗性。"
    ),
    ("Dragon Turtle", "action", "Tail"):(
        "7f64bc157a024e0fe63499c6a05a75511c50b2ddc9db0f0ae58635dc5d9fa1bc",
        "尾擊：近戰攻擊+13，觸及15呎；命中2d10+7（平均18）鈍擊傷害，巨型或更小生物倒地。"
    ),
    ("Dragon Turtle", "action", "Steam Breath {@recharge 5}"):(
        "f9bd9e6bc07f6608ec21c193409dc693e1010b5139b0cffc1a1c7ae60399da2a",
        "蒸汽吐息（充能5–6）：60呎錐形範圍每名生物體質豁免DC19；失敗16d6（平均56）火焰傷害，成功半傷；水下不提供對此火焰傷害的抗性。"
    ),
    ("Efreeti", "trait", "Elemental Restoration"):(
        "03351698d7dde3acbf3dbd06f86d6485b3bd7b50b95fc422d168b3b4f0c395ba",
        "元素復生：在火元素位面外死亡時化為灰燼，1d4天後在火元素位面某地獲得新身體並回滿HP復活。"
    ),
    ("Efreeti", "trait", "Magic Resistance"):(
        "4271528d68e736d9c8980b64efbaa302be2dd5ba6b3b438b8058757e1e2090de",
        "魔法抗性：對抗法術及其他魔法效果的豁免具優勢。"
    ),
    ("Efreeti", "trait", "Wishes"):(
        "bedb7ebde47aad54f0922bd8936a2e9301c6bab35f222e85f6fa0bb039b3c3a0",
        "許願：30%機率會 Wish；若會，只能替以自身能理解方式許願的非元素精靈（genie）生物施放，不承受法術造成的壓力；施放三次後365天不可再用。"
    ),
    ("Efreeti", "action", "Multiattack"):(
        "fa1f0822be15818cbcecf70aadec6ffef4d46fb5d76ed203f2a179803857ba75",
        "多重攻擊：進行三次熾熱刃或投擲火焰攻擊，可任意搭配。"
    ),
    ("Efreeti", "action", "Heated Blade"):(
        "6e7282a67b4f6fc721b659a217af75088d8524db583079aad0e497dea1d720f1",
        "熾熱刃：近戰攻擊+10，觸及5呎；命中2d6+6（平均13）揮砍及2d12（平均13）火焰傷害。"
    ),
    ("Efreeti", "action", "Hurl Flame"):(
        "17c6306e26830842075f53f9c450469f957d54f0407d0eb95ad21551f808b31c",
        "投擲火焰：遠程攻擊+8，射程120呎；命中7d6（平均24）火焰傷害。"
    ),
    ("Efreeti", "spellcasting", "Spellcasting"):(
        "d4a9a77ff5883e4588cdac3bce02999928d40b7e7ae3bc55ff5a8b506b0e7713",
        "施法：以魅力（DC16）施法，不需材料；隨意 Detect Magic、Elementalism；每天各1次 Gaseous Form、Invisibility、Major Image、Plane Shift、Tongues、Wall of Fire（7環版）。"
    ),
    ("Iron Golem", "trait", "Fire Absorption"):(
        "e343bb35dbeaf59a546bf7d5431a9561cb0b99b121a615959f780a2fab164838",
        "火焰吸收：受到火焰傷害時回復等於該傷害量的HP。"
    ),
    ("Iron Golem", "trait", "Immutable Form"):(
        "31775da3f79a8735d0e030c50cd5cc308fa3cac0e652c977e70090fa148e523e",
        "不變形態：不能變形。"
    ),
    ("Iron Golem", "trait", "Magic Resistance"):(
        "a4aa4a5402e70715c2135b9e02bef36b19df5cc2e493cb30cc8c76547ad6040b",
        "魔法抗性：對抗法術及其他魔法效果的豁免具優勢。"
    ),
    ("Iron Golem", "action", "Multiattack"):(
        "1bcdf59952ccbe3e3098cdbc96a8e9c3b09201e6a73dc51f652955e9e99ce0ab",
        "多重攻擊：進行兩次刃臂或烈焰彈攻擊，可任意搭配。"
    ),
    ("Iron Golem", "action", "Bladed Arm"):(
        "47512f03dbe8f9fe0b61478ecd8217e58c57538bf6933e5be75e4a7ebb84fa06",
        "刃臂：近戰攻擊+12，觸及10呎；命中3d8+7（平均20）揮砍及3d6（平均10）火焰傷害。"
    ),
    ("Iron Golem", "action", "Fiery Bolt"):(
        "e95c02b8fe559c6ecf1e2cdb6abb537adbbef0bc4abe652d1abf3578ff71f5cd",
        "烈焰彈：遠程攻擊+10，射程120呎；命中8d8（平均36）火焰傷害。"
    ),
    ("Iron Golem", "action", "Poison Breath {@recharge}"):(
        "d82aac6543e162d0df3ac93b722622acd6368547d32bc3ff5d2ad04109bddd97",
        "毒素吐息（充能6）：60呎錐形範圍各生物體質豁免DC18；失敗10d10（平均55）毒素傷害，成功半傷。"
    ),
    ("Kraken", "trait", "Amphibious"):(
        "2e93b5a4a212669a5076ffd4a78c5d563dc3002742e06664b16a4720baabce45",
        "兩棲：可在空氣及水中呼吸。"
    ),
    ("Kraken", "trait", "Legendary Resistance (4/Day, or 5/Day in Lair)"):(
        "04e3783cf1e6c0f4ee90daf091bcd24581132f299cfc6bf8649cd3e74edd77a9",
        "傳奇抗性：每天4次，巢穴內每天5次；豁免失敗可改為成功。"
    ),
    ("Kraken", "trait", "Siege Monster"):(
        "95d36c7422041da9af5a212fcc230e267318deed8b852663872a0a5c05b739c9",
        "攻城巨獸：對物件及建築造成雙倍傷害。"
    ),
    ("Kraken", "action", "Multiattack"):(
        "adfc9a60586235e468c0d3d15f67335169b34cadf2904a7399a055b242d4d8b4",
        "多重攻擊：進行兩次觸手攻擊並使用拋擲、閃電打擊或吞噬其中一項。"
    ),
    ("Kraken", "action", "Tentacle"):(
        "13970b97ebe0b5949e6355b7cb408a48a6485b6a1e7346fe1f49ce566060697b",
        "觸手：近戰攻擊+17，觸及30呎；命中4d6+10（平均24）鈍擊傷害，目標被十條觸手之一擒抱（逃脫DC20），期間束縛。"
    ),
    ("Kraken", "action", "Fling"):(
        "b3968703a0075f273aaeab8fd6fa9fbfcb051467e38a137ac483fb95985e8289",
        "拋擲：將被自身擒抱的大型或更小生物扔至60呎內可見且非空中的空間。被扔者及目的地內每名生物敏捷豁免DC25；失敗4d8（平均18）鈍擊傷害並倒地，成功僅半傷。"
    ),
    ("Kraken", "action", "Lightning Strike"):(
        "cc15159060503bb6b2cb478a0ca1b553035821cedaa28aec7b3452ef1e065064",
        "閃電打擊：120呎內一名可見生物敏捷豁免DC23；失敗6d10（平均33）閃電傷害，成功半傷。"
    ),
    ("Kraken", "action", "Swallow"):(
        "a9c833d116f82d9fae85956e8e268234d89727067ec4587dfba44a53b8401826",
        "吞噬：一名被自身擒抱的生物敏捷豁免DC25；失敗3d8+10（平均23）穿刺傷害，大型或更小者吞入並解除擒抱（最多四名）。期間束縛、對外部攻擊及效果具全掩護，目標每回合開始受7d6（平均24）酸蝕傷害。單回合被體內生物造成至少50點傷害，怪物於該回合結束體質豁免DC25，失敗吐出所有受困者至10呎內並倒地。怪物死亡解除束縛，花15呎移動力可離開並倒地。"
    ),
    ("Lich", "trait", "Legendary Resistance (4/Day, or 5/Day in Lair)"):(
        "62582f00750fdc0390440bb866aa70e345e88a340127c25024e513c53e3cba0f",
        "傳奇抗性：每天4次，巢穴內每天5次；豁免失敗可改為成功。"
    ),
    ("Lich", "trait", "Spirit Jar"):(
        "8bcccc1cb4384cb5376850a68491eac464cf3d040f8631ea7b13796da405d9e5",
        "靈魂容器：遭摧毀時若仍有靈魂容器，1d10天後在巢穴內無生物占據的空間形成新身體並回滿HP復活。"
    ),
    ("Lich", "action", "Multiattack"):(
        "52c23e8e37d5028d10760144661b6198528a3b44690822009960ab90b2a73294",
        "多重攻擊：進行三次異界爆發或麻痺觸碰攻擊，可任意搭配。"
    ),
    ("Lich", "action", "Eldritch Burst"):(
        "33f1ba57306e7ee2416288baecd1e8bb0280628a3d392e3946949bcf382b1c2b",
        "異界爆發：近戰或遠程攻擊+12，觸及5呎或射程120呎；命中4d12+5（平均31）力場傷害。"
    ),
    ("Lich", "action", "Paralyzing Touch"):(
        "7201b389427e83578677b60736c341848dd6ac392017e2c4dfab5f109348c3f4",
        "麻痺觸碰：近戰攻擊+12，觸及5呎；命中3d6+5（平均15）寒冷傷害，並麻痺至巫妖下回合開始。"
    ),
    ("Lich", "spellcasting", "Spellcasting"):(
        "d14c2f3290125a4bfbc5c89131ad9e0b0d27979e169b5f87b183a150795639bc",
        "施法：以智力（DC20）施法；隨意 Detect Magic、Detect Thoughts、Dispel Magic、Fireball（5環版）、Invisibility、Lightning Bolt（5環版）、Mage Hand、Prestidigitation；每天各2次 Animate Dead、Dimension Door、Plane Shift；每天各1次 Chain Lightning、Finger of Death、Power Word Kill、Scrying。"
    ),
    ("Lich", "spellcasting", "Protective Magic"):(
        "252e61e8436567e549a807c1305318b1b5ccd3d7868412a54dfd42d6c87dfed0",
        "防護魔法：符合相應法術觸發條件時以反應施展 Counterspell 或 Shield，沿用智力施法。"
    ),
    ("Mummy Lord", "trait", "Legendary Resistance (3/Day, or 4/Day in Lair)"):(
        "83cd4f1cd8319250b8dc66a33860a1fc085903ad22134bfca3301ff07b4bf039",
        "傳奇抗性：每天3次，巢穴內每天4次；豁免失敗可改為成功。"
    ),
    ("Mummy Lord", "trait", "Magic Resistance"):(
        "a306caa95c0afcc0cc35e19a1f5cfd733214bc6f32770f487ccbbbd00b5b86cd",
        "魔法抗性：對抗法術及其他魔法效果的豁免具優勢。"
    ),
    ("Mummy Lord", "trait", "Undead Restoration"):(
        "7638b8327c9b88387c213abe3641fcd9587af08618627e8c35148702cff160df",
        "不死復生：遭摧毀時若心臟完好，24小時後於巢穴內無生物占據空間獲新身體並回滿HP復活。心臟為微型物件，AC17、HP10，免疫火焰以外所有傷害。"
    ),
    ("Mummy Lord", "action", "Multiattack"):(
        "38b594a6893da399bcf1edf932c6d4411ec12ff0056c2152ec2ddc545762a79f",
        "多重攻擊：使用一次腐朽之拳或引導負能量，並使用驚駭凝視。"
    ),
    ("Mummy Lord", "action", "Rotting Fist"):(
        "3c16467bed3138ed5bbc614a2d59449243bd41a1672e10296cda910a54c97328",
        "腐朽之拳：近戰攻擊+9，觸及5呎；命中2d10+4（平均15）鈍擊及3d6（平均10）暗蝕傷害；生物受詛咒，期間不能回復HP、長休無收益，每經過24小時HP上限減3d6（平均10）；因這次攻擊HP歸0即死亡化為塵土。"
    ),
    ("Mummy Lord", "action", "Channel Negative Energy"):(
        "22b2e8762bdd27c36615ca2098d600fcbe3caac355961396d9e2ae43d8cadcbc",
        "引導負能量：遠程攻擊+9，射程60呎；命中6d6+4（平均25）暗蝕傷害。"
    ),
    ("Mummy Lord", "action", "Dreadful Glare"):(
        "f5148a4c4ecff0634508b8989a8d0f1aed3b4813c6b8db0561847a175c63e7d7",
        "驚駭凝視：60呎內一名可見生物感知豁免DC17；失敗6d6+4（平均25）心靈傷害，並麻痺至木乃伊下回合結束。"
    ),
    ("Mummy Lord", "reaction", "Whirlwind of Sand"):(
        "ce0a03721b098c70e1c5912fe628e1f2c9193f06b531457626dd4d525e383691",
        "沙塵旋風：被攻擊檢定命中時，以反應使對該次攻擊AC+2，可能使其未命中，並傳送至60呎內可見且無生物占據空間；目的地5呎內選任意可見生物使其目盲至木乃伊下回合結束。"
    ),
    ("Mummy Lord", "spellcasting", "Spellcasting"):(
        "5e2bf681f782965571c44ca2d85c4000b91913c04290f38c27ed877d50401387",
        "施法：以感知（DC17、法術攻擊+9）施法，不需材料；隨意 Dispel Magic、Thaumaturgy；每天各1次 Animate Dead、Harm、Insect Plague（7環版）。"
    ),
    ("Planetar", "trait", "Divine Awareness"):(
        "b8cfa163f4e2314fbb9a50c7d4a0f86f0fa11ea4693d939fc49f9ef079969d7d",
        "神聖洞察：聽見謊言時能辨識。"
    ),
    ("Planetar", "trait", "Exalted Restoration"):(
        "f19bdcdfafaa9b12adbdf536f4388a5d1f295f691e0d216d00f108334725b1ad",
        "天界復生：在天堂山之外死亡，身體消失，立即於天堂山某地獲新身體並回滿HP復活。"
    ),
    ("Planetar", "trait", "Magic Resistance"):(
        "bc00e48fc2e761c06d715dce5155442f19b2324b3e8e06b438189688c9fe7641",
        "魔法抗性：對抗法術及其他魔法效果的豁免具優勢。"
    ),
    ("Planetar", "action", "Multiattack"):(
        "6e30a226b1ec36d83bcf9d4167ea3fdcd036dc53398e0186082bb57af4b779f7",
        "多重攻擊：進行三次光耀劍攻擊，或兩次神聖爆發。"
    ),
    ("Planetar", "action", "Radiant Sword"):(
        "fc968f2192388f63897de393102930ab6b0936e76798b0f296d980ddaa785d39",
        "光耀劍：近戰攻擊+12，觸及10呎；命中2d6+7（平均14）揮砍及4d8（平均18）光耀傷害。"
    ),
    ("Planetar", "action", "Holy Burst"):(
        "638aa692e7454774e846b0fcafd38c18bad81fd0870eb6ec1a93459c7e3c4b80",
        "神聖爆發：選120呎內一個可見點，以該點為中心半徑20呎球狀範圍內每名敵人敏捷豁免DC20；失敗7d6（平均24）光耀傷害，成功半傷。"
    ),
    ("Planetar", "spellcasting", "Spellcasting"):(
        "0a99ae8e906cfbd83ab9d1c9e647085a5dd433ecf32ebd5f95cf3c6c78a9d78a",
        "施法：以魅力（DC20）施法，不需材料；隨意 Detect Evil and Good；每天各1次 Commune、Control Weather、Dispel Evil and Good、Raise Dead。"
    ),
    ("Planetar", "spellcasting", "Divine Aid (2/Day)"):(
        "28946bff1865757be9f24368820584d35750f28d8c3de95cf9c3cfdde8b0e3f3",
        "神聖支援（每天共2次）：附贈動作施展 Cure Wounds、Invisibility、Lesser Restoration 或 Remove Curse，沿用魅力施法。"
    ),
    ("Purple Worm", "trait", "Tunneler"):(
        "d1a207c008f09533bd0ccadf9f020d6b8f0d6945ae6aea7dfedc3719054c8e86",
        "掘穴：可以一半掘穴速度穿過堅硬岩石，留下直徑10呎隧道。"
    ),
    ("Purple Worm", "action", "Multiattack"):(
        "29979f317b4ac748920ff9e780f8a8990091ddef4d368a00037db405ed0b8c79",
        "多重攻擊：進行一次咬擊與一次尾螫。"
    ),
    ("Purple Worm", "action", "Bite"):(
        "ab9726ddd9954b7fdb45c0821f4fc25e0799e91de5c736351a1ff0e3f4e29870",
        "咬擊：近戰攻擊+14，觸及10呎；命中3d8+9（平均22）穿刺傷害；大型或更小生物擒抱（逃脫DC19），期間束縛。"
    ),
    ("Purple Worm", "action", "Tail Stinger"):(
        "4ed9c12a42ad1423f9c7de0fa8c95d007a7df4e4871adbbf91d735c5700412c8",
        "尾螫：近戰攻擊+14，觸及10呎；命中2d6+9（平均16）穿刺及10d6（平均35）毒素傷害。"
    ),
    ("Purple Worm", "bonus", "Swallow"):(
        "e54e377b47e4594ce760d8e5cb5bd5f38d565b3333edfac234ea62d43e78abe5",
        "吞噬：一名被自身擒抱的大型或更小生物力量豁免DC19；失敗被吞入並解除擒抱（最多三名），期間目盲及束縛、對外部攻擊及效果具全掩護；蟲每回合開始受困者受5d6（平均17）酸蝕傷害。單回合被體內生物造成至少30傷害時，蟲於該回合結束體質豁免DC21，失敗吐出所有受困者至5呎內並倒地。蟲死亡解除束縛，花20呎移動力可離開並倒地。"
    ),
    ("Rakshasa", "trait", "Greater Magic Resistance"):(
        "005249cebfe0aa29d4d303c3652e0a29c68d24bae138f6ffe97e04aaf9744170",
        "高等魔法抗性：對法術及其他魔法效果豁免自動成功，法術攻擊檢定自動未命中；未經它允許，法術無法遠端觀察或偵測其思想、生物類型及陣營。"
    ),
    ("Rakshasa", "trait", "Fiendish Restoration"):(
        "2af59ebf015bdd3f363fddb1b0b79785a4dd5a808eeb23368809f653729a9337",
        "邪魔復生：在九層地獄之外死亡時身體化為膿液，立即於九層地獄某處獲新身體並回滿HP復活。"
    ),
    ("Rakshasa", "action", "Multiattack"):(
        "2a1a2b55abb2ec21fab01168f164b4246770a47c92ef131d7eafbe18d49ca8d3",
        "多重攻擊：進行三次詛咒觸碰。"
    ),
    ("Rakshasa", "action", "Cursed Touch"):(
        "7e2fd2d6e4b639c5c3ad40efbc451e63f85bd3d6faa907e29750f5f3c619a1ce",
        "詛咒觸碰：近戰攻擊+10，觸及5呎；命中2d6+5（平均12）揮砍及3d12（平均19）暗蝕傷害；生物受詛咒，期間短休與長休皆無收益。"
    ),
    ("Rakshasa", "action", "Baleful Command {@recharge 5}"):(
        "10fefaccd254d4c1bea5f4a8d0b486117362097c49fa85e1ea7611fa1dcf1edd",
        "惡意命令（充能5–6）：自身30呎光環內每名敵人感知豁免DC18；失敗8d6（平均28）心靈傷害，並恐懼及失能至羅剎下回合開始。"
    ),
    ("Rakshasa", "spellcasting", "Spellcasting"):(
        "279862c28861062a4d49700fcf521d6074d6e9c0ffb7b02130f4df86bb650c56",
        "施法：以魅力（DC18）施法，不需材料；隨意 Detect Magic、Detect Thoughts、Disguise Self、Mage Hand、Minor Illusion；每天各1次 Fly、Invisibility、Major Image、Plane Shift。"
    ),
    ("Remorhaz", "trait", "Heat Aura"):(
        "7e6d5a2e546098a5d34cbd7c8340f9a23fab69e93d1088ec4cb78481748e16b2",
        "高熱光環：自身每回合結束，5呎光環內每名生物受3d10（平均16）火焰傷害。"
    ),
    ("Remorhaz", "action", "Bite"):(
        "42f4975cb6051a7da720776406758ef81ee0e8151bdcc74591c12374dac94a59",
        "咬擊：近戰攻擊+11，觸及10呎；命中2d10+7（平均18）穿刺及4d6（平均14）火焰傷害；大型或更小生物被擒抱（逃脫DC17），期間束縛。"
    ),
    ("Remorhaz", "bonus", "Swallow"):(
        "8825568c2993ea418be5f56289a8b9342353b84a16576e8c0f58755a92bd18ad",
        "吞噬：一名被自身擒抱的大型或更小生物力量豁免DC19；失敗吞入並解除擒抱（最多兩名），期間目盲及束縛、對外部攻擊及效果具全掩護；怪物每回合開始受困者受3d6（平均10）酸蝕及3d6（平均10）火焰傷害。若單回合被體內生物造成至少30傷害，怪物於該回合結束體質豁免DC15，失敗吐出全體至5呎內並倒地。怪物死亡解除束縛，花15呎移動力離開並倒地。"
    ),
    ("Roc", "action", "Multiattack"):(
        "f141e8cf1765a57976fb3365e695530f27db038a4ea1fa27d40a0488f31e4933",
        "多重攻擊：進行兩次喙擊，其中一次可換利爪攻擊。"
    ),
    ("Roc", "action", "Beak"):(
        "9398b77e5e695a23dc9bbbad85cee7cde8955ae475b49337951724be1db9cb61",
        "喙擊：近戰攻擊+13，觸及10呎；命中3d12+9（平均28）穿刺傷害。"
    ),
    ("Roc", "action", "Talons"):(
        "4284b62b063d2fee80fccf7dad5ce4230befd046257781546740b967a3331490",
        "利爪：近戰攻擊+13，觸及5呎；命中4d6+9（平均23）揮砍傷害；巨型或更小生物被雙爪擒抱（逃脫DC19），期間束縛。"
    ),
    ("Roc", "bonus", "Swoop {@recharge 5}"):(
        "52775bba7e035b2e024edfb30199b4193aa3774eb3da3661cad42571b3eac242",
        "飛掠（充能5–6）：已擒抱生物時，可飛行至多飛行速度的一半且不引發藉機攻擊，然後放開該生物。"
    ),
    ("Salamander", "trait", "Fire Aura"):(
        "c94b2844620b9172b7bdc1124c8d963fe2e92ff4babd6010b944ccf6d0f33a54",
        "烈焰光環：自身每回合結束，對5呎光環內任選生物造成2d6（平均7）火焰傷害。"
    ),
    ("Salamander", "action", "Multiattack"):(
        "f1f4254c8d09f13be02b8a87f9fe42e9fcc8a6e281656740b5de59a6350dc8de",
        "多重攻擊：進行兩次烈焰矛攻擊，其中一次可換絞纏。"
    ),
    ("Salamander", "action", "Flame Spear"):(
        "967712301dee9c7436e6ca06fd801549c274c9dac822b4af07b4bcf68148b657",
        "烈焰矛：近戰或遠程攻擊+7，觸及5呎或射程20/60呎；命中2d8+4（平均13）穿刺及2d6（平均7）火焰傷害；遠程攻擊後矛立即魔法返回。"
    ),
    ("Salamander", "action", "Constrict"):(
        "01cb8e59621924ceecc388326270b8090a98a88a97750163f2862ad959bcb56d",
        "絞纏：10呎內一名可見的大型或更小生物力量豁免DC15；失敗2d6+4（平均11）鈍擊及2d6（平均7）火焰傷害，擒抱（逃脫DC14），期間束縛。"
    ),
    ("Stone Golem", "trait", "Immutable Form"):(
        "31775da3f79a8735d0e030c50cd5cc308fa3cac0e652c977e70090fa148e523e",
        "不變形態：不能變形。"
    ),
    ("Stone Golem", "trait", "Magic Resistance"):(
        "a4aa4a5402e70715c2135b9e02bef36b19df5cc2e493cb30cc8c76547ad6040b",
        "魔法抗性：對抗法術及其他魔法效果的豁免具優勢。"
    ),
    ("Stone Golem", "action", "Multiattack"):(
        "5bbd1c15db22bc7fce1a971a504eb92d3207251e09483c6d332783ac919ec38d",
        "多重攻擊：進行兩次重擊或力場彈攻擊，可任意搭配。"
    ),
    ("Stone Golem", "action", "Slam"):(
        "3ee555ce9bdfac70e8f11f6cf0cdf7577f4bb2018595b4abf693f8f56092003d",
        "重擊：近戰攻擊+10，觸及5呎；命中2d8+6（平均15）鈍擊及2d8（平均9）力場傷害。"
    ),
    ("Stone Golem", "action", "Force Bolt"):(
        "af5cb7709e197247f8b0e5003a8cd0e96b3e2d4dbb66817d2ea5acd809707aa8",
        "力場彈：遠程攻擊+9，射程120呎；命中4d10（平均22）力場傷害。"
    ),
    ("Stone Golem", "spellcasting", "Slow {@recharge 5}"):(
        "bb3d46abc0defa4b51227ec5f3786651fa7f5c47419795273f2c28c0d410305c",
        "遲緩（充能5–6）：附贈動作以體質（DC17）施展 Slow，不需任何施法成分。"
    ),
    ("Treant", "trait", "Siege Monster"):(
        "8d9613ee8ff08b42fe543efc3b2dd9e56d9d1a972cf64d83bc00c3ea4831c9ba",
        "攻城巨獸：對物件及建築造成雙倍傷害。"
    ),
    ("Treant", "action", "Multiattack"):(
        "b7489fb40d92bde8634de999ef0554540a2601f63e37acc6d430eb9db8976f97",
        "多重攻擊：進行兩次重擊。"
    ),
    ("Treant", "action", "Slam"):(
        "70cd0d2c79c9c8a681751d1b0818ac6efb23f08cdebf7dde44f3a41c2b90a2eb",
        "重擊：近戰攻擊+10，觸及5呎；命中3d6+6（平均16）鈍擊傷害。"
    ),
    ("Treant", "action", "Hail of Bark"):(
        "63392f6a9ec821988595f5111c39a11328f2dfe6260b2dba3298bb6176e8257c",
        "樹皮彈雨：遠程攻擊+10，射程180呎；命中4d10+6（平均28）穿刺傷害。"
    ),
    ("Treant", "action", "Animate Trees (1/Day)"):(
        "3fd129385017609d1cd10f5e7500e8c7d6c110cb439112aae9fb4c683aedaaf4",
        "活化樹木（每天1次）：活化60呎內最多兩棵可見樹木，沿用樹人數值卡但智力、魅力皆1，不能說話及使用本能力。與樹人同先攻、緊接其回合行動並服從命令。持續1天，或活化樹／樹人死亡或距樹人超過120呎時結束，若可能重新扎根。"
    ),
    ("Vampire", "trait", "Legendary Resistance (3/Day, or 4/Day in Lair)"):(
        "aa6dc5765c362cb7060749cafea33b678446e2f3efa2f85563fdbb02c35667bd",
        "傳奇抗性：每天3次，巢穴內每天4次；豁免失敗可改為成功。"
    ),
    ("Vampire", "trait", "Misty Escape"):(
        "1237d3a8b6c09d217ee0c97a18832a4606b6aa780142d3c6d31ea2e3b7d9cfb5",
        "霧化逃脫：休息地之外HP降至0時，無需動作以變形能力化霧，無法變形則摧毀。0HP霧形不能恢復吸血鬼形態，須2小時內到休息地否則摧毀；到達後恢復原形且麻痺至回復HP，待滿1小時回復1HP。"
    ),
    ("Vampire", "trait", "Spider Climb"):(
        "4c69c3d1a129d7c8d627902afd1be599f9816b9d3d9fd3b4c411f5442ec5b2a7",
        "蛛行：攀爬困難表面或天花板不需屬性檢定。"
    ),
    ("Vampire", "trait", "Vampire Weakness"):(
        "bc9d589bcf0e3ee01cf61b7a8cdf739c3e0d68e006b4a85a0f53ff343374b66d",
        "吸血鬼弱點：住處沒有住客邀請則不可進入；流水中結束回合受20酸蝕；在休息地失能時心臟被具穿刺傷害的武器刺入即麻痺至拔除（並非直接死亡）；日光中開始回合受20光耀，在日光中攻擊及屬性檢定具劣勢。"
    ),
    ("Vampire", "action", "Multiattack (Vampire Form Only)"):(
        "636d19d009e80bff3441f1392fd4c673b6a4fdd1b491df03c74b961f9a3b81d0",
        "多重攻擊（僅原形）：進行兩次墓穴打擊及咬擊。"
    ),
    ("Vampire", "action", "Grave Strike (Vampire Form Only)"):(
        "c900c3ed7160373f8cf9efd01120dcf3544602a92fab308a0aed9da738ff7003",
        "墓穴打擊（僅原形）：近戰攻擊+9，觸及5呎；命中1d8+4（平均8）鈍擊及2d6（平均7）暗蝕傷害，大型或更小生物被雙手之一擒抱（逃脫DC14）。"
    ),
    ("Vampire", "action", "Bite (Bat or Vampire Form Only)"):(
        "32898863e4f5b29716023358ba65735672436f8cdcb0cf350e296cf498f5cb52",
        "咬擊（蝙蝠或原形）：5呎內一名自願、被擒抱、失能或束縛生物體質豁免DC17；失敗1d4+4（平均6）穿刺及3d8（平均13）暗蝕傷害，HP上限減少等於實際暗蝕傷害，吸血鬼回復相同數值HP。類人生物因此傷害歸0且下葬後，下次日落成為受其控制的吸血鬼衍體。"
    ),
    ("Vampire", "bonus", "Shape-Shift"):(
        "2d9a1040142735499c9eab9b5765ae12c86edc3d1887b996a17e60dc20b7b080",
        "變形：不在日光或流水中時變微型蝙蝠（速度5呎、飛行30呎）、中型霧團（速度5呎、飛行20呎可懸浮）或恢復原形，穿戴物一同變形。蝙蝠不能說話，除體型及速度外數值不變；霧形不能用動作、說話或操作物件，無重量，可佔據敵人空間，可穿過空氣能通過的空隙但不能穿液體；除日光傷害外具所有傷害抗性。"
    ),
    ("Vampire", "spellcasting", "Charm {@recharge 5}"):(
        "e14df8383cc1d38954a356b2cc91860baefb053a82d2cf813ff6d163ee43b65a",
        "魅惑（充能5–6）：附贈動作以魅力（DC17）施展 Charm Person，不需任何施法成分，持續24小時。被魅惑者自願接受吸血鬼咬擊，咬擊傷害不解除法術；結束後目標不知道自己曾被魅惑。"
    ),
    ("Archelon", "trait", "Amphibious"):(
        "5679a02a45a6a27951fc2b8f18adaa53887b1083da01e72bddc1e505bd96867a",
        "兩棲：可在空氣及水中呼吸。"
    ),
    ("Archelon", "action", "Multiattack"):(
        "d44ad54d4ef987c0cc4cdc700fb0e106a218d72022384842f8b2718048970e5b",
        "多重攻擊：進行兩次咬擊。"
    ),
    ("Archelon", "action", "Bite"):(
        "2b75f734ba24ea2dcfb0669ae1f88b893887a2528e7eb5f31ef5a5c5ccfbd34c",
        "咬擊：近戰攻擊+6，觸及5呎；命中3d6+4（平均14）穿刺傷害。"
    ),
    ("Baboon", "trait", "Pack Tactics"):(
        "2008dfcfb2a91a6237d9de60f2d2a4601ee119131e2b5ba9387d77f3f1f86fde",
        "集群戰術：目標5呎內有至少一名未失能盟友時，對目標攻擊檢定具優勢。"
    ),
    ("Baboon", "action", "Bite"):(
        "ed0737e9b589f93fd6aca80228f3276a3e629067cbe1d84eec8040c56b170943",
        "咬擊：近戰攻擊+1，觸及5呎；命中1d4-1（平均1）穿刺傷害。"
    ),
    ("Badger", "action", "Bite"):(
        "e71eb65ff8c59d4efd7ce7d09d69bc0cdbccba914090ba3fb0a1b75df0babbcc",
        "咬擊：近戰攻擊+2，觸及5呎；命中1點穿刺傷害。"
    ),
    ("Bat", "action", "Bite"):(
        "df5d64ecd6f05215f3e485e2f5b4ef8d342c0c3aa2809df61befb53ed07e685c",
        "咬擊：近戰攻擊+4，觸及5呎；命中1點穿刺傷害。"
    ),
    ("Blood Hawk", "trait", "Pack Tactics"):(
        "1bfda6d1b4a171bb909986a46a3c7c70bb240fb2bf38a8ed6fb3a2a5d459dbf3",
        "集群戰術：目標5呎內有至少一名未失能盟友時，對目標攻擊檢定具優勢。"
    ),
    ("Blood Hawk", "action", "Beak"):(
        "32508ecb7fa9f8dcd697919ae307ac49ca43a7020a98c685e9172bc09b45cec8",
        "喙擊：近戰攻擊+4，觸及5呎；命中1d4+2（平均4）穿刺傷害；若目標已重傷，改為1d8+2（平均6）穿刺傷害。"
    ),
    ("Camel", "action", "Bite"):(
        "c5bc0924ef52d6220dfefc75a4392a0f2b2d56eb8cc2641f346947c02fc2a61c",
        "咬擊：近戰攻擊+4，觸及5呎；命中1d4+2（平均4）鈍擊傷害。"
    ),
    ("Cat", "trait", "Jumper"):(
        "39ec625121478bfe33e0a7b2dde4e217d7ea8875443fef3baf64f190438d4025",
        "跳躍：跳躍距離以敏捷而非力量決定。"
    ),
    ("Cat", "action", "Scratch"):(
        "58612286e957ea98c1a8c9f94498af15ff40029cf64c8490c500231adcf8b49e",
        "抓擊：近戰攻擊+4，觸及5呎；命中1點揮砍傷害。"
    ),
    ("Crab", "trait", "Amphibious"):(
        "79d8948dba6a5fa68af6c41626724806873a9f68b3eaf34020fcbce2c14f010f",
        "兩棲：可在空氣及水中呼吸。"
    ),
    ("Crab", "action", "Claw"):(
        "3361fc0a3eb5476235add9425a6fc1bcd4da12b90685a1a11ac30811ef00510b",
        "爪擊：近戰攻擊+2，觸及5呎；命中1點鈍擊傷害。"
    ),
    ("Deer", "trait", "Agile"):(
        "8edc0466c7a559489718f3f2be4270322f7adeafed1d61022f3a34f7fb667ea8",
        "敏捷移動：離開敵人觸及不引發藉機攻擊。"
    ),
    ("Deer", "action", "Ram"):(
        "f62c965edba19ae96c9a5724774077731b9a0a8dc6e05350b158b455bf3f6e39",
        "衝撞：近戰攻擊+2，觸及5呎；命中1d4（平均2）鈍擊傷害。"
    ),
    ("Draft Horse", "action", "Hooves"):(
        "ae43ba7a9cc424e092eeed3b93065d9fe525993e59312c8661b725cac976bedb",
        "蹄擊：近戰攻擊+6，觸及5呎；命中1d4+4（平均6）鈍擊傷害。"
    ),
    ("Eagle", "action", "Talons"):(
        "8d8205061ca765552958bc599807bc1aab87eecf06c85a8fedeb7e950c93e862",
        "利爪：近戰攻擊+4，觸及5呎；命中1d4+2（平均4）揮砍傷害。"
    ),
    ("Elk", "action", "Ram"):(
        "2344dda12df333b33ad53e7fc1e23c3ef25d1e9e86344ad8388bc481f0778a2c",
        "衝撞：近戰攻擊+5，觸及5呎；命中1d6+3（平均6）鈍擊傷害。若命中大型或更小生物前立即直線靠近至少20呎，再受1d6（平均3）鈍擊傷害且倒地。"
    ),
    ("Frog", "trait", "Amphibious"):(
        "693d51a393d1e0b1c06a0c32b3bfaa125ae5b35be54c3b35d0d9ead530ef0468",
        "兩棲：可在空氣及水中呼吸。"
    ),
    ("Frog", "trait", "Standing Leap"):(
        "f21880b2a8cd879afdda2e5ccac9a742b0b2abfe96a806b9bec0ea6210f92ce2",
        "立定跳躍：不論有無助跑，跳遠至多10呎、跳高至多5呎。"
    ),
    ("Frog", "action", "Bite"):(
        "e0ecf953878cf0a4605c73819fd07a86f32bd136804d691008b9bcb83a0f4c13",
        "咬擊：近戰攻擊+3，觸及5呎；命中1點穿刺傷害。"
    ),
    ("Giant Crab", "trait", "Amphibious"):(
        "79d8948dba6a5fa68af6c41626724806873a9f68b3eaf34020fcbce2c14f010f",
        "兩棲：可在空氣及水中呼吸。"
    ),
    ("Giant Crab", "action", "Claw"):(
        "bd50f38b4f30155049c4bfe8493c5a78dba37e4fb2d22f066d8a8ce731abc7ef",
        "鉗擊：近戰攻擊+3，觸及5呎；命中1d6+1（平均4）鈍擊傷害，中型或更小生物被兩鉗之一擒抱（逃脫DC11）。"
    ),
    ("Giant Fire Beetle", "trait", "Illumination"):(
        "e2259340966a6b52c8a4bcc1c3a6e747c086bdb9da808fe209a18373c767236d",
        "照明：半徑10呎明亮光照，再向外10呎微光。"
    ),
    ("Giant Fire Beetle", "action", "Bite"):(
        "0500f5fa7e8aa23c7b6ca7274b9764b7d1b350fff9512ecc48a1e4155c2f47c1",
        "咬擊：近戰攻擊+1，觸及5呎；命中1點火焰傷害。"
    ),
    ("Giant Goat", "action", "Ram"):(
        "0f4fb1232225e169210f8a347a700f7e383139808827d5651dd3697e1e13920a",
        "衝撞：近戰攻擊+5，觸及5呎；命中1d6+3（平均6）鈍擊傷害。若命中大型或更小生物前立即直線靠近至少20呎，再受2d4（平均5）鈍擊傷害且倒地。"
    ),
    ("Giant Seahorse", "trait", "Water Breathing"):(
        "eb7f34d10daf5f3bc289331963ccf086ac3c5514481d47a7aeef59301b25a9c5",
        "水下呼吸：只能在水中呼吸。"
    ),
    ("Giant Seahorse", "action", "Ram"):(
        "5ff991da8dc4e0ff943bcd41e4728c16599ad18eee0270c46d6721d2cf7f9882",
        "衝撞：近戰攻擊+4，觸及5呎；命中2d6+2（平均9）鈍擊；若命中前立即直線靠近目標至少20呎，改為2d8+2（平均11）鈍擊傷害。"
    ),
    ("Giant Seahorse", "bonus", "Bubble Dash"):(
        "324defda35a96ff5f1333559c5b596b3914e97e639d7638bc46ac58f8e135bce",
        "氣泡疾行：水下以附贈動作移動至多游泳速度的一半，不引發藉機攻擊。"
    ),
    ("Giant Vulture", "trait", "Pack Tactics"):(
        "7852230bb5b8ceec7ee96b3ae6fec814b4968f681d5bd8e22abbe69d8862afe4",
        "集群戰術：目標5呎內有至少一名未失能盟友時，對目標攻擊檢定具優勢。"
    ),
    ("Giant Vulture", "action", "Gouge"):(
        "1b5cb024057d833669983f125354b10c89bfc912b6b0e680fd402022d358e2e3",
        "啄挖：近戰攻擊+4，觸及5呎；命中2d6+2（平均9）穿刺傷害，目標中毒至自己下回合結束。"
    ),
    ("Giant Weasel", "action", "Bite"):(
        "bcb58c8f8fc1427247f8ec72642e32ede60b2b186e669d6c0e632d49719ee490",
        "咬擊：近戰攻擊+5，觸及5呎；命中1d4+3（平均5）穿刺傷害。"
    ),
    ("Goat", "action", "Ram"):(
        "e700ba1278e09b8940a523da661467ee47eb64e2fc1805d7f827874e35078e74",
        "衝撞：近戰攻擊+2，觸及5呎；命中1點鈍擊，若命中前立即直線靠近至少20呎，改為1d4（平均2）鈍擊傷害。"
    ),
    ("Goblin Boss", "action", "Scimitar"):(
        "0e1f2482e91f21dd05d309b2a51e21fec17286cdfa4a0e6e2e015eba4dfaf689",
        "彎刀：近戰攻擊+4，觸及5呎；命中1d6+2（平均5）揮砍傷害；若該攻擊檢定具優勢，再造成1d4（平均2）揮砍傷害。"
    ),
    ("Goblin Boss", "action", "Shortbow"):(
        "ba4946807203e7cf8314bdca60d7a8ad88cc9d6ae7c16ae0d91a86a3ad7e6512",
        "短弓：遠程攻擊+4，射程80/320呎；命中1d6+2（平均5）穿刺傷害；若該攻擊檢定具優勢，再造成1d4（平均2）穿刺傷害。"
    ),
    ("Goblin Boss", "bonus", "Nimble Escape"):(
        "00bf2d03e41de493096f704803e1508d002630fab507b5479f849229ff94945c",
        "靈巧脫身：以附贈動作撤離或躲藏。"
    ),
    ("Harpy", "action", "Claw"):(
        "5277fa6dff27bf7f1cf136cd22a4c701445b21936c1cd4b5dbab635ac85afee2",
        "爪擊：近戰攻擊+3，觸及5呎；命中2d4+1（平均6）揮砍傷害。"
    ),
    ("Hawk", "action", "Talons"):(
        "97564b78550a6c2baa2d523cb17e124a0c0d8a6a6d796a5f49a82eb98c695c40",
        "利爪：近戰攻擊+5，觸及5呎；命中1點揮砍傷害。"
    ),
    ("Hippopotamus", "trait", "Hold Breath"):(
        "95cbd9ae77c956b3f6db0558e1f178803d828e739f290d2ba106025a3f6cf8fd",
        "閉氣：可閉氣10分鐘。"
    ),
    ("Hippopotamus", "action", "Multiattack"):(
        "cd8c561991f3fede5ff02d86bd5f1373cb9b2545c37192d0236961156930afc5",
        "多重攻擊：進行兩次咬擊。"
    ),
    ("Hippopotamus", "action", "Bite"):(
        "eeb696494f6e0d582f64eaaef285033d01a0c23b42dcb838a113eaa1a4c15c05",
        "咬擊：近戰攻擊+7，觸及5呎；命中2d10+5（平均16）穿刺傷害。"
    ),
    ("Hobgoblin Captain", "action", "Multiattack"):(
        "92fe77b400712f9d1b3df37b7b714d989144b6641713dd46ff93734e2ffd0f53",
        "多重攻擊：進行兩次巨劍或長弓攻擊，可任意搭配。"
    ),
    ("Hobgoblin Captain", "action", "Greatsword"):(
        "284b88b6e2a522208d748c3e69be892878e1530bc9baa9fbf86250d41e176f62",
        "巨劍：近戰攻擊+4，觸及5呎；命中2d6+2（平均9）揮砍及1d6（平均3）毒素傷害。"
    ),
    ("Hobgoblin Captain", "action", "Longbow"):(
        "aa93fba9ccdad1388e9fa8f1b841c5beca5a32125d9c58c3b6b90937a8e81679",
        "長弓：遠程攻擊+4，射程150/600呎；命中1d8+2（平均6）穿刺及2d4（平均5）毒素傷害。"
    ),
    ("Homunculus", "trait", "Telepathic Bond"):(
        "12b73938bdfd6bdd4867dbf46f67b9f1dd423b5c1b4a5f296861c14992d0a4bb",
        "心靈連結：與主人在同一存在位面時，雙方可心靈溝通。"
    ),
    ("Homunculus", "action", "Bite"):(
        "ad312f8a48994f4ccc15032abd0bf9e91803c0c3b2bd5a7f8785ded0c1218cc6",
        "咬擊：近戰攻擊+4，觸及5呎；命中1點穿刺傷害並體質豁免DC12；失敗中毒至魔寵下回合結束。失敗差距至少5時，中毒改為1分鐘，期間同時昏迷；受到傷害可提前解除昏迷。"
    ),
    ("Hyena", "trait", "Pack Tactics"):(
        "fed2f67ebf5d5a62c60c830307fe0714a5190a87e3e9d54a2722c13fb4b1007c",
        "集群戰術：目標5呎內有至少一名未失能盟友時，對目標攻擊檢定具優勢。"
    ),
    ("Hyena", "action", "Bite"):(
        "57127610571b684b2bbd21de8bf96d741841ac64ecfdeb9cb2c60ee5463a107b",
        "咬擊：近戰攻擊+2，觸及5呎；命中1d6（平均3）穿刺傷害。"
    ),
    ("Jackal", "action", "Bite"):(
        "ed0737e9b589f93fd6aca80228f3276a3e629067cbe1d84eec8040c56b170943",
        "咬擊：近戰攻擊+1，觸及5呎；命中1d4-1（平均1）穿刺傷害。"
    ),
    ("Lizard", "trait", "Spider Climb"):(
        "ff736e0f4ad10fae3ec6aec2d641f58008b45d70d3d07579c76a7082b42ec05f",
        "蛛行：攀爬困難表面及天花板無需屬性檢定。"
    ),
    ("Lizard", "action", "Bite"):(
        "e71eb65ff8c59d4efd7ce7d09d69bc0cdbccba914090ba3fb0a1b75df0babbcc",
        "咬擊：近戰攻擊+2，觸及5呎；命中1點穿刺傷害。"
    ),
    ("Mammoth", "action", "Multiattack"):(
        "1c97b774d94073471ea279e5fb4ec80873a9657de1b69517f01f454395454c5a",
        "多重攻擊：進行兩次獠牙撞擊。"
    ),
    ("Mammoth", "action", "Gore"):(
        "2c906f74e69e954d32bc1744809fba2a23db720be56fc64b4c7c383209e9fd29",
        "獠牙撞擊：近戰攻擊+10，觸及10呎；命中2d10+7（平均18）穿刺傷害。若命中巨型或更小生物前立即直線靠近至少20呎，目標倒地。"
    ),
    ("Mammoth", "bonus", "Trample"):(
        "2b4ae53fe873713ae51fad04f76f6f3cf6aa8392cf6fdc739e2ef49e4a62f180",
        "踐踏：5呎內一名倒地生物敏捷豁免DC18；失敗4d10+7（平均29）鈍擊傷害，成功半傷。"
    ),
    ("Mastiff", "action", "Bite"):(
        "55f9af1cba7e1d45b95c7530b84da7290ce0649ea893baaeb27150d4e19b62d4",
        "咬擊：近戰攻擊+3，觸及5呎；命中1d6+1（平均4）穿刺傷害；中型或更小生物倒地。"
    ),
    ("Merfolk Skirmisher", "trait", "Amphibious"):(
        "d4fe25c8248e69bbd6e6517f4298e26b63cfd09fb55afdde90a10703b899de58",
        "兩棲：可在空氣及水中呼吸。"
    ),
    ("Merfolk Skirmisher", "action", "Ocean Spear"):(
        "6c4ff98f5c3eeeda1596a3c92424536e1bb46759b17db86e798f3950e5496461",
        "海洋長矛：近戰或遠程攻擊+2，觸及5呎或射程20/60呎；命中1d6（平均3）穿刺及1d4（平均2）寒冷傷害，生物速度下降10呎至自己下回合結束；遠程攻擊後矛立即魔法返回。"
    ),
    ("Mule", "trait", "Beast of Burden"):(
        "be952c26f12b0c74fe0be5e0d897be35f650857d1faa8fdbaf85946823df49f2",
        "負重獸：計算負重能力時視為大一級體型。"
    ),
    ("Mule", "action", "Hooves"):(
        "c5bc0924ef52d6220dfefc75a4392a0f2b2d56eb8cc2641f346947c02fc2a61c",
        "蹄擊：近戰攻擊+4，觸及5呎；命中1d4+2（平均4）鈍擊傷害。"
    ),
    ("Mummy", "action", "Multiattack"):(
        "0e005362770b4ca84c3dbb65bf4cee7fbe344c0b59c0c1830463d672b639975b",
        "多重攻擊：進行兩次腐朽之拳，並使用驚駭凝視。"
    ),
    ("Mummy", "action", "Dreadful Glare"):(
        "e564506c6c76576f514782c4ab34469e5c0a83374a61c9318df17deb87bc36a1",
        "驚駭凝視：60呎內一名可見生物感知豁免DC11；失敗恐懼至木乃伊下回合結束，成功後24小時免疫此木乃伊的凝視。"
    ),
    ("Owl", "trait", "Flyby"):(
        "3692ce6b86992589c5dd71e1ebeb6a8d18574088211be6d842937af2b0ef8019",
        "掠飛：飛離敵人觸及不引發藉機攻擊。"
    ),
    ("Owl", "action", "Talons"):(
        "dc971c39a23acce1d1f88b2658708b2b41f9d1a82d74cb9c89137e07600ee136",
        "利爪：近戰攻擊+3，觸及5呎；命中1點揮砍傷害。"
    ),
    ("Pegasus", "action", "Hooves"):(
        "5f40fecb59a5ad2611b1ada353a15d1b528c14b7bcfcc77737a3aa532fcae045",
        "蹄擊：近戰攻擊+6，觸及5呎；命中1d6+4（平均7）鈍擊及2d4（平均5）光耀傷害。"
    ),
    ("Piranha", "trait", "Water Breathing"):(
        "2fbfedf85e31dcb44480da8316b2e2515589752dbabd954d2670a04ea2bd4584",
        "水下呼吸：只能在水中呼吸。"
    ),
    ("Piranha", "action", "Bite"):(
        "47ad7ee416232a934b55b010d6a86db996097ec932d1b11e2378d667779f90b8",
        "咬擊：近戰攻擊+5，觸及5呎；若目標HP未滿攻擊具優勢；命中1點穿刺傷害。"
    ),
    ("Plesiosaurus", "trait", "Hold Breath"):(
        "efc89847ac8eac91494da13ab76b33f6f8ab89503a7bcd24f1881a3def0c2148",
        "閉氣：可閉氣1小時。"
    ),
    ("Plesiosaurus", "action", "Bite"):(
        "1845703edfbd901a143c7fbc21538896a8b826fd1fc21b6839647f9cbe6e6688",
        "咬擊：近戰攻擊+6，觸及10呎；命中2d6+4（平均11）穿刺傷害。"
    ),
    ("Pony", "action", "Hooves"):(
        "c5bc0924ef52d6220dfefc75a4392a0f2b2d56eb8cc2641f346947c02fc2a61c",
        "蹄擊：近戰攻擊+4，觸及5呎；命中1d4+2（平均4）鈍擊傷害。"
    ),
    ("Rat", "trait", "Agile"):(
        "2c0313382acffeed1bdceab583fb45211c16984de773ee0bf689ec338230c2f1",
        "敏捷移動：離開敵人觸及不引發藉機攻擊。"
    ),
    ("Rat", "action", "Bite"):(
        "e71eb65ff8c59d4efd7ce7d09d69bc0cdbccba914090ba3fb0a1b75df0babbcc",
        "咬擊：近戰攻擊+2，觸及5呎；命中1點穿刺傷害。"
    ),
    ("Raven", "trait", "Mimicry"):(
        "82f965e0c79ab2da2a20b709de8a1aab629dc084317b5cb98d1ff244609341aa",
        "模仿：可模仿聽過的簡單聲響，如耳語或喳喳聲；聽者通過感知（洞悉）DC10即可識破。"
    ),
    ("Raven", "action", "Beak"):(
        "8c18a8eca8bc833883debd028d6ca3bb328cf2d67aebf37625e5711b33fc7287",
        "喙擊：近戰攻擊+4，觸及5呎；命中1點穿刺傷害。"
    ),
    ("Riding Horse", "action", "Hooves"):(
        "36b94096bcb72773b56e26c5c1d3af06e1eb1dab6099a084c2d7ac94f7637953",
        "蹄擊：近戰攻擊+5，觸及5呎；命中1d8+3（平均7）鈍擊傷害。"
    ),
    ("Rust Monster", "trait", "Iron Scent"):(
        "764ecf9e29718725e8a1bdcaf5ce475013dbaeda706707ce373b543534e05710",
        "聞鐵：可精確定位自身30呎內含鐵金屬。"
    ),
    ("Rust Monster", "action", "Multiattack"):(
        "18f19cbb1703128002fbb830d61ab3767d09292d952bba782598390783c7237d",
        "多重攻擊：進行一次咬擊，並使用兩次觸鬚。"
    ),
    ("Rust Monster", "action", "Bite"):(
        "a8dd743aadabf06e8aefedaee7915154396c34d056e2d1a5546b76f1e8bcf367",
        "咬擊：近戰攻擊+3，觸及5呎；命中1d8+1（平均5）穿刺傷害。"
    ),
    ("Scorpion", "action", "Sting"):(
        "3232c560a2f1be2e30eec760098373668d79b66090eafd48f0d823da9f5d6e57",
        "螫刺：近戰攻擊+2，觸及5呎；命中1點穿刺及1d6（平均3）毒素傷害。"
    ),
    ("Seahorse", "trait", "Water Breathing"):(
        "eb7f34d10daf5f3bc289331963ccf086ac3c5514481d47a7aeef59301b25a9c5",
        "水下呼吸：只能在水中呼吸。"
    ),
    ("Seahorse", "action", "Bubble Dash"):(
        "f49c2f9b9e8c8fdcb80b8576b80b0766d87d0d38b1aaa499ec0a87899a8fa0a6",
        "氣泡疾行：水下移動至多自身游泳速度，不引發藉機攻擊。"
    ),
    ("Specter", "trait", "Incorporeal Movement"):(
        "4454dd3f72a9a7cb64175c3b54df6cca7cff36a22206a47bc5a5576e1bcca781",
        "無形移動：穿過生物及物件時視為困難地形；若回合結束仍在物件中，自身受1d10（平均5）力場傷害。"
    ),
    ("Spider", "trait", "Spider Climb"):(
        "90ec836be94f47d6770ee04fa425402b7a5cf6d50945d1840e34347d1c1188be",
        "蛛行：攀爬困難表面及天花板無需屬性檢定。"
    ),
    ("Spider", "trait", "Web Walker"):(
        "69575bf4f2b428a266328777dd4d4a3d3c67e70e8b912a1572aeee081366994f",
        "蛛網行者：無視蛛網造成的移動限制，得知接觸同一蛛網的其他生物位置。"
    ),
    ("Spider", "action", "Bite"):(
        "c0b011760d48c35c4bd409c34c21215964eda85302f612e8622c68dd3598110d",
        "咬擊：近戰攻擊+4，觸及5呎；命中1點穿刺及1d4（平均2）毒素傷害。"
    ),
    ("Stirge", "action", "Proboscis"):(
        "c384a0ae440b3c5d266c2c06db2d778754a9135ed17451309a77758f9834d233",
        "吸血口器：近戰攻擊+5，觸及5呎；命中1d6+3（平均6）穿刺傷害並附著目標。附著期間不能再使用口器攻擊，每次自身回合開始目標受2d4（平均5）暗蝕傷害。自身花5呎移動力可脫離，目標或其5呎內生物可用動作移除。"
    ),
    ("Swarm of Bats", "trait", "Swarm"):(
        "fc5417719bf38de7c0be63d2d5ecae502230b97498d0ed0faf323b4f5a451f26",
        "群體：可與其他生物互相佔據空間，可穿過微型蝙蝠能通過的開口；無法回復HP或獲得臨時HP。"
    ),
    ("Swarm of Bats", "action", "Bites"):(
        "d45a06f5447a367627fc2478f1da2bb0601c946bb9465474e7414a6146d102fc",
        "群咬：近戰攻擊+4，觸及5呎；命中2d4（平均5）穿刺傷害；蝠群重傷時改為1d4（平均2）。"
    ),
    ("Swarm of Crawling Claws", "trait", "Swarm"):(
        "ef01dc57d723cd487faa4657c432f474155c0f69456525960bec0337c99a986e",
        "群體：可與其他生物互相佔據空間，可穿過微型生物能通過的開口；無法回復HP或獲得臨時HP。"
    ),
    ("Swarm of Crawling Claws", "action", "Swarm of Grasping Hands"):(
        "96c91518f4ffa89ce7eb51d5eb05b1b15088ae1f9834fef846bfa2e1e50941d9",
        "群手抓取：近戰攻擊+4，觸及5呎；命中4d8+2（平均20）暗蝕傷害；手群重傷時改為2d8+2（平均11）。中型或更小生物倒地。"
    ),
    ("Swarm of Insects", "trait", "Spider Climb"):(
        "19c10ab3bc430d8cfe112ce62dfeda8840adba8c6fc16f0c18a42ed9f219b5e6",
        "蛛行：若蟲群有攀爬速度，即可攀爬困難表面和天花板而不需屬性檢定。"
    ),
    ("Swarm of Insects", "trait", "Swarm"):(
        "44b880cc6cc73b5c01082a2db0a2f85b3d68c0290be37bdef285ef5f2551b918",
        "群體：可與其他生物互相佔據空間，可穿過微型昆蟲能通過的開口；無法回復HP或獲得臨時HP。"
    ),
    ("Swarm of Insects", "action", "Bites"):(
        "bbc7e3f4fc0765bc8a7249bd40eeb6c27cbaa6dd1e4fc965449790c1384ccccc",
        "群咬：近戰攻擊+3，觸及5呎；命中2d4+1（平均6）毒素傷害，蟲群重傷時改為1d4+1（平均3）。"
    ),
    ("Swarm of Piranhas", "trait", "Swarm"):(
        "e397f3f275b64f8fc2d9cde4a557ec595995c0eaf9347d90afdc7622ec328fc7",
        "群體：可與其他生物互相佔據空間，可穿過微型食人魚能通過的開口；無法回復HP或獲得臨時HP。"
    ),
    ("Swarm of Piranhas", "trait", "Water Breathing"):(
        "c1be957538cc3175023e720c1fa6a41c776e6d5664f52f93b1f0ee2868f3f253",
        "水下呼吸：只能在水中呼吸。"
    ),
    ("Swarm of Piranhas", "action", "Bites"):(
        "c544800efe7054f5ce3db2210562c371146ff37bf7205f86434d51747439d513",
        "群咬：近戰攻擊+5，觸及5呎；若目標HP未滿攻擊具優勢；命中2d4+3（平均8）穿刺傷害，魚群重傷時改為1d4+3（平均5）。"
    ),
    ("Swarm of Rats", "trait", "Swarm"):(
        "360dde750047bb6d3d1e250ebcb09a6220d72f69834126878fc8aea1fdddb5b8",
        "群體：可與其他生物互相佔據空間，可穿過微型鼠能通過的開口；無法回復HP或獲得臨時HP。"
    ),
    ("Swarm of Rats", "action", "Bites"):(
        "cdfdd5d56d9bb3ae83a7ae682a17aae8fdcb37930d0dba8504f79ce031ce2613",
        "群咬：近戰攻擊+2，觸及5呎；命中2d4（平均5）穿刺傷害，鼠群重傷時改為1d4（平均2）。"
    ),
    ("Swarm of Ravens", "trait", "Swarm"):(
        "2d7c6a933687538097ecdfcbca8e5818eebf5a2b076cedddbc151f13aca3793d",
        "群體：可與其他生物互相佔據空間，可穿過微型渡鴉能通過的開口；無法回復HP或獲得臨時HP。"
    ),
    ("Swarm of Ravens", "action", "Beaks"):(
        "565ab687d2f10dd17b7ddfae38f6bc40b48896cf272a406bd4681e73159ab305",
        "群啄：近戰攻擊+4，觸及5呎；命中1d6+2（平均5）穿刺傷害，鴉群重傷時改為1d4（平均2）。"
    ),
    ("Swarm of Ravens", "action", "Cacophony {@recharge}"):(
        "403588603fda6afadea9f5981e37b2dda25e96e8c8acd21aee4f1f50a873dd72",
        "刺耳噪音（充能6）：群體空間內一名生物感知豁免DC10；失敗耳聾至鴉群下回合開始，期間屬性檢定及攻擊檢定具劣勢。"
    ),
    ("Swarm of Venomous Snakes", "trait", "Swarm"):(
        "97783b2cff89117810ee7b5c3b538a05c5c975b1033ad1964340d763a34b60f6",
        "群體：可與其他生物互相佔據空間，可穿過微型蛇能通過的開口；無法回復HP或獲得臨時HP。"
    ),
    ("Swarm of Venomous Snakes", "action", "Bites"):(
        "ce618947ba78351c31c57a54bb3191f992ca3dab0283d4a8b187258d5f3e38f6",
        "群咬：近戰攻擊+6，觸及5呎；命中1d8+4（平均8）穿刺（重傷時1d4+4，平均6）並造成3d6（平均10）毒素傷害。"
    ),
    ("Venomous Snake", "action", "Bite"):(
        "26b36c05a89f47ff4df2c2076ea9a485a774eb733ff6fedde163210e04d97337",
        "咬擊：近戰攻擊+4，觸及5呎；命中1d4+2（平均4）穿刺及1d6（平均3）毒素傷害。"
    ),
    ("Vulture", "trait", "Pack Tactics"):(
        "7852230bb5b8ceec7ee96b3ae6fec814b4968f681d5bd8e22abbe69d8862afe4",
        "集群戰術：目標5呎內有至少一名未失能盟友時，對目標攻擊檢定具優勢。"
    ),
    ("Vulture", "action", "Beak"):(
        "0450e35be782a1b6d3970bb01e0e726c4a9ed0dfb2128271bf69d0899a07c0f9",
        "喙擊：近戰攻擊+2，觸及5呎；命中1d4（平均2）穿刺傷害。"
    ),
    ("Warhorse Skeleton", "action", "Hooves"):(
        "3a423536aeea81ff19a6c7483973cf110369ec4af43412385292e6e26daad5b0",
        "蹄擊：近戰攻擊+6，觸及5呎；命中1d6+4（平均7）鈍擊傷害。若命中大型或更小生物前立即直線靠近至少20呎，目標倒地。"
    ),
    ("Weasel", "action", "Bite"):(
        "60705306a5af0d66287c6c35b74b8f3759e46460d657146b0c90c4684d60214d",
        "咬擊：近戰攻擊+5，觸及5呎；命中1點穿刺傷害。"
    ),
    ("Zombie", "action", "Slam"):(
        "3aa771d9aef840a2a426139f9d01a0e8cc42f9b1061f214251d66e3d2c8fa621",
        "重擊：近戰攻擊+3，觸及5呎；命中1d8+1（平均5）鈍擊傷害。"
    ),
    ("Deva", "trait", "Exalted Restoration"):(
        "26a7e0699cddf9c6bd7368a81052a1ef29c3fee25e1afb91b7df168e1652b056",
        "天界復生：在天堂山之外死亡，身體消失，立即於天堂山某地獲新身體並回滿HP復活。"
    ),
    ("Deva", "trait", "Magic Resistance"):(
        "c958dca5e50ede8ffda353efff416b0cab102157b058c6febaab777c6ed56c33",
        "魔法抗性：對抗法術及其他魔法效果的豁免具優勢。"
    ),
    ("Deva", "action", "Multiattack"):(
        "f238dd455f31d29b96d2f348a481003ff855ba07dee8fad9fc32cf373572464c",
        "多重攻擊：進行兩次神聖錘攻擊。"
    ),
    ("Deva", "action", "Holy Mace"):(
        "3634ca3883200c7b1d524b19d9f9e1f3aafee9ad7cc66acb408ae924fa497773",
        "神聖錘：近戰攻擊+8，觸及5呎；命中1d6+4（平均7）鈍擊及4d8（平均18）光耀傷害。"
    ),
    ("Deva", "spellcasting", "Spellcasting"):(
        "4eef996e1276b1cbaa6e3498e380ce2b9f276c4be0747b2a26203a5f1e1b1313",
        "施法：以魅力（DC17）施法，不需材料；隨意 Detect Evil and Good、Shapechange（限野獸或類人生物形態，不獲臨時HP，維持無需專注或臨時HP）；每天各1次 Commune、Raise Dead。"
    ),
    ("Deva", "spellcasting", "Divine Aid (2/Day)"):(
        "2b18bf5af1b945dc390f0edd0d0b1579a976f740124549b4543c92f0c9965943",
        "神聖支援（每天共2次）：附贈動作施展 Cure Wounds、Lesser Restoration 或 Remove Curse，沿用魅力施法。"
    ),
    ("Guardian Naga", "trait", "Celestial Restoration"):(
        "c248b79bc89011f8a79012212f61dc23169493dc45db4c5a4cbc51457178b311",
        "天界復生：死亡後1d6天復活並回滿HP，除非對遺骸施展 Dispel Evil and Good。"
    ),
    ("Guardian Naga", "action", "Multiattack"):(
        "04b7429d40cd92efa4dbb00fce64ee55fe355d1e463a5b61700343f165132d1e",
        "多重攻擊：進行兩次咬擊，任一次可替換為毒素唾液。"
    ),
    ("Guardian Naga", "action", "Bite"):(
        "d65bedb19867c50a50160c9e37888d3c6154864e055dd54407b8f71cb8c177a5",
        "咬擊：近戰攻擊+8，觸及10呎；命中2d12+4（平均17）穿刺及4d10（平均22）毒素傷害。"
    ),
    ("Guardian Naga", "action", "Poisonous Spittle"):(
        "8d36202f78603a461d53223c94766af0dbcb1140a8acc7d38c7b36262bd113de",
        "毒素唾液：60呎內一名可見生物體質豁免DC16；失敗7d8（平均31）毒素傷害，並目盲至娜迦下回合開始；成功僅半傷。"
    ),
    ("Guardian Naga", "spellcasting", "Spellcasting"):(
        "9cc4578341edfc9c8309cdaf3437bd28255e51c934e4fc9bf4a20031460414f7",
        "施法：以感知（DC16）施法，不需姿勢及材料成分；隨意 Thaumaturgy；每天各1次 Clairvoyance、Cure Wounds（6環版）、Flame Strike（6環版）、Geas、True Seeing。"
    ),
    ("Incubus", "trait", "Succubus Form"):(
        "07087dc46f645b90b5dde036a310447b715118ee8ed509734ba4d19bc361d04a",
        "魅魔形態：完成長休後可變為 Succubus，改用該數值卡；穿戴及攜帶裝備不變形。"
    ),
    ("Incubus", "action", "Multiattack"):(
        "bde603978e2d747df8d472e6dc9d47e886306865f95942f5520b856984966e8c",
        "多重攻擊：進行兩次不眠觸碰。"
    ),
    ("Incubus", "action", "Restless Touch"):(
        "776de72a0887f3144acca975297cd386a318846780c71ccacc63b043ef04f975",
        "不眠觸碰：近戰攻擊+7，觸及5呎；命中3d6+5（平均15）心靈傷害，目標受詛咒24小時或至魔怪死亡；期間短休無收益。"
    ),
    ("Incubus", "bonus", "Nightmare {@recharge}"):(
        "d28c7db2a655d78f4ff7bb0700897e6771f242c17bb9bb51111fd7fb1f53b1b0",
        "夢魘（充能6）：60呎內一名可見生物感知豁免DC15；失敗且HP不超過20時昏迷1小時，受傷或5呎內生物以動作喚醒可提前解除；否則受4d8（平均18）心靈傷害。"
    ),
    ("Incubus", "spellcasting", "Spellcasting"):(
        "dcf629aeef17dd21123ca37fecadd0c78e9b2a3c989c34d39e69ad17686a444f",
        "施法：以魅力（DC15）施法，不需材料；隨意 Disguise Self、Etherealness；每天各1次 Dream、Hypnotic Pattern。"
    ),
    ("Solar", "trait", "Divine Awareness"):(
        "7bbdb93912c57033b5102c5583f7236ea26b98d7c42e12c40b936a68c6d12ca9",
        "神聖洞察：聽見謊言時能辨識。"
    ),
    ("Solar", "trait", "Exalted Restoration"):(
        "d89ca83313546a222257fdc4e771f0f3438638e0ead6a79dcddc4c65878990cd",
        "天界復生：在天堂山之外死亡，身體消失，立即於天堂山某地獲新身體並回滿HP復活。"
    ),
    ("Solar", "trait", "Legendary Resistance (4/Day)"):(
        "032189e4d267157c5f290202693bb2049620f6f51c039eb9b6876361f84409ee",
        "傳奇抗性（每天4次）：豁免失敗時可選擇改為成功。"
    ),
    ("Solar", "trait", "Magic Resistance"):(
        "e860cf6a13798fe06d3e9bc110b5c19643a47c5770fc808a0c7651dd83c929c4",
        "魔法抗性：對抗法術及其他魔法效果的豁免具優勢。"
    ),
    ("Solar", "action", "Multiattack"):(
        "9f130fdc301a7177813fc4faa609e315add721ae89e17d855fc9bf2aa4c0ec4e",
        "多重攻擊：進行兩次飛劍攻擊，可替換一次為屠戮弓。"
    ),
    ("Solar", "action", "Flying Sword"):(
        "84abb2556810a97c7a1906a9e0b0856bd16badd9debeca9950a46021d167bd7c",
        "飛劍：近戰或遠程攻擊+15，觸及10呎或射程120呎；命中4d6+8（平均22）揮砍及8d8（平均36）光耀傷害。遠程攻擊後立即魔法返回手中或懸浮於自身5呎內。"
    ),
    ("Solar", "action", "Slaying Bow"):(
        "e58d476dfcc541b5174e747863aef1cddf097f8851bfbea577c9f8a9d67d73bc",
        "屠戮弓：600呎內一名可見生物敏捷豁免DC21；失敗且HP不超過100即死亡，否則受4d8+6（平均24）穿刺及8d8（平均36）光耀傷害。"
    ),
    ("Solar", "spellcasting", "Spellcasting"):(
        "c1e94dde421ef44882de95a7145896ce449cc498eea40fe68d9bfa3e827d27f9",
        "施法：以魅力（DC25）施法，不需材料；隨意 Detect Evil and Good；每天各1次 Commune、Control Weather、Dispel Evil and Good、Resurrection。"
    ),
    ("Solar", "spellcasting", "Divine Aid (3/Day)"):(
        "d901b308fafe3de447f00148256dea5085f2a55aa793daccfb70d3d25dc6dafc",
        "神聖支援（每天共3次）：附贈動作施展 Cure Wounds（2環版）、Lesser Restoration 或 Remove Curse，沿用魅力施法。"
    ),
    ("Sphinx of Lore", "trait", "Inscrutable"):(
        "782d93efad3e3167942016892e13afb0ed3a654049d92354ac1322d489cccd38",
        "不可窺探：未經它允許，魔法無法遠端觀察或讀取思想；判斷其意圖或誠意的感知（洞悉）檢定具劣勢。"
    ),
    ("Sphinx of Lore", "trait", "Legendary Resistance (3/Day, or 4/Day in Lair)"):(
        "13f34f7401f4a49311dd9b2917ea8f44cc88aad93d2ad5260c7b8c71d1ac97f1",
        "傳奇抗性：每天3次，巢穴內每天4次；豁免失敗可改為成功。"
    ),
    ("Sphinx of Lore", "action", "Multiattack"):(
        "acd55191230a9362febec69f624a052586065febe6fa27d0ed3ffc85e9e9e9b2",
        "多重攻擊：進行三次爪擊。"
    ),
    ("Sphinx of Lore", "action", "Claw"):(
        "50cc51472493350d7d0323b62a8c00373eca6e4df71da0166b1207bb0620acd1",
        "爪擊：近戰攻擊+8，觸及5呎；命中3d6+4（平均14）揮砍傷害。"
    ),
    ("Sphinx of Lore", "action", "Mind-Rending Roar {@recharge 5}"):(
        "c93b6bc9bf10f689ee7855414cb8971c0309e63e178b98f7020131e2ffa4049f",
        "撕裂心智的咆哮（充能5–6）：自身300呎光環每名敵人感知豁免DC16；失敗10d6（平均35）心靈傷害，並失能至斯芬克斯下回合開始。"
    ),
    ("Sphinx of Lore", "spellcasting", "Spellcasting"):(
        "76fdb7c4346856b47f6ea3ad8cbb21513f7352882b9194bc73ca14f128f3e106",
        "施法：以智力（DC16）施法，不需材料；隨意 Detect Magic、Identify、Mage Hand、Minor Illusion、Prestidigitation；每天各1次 Dispel Magic、Legend Lore、Locate Object、Plane Shift、Remove Curse、Tongues。"
    ),
    ("Sphinx of Valor", "trait", "Inscrutable"):(
        "782d93efad3e3167942016892e13afb0ed3a654049d92354ac1322d489cccd38",
        "不可窺探：未經它允許，魔法無法遠端觀察或讀取思想；判斷其意圖或誠意的感知（洞悉）檢定具劣勢。"
    ),
    ("Sphinx of Valor", "trait", "Legendary Resistance (3/Day, or 4/Day in Lair)"):(
        "13f34f7401f4a49311dd9b2917ea8f44cc88aad93d2ad5260c7b8c71d1ac97f1",
        "傳奇抗性：每天3次，巢穴內每天4次；豁免失敗可改為成功。"
    ),
    ("Sphinx of Valor", "action", "Multiattack"):(
        "3d06875bdf337a375939a7d72ddce9bc8390324195c2fb0d6c084a19f4a770de",
        "多重攻擊：進行兩次爪擊並使用咆哮。"
    ),
    ("Sphinx of Valor", "action", "Claw"):(
        "2871bc2d55bf8ab7581c768f3763a6b0c7ce15baa261b5a060f1d18a2cc7bc58",
        "爪擊：近戰攻擊+12，觸及5呎；命中4d6+6（平均20）揮砍傷害。"
    ),
    ("Sphinx of Valor", "action", "Roar (3/Day)"):(
        "99431348c0efded5cdab1521236a8ce2881a3e05d62ff987a4e4faf5abaea3be",
        "咆哮（每天3次）：自身500呎光環內每名敵人依序承受三種效果，長休重置順序。第一聲感知豁免DC20，失敗恐懼1分鐘。第二聲感知豁免DC20，失敗麻痺、每回合結束重擲，成功解除，1分鐘後自動成功。第三聲體質豁免DC20，失敗8d10（平均44）雷鳴傷害並倒地，成功僅半傷。"
    ),
    ("Sphinx of Valor", "spellcasting", "Spellcasting"):(
        "56317a8cdb45a0109040adf329cab250150cb6de6aeb5678115f7396782b79fe",
        "施法：以感知（DC20）施法，不需材料；隨意 Detect Evil and Good、Thaumaturgy；每天各1次 Detect Magic、Dispel Magic、Greater Restoration、Heroes' Feast、Zone of Truth。"
    ),
    ("Succubus", "trait", "Incubus Form"):(
        "f8ce0005af082a2885b2572e6aa7058ac81ee900fc2983adbd1cfaee50c328c8",
        "夢魔形態：完成長休後可變為 Incubus，改用該數值卡。"
    ),
    ("Succubus", "action", "Multiattack"):(
        "6c4d122c84bd49e08748ed59c4968e53eda1f60036703de4989a78d4b9b809eb",
        "多重攻擊：進行一次邪魔觸碰，並使用魅惑或吸取之吻。"
    ),
    ("Succubus", "action", "Fiendish Touch"):(
        "7e47b3cfc392b60fe365845da57dcde9d3ce1d55d436756894becbfc3b726de5",
        "邪魔觸碰：近戰攻擊+7，觸及5呎；命中2d10+5（平均16）心靈傷害。"
    ),
    ("Succubus", "action", "Charm"):(
        "b88af2a5a8554f8514c28ac48b3aa569f143a0408b06697fd49183e9187faa10",
        "魅惑：以魅力（DC15）施展 Dominate Person（8環版），不需任何施法成分。"
    ),
    ("Succubus", "action", "Draining Kiss"):(
        "91de1238e4f7503b5c4565450be248c135510af45010f81ec34a7ee526f6e5e0",
        "吸取之吻：5呎內一名被自身魅惑的生物體質豁免DC15；失敗3d8（平均13）心靈傷害，成功半傷；不論成功失敗，HP上限減少等於實際受到傷害的數值。"
    ),
    ("Succubus", "bonus", "Shape-Shift"):(
        "a42a0f01d1cb1d19f72535b4f4cffa1319105eaae2e6c2915e0b6ce3fd88130a",
        "變形：化為中型或小型類人生物外貌，或恢復真身；數值不變，唯飛行速度僅真身可用；穿戴及攜帶裝備不變形。"
    ),
    ("Tarrasque", "trait", "Legendary Resistance (6/Day)"):(
        "fe94dc1713768d9c7b2d8a9a0ef5bedd1ceeef3b20e81ba1a85f78f44aa2623c",
        "傳奇抗性（每天6次）：豁免失敗時可選擇改為成功。"
    ),
    ("Tarrasque", "trait", "Magic Resistance"):(
        "ff939ee12ae050ae980d298ae1392b25175534fa7b13bbdeb5995de71a51a8df",
        "魔法抗性：對抗法術及其他魔法效果的豁免具優勢。"
    ),
    ("Tarrasque", "trait", "Reflective Carapace"):(
        "b9adb2b4d0fb63a747605f59a9ebe2113312a9045cfcc0cf52cb6b678b5513bd",
        "反射甲殼：被 Magic Missile 或需遠程攻擊檢定的法術指定為目標時擲1d6，1–5不受影響，6亦不受影響且將法術反射，改由施法者成為目標。"
    ),
    ("Tarrasque", "trait", "Siege Monster"):(
        "c1b7f168c84fd702ee44ba0d2dc7bd9905e0c48be4853be6ba7a28dc11ddbe82",
        "攻城巨獸：對物件及建築造成雙倍傷害。"
    ),
    ("Tarrasque", "action", "Multiattack"):(
        "fa12968506dc1c9b7dcefdfca5319450aff66145a7ac7231c1ae40effa0991c8",
        "多重攻擊：一次咬擊及其他三次爪擊或尾擊，可任意搭配。"
    ),
    ("Tarrasque", "action", "Bite"):(
        "ab10861d2b8ddfbca4f400cf88a6c3a4bcf9587df9023c43996692068dc6b604",
        "咬擊：近戰攻擊+19，觸及15呎；命中4d12+10（平均36）穿刺傷害，目標被擒抱（逃脫DC20），期間束縛且不能傳送。"
    ),
    ("Tarrasque", "action", "Claw"):(
        "aa956a9afb24e98df4989a67e23e9077e2ef484b50870ce7511d1664487209d1",
        "爪擊：近戰攻擊+19，觸及15呎；命中4d8+10（平均28）揮砍傷害。"
    ),
    ("Tarrasque", "action", "Tail"):(
        "042c798a5fdedd051a7a9ab80cd74130b3f0664b4d1b50cd29c7dc9e5d310a54",
        "尾擊：近戰攻擊+19，觸及30呎；命中3d8+10（平均23）鈍擊傷害；巨型或更小生物倒地。"
    ),
    ("Tarrasque", "action", "Thunderous Bellow {@recharge 5}"):(
        "0cf20d14d77ce5103f81c17204f6dfbb83b035c2a12aadad27f9b446078ff997",
        "雷鳴咆哮（充能5–6）：150呎錐形內每名生物及未穿戴或攜帶的物件體質豁免DC27；失敗12d12（平均78）雷鳴傷害，且耳聾及恐懼至目標下回合結束，成功僅半傷。"
    ),
    ("Tarrasque", "bonus", "Swallow"):(
        "bed9cfe748cbee2bf49af63f5ccde88b0455bd8cb982b5c165ca685ceb298ccb",
        "吞噬：一名被自身擒抱的大型或更小生物力量豁免DC27；失敗吞入並解除擒抱（最多六名），期間目盲、束縛、不能傳送且對外部攻擊與效果具全掩護。怪物每回合開始，受困者受16d6（平均56）酸蝕傷害。單回合被體內生物造成至少60傷害時，怪物於該回合結束體質豁免DC20，失敗吐出全體至10呎內且倒地。怪物死亡解除束縛，花20呎移動力可離開並倒地。"
    ),
    ("Werebear", "action", "Multiattack"):(
        "700478a32a530c783dd89fcbd41a45c77dc3a26c3d08f0afe9b3968e99111a83",
        "多重攻擊：進行兩次手斧或撕裂攻擊，可任意搭配；其中一次可換咬擊。"
    ),
    ("Werebear", "action", "Bite (Bear or Hybrid Form Only)"):(
        "69af3b3e50a6eff60de5f99e11416fdd4d5d36c2de541ffe84ea560e4ed2fbd6",
        "咬擊（熊形或混合形態）：近戰攻擊+7，觸及5呎；命中2d12+4（平均17）穿刺傷害；類人生物體質豁免DC14，失敗受詛咒，之後HP歸0時改成由GM控制的熊人並有10HP；成功則24小時免疫這名熊人的詛咒。"
    ),
    ("Werebear", "action", "Handaxe (Humanoid or Hybrid Form Only)"):(
        "410c6ea242136a7b6534daeaadc2bcf9d03a51dd9ea808f32274d85ef6a1209b",
        "手斧（人形或混合形態）：近戰或遠程攻擊+7，觸及5呎或射程20/60呎；命中3d6+4（平均14）揮砍傷害。"
    ),
    ("Werebear", "action", "Rend (Bear or Hybrid Form Only)"):(
        "a466571e9d9ac75c82121cb5832b67b748289b30396e016f927473de4f8140c5",
        "撕裂（熊形或混合形態）：近戰攻擊+7，觸及5呎；命中2d8+4（平均13）揮砍傷害。"
    ),
    ("Werebear", "bonus", "Shape-Shift"):(
        "eaf222927ac1149da2be624c96848f4f968b713a4337c19b2ccbfd43ba082334",
        "變形：化為大型熊人混合形態、大型熊或恢復真實類人生物形態；除體型外數值不變，穿戴及攜帶裝備不變形。"
    ),
    ("Wereboar", "action", "Multiattack"):(
        "f73a5df25ae15c5f77bb0ba9d788e3e5753dc242b3e614f0e993130d1c233768",
        "多重攻擊：進行兩次標槍或獠牙攻擊，可任意搭配，其中一次可換獠牙撞擊。"
    ),
    ("Wereboar", "action", "Gore (Boar or Hybrid Form Only)"):(
        "6e28e3af8429a3787b013f1c8e3f794e75415032d3b40c85a0bce547281360be",
        "獠牙撞擊（野豬或混合形態）：近戰攻擊+5，觸及5呎；命中2d8+3（平均12）穿刺傷害；類人生物體質豁免DC12，失敗受詛咒，之後HP歸0改成由GM控制的野豬人並有10HP；成功則24小時免疫這名野豬人詛咒。"
    ),
    ("Wereboar", "action", "Javelin (Humanoid or Hybrid Form Only)"):(
        "163f2b3e7195d2820a604e6ad51594921eb7099d0b939ddef3b6dc05073567ac",
        "標槍（人形或混合形態）：近戰或遠程攻擊+5，觸及5呎或射程30/120呎；命中3d6+3（平均13）穿刺傷害。"
    ),
    ("Wereboar", "action", "Tusk (Boar or Hybrid Form Only)"):(
        "e7410e6ff32a763c476b85f5bfbcd59c2ebfe3dbc083b0c8d59d7acf37231956",
        "獠牙（野豬或混合形態）：近戰攻擊+5，觸及5呎；命中2d6+3（平均10）穿刺傷害。若命中中型或更小生物前立即直線靠近至少20呎，再受2d6（平均7）穿刺傷害並倒地。"
    ),
    ("Wereboar", "bonus", "Shape-Shift"):(
        "f2f1ad1e23735e3f9fb02fbe1658e611cb01b49e5946a3482a77d941be8c2c1a",
        "變形：化為中型野豬人混合形態、小型野豬，或恢復真實類人生物形態；除體型外數值不變，穿戴及攜帶裝備不變形。"
    ),
    ("Wererat", "action", "Multiattack"):(
        "44e662d5828aa933c20d06bfa176c3637ae0b2b6f0c7fd991a0bbb1e940278cc",
        "多重攻擊：進行兩次抓擊或手弩攻擊，可任意搭配，其中一次可換咬擊。"
    ),
    ("Wererat", "action", "Bite (Rat or Hybrid Form Only)"):(
        "e314a6b47384363daa097516731a0276195927bdd0a6070f728ef6a14ff12098",
        "咬擊（鼠形或混合形態）：近戰攻擊+5，觸及5呎；命中2d4+3（平均8）穿刺傷害；類人生物體質豁免DC11，失敗受詛咒，之後HP歸0改成由GM控制的鼠人並有10HP；成功則24小時免疫這名鼠人詛咒。"
    ),
    ("Wererat", "action", "Scratch"):(
        "95918267d820b9008c0e888c1ac77d6fe5a5f46084ad674a83af3c9708e3a863",
        "抓擊：近戰攻擊+5，觸及5呎；命中1d6+3（平均6）揮砍傷害。"
    ),
    ("Wererat", "action", "Hand Crossbow (Humanoid or Hybrid Form Only)"):(
        "d55624e4380741aa5ca20c16e2f3801ca4ed270b492f4afaf1f47a49a68b4794",
        "手弩（人形或混合形態）：遠程攻擊+5，射程30/120呎；命中1d6+3（平均6）穿刺傷害。"
    ),
    ("Wererat", "bonus", "Shape-Shift"):(
        "87b1a4172f572511fde12d5ed8e77671a7e28638566bbdb2e39506128959d860",
        "變形：化為中型鼠人混合形態、小型鼠，或恢復真實類人生物形態；除體型外數值不變，穿戴及攜帶裝備不變形。"
    ),
    ("Weretiger", "action", "Multiattack"):(
        "68e074c96c4b56fc5d6a04de9e4eac23fb4f12b1a24d4c5314795da6bba8a551",
        "多重攻擊：進行兩次抓擊或長弓攻擊，可任意搭配，其中一次可換咬擊。"
    ),
    ("Weretiger", "action", "Bite (Tiger or Hybrid Form Only)"):(
        "10c64f0fc9fe55029465fc3d690863dc5fd2d16cf507ac62fecacbd31186d7c0",
        "咬擊（虎形或混合形態）：近戰攻擊+5，觸及5呎；命中2d8+3（平均12）穿刺傷害；類人生物體質豁免DC13，失敗受詛咒，之後HP歸0改成由GM控制的虎人並有10HP；成功則24小時免疫這名虎人詛咒。"
    ),
    ("Weretiger", "action", "Scratch"):(
        "285231276f9544d52ece6426dd55b8e0a5ee8bb4763c7741d0ec79e9743749a3",
        "抓擊：近戰攻擊+5，觸及5呎；命中2d6+3（平均10）揮砍傷害。"
    ),
    ("Weretiger", "action", "Longbow (Humanoid or Hybrid Form Only)"):(
        "0def8b78cc2356977ec7778aca6ed8bc43d137b915a14fa5c8cf2cf73fb8e386",
        "長弓（人形或混合形態）：遠程攻擊+4，射程150/600呎；命中2d8+2（平均11）穿刺傷害。"
    ),
    ("Weretiger", "bonus", "Prowl (Tiger or Hybrid Form Only)"):(
        "0b9d695648ae8cfa888f209e453fc29dc3c026150a47efeefec87b3f8265ae92",
        "潛獵（虎形或混合形態）：移動至多自身速度，不引發藉機攻擊；移動結束可執行躲藏。"
    ),
    ("Weretiger", "bonus", "Shape-Shift"):(
        "55b477eb9835f72ab42e6d1da9fe8d6afaf4b705a5284137efb9b6f847545e9a",
        "變形：化為大型虎人混合形態、大型虎，或恢復真實類人生物形態；除體型外數值不變，穿戴及攜帶裝備不變形。"
    ),
    ("Aboleth", "legendary", "Lash"):(
        "f2c028018a01a0223090f641de8c5f7371378b1b22740d61f332230e41b766d5",
        "鞭打：進行一次觸手攻擊。"
    ),
    ("Aboleth", "legendary", "Psychic Drain"):(
        "718ed5ac4bc11865d88619ecfe6a13ecd88b0d00f54ae3d1c29f65b0fad7e7b5",
        "心靈汲取：若有至少一名生物被自身魅惑或擒抱，使用吞噬記憶並回復1d10（平均5）HP。"
    ),
    ("Kraken", "legendary", "Storm Bolt"):(
        "b9c0752299b1f62985dde15ce2fd126257f93af5490f5d908e2f8c6e2c9c1eac",
        "風暴彈：使用閃電打擊。"
    ),
    ("Kraken", "legendary", "Toxic Ink"):(
        "9070b88a459d23a23f04f5e5b5e2f654f281cd54619e2910f122ba29f9120c7a",
        "毒墨：自身在水下時，15呎光環內每名生物體質豁免DC23；失敗目盲及中毒至克拉肯下回合結束。克拉肯隨後移動至多自身速度；無論豁免結果，此能力至自己下回合開始前不可再用。"
    ),
    ("Lich", "legendary", "Deathly Teleport"):(
        "5c48110035939356594cd8e924438b8deb53c35e15c36ca0899852ae8de2e679",
        "死亡傳送：傳送至多60呎至可見且無生物占據空間，離開空間10呎內每名生物受2d10（平均11）暗蝕傷害。"
    ),
    ("Lich", "legendary", "Disrupt Life"):(
        "650a6445a4cfb2c75bad82b0ce4d826c1ee08bbe7c1312335d30c6fab5778fd6",
        "擾亂生命：自身20呎光環內每名不死生物以外的生物體質豁免DC20；失敗9d6（平均31）暗蝕傷害，成功半傷；無論豁免結果，自身下回合開始前不可再用。"
    ),
    ("Lich", "spellcasting", "Frightening Gaze"):(
        "08af0e80ab3b176e95da4e0efb6303dfaf663cd06c68e4ea488037fbdb63f1fe",
        "恐懼凝視：傳奇動作，沿用智力施法施展 Fear；自身下回合開始前不可再用。"
    ),
    ("Mummy Lord", "legendary", "Glare"):(
        "9fd32b01afdd9963ac7cc2d92d282c3a479142bf3abf514090840c0bdaaa6128",
        "凝視：使用驚駭凝視；自身下回合開始前不可再用。"
    ),
    ("Mummy Lord", "legendary", "Necrotic Strike"):(
        "17b2154c9d31105eca15ed81e32a1198f90b2428fa9b020d55b2a74663c1665c",
        "暗蝕打擊：進行一次腐朽之拳或引導負能量攻擊。"
    ),
    ("Mummy Lord", "spellcasting", "Dread Command"):(
        "38e32400cd6a9f485084c797c6dadf3c20334b39525d5ae85bd8fc2400d61709",
        "恐怖命令：傳奇動作，沿用感知施法施展 Command（2環版）；自身下回合開始前不可再用。"
    ),
    ("Solar", "legendary", "Blinding Gaze"):(
        "c09e890b7b7c267e41729319c7a369f4e5695479be5bb40f38e0ecdd83dd968e",
        "致盲凝視：120呎內一名可見生物體質豁免DC25；失敗目盲1分鐘；無論豁免結果，自身下回合開始前不可再用。"
    ),
    ("Solar", "legendary", "Radiant Teleport"):(
        "88aa0a30e999a8e5716a10912defaa6d628f9fb211159e4ee2b61d6c0193220e",
        "光耀傳送：傳送至多60呎至可見且無生物占據空間；抵達後以自身為中心的10呎光環每名生物敏捷豁免DC25；失敗2d10（平均11）光耀傷害，成功半傷。"
    ),
    ("Sphinx of Lore", "legendary", "Arcane Prowl"):(
        "8629255099b1bde51c9a4f4aa03e20ee0c85a6d72c1c288b8199936a815288b2",
        "奧術潛行：可傳送至多30呎至自身可見且無生物占據處，並進行一次爪擊。"
    ),
    ("Sphinx of Lore", "legendary", "Weight of Years"):(
        "b390d6b72179cc592c38076f0f2796d73e725600cb918208609f6436add01f86",
        "歲月重壓：120呎內一名可見生物體質豁免DC16；失敗力竭增加1級，具有任何力竭等級期間外觀老化3d10歲；無論豁免結果，自身下回合開始前不可再用。"
    ),
    ("Sphinx of Valor", "legendary", "Arcane Prowl"):(
        "8629255099b1bde51c9a4f4aa03e20ee0c85a6d72c1c288b8199936a815288b2",
        "奧術潛行：可傳送至多30呎至自身可見且無生物占據處，並進行一次爪擊。"
    ),
    ("Sphinx of Valor", "legendary", "Weight of Years"):(
        "b390d6b72179cc592c38076f0f2796d73e725600cb918208609f6436add01f86",
        "歲月重壓：120呎內一名可見生物體質豁免DC16；失敗力竭增加1級，具有任何力竭等級期間外觀老化3d10歲；無論豁免結果，自身下回合開始前不可再用。"
    ),
    ("Tarrasque", "legendary", "Onslaught"):(
        "261d1fd825313485c5a7f88de25434bb9f717a1acb07b538fe78e7a2b18d306e",
        "猛攻：移動至多自身速度的一半，並進行一次爪擊或尾擊。"
    ),
    ("Tarrasque", "legendary", "World-Shaking Movement"):(
        "00e18c80b3bb0e222e66ad8d9106e3caff896fc4dff1b17ca25be7b8e9b4638c",
        "震地移動：移動至多自身速度，移動結束時瞬間產生自身60呎光環震波，範圍內生物失去專注，中型或更小生物並倒地；自身下回合開始前不可再用。"
    ),
    ("Unicorn", "legendary", "Charging Horn"):(
        "8feefe35290cee8dd373f38e74fba98005854008ac1c96173ece88621dc157c7",
        "衝鋒角擊：移動至多自身速度的一半，不引發藉機攻擊，並進行一次光耀角擊。"
    ),
    ("Unicorn", "legendary", "Shimmering Shield"):(
        "fdf476a58a4cc44feae414add226f91a1bcf03bc7366f0d20fd1b05810c26521",
        "閃耀護盾：自身或60呎內一名可見生物獲3d6（平均10）臨時HP，且AC+2至獨角獸下回合結束；自身下回合開始前不可再用。"
    ),
    ("Vampire", "legendary", "Deathless Strike"):(
        "c05f77df2d0c4184206addfb4413836e7cccadb965288eeb08e539fd4b7bd7ed",
        "不死打擊：移動至多自身速度的一半，並進行一次墓穴打擊。"
    ),
    ("Vampire", "spellcasting", "Beguile"):(
        "305abf57261f7e462e9266bbbd5e2c706a553319400ec989a612495991e3ce2c",
        "迷誘：傳奇動作，以魅力（DC17）施展 Command，不需材料成分；自身下回合開始前不可再用。"
    ),
    ("Adult Black Dragon", "legendary", "Cloud of Insects"):(
        "bafe893546eb79c33c4fe7935fbbda2a7fe2025f8e630a8d78e45292f251c4f1",
        "蟲雲：120呎內一名可見生物敏捷豁免DC17；失敗4d10（平均22）毒素傷害，維持專注的豁免具劣勢至目標下回合結束；自身下回合開始前不可再用。"
    ),
    ("Adult Black Dragon", "legendary", "Frightful Presence"):(
        "4a57c7576ea1331b2f0d80d13c356bad27716aff8b93ffd15180ab7fecfa0515",
        "駭人威儀：使用施法能力施展 Fear。自身下回合開始前不可再用。"
    ),
    ("Adult Black Dragon", "legendary", "Pounce"):(
        "22434af29bd378c8882d4ea7f12a75591cc47a65fc9c84a5ac07551d906b31db",
        "猛撲：移動至多自身速度的一半，並進行一次撕裂。"
    ),
    ("Adult Blue Dragon", "legendary", "Cloaked Flight"):(
        "0a4830d219e9f7088e8f9bb178cf28f92d2c855f296fb7c71458954709c4bb6d",
        "隱蔽飛行：對自身使用施法能力施展 Invisibility，並可飛行至多飛行速度的一半；自身下回合開始前不可再用。"
    ),
    ("Adult Blue Dragon", "legendary", "Sonic Boom"):(
        "e347b65e308a0606cf574f6dbbe20446a4281daa2b66f37f5f7aadb9794d2a6f",
        "音爆：使用施法能力施展 Shatter。自身下回合開始前不可再用。"
    ),
    ("Adult Blue Dragon", "legendary", "Tail Swipe"):(
        "80c0e7c68e31d060b1de9bf87f5f2195c6ea6b0862e1204b6f9aae0a8e39de5f",
        "尾掃：進行一次撕裂。"
    ),
    ("Adult Brass Dragon", "legendary", "Blazing Light"):(
        "c954374dc2a7748214d3d98e2a5235f0515a326e210143144a165fe73e0913d0",
        "熾烈光芒：使用施法能力施展 Scorching Ray。"
    ),
    ("Adult Brass Dragon", "legendary", "Pounce"):(
        "c26392419934af15cffff85a5f8002f7367ba949b5015bdeca6e75bf8de51675",
        "猛撲：移動至多自身速度的一半，並進行一次撕裂。"
    ),
    ("Adult Brass Dragon", "legendary", "Scorching Sands"):(
        "91fb663cfddf0f4623147659e16f51758095288287a7841a784086af3c749460",
        "灼熱沙塵：120呎內一名可見生物敏捷豁免DC16；失敗6d8（平均27）火焰傷害，速度減半至目標下回合結束；自身下回合開始前不可再用。"
    ),
    ("Adult Bronze Dragon", "legendary", "Guiding Light"):(
        "07eaeedf2c1829e62b33a56b93486ff000350398b7f799c8a85328393a0006c0",
        "引導光芒：使用施法能力施展 Guiding Bolt（2環版）。"
    ),
    ("Adult Bronze Dragon", "legendary", "Pounce"):(
        "c26392419934af15cffff85a5f8002f7367ba949b5015bdeca6e75bf8de51675",
        "猛撲：移動至多自身速度的一半，並進行一次撕裂。"
    ),
    ("Adult Bronze Dragon", "legendary", "Thunderclap"):(
        "fb92560df8ef7e31bbb5cff7345b43c14436e0ec2ebc27eda5f981bd6357bb61",
        "雷鳴爆發：選90呎內一個可見點，以該點為中心半徑20呎球形區域每名生物體質豁免DC17；失敗3d6（平均10）雷鳴傷害，並耳聾至目標下回合結束。"
    ),
    ("Adult Copper Dragon", "legendary", "Giggling Magic"):(
        "563cdc8421e259d7ab5621a649cbf4e83989c079d02c61079e17001f8770a997",
        "嬉笑魔法：90呎內一名可見生物魅力豁免DC17；失敗7d6（平均24）心靈傷害。至目標下回合結束前，每次屬性檢定或攻擊檢定擲1d6，從D20檢定扣去結果；自身下回合開始前不可再用。"
    ),
    ("Adult Copper Dragon", "legendary", "Mind Jolt"):(
        "ac367ba9936c3418b068e9b8e82dcc35007d93ec175bc45c015c0bacc967ec85",
        "心靈震擊：使用施法能力施展 Mind Spike（4環版）。自身下回合開始前不可再用。"
    ),
    ("Adult Copper Dragon", "legendary", "Pounce"):(
        "c26392419934af15cffff85a5f8002f7367ba949b5015bdeca6e75bf8de51675",
        "猛撲：移動至多自身速度的一半，並進行一次撕裂。"
    ),
    ("Adult Gold Dragon", "legendary", "Banish"):(
        "bbe98b4978290b567bd2f99f8036728fd315e0553ecd86dbb418a0dc685bc4e1",
        "放逐：120呎內一名可見生物魅力豁免DC21；失敗3d6（平均10）力場傷害，並失能及傳送到無害半位面至龍下回合開始，屆時回到龍120呎內由龍選定的無生物占據空間；自身下回合開始前不可再用。"
    ),
    ("Adult Gold Dragon", "legendary", "Guiding Light"):(
        "07eaeedf2c1829e62b33a56b93486ff000350398b7f799c8a85328393a0006c0",
        "引導光芒：使用施法能力施展 Guiding Bolt（2環版）。"
    ),
    ("Adult Gold Dragon", "legendary", "Pounce"):(
        "c26392419934af15cffff85a5f8002f7367ba949b5015bdeca6e75bf8de51675",
        "猛撲：移動至多自身速度的一半，並進行一次撕裂。"
    ),
    ("Adult Green Dragon", "legendary", "Mind Invasion"):(
        "f7b85a878b57d8980a447020eaed936be32316a5acca5ea8b191bcb97e5de21d",
        "心靈入侵：使用施法能力施展 Mind Spike（3環版）。"
    ),
    ("Adult Green Dragon", "legendary", "Noxious Miasma"):(
        "8ae6a51de057c452546ee95c84974617109dbf715e4b732a49a809aba591c476",
        "有毒瘴氣：選90呎內一個可見點，以該點為中心半徑20呎球形區域每名生物體質豁免DC17；失敗2d6（平均7）毒素傷害，並AC−2至目標下回合結束；自身下回合開始前不可再用。"
    ),
    ("Adult Green Dragon", "legendary", "Pounce"):(
        "c26392419934af15cffff85a5f8002f7367ba949b5015bdeca6e75bf8de51675",
        "猛撲：移動至多自身速度的一半，並進行一次撕裂。"
    ),
    ("Adult Red Dragon", "legendary", "Commanding Presence"):(
        "5f2b47895358528535dd5ec9043c468e6f076ea3330c260ecb0c5d7d497e7c7a",
        "威令：使用施法能力施展 Command（2環版）。自身下回合開始前不可再用。"
    ),
    ("Adult Red Dragon", "legendary", "Fiery Rays"):(
        "3e75be6944fbf2b84bdfce20575b64cdf1ca149f17f7f85657dfd8f71493e593",
        "火焰射線：使用施法能力施展 Scorching Ray。自身下回合開始前不可再用。"
    ),
    ("Adult Red Dragon", "legendary", "Pounce"):(
        "c26392419934af15cffff85a5f8002f7367ba949b5015bdeca6e75bf8de51675",
        "猛撲：移動至多自身速度的一半，並進行一次撕裂。"
    ),
    ("Adult Silver Dragon", "legendary", "Chill"):(
        "490490fb60acc6d02f9d1d20bb968226bb38610da9d4f93350006925db4efafa",
        "寒意：使用施法能力施展 Hold Monster。自身下回合開始前不可再用。"
    ),
    ("Adult Silver Dragon", "legendary", "Cold Gale"):(
        "b28f246deb6c33c3c65849e1faecd2838c42cce40caf3c99551f5c9863d2b0ba",
        "寒冷烈風：長60呎、寬10呎直線範圍每名生物敏捷豁免DC19；失敗4d6（平均14）寒冷傷害並直線推離至多30呎，成功僅半傷；自身下回合開始前不可再用。"
    ),
    ("Adult Silver Dragon", "legendary", "Pounce"):(
        "c26392419934af15cffff85a5f8002f7367ba949b5015bdeca6e75bf8de51675",
        "猛撲：移動至多自身速度的一半，並進行一次撕裂。"
    ),
    ("Adult White Dragon", "legendary", "Freezing Burst"):(
        "7e8e0c9752b785bbcbcd35890eee9bd07bcee5e2146ff86ea4e95d28cdc06cff",
        "冰霜爆發：選120呎內一個可見點，以該點為中心半徑30呎球形區域每名生物體質豁免DC14；失敗2d6（平均7）寒冷傷害，並速度降至0至目標下回合結束；自身下回合開始前不可再用。"
    ),
    ("Adult White Dragon", "legendary", "Pounce"):(
        "c26392419934af15cffff85a5f8002f7367ba949b5015bdeca6e75bf8de51675",
        "猛撲：移動至多自身速度的一半，並進行一次撕裂。"
    ),
    ("Adult White Dragon", "spellcasting", "Frightful Presence"):(
        "300d47529f41995a7bf7b936662f43ef5680fa977cb52a750ee1d0219fc98d46",
        "駭人威儀：傳奇動作，以魅力（DC14）施展 Fear，不需材料成分；自身下回合開始前不可再用。"
    ),
    ("Ancient Black Dragon", "legendary", "Cloud of Insects"):(
        "a72511bf162b0a02d3d5dfe82da1a6ac2419ba5440e5194d7c0c34aa4e0344a4",
        "蟲雲：120呎內一名可見生物敏捷豁免DC21；失敗6d10（平均33）毒素傷害，維持專注的豁免具劣勢至目標下回合結束；自身下回合開始前不可再用。"
    ),
    ("Ancient Black Dragon", "legendary", "Frightful Presence"):(
        "4a57c7576ea1331b2f0d80d13c356bad27716aff8b93ffd15180ab7fecfa0515",
        "駭人威儀：使用施法能力施展 Fear。自身下回合開始前不可再用。"
    ),
    ("Ancient Black Dragon", "legendary", "Pounce"):(
        "c26392419934af15cffff85a5f8002f7367ba949b5015bdeca6e75bf8de51675",
        "猛撲：移動至多自身速度的一半，並進行一次撕裂。"
    ),
    ("Ancient Blue Dragon", "legendary", "Cloaked Flight"):(
        "0a4830d219e9f7088e8f9bb178cf28f92d2c855f296fb7c71458954709c4bb6d",
        "隱蔽飛行：對自身使用施法能力施展 Invisibility，並可飛行至多飛行速度的一半；自身下回合開始前不可再用。"
    ),
    ("Ancient Blue Dragon", "legendary", "Sonic Boom"):(
        "4236529fa20b54159580a8689a6ba5b7e0f855041d9ff78b0767f0076705fcfa",
        "音爆：使用施法能力施展 Shatter（3環版）。自身下回合開始前不可再用。"
    ),
    ("Ancient Blue Dragon", "legendary", "Tail Swipe"):(
        "80c0e7c68e31d060b1de9bf87f5f2195c6ea6b0862e1204b6f9aae0a8e39de5f",
        "尾掃：進行一次撕裂。"
    ),
    ("Ancient Brass Dragon", "legendary", "Blazing Light"):(
        "826878e4aae380685af612f1851527aa1802c534e5caa693f397720652170da1",
        "熾烈光芒：使用施法能力施展 Scorching Ray（3環版）。"
    ),
    ("Ancient Brass Dragon", "legendary", "Pounce"):(
        "c26392419934af15cffff85a5f8002f7367ba949b5015bdeca6e75bf8de51675",
        "猛撲：移動至多自身速度的一半，並進行一次撕裂。"
    ),
    ("Ancient Brass Dragon", "legendary", "Scorching Sands"):(
        "997a42ca961359850a4248858ff4857ffd48d868443f6482587587a326f66491",
        "灼熱沙塵：120呎內一名可見生物敏捷豁免DC20；失敗8d8（平均36）火焰傷害，速度減半至目標下回合結束；自身下回合開始前不可再用。"
    ),
    ("Ancient Bronze Dragon", "legendary", "Guiding Light"):(
        "07eaeedf2c1829e62b33a56b93486ff000350398b7f799c8a85328393a0006c0",
        "引導光芒：使用施法能力施展 Guiding Bolt（2環版）。"
    ),
    ("Ancient Bronze Dragon", "legendary", "Pounce"):(
        "c26392419934af15cffff85a5f8002f7367ba949b5015bdeca6e75bf8de51675",
        "猛撲：移動至多自身速度的一半，並進行一次撕裂。"
    ),
    ("Ancient Bronze Dragon", "legendary", "Thunderclap"):(
        "edc1f9eac5ead346a9096020626f876fad80d3a32f9ea8fd6ea5b64ff7367ad8",
        "雷鳴爆發：選120呎內一個可見點，以該點為中心半徑20呎球形區域每名生物體質豁免DC22；失敗3d8（平均13）雷鳴傷害，並耳聾至目標下回合結束。"
    ),
    ("Ancient Copper Dragon", "legendary", "Giggling Magic"):(
        "ff514e597f1a2628a4f3466b0c714a168ab20fcc639e316295034868a5cf15b6",
        "嬉笑魔法：120呎內一名可見生物魅力豁免DC21；失敗9d6（平均31）心靈傷害。至目標下回合結束前，每次屬性檢定或攻擊檢定擲1d8，從D20檢定扣去結果；自身下回合開始前不可再用。"
    ),
    ("Ancient Copper Dragon", "legendary", "Mind Jolt"):(
        "03dc70be5c67133b937800c476862c3525c0fdfd5c2aaadc534c7ffe2b5cf24a",
        "心靈震擊：使用施法能力施展 Mind Spike（5環版）。自身下回合開始前不可再用。"
    ),
    ("Ancient Copper Dragon", "legendary", "Pounce"):(
        "c26392419934af15cffff85a5f8002f7367ba949b5015bdeca6e75bf8de51675",
        "猛撲：移動至多自身速度的一半，並進行一次撕裂。"
    ),
    ("Ancient Gold Dragon", "legendary", "Banish"):(
        "cd0998d9c02e6e77530ef821a555b235876b05e763331766206417ab70693e1f",
        "放逐：120呎內一名可見生物魅力豁免DC24；失敗7d6（平均24）力場傷害，並失能及傳送到無害半位面至龍下回合開始，屆時回到龍120呎內由龍選定的無生物占據空間；自身下回合開始前不可再用。"
    ),
    ("Ancient Gold Dragon", "legendary", "Guiding Light"):(
        "033f0641e6d3249502e5f14f4be50d1af7d587015f88dbce334b6a8ffe1172c3",
        "引導光芒：使用施法能力施展 Guiding Bolt（4環版）。"
    ),
    ("Ancient Gold Dragon", "legendary", "Pounce"):(
        "c26392419934af15cffff85a5f8002f7367ba949b5015bdeca6e75bf8de51675",
        "猛撲：移動至多自身速度的一半，並進行一次撕裂。"
    ),
    ("Ancient Green Dragon", "legendary", "Mind Invasion"):(
        "9fb669b37873a67fd103079095f8e6674d650aa18d09b43e4604a86e88084a12",
        "心靈入侵：使用施法能力施展 Mind Spike（5環版）。"
    ),
    ("Ancient Green Dragon", "legendary", "Noxious Miasma"):(
        "b855a71a03022701b3cb4f45cf39f614dd3cb50e20357dcafd9fa18bb8551ee8",
        "有毒瘴氣：選90呎內一個可見點，以該點為中心半徑30呎球形區域每名生物體質豁免DC21；失敗5d6（平均17）毒素傷害，並AC−2至目標下回合結束；自身下回合開始前不可再用。"
    ),
    ("Ancient Green Dragon", "legendary", "Pounce"):(
        "c26392419934af15cffff85a5f8002f7367ba949b5015bdeca6e75bf8de51675",
        "猛撲：移動至多自身速度的一半，並進行一次撕裂。"
    ),
    ("Ancient Red Dragon", "legendary", "Commanding Presence"):(
        "5f2b47895358528535dd5ec9043c468e6f076ea3330c260ecb0c5d7d497e7c7a",
        "威令：使用施法能力施展 Command（2環版）。自身下回合開始前不可再用。"
    ),
    ("Ancient Red Dragon", "legendary", "Fiery Rays"):(
        "abea903b16bb8856fa1642f71270aa28ed6e26f2bae6838da77142a917c251f1",
        "火焰射線：使用施法能力施展 Scorching Ray（3環版）。自身下回合開始前不可再用。"
    ),
    ("Ancient Red Dragon", "legendary", "Pounce"):(
        "c26392419934af15cffff85a5f8002f7367ba949b5015bdeca6e75bf8de51675",
        "猛撲：移動至多自身速度的一半，並進行一次撕裂。"
    ),
    ("Ancient Silver Dragon", "legendary", "Chill"):(
        "490490fb60acc6d02f9d1d20bb968226bb38610da9d4f93350006925db4efafa",
        "寒意：使用施法能力施展 Hold Monster。自身下回合開始前不可再用。"
    ),
    ("Ancient Silver Dragon", "legendary", "Cold Gale"):(
        "7c78f205034fc9c91294c062e31a2eb9b2ad924e3dfc3d11c2586a35e624dfb1",
        "寒冷烈風：長60呎、寬10呎直線範圍每名生物敏捷豁免DC23；失敗4d6（平均14）寒冷傷害並直線推離至多30呎，成功僅半傷；自身下回合開始前不可再用。"
    ),
    ("Ancient Silver Dragon", "legendary", "Pounce"):(
        "c26392419934af15cffff85a5f8002f7367ba949b5015bdeca6e75bf8de51675",
        "猛撲：移動至多自身速度的一半，並進行一次撕裂。"
    ),
    ("Ancient White Dragon", "legendary", "Freezing Burst"):(
        "bd13a4803a5c1bae7a28ad31ed613b71ca22386bbaaf81ba7f14c374f6ded377",
        "冰霜爆發：選120呎內一個可見點，以該點為中心半徑30呎球形區域每名生物體質豁免DC20；失敗4d6（平均14）寒冷傷害，並速度降至0至目標下回合結束；自身下回合開始前不可再用。"
    ),
    ("Ancient White Dragon", "legendary", "Pounce"):(
        "c26392419934af15cffff85a5f8002f7367ba949b5015bdeca6e75bf8de51675",
        "猛撲：移動至多自身速度的一半，並進行一次撕裂。"
    ),
    ("Ancient White Dragon", "spellcasting", "Frightful Presence"):(
        "3bef47ea3d921fca41cc99cea49f02f579dfe03874de44366c43ab281dff2615",
        "駭人威儀：傳奇動作，以魅力（DC18）施展 Fear，不需材料成分；自身下回合開始前不可再用。"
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


def project_monster_spell_labels(data, spells, links):
    """Localize only reviewed spellcasting-note names using the native XPHB identity contract."""
    import re
    from urllib.parse import unquote

    rows = spells["spell"]
    refs = list(links["entries"].values())
    assert len(rows) == len(refs) == 391
    canonical = {}
    for ref in refs:
        name, zh = ref["name"], ref["nameZh"]
        assert ref["source"] == "XPHB" and ref["edition"] == "2024"
        assert name not in canonical and isinstance(zh, str) and zh.strip(), name
        assert unquote(ref["hash"]) == name.lower() + "_xphb", name
        matches = [s for s in rows if (s["source"], s["name"]) == ("XPHB", name)]
        assert len(matches) == 1 and matches[0]["nameZh"] == zh, name
        canonical[name] = zh

    # Longest exact English whole spell name; not substring replacement. Chinese
    # Unicode adjacent text is permitted, Latin identifier substrings are not.
    ordered_names = sorted(canonical, key=lambda name: (-len(name), name))
    spell_name = re.compile(r"(?<![A-Za-z])(?:" + "|".join(map(re.escape, ordered_names)) + r")(?![A-Za-z])")
    tag_pattern = re.compile(r"\{@spell ([^|}]+)(?:\|([^|}]+))?(?:\|[^}]*)?\}")
    total = changed = references = bilingual = 0
    used = set()
    for (name, kind, ability), (pin, summary) in NOTES.items():
        if kind != "spellcasting":
            continue
        total += 1
        monsters = [m for m in data["monster"] if (m["source"], m["name"]) == ("XMM", name)]
        assert len(monsters) == 1 and monsters[0].get("srd52") is True, name
        matches = [x for x in monsters[0]["spellcasting"] if x["name"] == ability]
        assert len(matches) == 1, (name, ability)
        record = matches[0]
        entries = record["headerEntries"]
        # Only the source-pinned appended note is eligible. The original spell
        # tags, targeting exceptions, usage limits and other fields stay untouched.
        original = {**record, "headerEntries": entries[:-1]}
        assert digest(original) == pin, (name, ability, "native spellcasting source changed")
        tags = tag_pattern.findall(json.dumps(original, ensure_ascii=False))
        assert tags and all(source == "XPHB" and spell in canonical for spell, source in tags), (name, ability)
        permitted = {spell for spell, _ in tags}
        old_note = PREFIX + summary
        def localized(match):
            nonlocal references, bilingual
            spell = match.group()
            assert spell in permitted, (name, ability, spell, "summary name lacks exact native XPHB reference")
            zh = canonical[spell]
            i, j = match.span()
            # Retain already-canonical explicit bilingual labels exactly. Never
            # duplicate an existing translation or relabel a near substring.
            if i > 0 and old_note[i-1] == "（" and old_note[j:j+1] == "）":
                assert old_note[:i-1].endswith(zh), (name, ability, spell, "bilingual label drift")
                bilingual += 1
                return spell
            references += 1
            used.add(spell)
            return zh
        new_note = spell_name.sub(localized, old_note)
        changed += new_note != old_note
        assert entries[-1] in (old_note, new_note), (name, ability, "unexpected note")
        entries[-1] = new_note
    assert (total, changed, references, len(used), bilingual) == (86, 79, 367, 115, 10)
    return data

