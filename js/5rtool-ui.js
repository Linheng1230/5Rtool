
globalThis.FiveRUi = {
 label(s) {
  const map = {"Cantrip":"戲法","Action":"動作","Bonus":"附贈動作","Bonus Action":"附贈動作","Reaction":"反應","Touch":"接觸","Self":"自身","Instantaneous":"瞬間","Concentration":"專注","Until dispelled":"直到解除","Unlimited":"無限","Special":"特殊","Abjuration":"防護","Conjuration":"咒法","Divination":"預言","Enchantment":"惑控","Evocation":"塑能","Illusion":"幻術","Necromancy":"死靈","Transmutation":"變化","Abj.":"防護","Conj.":"咒法","Divin.":"預言","Ench.":"惑控","Evoc.":"塑能","Illu.":"幻術","Necro.":"死靈","Trans.":"變化","Bard":"吟遊詩人","Cleric":"牧師","Druid":"德魯伊","Paladin":"聖武士","Ranger":"遊俠","Sorcerer":"術士","Warlock":"邪術師","Wizard":"法師"};
  return String(s).replace(/\b\d+(?:st|nd|rd|th)\b/g,m=>parseInt(m)+"環").replace(/\bLevel (\d+)\b/gi,"$1環")
   .replace(/\b(\d+)\s*(?:feet|foot)\b/gi,"$1 呎").replace(/\b(\d+)-foot\b/gi,"$1 呎")
   .replace(/\b(\d+)\s*(?:minutes?|Min\.)/gi,"$1 分鐘").replace(/\b(\d+)\s*(?:hours?|Hr\.)/gi,"$1 小時")
   .replace(/\b(\d+)\s*rounds?\b/gi,"$1 輪").replace(/\(rit\.\)/g,"（儀式）")
   .replace(/\bup to\b/gi,"最長").replace(/\bradius\b/gi,"半徑").replace(/\bcone\b/gi,"錐形").replace(/\bcube\b/gi,"立方體")
   .replace(/\bsphere\b/gi,"球形").replace(/\bline\b/gi,"直線")
   .replace(new RegExp(Object.keys(map).sort((a,b)=>b.length-a.length).map(k=>k.replace(/[.*+?^${}()|[\]\\]/g,"\\$&")).join("|"),"g"),m=>map[m]);
 }
};
