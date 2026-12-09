"""Theme helper for the Project Maieutic slides.

setup()  Run once before presenting (the deck's first code cell does it).
         It puts the rules of sliveshow.css into this browser page, with the
         CityU logo embedded, so the slides get the theme on any sliveshow
         version, including builds that do not read sliveshow.css by
         themselves. Running it again after editing sliveshow.css updates the
         theme in place.
"""

import base64
import json
from pathlib import Path

from IPython.display import HTML, Javascript, display

HERE = Path(__file__).resolve().parent
LOGO = HERE / "assets" / "CityUHK_Logo_Vertical_RGB.png"


def setup():
    css = (HERE / "sliveshow.css").read_text(encoding="utf-8")
    if LOGO.exists():
        data = base64.b64encode(LOGO.read_bytes()).decode("ascii")
        # higher specificity than the rule in sliveshow.css, so the embedded
        # logo wins even where a relative url() cannot be resolved
        css += ("\nhtml body .reveal::after { background-image: "
                f"url('data:image/png;base64,{data}') !important; }}\n")
    js = """
(function () {
  var el = document.getElementById('pm-maieutic-theme');
  if (!el) {
    el = document.createElement('style');
    el.id = 'pm-maieutic-theme';
    document.head.appendChild(el);
  }
  el.textContent = %s;
})();
""" % json.dumps(css)
    display(Javascript(js))
    display(HTML("&#9989; Slide theme applied. <b>Next:</b> Sliveshow &rarr; "
                 "<i>Start from first cell (full screen)</i>."))
