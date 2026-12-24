"""Overlap check of the Final's questions against both midterms: shared 5-word phrases and shared context words."""
import re, subprocess, sys
def txt(p):
    t = subprocess.run(["pdftotext", p, "-"], capture_output=True, text=True).stdout
    return re.sub(r"\s+", " ", t).lower()
F = txt(sys.argv[1]); M = txt(sys.argv[2]) + " " + txt(sys.argv[3])
fq = F[F.index("section i: multiple choice 25"):F.index("formula sheet", F.index("section ii: free response 5"))]
def grams(s, n=5):
    w = re.findall(r"[a-z]+", s)
    return {" ".join(w[i:i + n]) for i in range(len(w) - n + 1)}
common = grams(fq) & grams(M)
stop = ("the", "of", "a", "and", "to", "in", "is", "that", "for", "with", "be", "are", "this", "what", "which", "points")
inter = sorted(g for g in common if sum(x not in stop for x in g.split()) >= 4)
print(len(inter), "shared 5-word phrases with at least 4 content words:")
for g in inter: print("  ", g)
