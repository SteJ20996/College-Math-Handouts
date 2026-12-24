"""Self-check 2: fresh pass on the answer key text, the tables and the images."""
import os, re, pymupdf
from scipy import stats as st
from math import sqrt
doc = pymupdf.open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "Statistics_Midterm_2_Handouts_6-10.pdf"))
txt = [re.sub(r"\s+", " ", p.get_text()) for p in doc]
full = " ".join(txt)
ans = full[full.index("Answer Key and Scoring Guide"):]
tables = full[full.index("Table A: Standard Normal"):full.index("Answer Key and Scoring Guide")]
bad = []
def chk(cond, label):
    print("OK  " if cond else "BAD ", label)
    if not cond: bad.append(label)
# table lookups used in the key
for z, v in [(2.08, "0.9812"), (2.18, "0.9854"), (0.98, "0.8365"), (1.54, "0.9382")]:
    chk(f"{st.norm.cdf(z):.4f}" == v and v in tables, f"z table {z} -> {v}")
for df, p, v in [(11, .025, "2.201"), (14, .025, "2.145"), (19, .01, "2.539")]:
    chk(f"{st.t.ppf(1-p, df):.3f}" == v and v in tables, f"t table df {df} p {p} -> {v}")
for df, p, v in [(6, .0025, "20.25"), (6, .001, "22.46")]:
    chk(f"{st.chi2.isf(p, df):.2f}" == v and v in tables, f"chi table df {df} p {p} -> {v}")
# answer values
vals = {"Q1 a": "7.211", "Q1 b": "0.0188", "Q1 c": "0.0537", "Q1 d": "0.3270",
        "Q2 z": "2.18", "Q2 P": "0.0146", "Q3 CI": "(0.119, 0.448)", "Q4 E": "14.40", "Q4 comp": "2.844",
        "Q4 chi": "22.14", "Q4 P": "0.0011", "Q5 t": "2.87", "Q5 P": "0.006", "Q5 sim": "0.015",
        "Q5 CI": "(0.059, 0.409)", "Q5 slope": "0.2339"}
for k, v in vals.items():
    chk(v in ans, f"{k} {v} in key")
# independent recomputation of a few
chk(abs(2*(1-st.norm.cdf(0.98)) - 0.3271) < 1e-3, "Q1d tail")
pc = 241/300; z = (128/150-113/150)/sqrt(pc*(1-pc)*(2/150)); chk(round(z, 2) == 2.18, "Q2 z recomputed")
chk(round(0.23389 - 2.145*0.081539, 3) == 0.059 and round(0.23389 + 2.145*0.081539, 3) == 0.409, "Q5 CI recomputed")
chk(round(0.2833 + 2.201*0.2588/sqrt(12), 3) == 0.448, "Q3 upper")
# points add up
pts = [10, 11, 12, 12, 15]; chk(sum(pts) + 40 == 100, "points total 100")
for q, parts in {1: [2, 2, 3, 3], 2: [7, 2, 2], 3: [2, 7, 3], 4: [2, 8, 2], 5: [2, 3, 3, 4, 3]}.items():
    chk(sum(parts) == pts[q-1], f"Q{q} parts {parts} = {pts[q-1]}")
chk("40 minutes" in full and "120 minutes" in full and "24 minutes" in full, "timing on cover")
chk(12 + 14 + 15 + 15 + 24 == 80, "Section II minutes = 80")
chk("pages 11 to 16" in full, "cover page reference")
imgs = sum(len(p.get_images()) for p in doc); print("embedded images (incl. math):", imgs)
for p in doc:
    names = [i for i in p.get_images() if i[2] > 300]
cjk = [c for c in full if '\u3000' <= c <= '\u9fff']; chk(not cjk, "0 CJK")
chk("Image Credits" in full and "CC0" in full and "Public domain" in full, "credits page")
print("pages", len(doc), "BAD:", bad)
