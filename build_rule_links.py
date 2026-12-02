from pathlib import Path
import json, urllib.parse, urllib.request, re, subprocess, hashlib
ROOT=Path(__file__).resolve().parent
PIN="59e39dfbedd660ddaa044eed05972fe52c1b1f0c"
CREATOR="42f56d5e2adcf13fd8f60f58e09a5181c58b1fc4"
ALIASES={"Antipathy/Sympathy":"AntipathySympathy","Jallarzi's Storm of Radiance":"Jailarzi's Storm of Radiance","Lightning Arrow":"Lightning Arrows","Meld into Stone":"Meld Into Stone","Shining Smite":"Branding Smite"}
def encode(name):return urllib.parse.quote(name.lower(),safe="!'()*~-._")+"_xphb"
def norm(name):return re.sub(r"[^a-z0-9]","",name.lower())
def create(spells):
    # Build using the existing, verified creator identity map, not a second rules database.
    # Pinned public canonical source verified byte-for-byte against the creator's deployed asset.
    # Cache only locally; the release contains only SRD identity metadata.
    cache=ROOT/"private-data"/("creator-spell-identities-"+CREATOR+".js")
    digest="a2443e3fa19f7ba5beb23ac390e360b8b23888324bff3cfbb69c075ebba6fd81"
    if not cache.exists():
        url="https://raw.githubusercontent.com/linheng1230/TRPG_playercheet/"+CREATOR+"/assets/data/spells-phb-2024.js"
        with urllib.request.urlopen(url,timeout=20) as res: raw=res.read()
        assert hashlib.sha256(raw).hexdigest()==digest
        cache.parent.mkdir(exist_ok=True)
        cache.write_bytes(raw)
    raw=cache.read_bytes()
    assert hashlib.sha256(raw).hexdigest()==digest
    rows=json.JSONDecoder().raw_decode(raw.decode("utf-8-sig").split("globalThis.SPELLS_2024_TUPLES=",1)[1].lstrip())[0]
    identities={norm(x[2]):x[0] for x in rows}
    assert len(rows)==len(identities)==391
    for native,creator in ALIASES.items():
        identities[norm(native)]=identities[norm(creator)]
    src=json.loads(subprocess.check_output(["git","show",PIN+":data/spells/spells-xphb.json"],cwd=ROOT/"upstream-local"))["spell"]
    native={norm(x["name"] if x["srd52"] is True else x["srd52"]):x["name"] for x in src if x.get("srd52")}
    result={}
    for sp in spells:
        assert sp.get("srd52") is True
        name=sp["name"]
        original=native[norm(name)]
        key=identities[norm(original)]
        assert re.fullmatch(r"[a-z0-9][a-z0-9-]{0,99}",key) and key not in result
        result[key]={"hash":encode(name),"name":name,"nameZh":sp["nameZh"],"edition":"2024","source":"SRD52"}
    assert len(result)==339
    return {"contractVersion":1,"creatorRevision":CREATOR,"edition":"2024","kind":"spell","entries":result}
def create_private():
    # Consume only the already validated private identity map, retaining XPHB identity.
    bridge=json.loads((ROOT/"private-data/creator-spell-bridge.json").read_text(encoding="utf8"))
    assert bridge["creatorSha"]==CREATOR and bridge["liveMatch"] and bridge["mapped"]==391
    out=ROOT/"private-data/native-candidates/5R_2024"
    native=json.loads((out/"data/spells/spells-xphb.json").read_text(encoding="utf8"))["spell"]
    records={x["name"]:x for x in native}
    entries={}
    for x in bridge["identities"]:
        name=x["name"]
        key=x["creatorId"]
        assert re.fullmatch(r"[a-z0-9][a-z0-9-]{0,99}",key) and key not in entries
        assert records[name]["source"]=="XPHB"
        entries[key]={"hash":encode(name),"name":name,"nameZh":records[name]["nameZh"],"edition":"2024","source":"XPHB (私人本機)"}
    assert len(entries)==len(records)==391
    return out,{"contractVersion":1,"creatorRevision":CREATOR,"edition":"2024","kind":"spell","entries":entries}

def write_page(out, mapping):
    out=Path(out)
    (out/"rule-links.json").write_text(json.dumps(mapping,ensure_ascii=False,separators=(",",":")),encoding="utf8",newline="\n")
    (out/"rules-link.html").write_text((ROOT/"rules-link.html").read_text(encoding="utf8"),encoding="utf8",newline="\n")
    (out/"js/rules-link.js").write_text((ROOT/"rules-link.js").read_text(encoding="utf8"),encoding="utf8",newline="\n")
if __name__=="__main__":
    sp=json.loads((ROOT/"upstream-local/data/spells/spells-xphb.json").read_text(encoding="utf8"))["spell"]
    m=create(sp)
    print("Public verified identity mappings",len(m["entries"]))
