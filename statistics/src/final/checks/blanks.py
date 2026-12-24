"""Report blank space at the bottom of each page (points) and what started the next page."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from reportlab.platypus import BaseDocTemplate
import build as B
from lib import build, Marker

LOG = []
orig_end = BaseDocTemplate.handle_pageEnd
orig_flow = BaseDocTemplate.handle_flowable
state = {"last": None}

def pe(self):
    f = self.frame
    LOG.append((self.page, round(f._y - f._y1), state["last"]))
    return orig_end(self)

def hf(self, flowables):
    if flowables:
        fl = flowables[0]
        txt = ""
        if hasattr(fl, "getPlainText"):
            txt = fl.getPlainText()[:50]
        elif hasattr(fl, "_content") and fl._content:
            c = [x for x in fl._content if hasattr(x, "getPlainText")]
            txt = c[0].getPlainText()[:50] if c else type(fl._content[0]).__name__
        state["last"] = type(fl).__name__ + ": " + txt
    return orig_flow(self, flowables)

BaseDocTemplate.handle_pageEnd = pe
BaseDocTemplate.handle_flowable = hf
build("/tmp/final_probe.pdf", B.story, "x", "x")
n = max(p for p, _, _ in LOG)
for p, blank, last in LOG[-n:]:
    flag = "  <-- " if blank > 160 else ""
    print(f"p{p:2d} blank {blank:4d}{flag}  next: {last}")
