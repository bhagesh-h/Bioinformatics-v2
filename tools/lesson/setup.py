import hashlib, json, os, re, subprocess, sys, urllib.request
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
%matplotlib inline

DATA    = Path(os.environ.get("GOLDSTANDARD_DATA", "/data"))
WORK    = Path(os.environ.get("GOLDSTANDARD_WORK", "/work")) / "@@MODULE@@"
THREADS = int(os.environ.get("THREADS", "4"))
WORK.mkdir(parents=True, exist_ok=True)
plt.rcParams.update({"figure.dpi": 110, "savefig.bbox": "tight", "font.size": 9,
                     "axes.spines.top": False, "axes.spines.right": False})
BLUE, ORANGE, GREY, INK = "#257de0", "#f47230", "#a8a8a8", "#191919"

def sh(cmd, show=True):
    "Run a shell command in the work folder, show it, and stop the notebook if it fails."
    if show:
        print("$", re.sub(rf"(?<![\w.-]){DATA}/", "$DATA/", cmd.replace(f"{WORK}/", "")))
    r = subprocess.run(["bash", "-o", "pipefail", "-c", cmd], text=True, capture_output=True, cwd=WORK)
    if r.returncode:
        raise RuntimeError(f"command failed ({r.returncode}): {cmd}\n{r.stdout[-2000:]}\n{r.stderr[-3000:]}")
    return r.stdout
