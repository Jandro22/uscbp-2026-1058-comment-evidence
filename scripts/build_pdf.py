import markdown, pathlib, subprocess, sys
src = pathlib.Path(sys.argv[1]); out_html = src.with_suffix(".html"); out_pdf = pathlib.Path(sys.argv[2])
body = markdown.markdown(src.read_text(encoding="utf-8"), extensions=["tables", "sane_lists"])
css = """
@page { size: Letter; margin: 0.9in 0.95in 0.9in 0.95in; }
body { font-family: Georgia, 'Times New Roman', serif; font-size: 10.8pt; line-height: 1.45; color: #111; }
h1 { font-size: 17pt; margin: 0 0 6pt; line-height: 1.2; }
h2 { font-size: 13pt; margin: 18pt 0 6pt; border-bottom: 0.6pt solid #999; padding-bottom: 2pt; page-break-after: avoid; }
h3 { font-size: 11.2pt; margin: 12pt 0 4pt; page-break-after: avoid; }
p { margin: 0 0 7pt; text-align: left; }
ul, ol { margin: 0 0 7pt 0; padding-left: 20pt; } li { margin-bottom: 3pt; }
table { border-collapse: collapse; width: 100%; margin: 6pt 0 9pt; font-size: 9.2pt; page-break-inside: avoid; }
th, td { border: 0.5pt solid #888; padding: 3pt 5pt; vertical-align: top; text-align: left; }
th { background: #eee; }
hr { border: 0; border-top: 0.6pt solid #bbb; margin: 12pt 0; }
code { font-family: Consolas, monospace; font-size: 9pt; }
a { color: #1a4d8f; text-decoration: none; word-break: break-all; }
"""
out_html.write_text(f"<!DOCTYPE html><html><head><meta charset='utf-8'><title>Comment on USCBP-2026-1058</title><style>{css}</style></head><body>{body}</body></html>", encoding="utf-8")
edge = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
import tempfile; subprocess.run([edge, "--headless=new", "--disable-gpu", f"--user-data-dir={tempfile.mkdtemp()}", "--no-pdf-header-footer", f"--print-to-pdf={out_pdf.resolve()}", out_html.resolve().as_uri()], check=True, timeout=120)
import time
for _ in range(120):
    if out_pdf.exists() and out_pdf.stat().st_size > 0: break
    time.sleep(0.5)
else:
    sys.exit("PDF was not written")
time.sleep(1); print("wrote", out_pdf, out_pdf.stat().st_size)
