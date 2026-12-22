#!/usr/bin/env python3
"""Replace the header on every root page with blog-src/nav.py header. Run from the site folder, then run gen_* and build_blog."""
import re, glob, sys
sys.path.insert(0, "blog-src")
import nav
n = 0
for f in glob.glob("*.html"):
    s = open(f).read()
    if "<header>" not in s: continue
    m = re.search(r'<header><a href="(/?)assets/', s)
    new = nav.header("/" if m and m.group(1) == "/" else "")
    s2 = re.sub(r"<header>.*?</header>", lambda _: new, s, count=1, flags=re.S)
    if s2 != s:
        open(f, "w").write(s2); n += 1
print("headers updated:", n)
