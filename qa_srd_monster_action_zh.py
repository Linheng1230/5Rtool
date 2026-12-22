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
    assert action["entries"][-1]==PREFIX+summary
    if original_action["entries"][-1]!=PREFIX+summary:
        action["entries"].pop()
assert len(NOTES)==20
assert len({name for name,_,_ in NOTES})==10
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
print(f"PASS: {len(NOTES)} abilities, {len(original['monster'])} exact source identities; English rule data preserved, legacy isolation, idempotency, stale-source refusal.")
