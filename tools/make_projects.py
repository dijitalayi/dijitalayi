import re
from pathlib import Path
from xml.sax.saxutils import escape

PROJECTS = [
    ("dijiaomarket", "Dijiao Market", "Albion Black Market flip finder", "Next.js"),
    ("gw2assistance-2", "GW2 Assistance", "Guild Wars 2 companion dashboard", "TypeScript"),
    ("dijitalayi", "Readme Template", "Animation readme template", "Template"),
]

ROOT = Path(__file__).resolve().parent.parent
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"

def text(x, y, s, size, fill, font=MONO, extra=""):
    return f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" fill="{fill}" {extra}>{escape(s)}</text>'

def save(name, w, h, body):
    (ROOT / "assets" / name).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
        f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="8" fill="#08100e" stroke="#1d2c27"/>{body}</svg>',
        encoding="utf-8")

rows = []
for i, (repo, title, desc, tech) in enumerate(PROJECTS, 1):
    num = f"{i:02d}"
    save(f"row-{repo}.svg", 900, 56,
         text(24, 34, num, 14, "#c8ff4a") + text(64, 35, title, 18, "#f4f7f5", SANS, 'font-weight="700"')
         + text(250, 34, desc, 15, "#9aa8a2", SANS)
         + text(836, 34, tech, 13, "#c8ff4a", MONO, 'text-anchor="end"')
         + text(876, 35, "↗", 18, "#c8ff4a", SANS, 'text-anchor="end"'))
    save(f"row-{repo}-m.svg", 420, 76,
         text(18, 31, num, 13, "#c8ff4a") + text(52, 32, title, 18, "#f4f7f5", SANS, 'font-weight="700"')
         + text(52, 58, desc, 15, "#9aa8a2", SANS)
         + text(402, 32, "↗", 18, "#c8ff4a", SANS, 'text-anchor="end"'))
    rows.append(f'<a href="https://github.com/dijitalayi/{repo}"><picture>'
                f'<source media="(max-width: 600px)" srcset="./assets/row-{repo}-m.svg" />'
                f'<img src="./assets/row-{repo}.svg" width="100%" alt="{escape(title)}: {escape(desc)}" /></picture></a>')

readme = ROOT / "README.md"
block = "<!--projects-->\n" + "\n".join(rows) + "\n<!--/projects-->"
new, n = re.subn(r"<!--projects-->.*?<!--/projects-->", lambda _: block, readme.read_text(encoding="utf-8"), flags=re.S)
if not n:
    raise SystemExit("<!--projects--> markers not found in README.md")
readme.write_text(new, encoding="utf-8")
print(f"{len(rows)} projects written")
