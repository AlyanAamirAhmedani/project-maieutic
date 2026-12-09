# Project Maieutic: Students as Co-Creators

Slides for Dr. Chung Chan's talk, made as a Jupyter notebook and presented with
[sliveshow](https://github.com/AlyanAamirAhmedani/sliveshow). The whole thing runs in your
browser through [JupyterLite](https://jupyterlite.readthedocs.io): nothing to install.

**Open the slides:** https://alyanaamirahmedani.github.io/project-maieutic/

## Presenting

1. Open the link above. The notebook opens by itself.
2. Menu **Sliveshow → Start from first cell (full screen)**.
3. Space or → moves forward (animations play step by step), ← goes back,
   ↓ opens the optional slides below a slide (the two videos), Esc shows an overview.

Python code cells run in the browser (Pyodide), so the first run takes a few seconds to load.
Your edits stay in your own browser only; reload the original from
*Help → Reset Application State* if needed.

## What is in this repository

- `content/`: the notebook, its theme (`sliveshow.css`), pictures (`assets/`) and videos.
  This is what the site shows.
- `requirements.txt`, `jupyter-lite.json`, `overrides.json`: how the site is built.
- `.github/workflows/deploy.yml`: builds the site and publishes it to GitHub Pages on every push.

To update the slides, replace the files in `content/` and push.

## Build it locally

```
python3 -m pip install -r requirements.txt
jupyter lite build --contents content --output-dir dist
python3 tools/open_slides_first.py dist Project_Maieutic.ipynb
python3 -m http.server -d dist 8000
```

Then open http://localhost:8000.
