"""Helpers: exact row reduction, LaTeX rendering of matrices/systems/steps, solution checks."""
from sympy import Matrix, Rational, Symbol, simplify, sympify, latex, symbols
import os

GEN = os.path.join(os.path.dirname(os.path.abspath(__file__)), "gen")

def Q(x):
    return sympify(x) if not isinstance(x, str) else sympify(x)

def ent(x):
    x = sympify(x)
    if x.is_Rational:
        if x.q == 1:
            return str(x.p)
        s = "-" if x < 0 else ""
        return f"{s}\\frac{{{abs(x.p)}}}{{{x.q}}}"
    return latex(x)

def ewidth(x):
    """rough printed width of an entry, in em"""
    x = sympify(x)
    if x.is_Rational:
        w = 0.5 * max(len(str(abs(x.p))), len(str(x.q)))
        if x.q != 1:
            w += 0.2
        return w + (0.78 if x < 0 else 0)
    return 0.5 * len(latex(x))

def mat(M, aug=True, pad=None):
    """pad: list of entries, one per column, giving the column width to reserve (for aligned chains)"""
    M = Matrix(M)
    m, n = M.shape
    if aug is True:
        spec = "r" * (n - 1) + "|r"
    elif aug is False or aug is None:
        spec = "r" * n
    else:  # aug = number of columns before the bar, e.g. [A | I]
        spec = "r" * aug + "|" + "r" * (n - aug)
    frac = any("\\frac" in ent(M[i, j]) for i in range(m) for j in range(n))
    if frac:  # full-size stacked fractions so they stay readable
        strut = "\\rule[-1.8ex]{0pt}{5.0ex}"
        rows = [" & ".join(ent(M[i, j]).replace("\\frac", "\\dfrac") for j in range(n)) + strut for i in range(m)]
    else:
        rows = [" & ".join(ent(M[i, j]) for j in range(n)) for i in range(m)]
    if pad is not None:
        def cell(e, w):
            if frac:
                e, w = e.replace("\\frac", "\\dfrac"), w.replace("\\frac", "\\dfrac")
            return f"\\hphantom{{{w}}}\\llap{{$\\displaystyle {e}$}}" if frac else f"\\hphantom{{{w}}}\\llap{{${e}$}}"
        first = " & ".join(cell(ent(M[0, j]), ent(pad[j])) for j in range(n))
        rows[0] = first + (strut if frac else "")
    stretch = "1" if frac else "1.25"
    return ("\\left[\\renewcommand{\\arraystretch}{" + stretch + "}\\begin{array}{" + spec + "}"
            + " \\\\ ".join(rows) + "\\end{array}\\right]")

def coef(c, j):
    """coefficient c times R_j as text (no leading sign handling)."""
    c = sympify(c)
    a = abs(c)
    if a == 1:
        return f"R_{j}"
    return f"{ent(a)}R_{j}"

def oplabel(op):
    k = op[0]
    if k == "swap":
        return f"R_{op[1]} \\leftrightarrow R_{op[2]}"
    if k == "scale":
        c = sympify(op[2])
        if c == -1:
            return f"R_{op[1]} \\leftarrow -R_{op[1]}"
        return f"R_{op[1]} \\leftarrow {ent(c)}R_{op[1]}"
    if k == "add":
        i, j, c = op[1], op[2], sympify(op[3])
        sign = "-" if c < 0 else "+"
        return f"R_{i} \\leftarrow R_{i} {sign} {coef(c, j)}"
    raise ValueError(op)

def apply(M, op):
    M = Matrix(M).copy()
    k = op[0]
    if k == "swap":
        i, j = op[1] - 1, op[2] - 1
        ri, rj = M.row(i), M.row(j)
        M[i, :] = rj
        M[j, :] = ri
    elif k == "scale":
        c = sympify(op[2])
        assert c != 0
        M[op[1] - 1, :] = c * M.row(op[1] - 1)
    elif k == "add":
        i, j, c = op[1] - 1, op[2] - 1, sympify(op[3])
        assert i != j
        M[i, :] = M.row(i) + c * M.row(j)
    M = M.applyfunc(simplify)
    return M

def auto_groups(M, ncoef=None, backward=True):
    """Hand-style Gauss-Jordan: forward phase (pivot 1 preferred), then backward phase."""
    M = Matrix(M)
    m, n = M.shape
    if ncoef is None:
        ncoef = n - 1
    groups = []
    r = 0
    pivots = []
    for c in range(ncoef):
        if r >= m:
            break
        cand = [i for i in range(r, m) if M[i, c] != 0]
        if not cand:
            continue
        best = None
        for i in cand:
            if M[i, c] == 1:
                best = i; break
        if best is None:
            for i in cand:
                if M[i, c] == -1:
                    best = i; break
        if best is None:
            best = min(cand, key=lambda i: (abs(M[i, c]), i))
        if best != r:
            op = ("swap", r + 1, best + 1); groups.append([op]); M = apply(M, op)
        if M[r, c] != 1:
            op = ("scale", r + 1, 1 / M[r, c]); groups.append([op]); M = apply(M, op)
        g = []
        for i in range(r + 1, m):
            if M[i, c] != 0:
                op = ("add", i + 1, r + 1, -M[i, c]); g.append(op); M = apply(M, op)
        if g:
            groups.append(g)
        pivots.append((r, c))
        r += 1
    for (r, c) in (reversed(pivots) if backward else []):
        g = []
        for i in range(r - 1, -1, -1):
            if M[i, c] != 0:
                op = ("add", i + 1, r + 1, -M[i, c]); g.append(op); M = apply(M, op)
        if g:
            groups.append(g)
    return groups

def run(M, groups):
    mats = [Matrix(M)]
    for g in groups:
        A = mats[-1]
        for op in g:
            A = apply(A, op)
        mats.append(A)
    return mats

def steps_tex(M, groups, aug=True, notes=None):
    mats = run(M, groups)
    n = Matrix(mats[0]).cols
    pad = []
    for j in range(n):
        es = [Matrix(Mk)[i, j] for Mk in mats for i in range(Matrix(Mk).rows)]
        pad.append(max(es, key=ewidth))
    lines = [f" & {mat(mats[0], aug, pad)} & \\\\ \\noalign{{\\vskip 7pt}}"]
    for k, g in enumerate(groups):
        lab = " \\\\ ".join(oplabel(op) for op in g)
        note = ""
        if notes and notes.get(k):
            note = f" \\\\ \\text{{\\footnotesize\\itshape\\color{{notegray}} {notes[k]}}}"
        lines.append(f"\\sim & {mat(mats[k+1], aug, pad)} & \\begin{{array}}[c]{{@{{}}l@{{}}}}\\color{{opblue}}{lab.replace(' \\\\ ', ' \\\\ \\color{opblue}').replace('\\frac', '\\dfrac')}{note}\\end{{array}} \\\\ \\noalign{{\\vskip 7pt}}")
    # split long chains into several displays so a page can break between them
    head = "\\[\\begin{array}{@{}r@{\\;\\;}c@{\\qquad}l@{}}\n"
    tail = "\n\\end{array}\\]%\n"
    import math
    sizes = [Matrix(mats[k]).rows for k in range(len(lines))]
    nch = max(1, math.ceil(sum(sizes) / 24))
    target = sum(sizes) / nch  # balanced chunks, so no display holds a lone step
    chunks, cur, rows = [], [], 0
    for k, line in enumerate(lines):
        r = sizes[k]
        if cur and len(chunks) < nch - 1 and rows + r / 2 > target:
            chunks.append(cur); cur, rows = [], 0
        cur.append(line); rows += r
    chunks.append(cur)
    tex = "".join(head + "\n".join(c) + tail for c in chunks)
    return tex, mats[-1]

def write(name, tex):
    with open(os.path.join(GEN, name + ".tex"), "w") as f:
        f.write(tex)

# ---------- systems as equations ----------
def eq_row_cells(row, vars):
    n = len(vars)
    cells = []
    first = True
    for j in range(n):
        c = sympify(row[j])
        if c == 0:
            cells += ["", ""]
            continue
        a = abs(c)
        term = (vars[j] if a == 1 else f"{ent(a)}{vars[j]}")
        if first:
            cells += ["", ("-" if c < 0 else "") + term]
            first = False
        else:
            cells += ["-" if c < 0 else "+", term]
    if first:
        cells[-1] = "0"
    cells = cells[1:]  # drop the sign cell before the first variable
    return " & ".join(cells) + " & = & " + ent(row[n])

def system_tex(M, vars, env=True):
    M = Matrix(M)
    n = len(vars)
    spec = "r" + "cr" * (n - 1) + "cr"
    rows = [eq_row_cells(list(M.row(i)), vars) for i in range(M.rows)]
    inner = ("\\begin{array}{@{}" + spec.replace("c", "@{\\;}c@{\\;}") + "@{}}" + " \\\\ ".join(rows) + "\\end{array}")
    return inner

def side_by_side_tex(M, groups, vars):
    mats = run(M, groups)
    out = ["\\begin{center}\\renewcommand{\\arraystretch}{1.15}",
           "\\begin{tabular}{@{}l@{\\hspace{1.2em}}c@{\\hspace{1.8em}}c@{}}",
           "\\toprule \\textbf{Step} & \\textbf{Equations} & \\textbf{Augmented matrix}\\\\ \\midrule"]
    out.append(f"Start & ${system_tex(mats[0], vars)}$ & ${mat(mats[0])}$ \\\\[6pt]")
    for k, g in enumerate(groups):
        lab = ", ".join(oplabel(op) for op in g)
        out.append(f"\\color{{opblue}}${lab}$ & ${system_tex(mats[k+1], vars)}$ & ${mat(mats[k+1])}$ \\\\[6pt]")
    out.append("\\bottomrule\\end{tabular}\\end{center}")
    return "\n".join(out), mats[-1]

def eq_steps_tex(M, groups, vars):
    """One shared array so the columns line up across every step."""
    mats = run(M, groups)
    n = len(vars)
    spec = "r" + "cr" * (n - 1) + "cr"
    spec = spec.replace("c", "@{\\;}c@{\\;}")
    lines = []
    blocks = [(None, mats[0])] + [(g, mats[k+1]) for k, g in enumerate(groups)]
    for b, (g, A) in enumerate(blocks):
        A = Matrix(A)
        m = A.rows
        mid = m // 2
        for i in range(m):
            row = eq_row_cells(list(A.row(i)), vars)
            arrow = "\\Longrightarrow" if (g is not None and i == mid) else ""
            lab = ""
            if g is not None and i == mid:
                labs = [oplabel(op).replace("R_", "E_") for op in g]
                lab = "\\begin{array}[c]{@{}l@{}}" + " \\\\ ".join("\\color{opblue}" + l for l in labs) + "\\end{array}"
            end = "\\\\[8pt]" if (i == m - 1 and b < len(blocks) - 1) else "\\\\"
            if i == m - 1 and b == len(blocks) - 1:
                end = ""
            lines.append(f"{arrow} & {row} & {lab} {end}")
    return ("\\[\\begin{array}{@{}r@{\\;\\;}" + spec + "@{\\qquad}l@{}}\n" + "\n".join(lines) + "\n\\end{array}\\]\n"), mats[-1]

# ---------- solution reading and checks ----------
PARAMS = ["t", "s", "u"]

def classify(Ab):
    Ab = Matrix(Ab)
    A = Ab[:, :-1]
    rA, rAb = A.rank(), Ab.rank()
    if rA < rAb:
        return "none"
    return "unique" if rA == A.cols else "infinite"

def read_solution(R, vars, params=None):
    """R in RREF (augmented). Returns list of sympy exprs (one per var) using param symbols for free vars."""
    R = Matrix(R)
    m, n1 = R.shape
    n = n1 - 1
    piv = {}
    for i in range(m):
        for j in range(n):
            if R[i, j] != 0:
                piv[j] = i
                break
    free = [j for j in range(n) if j not in piv]
    if params is None:
        params = PARAMS if len(free) == 1 else ["s", "t", "u"]
    ps = {j: Symbol(params[k]) for k, j in enumerate(free)}
    sol = []
    for j in range(n):
        if j in ps:
            sol.append(ps[j])
        else:
            i = piv[j]
            sol.append(R[i, n] - sum(R[i, f] * ps[f] for f in free))
    return sol, [ps[j] for j in free]

def lin_tex(e, params):
    e = sympify(e).expand()
    const = e.subs({p: 0 for p in params})
    parts = []
    if const != 0 or all(e.coeff(p) == 0 for p in params):
        parts.append(ent(const))
    for p in params:
        c = e.coeff(p)
        if c == 0:
            continue
        a = abs(c)
        term = (str(p) if a == 1 else f"{ent(a)}{p}")
        if not parts:
            parts.append(("-" if c < 0 else "") + term)
        else:
            parts.append(("- " if c < 0 else "+ ") + term)
    return " ".join(parts)

def sol_tex(sol, params, vars):
    return ",\\quad ".join(f"{v} = {lin_tex(e, params)}" for v, e in zip(vars, sol))

def check_solution(Ab, sol, params):
    Ab = Matrix(Ab)
    A, b = Ab[:, :-1], Ab[:, -1]
    x = Matrix(sol)
    assert simplify(A * x - b) == Matrix.zeros(A.rows, 1), "not a solution"
    n = A.cols
    assert len(params) == n - A.rank(), "wrong number of parameters"
    if params:
        J = x.jacobian(Matrix(params))
        assert J.rank() == len(params)
    return True

def answer_system(name, Ab, vars, groups=None, conclude=True, params=None, extra=""):
    Ab = Matrix(Ab)
    kind = classify(Ab)
    if groups is None:
        groups = auto_groups(Ab, backward=(kind != "none"))
    tex, R = steps_tex(Ab, groups)
    if kind == "none":
        r = Ab[:, :-1].rank()
        assert all(R[r, j] == 0 for j in range(Ab.cols - 1)) and R[r, -1] != 0
    else:
        assert R == Ab.rref()[0], f"{name}: steps do not reach RREF"
    out = tex
    if conclude:
        if kind == "none":
            out += "The last nonzero row reads $0 = " + ent(R[Ab[:, :-1].rank(), -1]) + "$, which is impossible. \\textbf{The system has no solution} (it is inconsistent).\n"
        else:
            sol, ps = read_solution(R, vars, params)
            check_solution(Ab, sol, ps)
            if kind == "unique":
                out += "\\textbf{Unique solution:} $" + sol_tex(sol, ps, vars) + "$.\n"
            else:
                fr = ", ".join(f"${p}$" for p in ps)
                out += ("\\textbf{Infinitely many solutions.} With " + fr + " any real number" + ("s" if len(ps) > 1 else "") + ":\n"
                        "\\[" + sol_tex(sol, ps, vars) + ".\\]\n")
    write(name, out + extra)
    return R, kind
