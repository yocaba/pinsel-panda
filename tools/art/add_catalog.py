"""Adds pictures to Catalog.kt and both strings files: python3 add_catalog.py CATEGORY prefix id:English:Deutsch ..."""
import sys

cat, prefix, items = sys.argv[1], sys.argv[2], [a.split(":") for a in sys.argv[3:]]
root = "../../app/src/main/"
p = root + "java/com/yocaba/pinselpanda/data/catalog/Catalog.kt"
s = open(p).read()
lines = s.splitlines()
last = max(i for i, l in enumerate(lines) if f"Category.{cat}," in l)
new = [f'        Picture("{prefix}_{i}", Category.{cat}, R.string.picture_{prefix}_{i}),' for i, _, _ in items if f'"{prefix}_{i}"' not in s]
lines[last + 1:last + 1] = new
open(p, "w").write("\n".join(lines) + "\n")
for path, idx in [(root + "res/values/strings.xml", 1), (root + "res/values-de/strings.xml", 2)]:
    s = open(path).read()
    add = "".join(f'    <string name="picture_{prefix}_{t[0]}">{t[idx]}</string>\n' for t in items if f'picture_{prefix}_{t[0]}"' not in s)
    s = s.replace("</resources>", add + "</resources>")
    open(path, "w").write(s)
