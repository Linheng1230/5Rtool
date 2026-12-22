"""Public 5R SRD ability quick-reference notes; no private references consulted.

Derived from System Reference Document 5.2.1 by Wizards of the Coast LLC, CC BY 4.0,
https://www.dndbeyond.com/srd
https://creativecommons.org/licenses/by/4.0/
Source pages 261–262, 272, 278, 287–288, 290, 297, 299, 309, 320–321, 326–327, 342–343, 364:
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
        if entries and entries[-1]==note:
            assert source_digest(entries[:-1])==pin,(name,ability,"upstream prose changed")
        else:
            assert source_digest(entries)==pin,(name,ability,"upstream prose changed")
            entries.append(note)
    return data
