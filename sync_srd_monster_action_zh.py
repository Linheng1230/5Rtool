"""Public 5R SRD ability quick-reference notes; no private references consulted.

Derived from System Reference Document 5.2.1 by Wizards of the Coast LLC, CC BY 4.0,
https://www.dndbeyond.com/srd
https://creativecommons.org/licenses/by/4.0/
Source pages 272, 290, 297, 299, 309, 320–321, 343, 364:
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
        entries=actions[0]["entries"]
        note=PREFIX+summary
        if entries and entries[-1]==note:
            assert digest(entries[:-1])==pin,(name,ability,"upstream prose changed")
        else:
            assert digest(entries)==pin,(name,ability,"upstream prose changed")
            entries.append(note)
    return data
