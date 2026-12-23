"""Minimal approved XPHB display overlay at the existing native release gate.

Creator #417 (b0cd445e7ad1810405a911634bc3179b4b26865f) tests/qa-approved-spell-names.js
sets True Strike to 克敵機先. Keep the old label as a search alias.
Thunderwave clarification uses XPHB spell and 2024 Rules Glossary Cube.
https://www.dndbeyond.com/spells/2619184-thunderwave
https://www.dndbeyond.com/sources/dnd/br-2024/rules-glossary
The original mechanical fields, source and body translation provenance stay intact.
"""
OLD_CUBE = "在以你為源點15呎立方區域內的每名生物必須進行一次體質豁免。"
NEW_CUBE = ("在以你所在位置為起點、每邊長15呎的立方體內，每名生物必須進行一次體質豁免。"
            "起點位於立方體其中一面，通常不包含你自己，除非你選擇將自己納入。")
OLD_NAME = "克敵先擊"
NEW_NAME = "克敵機先"
def project(spells, index, links):
    rows = spells["spell"]
    assert len(rows) == 391, "Review unexpected XPHB snapshot count before release"
    def spell(name):
        matches=[x for x in rows if (x["source"],x["name"])==("XPHB",name)]
        assert len(matches)==1, name
        return matches[0]
    strike=spell("True Strike")
    assert strike["nameZh"] in (OLD_NAME,NEW_NAME), "Review upstream canonical translation"
    strike["nameZh"]=NEW_NAME
    aliases=strike.get("nameSearchAliasesZh",[])
    strike["nameSearchAliasesZh"] = list(dict.fromkeys([a for a in aliases if a != NEW_NAME] + [OLD_NAME]))
    assert strike["components"]["m"]["cost"]==1
    # SRD 5.2.1 p135 / 2024 PHB p278: two Copper Pieces consumed.
    repose = spell("Gentle Repose")
    assert (repose["page"],repose["level"],repose.get("srd52"),repose.get("basicRules2024")) == (278,2,True,True)
    assert repose["components"] in (
        {"v":True,"s":True,"m":{"text":"2 Copper Pieces, which the spell consumes","consume":True}},
        {"v":True,"s":True,"m":{"text":"2 Copper Pieces, which the spell consumes","consume":True,"cost":2}},
    ), "Review Gentle Repose source before material metadata projection"
    repose["components"]["m"]["cost"]=2
    fey=spell("Conjure Fey")
    assert (fey["page"],fey["level"],fey["school"],fey.get("srd52"),fey.get("basicRules2024")) == (255,6,"C",True,True)
    assert len(fey["entries"])==2 and "melee spell attack" in fey["entries"][0] and "{@damage 3d12}" in fey["entries"][0]
    assert fey["damageInflict"]==["psychic"] and fey["conditionInflict"]==["frightened"]
    assert fey.get("spellAttack") in (None,["M"]), "Review newer Conjure Fey attack metadata"
    fey["spellAttack"]=["M"]
    smite=spell("Banishing Smite")
    assert (smite["page"],smite["level"],smite["school"]) == (245,5,"C")
    assert len(smite["entries"])==1 and "50 {@variantrule Hit Points|XPHB} or fewer" in smite["entries"][0] and "Charisma saving throw" in smite["entries"][0]
    assert smite["damageInflict"]==["force"] and smite["conditionInflict"]==["incapacitated"]
    assert smite.get("savingThrow") in (None,["charisma"]), "Review newer Banishing Smite save metadata"
    smite["savingThrow"]=["charisma"]
    assert not strike.get("spellAttack") and not strike.get("savingThrow"), "True Strike is a weapon attack, not a spell attack"
    thunder=spell("Thunderwave")
    body=thunder["bodyZh"]
    if OLD_CUBE in body:
        assert body.count(OLD_CUBE)==1
        thunder["bodyZh"]=body.replace(OLD_CUBE,NEW_CUBE,1)
    elif NEW_CUBE not in body:
        # Newer native projections may already use different approved wording.
        # Fail closed instead of overwriting an unseen translation.
        raise ValueError("Review newer Thunderwave source before applying display clarification")
    matches=[x for x in index["x"] if x["c"]==2 and x["u"]=="true%20strike_xphb" and x["s"]==index["m"]["s"]["XPHB"]]
    assert len(matches)==1
    item=matches[0]
    assert item["n"] in (OLD_NAME+" True Strike",NEW_NAME+" True Strike")
    assert item.get("a","") in ("",OLD_NAME,NEW_NAME), "Review new search aliases"
    item.update(n=NEW_NAME+" True Strike", a=OLD_NAME)
    assert len(links["entries"])==391
    entry=links["entries"]["true-strike"]
    assert (entry["name"],entry["source"],entry["edition"],entry["hash"])==("True Strike","XPHB","2024","true%20strike_xphb")
    assert entry["nameZh"] in (OLD_NAME,NEW_NAME)
    entry["nameZh"]=NEW_NAME
    return spells,index,links
