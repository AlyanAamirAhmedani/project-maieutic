"""Make the site's front page open the slides notebook instead of an empty JupyterLab.

JupyterLite's root index.html redirects to the app (lab/index.html). This patches that
one redirect in dist/config-utils.js so it also passes ?path=<notebook>.
usage: python tools/open_slides_first.py dist Project_Maieutic.ipynb
"""
import sys
from pathlib import Path

dist, notebook = Path(sys.argv[1]), sys.argv[2]
f = dist / "config-utils.js"
old = "config.appUrl.replace(/\\/?$/, '/index.html')"
new = old + " + '?path=" + notebook + "'"
src = f.read_text(encoding="utf-8")
assert src.count(old) == 1, "JupyterLite changed its redirect; update tools/open_slides_first.py"
f.write_text(src.replace(old, new), encoding="utf-8")
print("front page now opens", notebook)
