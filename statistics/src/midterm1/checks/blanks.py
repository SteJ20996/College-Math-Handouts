"""Blank space at the bottom of each page, as a fraction of the text frame (from rendered pages)."""
import sys, subprocess, glob, os, tempfile
import numpy as np
from PIL import Image
pdf = sys.argv[1]
d = tempfile.mkdtemp()
subprocess.run(["pdftoppm", "-r", "50", "-png", pdf, os.path.join(d, "p")], check=True)
for f in sorted(glob.glob(os.path.join(d, "p-*.png"))):
    a = np.asarray(Image.open(f).convert("L"))
    h = a.shape[0]
    top, bot = int(h * 58 / 792), int(h * (792 - 54) / 792)
    rows = np.where((a[top:bot] < 200).any(axis=1))[0]
    last = rows.max() + top if len(rows) else top
    frac = (bot - last) / (bot - top)
    print(os.path.basename(f), f"{frac:.0%}", "<-- large" if frac > 0.2 else "")
