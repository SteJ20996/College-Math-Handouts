# Linear Algebra: source files

LaTeX and Python source for the handouts and exams in [linear-algebra/](../). The finished PDFs are in `linear-algebra/` and `linear-algebra/exams/`; they are not repeated here.

| Folder | Builds |
|---|---|
| `handout01` to `handout08` | Handouts 1–8 (`main.tex`) |
| `midterm1` | Midterm 1, Handouts 1–4 (`exam.tex`, `key.tex`) |
| `midterm2` | Midterm 2, Handouts 5–8 (`exam.tex`, `key.tex`) |
| `final` | Final exam, Handouts 1–8 (`exam.tex`, `key.tex`) |

## What you need

- TeX Live with `latexmk` and `pdflatex`, including the LaTeX extra, pictures and recommended font packages
- Python 3 with `numpy`, `matplotlib` and `sympy`
- Ghostscript (`gs`), used by `figs.py` to crop the 3D figures
- The TeX Gyre Pagella fonts. `figs.py` in Handouts 4–8 looks for them in `/usr/share/texmf/fonts/opentype/public/tex-gyre/`; change `_G` at the top of the file if yours are elsewhere

On Debian or Ubuntu:

```
sudo apt install latexmk texlive-latex-extra texlive-fonts-recommended texlive-pictures tex-gyre fonts-texgyre ghostscript poppler-utils
pip install numpy matplotlib sympy
```

## Build a handout

The 3D figures are not stored here, so draw them first. The `fig` folder must exist before you run the script.

```
cd handout08
mkdir -p fig
python3 figs.py
latexmk -pdf main.tex
```

## Build an exam

```
cd midterm1
latexmk -pdf exam.tex key.tex
```

## Other files

- `gen/` holds the worked row reductions and similar steps, already generated, so you do not need to run `gen.py` to build.
- `gen*.py` and `la.py` are the scripts that wrote the files in `gen/`.
- `check*.py` and `verify2.py` re-check answers. `final/check8.py` reads `exam.pdf`, so build the exam first; it also needs `pdftotext`.
