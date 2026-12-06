"""Markdown -> styled HTML -> PDF via headless Edge (Chromium >= 131 for @page margin boxes).
Usage: python build_pdf.py comment.md out.pdf"""
import markdown, pathlib, re, subprocess, sys, tempfile, time
from bs4 import BeautifulSoup

src = pathlib.Path(sys.argv[1]); out_html = src.with_suffix(".html"); out_pdf = pathlib.Path(sys.argv[2])
html = markdown.markdown(src.read_text(encoding="utf-8"), extensions=["tables", "sane_lists", "smarty", "md_in_html"])
soup = BeautifulSoup(html, "html.parser")

# Section headings: move "(Q..)" into a muted subtitle line.
for h in soup.find_all("h2"):
    m = re.match(r"^(.*?)\s*\((Q[^)]*)\)\s*$", h.get_text())
    if m:
        h.string = m.group(1)
        sub = soup.new_tag("p", attrs={"class": "qs"}); sub.string = "Addressing " + m.group(2)
        h.insert_after(sub)

# Recommendation paragraphs get a callout.
for p in soup.find_all("p"):
    if p.strong and p.contents and p.contents[0] == p.strong and p.strong.get_text().startswith("Recommendation"):
        p["class"] = p.get("class", []) + ["rec"]

# Bare URLs -> links (outside code/links).
url = re.compile(r"https?://[^\s<>()]+[^\s<>().,;:]")
for t in list(soup.find_all(string=url)):
    if t.find_parent(["a", "code"]): continue
    parts, last = [], 0
    for m in url.finditer(t):
        parts.append(t[last:m.start()])
        a = soup.new_tag("a", href=m.group(0)); a.string = m.group(0)
        if len(m.group(0)) <= 70: a["class"] = "nowrap"
        parts.append(a); last = m.end()
    parts.append(t[last:])
    for piece in parts: t.insert_before(piece)
    t.extract()

# Right-align numeric table columns.
num = re.compile(r"^[\s+\-−±$~≈]*[\d.,]+\s*(%|percent|pp)?$")
for tbl in soup.find_all("table"):
    rows = [r.find_all(["td", "th"]) for r in tbl.find_all("tr")]
    if len(rows[0]) == 2: tbl["class"] = tbl.get("class", []) + ["narrow"]
    body = [r for r in rows[1:] if r]
    for j in range(len(rows[0])):
        cells = [r[j].get_text().strip() for r in body if j < len(r)]
        if cells and all(num.match(c) or c in ("", "—", "–") for c in cells):
            for r in rows:
                if j < len(r): r[j]["class"] = r[j].get("class", []) + ["num"]

css = """
@page { size: Letter; margin: 0.85in 0.95in 0.85in 0.95in;
  @top-left { content: "Comment on USCBP-2026-1058"; font: 8.5pt Georgia, serif; color: #666; }
  @top-right { content: "Alejandro Grenier"; font: 8.5pt Georgia, serif; color: #666; }
  @bottom-center { content: "Page " counter(page) " of " counter(pages); font: 8.5pt Georgia, serif; color: #666; } }
@page :first { @top-left { content: none; } @top-right { content: none; } @bottom-center { content: none; } }
body { font-family: Georgia, 'Times New Roman', serif; font-size: 10.5pt; line-height: 1.42; color: #1a1a1a; }
.eyebrow { font-size: 8.5pt; letter-spacing: 0.12em; text-transform: uppercase; color: #555; margin-bottom: 10pt; }
h1 { font-size: 18pt; font-weight: normal; margin: 0 0 10pt; line-height: 1.2; color: #111; }
.meta { border-left: 2.5pt solid #1f3a5f; background: #f4f6f9; padding: 7pt 10pt; margin: 0 0 10pt; font-size: 9.6pt; }
.meta p { margin: 0; }
h2 { font-size: 13pt; margin: 22pt 0 5pt; border-bottom: 0.5pt solid #c8cfd8; padding-bottom: 3pt; break-after: avoid; color: #111; }
p.qs { font-size: 9.5pt; color: #5a6575; margin: -2pt 0 8pt; break-after: avoid; }
h3 { font-size: 11pt; margin: 14pt 0 4pt; break-after: avoid; }
p { margin: 0 0 7pt; orphans: 3; widows: 3; }
p.rec { break-inside: avoid; border-left: 2.5pt solid #1f3a5f; background: #f6f8fa; padding: 6pt 9pt; }
ul, ol { margin: 0 0 7pt 0; padding-left: 20pt; } li { margin-bottom: 3pt; }
table { border-collapse: collapse; width: 100%; margin: 9pt 0 11pt; font-size: 9.3pt; break-inside: avoid;
  font-variant-numeric: lining-nums tabular-nums; }
thead th { border-top: 1.2pt solid #222; border-bottom: 0.6pt solid #222; padding: 4pt 6pt; text-align: left; font-weight: bold; }
tbody td { border: none; padding: 3.5pt 6pt; vertical-align: top; }
tbody tr:last-child td { border-bottom: 1.2pt solid #222; }
th.num, td.num { text-align: right; }
table.narrow { width: 55%; }
table.narrow tbody tr:nth-child(even) { background: #f6f8fa; }
figure { margin: 10pt 0 12pt; break-inside: avoid; }
figure img { width: 86%; margin: 0 auto; display: block; }
figcaption { font-size: 8.8pt; color: #444; line-height: 1.35; margin-top: 4pt; }
hr { display: none; }
code { font-family: Consolas, monospace; font-size: 8.8pt; }
a { color: #1f3a5f; text-decoration: none; overflow-wrap: anywhere; }
a.nowrap { white-space: nowrap; font-family: Consolas, monospace; font-size: 9.2pt; }
.signature { margin: 20pt 0 0; break-inside: avoid; }
.signature p { margin: 0 0 6pt; }
.pagebreak { break-before: page; }
h2 + p, h3 + p { break-before: avoid; }
p:has(+ table) { break-after: avoid; }
"""
out_html.write_text(f"<!DOCTYPE html><html><head><meta charset='utf-8'><title>Comment on USCBP-2026-1058</title><style>{css}</style></head><body>{soup}</body></html>", encoding="utf-8")
edge = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
if out_pdf.exists(): out_pdf.unlink()
subprocess.run([edge, "--headless=new", "--disable-gpu", f"--user-data-dir={tempfile.mkdtemp()}", "--no-pdf-header-footer",
                f"--print-to-pdf={out_pdf.resolve()}", out_html.resolve().as_uri()], check=True, timeout=120)
for _ in range(120):
    if out_pdf.exists() and out_pdf.stat().st_size > 0: break
    time.sleep(0.5)
else:
    sys.exit("PDF was not written")
time.sleep(1); print("wrote", out_pdf, out_pdf.stat().st_size)
