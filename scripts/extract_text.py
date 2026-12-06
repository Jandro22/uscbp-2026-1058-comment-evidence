"""Extract text from downloaded comment attachments into data/text/<file>.txt.

Usage: python -I scripts/extract_text.py <project_dir>
Reads data/attachments/*, writes data/text/*.txt and data/raw/extraction_report.csv.
"""
import csv
import sys
from pathlib import Path

import fitz  # PyMuPDF
import docx

root = Path(sys.argv[1])
src = root / "data" / "attachments"
out = root / "data" / "text"
out.mkdir(parents=True, exist_ok=True)

rows = []
for f in sorted(src.iterdir()):
    ext = f.suffix.lower()
    text, pages, note = "", 0, ""
    try:
        if ext == ".pdf":
            with fitz.open(f) as doc:
                pages = doc.page_count
                text = "\n\n".join(f"[page {i+1}]\n{p.get_text()}" for i, p in enumerate(doc))
        elif ext == ".docx":
            d = docx.Document(f)
            text = "\n".join(p.text for p in d.paragraphs)
            for t in d.tables:
                for r in t.rows:
                    text += "\n" + " | ".join(c.text for c in r.cells)
        elif ext in (".txt", ".htm", ".html"):
            text = f.read_text(encoding="utf-8", errors="replace")
        else:
            note = "unsupported type"
    except Exception as e:  # keep going on bad files
        note = f"error: {e}"
    chars = len(text.strip())
    if ext == ".pdf" and pages and chars < 200 * pages * 0.2:
        note = (note + " likely scanned; needs OCR").strip()
    (out / (f.name + ".txt")).write_text(text, encoding="utf-8")
    rows.append([f.name, ext, pages, chars, note])

with open(root / "data" / "raw" / "extraction_report.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["file", "ext", "pages", "chars", "note"])
    w.writerows(rows)
print(f"{len(rows)} files processed; flagged:", sum(1 for r in rows if r[4]))
