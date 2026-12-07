"""Copies products.json and config.json into index.html as a fallback.
Needed only so index.html also works when opened by double-click (without a server).
Run from the site folder:  python tools/embed.py
"""
import json, re, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
html = (root / "index.html").read_text(encoding="utf-8")
for key, name in (("products", "products.json"), ("config", "config.json")):
    data = json.dumps(json.loads((root / name).read_text(encoding="utf-8")), ensure_ascii=False)
    data = data.replace("</", "<" + "\\" + "/")
    html = re.sub(r'(<script type="application/json" id="fallback-%s">).*?(</script>)' % key,
                  lambda m: m.group(1) + data + m.group(2), html, flags=re.S)
(root / "index.html").write_text(html, encoding="utf-8")
print("Готово: данные встроены в index.html")
