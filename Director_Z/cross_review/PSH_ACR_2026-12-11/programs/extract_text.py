"""Extract page text of the four target PDFs. Usage: python3 -I extract_text.py <pdf> <out.txt> (refuses to overwrite)."""
import sys, os, fitz
pdf, out = sys.argv[1], sys.argv[2]
if os.path.exists(out): sys.exit("refuse to overwrite " + out)
d = fitz.open(pdf)
with open(out, "x") as f:
    for i, p in enumerate(d, 1):
        f.write(f"\n===== page {i} =====\n" + p.get_text())
print(out, len(d), "pages")
