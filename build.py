#!/usr/bin/env python3
"""Privacy policy & support pages for Bus Tangle, one per language. The wording lives in texts.json;
this writes index.html (English) and <lang>/index.html.

    python3 build.py
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "/bus-tangle-support/"
NAMES = [("en", "English"), ("ru", "Русский"), ("uk", "Українська"), ("kk", "Қазақша"), ("de", "Deutsch"), ("fr", "Français"),
         ("es", "Español"), ("pt-br", "Português (BR)"), ("it", "Italiano"), ("ja", "日本語"), ("ko", "한국어"), ("zh-hans", "简体中文")]

PAGE = """<!doctype html>
<html lang="{html_lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<style>
  :root {{ color-scheme: light dark; }}
  body {{
    max-width: 42rem; margin: 0 auto; padding: 2rem 1.25rem 4rem;
    font: 17px/1.6 Georgia, 'Times New Roman', serif;
    color: #1c1c1e; background: #fbfaf7;
  }}
  @media (prefers-color-scheme: dark) {{
    body {{ color: #e6e4df; background: #17181a; }}
    a {{ color: #9ec1e0; }}
  }}
  h1 {{ font-size: 1.6rem; line-height: 1.25; margin-bottom: 0.25rem; }}
  h2 {{ font-size: 1.2rem; margin-top: 2.2rem; }}
  .muted {{ opacity: 0.65; font-size: 0.95rem; }}
  ul {{ padding-left: 1.2rem; }}
  nav {{ margin-top: 2.5rem; padding-top: 1.5rem; border-top: 1px solid rgba(128,128,128,0.35);
        font-size: 0.9rem; opacity: 0.8; }}
  nav a {{ white-space: nowrap; }}
</style>
</head>
<body>

<h1>Bus Tangle</h1>
<p class="muted">{subtitle}</p>

<h2>{h_privacy}</h2>
<p><strong>Bus Tangle</strong>{intro}</p>

<p><strong>{collect}</strong></p>
<ul>
  <li>{events}</li>
  <li>{identifier}</li>
  <li>{technical}</li>
</ul>
<p>{use}</p>

<p><strong>{never}</strong></p>
<ul>
  <li>{no_ads}</li>
  <li>{no_sdk}</li>
  <li>{no_account}</li>
  <li>{storage}</li>
  <li>{offline}</li>
</ul>

<p>{purchases}</p>

<p><strong>{children_label}</strong> {children}</p>

<p>{changes}</p>

<h2>{h_support}</h2>
<p>{support}</p>

{nav}

</body>
</html>
"""


def nav(current):
    links = []
    for code, name in NAMES:
        href = BASE if code == "en" else f"{BASE}{code}/"
        links.append(f"<strong>{name}</strong>" if code == current else f'<a href="{href}">{name}</a>')
    return "<nav>" + " · ".join(links) + "</nav>"


texts = json.load(open(os.path.join(HERE, "texts.json"), encoding="utf-8"))
assert set(texts) == {code for code, _ in NAMES}
for lang, t in texts.items():
    path = os.path.join(HERE, "index.html") if lang == "en" else os.path.join(HERE, lang, "index.html")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(PAGE.format(nav=nav(lang), **t))
print("ok:", ", ".join(code for code, _ in NAMES))
