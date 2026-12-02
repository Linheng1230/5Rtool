from pathlib import Path
UP=Path(__file__).resolve().parent/"upstream-local"
def patch(rel,old,new):
 p=UP/rel;s=p.read_text(encoding="utf-8")
 if new in s:return
 assert s.count(old)==1,(rel,old,s.count(old))
 p.write_text(s.replace(old,new),encoding="utf-8",newline="\n")
# Original keyboard handler missed input-only events emitted by Chinese IMEs and paste.
patch("js/utils-ui.js",'const onInput = evt => {\n\t\t\tclearTimeout(timerTyping);','const onInput = evt => {\n\t\t\tif (evt.isComposing) return;\n\t\t\tclearTimeout(timerTyping);')
patch("js/utils-ui.js",'.vee.onn("keyup", evt => onInput(evt))','.vee.onn("keyup", evt => onInput(evt))\n\t\t\t.vee.onn("input", evt => onInput(evt))\n\t\t\t.vee.onn("compositionend", evt => onInput(evt))')
patch("js/omnisearch.js",'let typeTimer;\n\t\trdState.iptSearch','let typeTimer;\n\t\tconst queueSearch = evt => {\n\t\t\tif (evt.isComposing) return;\n\t\t\trdState.clickFirst = false;\n\t\t\tclearTimeout(typeTimer);\n\t\t\ttypeTimer = setTimeout(() => this._handleClick_pSubmit({rdState}), this._TYPE_TIMEOUT_MS);\n\t\t};\n\t\trdState.iptSearch.vee.onn("input", queueSearch).vee.onn("compositionend", queueSearch);\n\t\trdState.iptSearch')
patch("js/omnisearch.js",'if (evt.key !== "Enter") rdState.clickFirst = false;','if (evt.isComposing) return;\n\t\t\t\tif (evt.key !== "Enter") rdState.clickFirst = false;')
patch("js/omnisearch.js",'switch (evt.key) {\n\t\t\t\t\tcase "Enter":','if (evt.isComposing) return;\n\t\t\t\tswitch (evt.key) {\n\t\t\t\t\tcase "Enter":')
print("IME input and compositionend support patched at native search event owners.")
