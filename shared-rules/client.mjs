// Read-only, version-pinned shared identity adapter. Never writes character state.
export async function loadSpellContract(base, revision, fetcher=fetch) {
  if(!/^[a-f0-9]{64}$/.test(revision)) throw Error("A pinned revision is required");
  const url=new URL("spells-2024."+revision+".json",base);
  const res=await fetcher(url,{credentials:"omit",cache:"default"});
  if(!res.ok)throw Error("Shared rules unavailable");
  const raw=await res.arrayBuffer();
  const hash=Array.from(new Uint8Array(await crypto.subtle.digest("SHA-256",raw))).map(x=>x.toString(16).padStart(2,"0")).join("");
  if(hash!==revision)throw Error("Rules revision mismatch");
  const doc=JSON.parse(new TextDecoder().decode(raw));
  if(doc.schemaVersion!==1 || doc.edition!=="2024" || doc.source!=="XPHB" || doc.records.length!==391)throw Error("Unsupported rules contract");
  const byId=new Map();
  for(const record of doc.records){
    if(!/^[a-z0-9][a-z0-9-]{0,99}$/.test(record.id)||byId.has(record.id)||record.key!=="2024:spell:XPHB:"+record.id||record.source!=="XPHB"||record.edition!=="2024"||record.kind!=="spell")throw Error("Invalid record");
    if(!Number.isInteger(record.level)||record.level<0||record.level>9)throw Error("Invalid level");
    if(record.schoolStatus==="review"?record.school!==null:!["A","C","D","E","I","N","T","V"].includes(record.school))throw Error("Invalid school");
    byId.set(record.id,Object.freeze(record));
  }
  return Object.freeze({
    revision,
    get(id,edition="2024"){return edition==="2024"?byId.get(id)??null:null;},
    projectTuple(tuple){
      const record=byId.get(tuple[0]);
      if(!record||tuple[2]!==record.creatorName||tuple[4]!==record.level||tuple[3]!==record.nameZh)throw Error("Creator tuple identity mismatch");
      if(record.schoolStatus==="review")return {status:"review",tuple:tuple.slice()};
      if(tuple[5]!==record.school)throw Error("Creator school mismatch");
      const next=tuple.slice();next[3]=record.nameZh;next[4]=record.level;next[5]=record.school;
      return {status:"matched",tuple:next};
    },
    ruleUrl(base,id,{edition="2024",full=false}={}){
      const record=edition==="2024"?byId.get(id):null;
      if(!record||(!full&&!record.publicHash))return null;
      const u=new URL("rules-link.html",base);
      if(!["https:","http:"].includes(u.protocol))throw Error("Invalid rules origin");
      u.search=new URLSearchParams({edition,kind:"spell",id}).toString();
      return u.href;
    }
  });
}
