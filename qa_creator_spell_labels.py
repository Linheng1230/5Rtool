"""Test the existing release projection against fetched public snapshots (read-only)."""
import argparse, copy, json
from pathlib import Path
from sync_creator_spell_labels import project, OLD_CUBE, NEW_CUBE
p=argparse.ArgumentParser()
p.add_argument("spells",type=Path);p.add_argument("search",type=Path);p.add_argument("links",type=Path)
a=p.parse_args()
s,i,l=[json.loads(f.read_text(encoding="utf-8-sig")) for f in (a.spells,a.search,a.links)]
expected_s,expected_i,expected_l=copy.deepcopy(s),copy.deepcopy(i),copy.deepcopy(l)
out_s,out_i,out_l=project(copy.deepcopy(s),copy.deepcopy(i),copy.deepcopy(l))
def locate(d,n):return next(x for x in d["spell"] if x["source"]=="XPHB" and x["name"]==n)
t=locate(expected_s,"True Strike")
t["nameZh"]="克敵機先"; t["nameSearchAliasesZh"]=["克敵先擊"]
t=locate(expected_s,"Thunderwave")
assert OLD_CUBE in t["bodyZh"]
t["bodyZh"]=t["bodyZh"].replace(OLD_CUBE,NEW_CUBE,1)
target=next(x for x in expected_i["x"] if x["c"]==2 and x["u"]=="true%20strike_xphb")
target.update(n="克敵機先 True Strike",a="克敵先擊")
expected_l["entries"]["true-strike"]["nameZh"]="克敵機先"
assert out_s==expected_s and out_i==expected_i and out_l==expected_l
assert len(out_s["spell"])==391 and len(out_i["x"])==len(i["x"])
assert project(copy.deepcopy(out_s),copy.deepcopy(out_i),copy.deepcopy(out_l))==(out_s,out_i,out_l)
# Exact deep equality for every other row verifies legacy, identity, numbers, original rules and citations.
legacy=lambda d:[x for x in d["x"] if x["u"].endswith("_phb")]
assert legacy(i)==legacy(out_i)
assert legacy(i), "Test must cover actual 2014 records"
assert next(x for x in legacy(i) if x["u"]=="true%20strike_phb") == next(x for x in legacy(out_i) if x["u"]=="true%20strike_phb")
assert locate(out_s,"True Strike")["components"]["m"]["cost"]==1
assert locate(out_s,"Thunderwave")["range"]["distance"]["amount"]==15
print(f"PASS: {len(s['spell'])} spells, {len(i['x'])} search rows, {len(l['entries'])} rule links, {len(legacy(i))} legacy entries exact; mechanical fields, source provenance, and idempotency verified.")
