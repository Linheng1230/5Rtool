from pathlib import Path
import argparse,hashlib,json,re,shutil
p=argparse.ArgumentParser()
p.add_argument('--source',required=True,type=Path);p.add_argument('--output',required=True,type=Path);p.add_argument('--core',required=True,type=Path)
a=p.parse_args()
sha=lambda b:hashlib.sha256(b).hexdigest()
native_pin='71fc2b41d9077ebb611b362b4dbce268d332dd432b83a08e268551e3efce6a40'
core_pin='1862bae39bf6da9d7c4a32579b7304e0e868eb75e5f506623b59823064883cf2'
assert not a.output.exists()
source_manifest=json.loads((a.source/'release-manifest.json').read_text(encoding='utf8'))
actual={f.relative_to(a.source).as_posix() for f in a.source.rglob('*') if f.is_file()}
assert actual==set(source_manifest)|{'release-manifest.json'}
for k,h in source_manifest.items():assert sha((a.source/k).read_bytes())==h,k
core=a.core.read_bytes();assert sha(core)==core_pin
raw=(a.source/'js/render-dice.js').read_bytes();assert sha(raw)==native_pin
shutil.copytree(a.source,a.output)
def write(k,s):(a.output/k).write_bytes(s if isinstance(s,bytes) else s.encode('utf8'))
write('js/shared-dice-core.js',core)
s=raw.decode('utf-8-sig').replace('\r\n','\n')
start=s.index('Renderer.dice.util = class {')
end=s.index('if (!globalThis.IS_VTT && typeof window !== "undefined")',start)
bridge='''// Native UI uses the pinned shared AST and evaluator; original parser removed from this file.
globalThis.SharedDiceCore.installNative(Renderer,{Parser,SortUtil,JqueryUtil,RollerUtil});
Renderer.dice.sharedCoreArtifactSha256="'''+core_pin+'";\n\n'
write('js/render-dice.js',s[:start]+bridge+s[end:])
pages=[]
for f in sorted(a.output.rglob('*.html')):
 t=f.read_text(encoding='utf-8-sig')
 pattern=r'(<script\b[^>]*\bsrc="js/render-dice\.js"[^>]*>)'
 if not re.search(pattern,t):continue
 assert len(re.findall(pattern,t))==1,f
 t=re.sub(pattern,r'<script defer src="js/shared-dice-core.js?v='+core_pin[:12]+r'"></script>\n\1',t,count=1)
 t=t.replace('src="js/render-dice.js"','src="js/render-dice.js?v='+core_pin[:12]+'"')
 write(f.relative_to(a.output).as_posix(),t);pages.append(f.relative_to(a.output).as_posix())
assert len(pages)>=45
info=json.loads((a.output/'release-info.json').read_text(encoding='utf8'))
info['sharedDice']={'upstreamSha256':native_pin,'artifactSha256':core_pin,'nativeEntryPages':len(pages),'source':'creator shared dice core; versioned identical bytes'}
write('release-info.json',json.dumps(info,indent=2)+'\n')
manifest={f.relative_to(a.output).as_posix():sha(f.read_bytes()) for f in a.output.rglob('*') if f.is_file() and f.name!='release-manifest.json'}
write('release-manifest.json',json.dumps(manifest,indent=2)+'\n')
changed={k for k,v in manifest.items() if source_manifest.get(k)!=v}
assert changed==set(pages)|{'js/shared-dice-core.js','js/render-dice.js','release-info.json'},changed
assert set(source_manifest)<=set(manifest)
assert len(manifest)+1<=20000 and max(f.stat().st_size for f in a.output.rglob('*') if f.is_file())<=25*1024**2
print(json.dumps({'files':len(manifest)+1,'pages':len(pages),'changed':len(changed),'artifactSha256':core_pin,'books':info['books'],'adventures':info['adventures']}))
