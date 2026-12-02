"""Private native 2024 display patch; native mechanics stay authoritative."""
from pathlib import Path
R=Path(__file__).resolve().parent
C=R/"private-data/native-candidates/5R_2024/js"
def patch(name,old,new):
 p=C/name;s=p.read_text(encoding="utf8")
 if new in s:return
 assert s.count(old)==1,(name,old,s.count(old))
 p.write_text(s.replace(old,new,1),encoding="utf8",newline="\n")
patch("render.js","static getNameTr (ent, opts) {",'''static getFoundryReferenceHtml (ent) {
		if (typeof ent.foundryReferenceZh !== "string" || !ent.foundryReferenceZh.trim()) return "";
		const esc = text => text.replace(/[&<>"']/g, ch => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[ch]));
		return '<details class="five-r-foundry-reference ve-mt-2"><summary>既有繁中譯文（參考・待校訂）</summary><div class="ve-small">沿用 Foundry 翻譯資料；數值及前置條件以原生規則與官方勘誤為準。</div><div style="white-space:pre-wrap;line-height:1.7">'+esc(ent.foundryReferenceZh)+'</div></details>';
	}
	static getNameTr (ent, opts) {''')
patch("render-items.js","let renderedText = Renderer.item.getRenderedEntries(ent);","let renderedText = Renderer.utils.getFoundryReferenceHtml(ent) + Renderer.item.getRenderedEntries(ent);")
patch("render-feats.js",'return stack.join("");','return Renderer.utils.getFoundryReferenceHtml(ent) + stack.join("");')
patch("render.js",'${opts.htmlControlRhs || ""}', '''${opts.htmlControlRhs || ""}${ent.foundryLabelSource ? '<span class="ve-small ve-muted ve-ml-2">參考譯名</span>' : ""}''')
patch("bestiary.js",'text: mon.name}),','text: mon.nameZh ? `${mon.nameZh} ${mon.name}` : mon.name}),')
patch("bestiary.js","\n\t\t\tmon.name,","\n\t\t\t(mon.nameZh ? `${mon.nameZh} ${mon.name}` : mon.name),")
print("Private reference panels and bilingual bestiary list enabled.")
