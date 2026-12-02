"""Verify reference-only overlay and hold rules against the untouched native archive."""
from pathlib import Path
import json,hashlib
from reuse_foundry_translations import plain,label,load,ROOT,P,C
inv=load(P/"native-archive-inventory.json")
O=Path(next(x["extracted"] for x in inv if x["edition"]=="5R_2024" and not x["withImages"]))
r=load(P/"foundry-reuse-report.json")
assert r["applied"]
# Negative tests: no ambiguous identity, executable text or unresolved dynamic expansion.
assert label("Example",{"name":"測試（Other）"}) is None
assert label("Example",{"name":"<img>測試（Example）"}) is None
assert plain("<p>測試 [[lookup @name]]</p>")[1]=="dynamic-reference"
assert plain("<p>測試 @Embed[Compendium.foo]</p>")[1]=="dynamic-reference"
assert plain("<p>測試</p><section class='secret'>Foundry Note</section>")[0]=="測試"
assert plain("<p>測試 @UUID[Compendium.foo]{火焰箭}</p>")[0]=="測試 火焰箭"
assert plain("<p>測試</p><script>alert(1)</script>")[0]=="測試"
skip={"nameZh","bodyZh","bodyZhSource","foundryLabelSource","foundryReferenceZh","foundryReferenceSource","foundryActorReferences","foundryTableReference"}
def clean(x):
 if isinstance(x,dict):return {k:clean(v) for k,v in x.items() if k not in skip}
 if isinstance(x,list):return [clean(v) for v in x]
 return x
files=["items-base.json","items.json","feats.json","bestiary/bestiary-xphb.json","bestiary/bestiary-xmm.json"]
checked=0;names=0;bodies=0
for fn in files:
 a=load(O/"data"/fn);b=load(C/"data"/fn)
 for k,v in a.items():
  if not isinstance(v,list):assert v==b[k];continue
  assert len(v)==len(b[k])
  for x,y in zip(v,b[k]):
   if not isinstance(x,dict):assert x==y;continue
   assert clean(y)==clean(x),(fn,k,x.get("name"))
   checked+=1
   for field,count in (("foundryLabelSource","name"),("foundryReferenceSource","body")):
    if y.get(field):
     pack,digest=y[field].split(":")
     assert digest==r["sourceFiles"][pack]["sha256"]
     if count=="name":names+=1
     else:bodies+=1
for pack,x in r["sourceFiles"].items():
 p=Path(r["sourceRoot"])/("dnd5e."+pack+".json")
 assert hashlib.sha256(p.read_bytes()).hexdigest()==x["sha256"]
assert names==430 and bodies==316
result={"preservedNativeRecords":checked,"sourceFiles":len(r["sourceFiles"]),"newLabels":names,"referenceBodies":bodies,"negativeChecks":7,"pass":True}
(P/"qa-foundry-projection.json").write_text(json.dumps(result,indent=2),encoding="utf8")
print(result)
