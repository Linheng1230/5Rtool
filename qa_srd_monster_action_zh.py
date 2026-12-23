import copy
import json
import sys
from pathlib import Path
from sync_srd_monster_action_zh import project_monsters,NOTES,PREFIX
original=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8-sig"))
candidate=project_monsters(copy.deepcopy(original))
assert project_monsters(copy.deepcopy(candidate))==candidate
restored=copy.deepcopy(candidate)
for (name,kind,ability),(_,summary) in NOTES.items():
    row=next(r for r in restored["monster"] if (r["source"],r["name"])==("XMM",name))
    assert row["srd52"] is True
    action=next(a for a in row[kind] if a["name"]==ability)
    original_row=next(r for r in original["monster"] if (r["source"],r["name"])==("XMM",name))
    original_action=next(a for a in original_row[kind] if a["name"]==ability)
    field="headerEntries" if kind=="spellcasting" else "entries"
    assert action[field][-1]==PREFIX+summary
    legacy_note=(PREFIX+summary).replace("酸蝕傷害","強酸傷害")
    if original_action[field][-1]==legacy_note and legacy_note!=PREFIX+summary:
        action[field][-1]=legacy_note
    elif original_action[field][-1]!=PREFIX+summary:
        action[field].pop()
assert len(NOTES)==819
assert len({name for name,_,_ in NOTES})==225
assert restored==original
assert len(original["monster"])==503
# Same-named 2014 entries present in fixtures would be untouched.
legacy=copy.deepcopy(original["monster"][0])
legacy.update(source="MM",name="Harpy")
mixed=copy.deepcopy(original)
mixed["monster"].append(legacy)
assert project_monsters(mixed)["monster"][-1]==legacy
# Unexpected source drift must fail before a stale summary is appended.
drift=copy.deepcopy(original)
row=next(x for x in drift["monster"] if x["name"]=="Harpy" and x["source"]=="XMM")
next(a for a in row["action"] if a["name"]=="Luring Song")["entries"][0]+=" changed"
try: project_monsters(drift)
except AssertionError: pass
else: raise AssertionError("Changed official source was accepted")
spell_drift=copy.deepcopy(original)
fanatic=next(x for x in spell_drift["monster"] if x["name"]=="Cultist Fanatic" and x["source"]=="XMM")
next(x for x in fanatic["spellcasting"] if x["name"]=="Spellcasting")["daily"]["2"].append("unverified")
try: project_monsters(spell_drift)
except AssertionError: pass
else: raise AssertionError("Changed spell list accepted")
legacy_zh=copy.deepcopy(candidate)
acid=next(x for x in legacy_zh["monster"] if x["name"]=="Ankheg" and x["source"]=="XMM")
bite=next(x for x in acid["action"] if x["name"]=="Bite")
bite["entries"][-1]=bite["entries"][-1].replace("酸蝕傷害","強酸傷害")
assert project_monsters(legacy_zh)==candidate
print(f"PASS: {len(NOTES)} abilities, {len(original['monster'])} exact source identities; English rule data preserved, legacy isolation, idempotency, stale-source refusal.")
