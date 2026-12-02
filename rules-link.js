// Resolve only pre-generated, edition-scoped identities; never treat query input as HTML or a URL.
(async () => {
  const status = document.getElementById("rule-link-status");
  const detail = document.getElementById("rule-link-detail");
  const link = document.getElementById("rule-link-target");
  const query = new URLSearchParams(location.search);
  const edition = query.get("edition"), kind = query.get("kind"), id = query.get("id");
  const unavailable = (message) => { status.textContent = message; detail.textContent = "請使用相符版本的合法規則來源。本站不會自動替換成另一版規則。"; };
  if (["edition","kind","id"].some(key => query.getAll(key).length !== 1) || !/^[a-z0-9][a-z0-9-]{0,99}$/.test(id || "")) {
    unavailable("規則識別不完整或格式錯誤。"); return;
  }
  try {
    const res = await fetch("rule-links.json", {cache:"no-cache"});
    if (!res.ok) throw Error("mapping unavailable");
    const map = await res.json();
    if (map.contractVersion !== 1 || edition !== map.edition || kind !== map.kind) {
      unavailable("目前此入口不支援指定的規則版本或類別。"); return;
    }
    const entry = Object.hasOwn(map.entries,id) ? map.entries[id] : null;
    if (!entry || entry.edition !== edition) { unavailable("目前的規則庫沒有這筆可用資料。"); return; }
    if (typeof entry.hash !== "string" || !/^[a-z0-9%!'()*~._-]+_(?:xphb|phb)$/.test(entry.hash)) throw Error("invalid destination");
    link.href = "spells.html#" + entry.hash;
    link.hidden = false;
    status.textContent = entry.nameZh + " " + entry.name;
    detail.textContent = "規則版本：" + edition + "｜資料來源：" + entry.source;
    location.replace(link.href);
  } catch (_) {
    unavailable("無法讀取規則對應資料。");
  }
})();
