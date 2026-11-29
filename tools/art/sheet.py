"""Contact sheet for reviewing artwork: python3 sheet.py out.svg a.svg b.svg ... (3 columns)."""
import re
import sys

out, files = sys.argv[1], sys.argv[2:]
cell, cols = 500, 3
rows = (len(files) + cols - 1) // cols
parts = []
for i, path in enumerate(files):
    s = open(path).read()
    prefix = f"p{i}_"
    s = re.sub(r'id="([^"]+)"', lambda m: f'id="{prefix}{m.group(1)}"', s)
    s = re.sub(r'url\(#([^)]+)\)', lambda m: f'url(#{prefix}{m.group(1)})', s)
    x, y = (i % cols) * cell, (i // cols) * cell
    s = s.replace("<svg ", f'<svg x="{x + 10}" y="{y + 10}" width="{cell - 20}" height="{cell - 20}" ', 1)
    s = re.sub(r'<title>.*?</title>', '', s)
    parts.append(f'<rect x="{x + 5}" y="{y + 5}" width="{cell - 10}" height="{cell - 10}" fill="none" stroke="#bbb"/>{s}')
with open(out, "w") as fh:
    fh.write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{cols * cell}" height="{rows * cell}" '
             f'viewBox="0 0 {cols * cell} {rows * cell}"><rect width="100%" height="100%" fill="#fff"/>{"".join(parts)}</svg>')
