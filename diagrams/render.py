"""Render diagrams/src/*.mmd to diagrams/*.png in the sketchy style.

Usage:
    pip install playwright && playwright install chromium
    python diagrams/render.py [plik.mmd ...]

Mermaid and the font are loaded from jsDelivr. Mermaid's hand-drawn
roughness is fixed in the library, so it is raised at load time.
"""
import json
import pathlib
import sys

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent
MERMAID_URL = "https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.min.js"
FONT_URL = "https://cdn.jsdelivr.net/npm/@fontsource/patrick-hand/index.css"
ROUGHNESS = "1.5"
BOWING = "2"

PAGE = """<!DOCTYPE html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="%(font)s">
<style>body{margin:0;background:#fffdf7}#d{padding:24px;display:inline-block}</style>
</head><body><div id="d"></div><script>
(async () => {
  const src = await (await fetch("%(mermaid)s")).text();
  const patched = src.replace(/roughness:\\s*0?\\.7\\b/g, "roughness:%(r)s,bowing:%(b)s");
  const url = URL.createObjectURL(new Blob([patched], {type: "text/javascript"}));
  await new Promise((ok) => {
    const s = document.createElement("script");
    s.src = url;
    s.onload = ok;
    document.head.appendChild(s);
  });
  await document.fonts.load('22px "Patrick Hand"');
  mermaid.initialize({startOnLoad: false, flowchart: {useMaxWidth: false}});
  const {svg} = await mermaid.render("g", %(diagram)s);
  document.getElementById("d").innerHTML = svg;
  const el = document.querySelector("#d svg"), vb = el.viewBox.baseVal;
  el.setAttribute("width", vb.width);
  el.setAttribute("height", vb.height);
  el.style.maxWidth = "none";
  document.body.dataset.ok = "1";
})();
</script></body></html>"""


def main(files):
    files = [pathlib.Path(f) for f in files] or sorted((ROOT / "src").glob("*.mmd"))
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for src in files:
            page = browser.new_page(device_scale_factor=2)
            html = PAGE % {
                "font": FONT_URL, "mermaid": MERMAID_URL, "r": ROUGHNESS, "b": BOWING,
                "diagram": json.dumps(src.read_text(encoding="utf-8")),
            }
            page.set_content(html)
            page.wait_for_selector("body[data-ok]", timeout=60000)
            out = ROOT / f"{src.stem}.png"
            page.locator("#d svg").screenshot(path=str(out))
            print(f"{src.name} -> {out.relative_to(ROOT.parent)}")
            page.close()
        browser.close()


if __name__ == "__main__":
    main(sys.argv[1:])
