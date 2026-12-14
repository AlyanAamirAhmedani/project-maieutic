"""Give each published version of the site its own browser storage.

JupyterLite keeps notebooks a visitor saved in the browser and shows that copy
instead of the published one, so after an update an earlier visitor could still
see old slides. Naming the storage after the commit means every deploy starts
from the published files.
usage: python tools/fresh_storage.py dist <commit sha>
"""
import json
import sys
from pathlib import Path

dist, sha = Path(sys.argv[1]), sys.argv[2][:7]
f = dist / "jupyter-lite.json"
cfg = json.loads(f.read_text(encoding="utf-8"))
cfg["jupyter-config-data"]["contentsStorageName"] = f"JupyterLite Storage - project-maieutic {sha}"
f.write_text(json.dumps(cfg, indent=2) + "\n", encoding="utf-8")
print("browser storage for this version:", cfg["jupyter-config-data"]["contentsStorageName"])
