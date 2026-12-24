# Calculus sources

Source files for the 12 calculus handouts in `calculus/` and the 4 exams in `calculus/exams/`. The text is written in [Typst](https://typst.app/). The figures are SVG files drawn with Python (matplotlib).

## Folders

| Folder | Builds | Pages |
|---|---|---|
| `handout01` | Calculus_AB_Handout_01_Limits_and_Continuity.pdf | 62 |
| `handout02` | Calculus_AB_Handout_02_Derivative_Definition_and_Basic_Rules.pdf | 60 |
| `handout03` | Calculus_AB_Handout_03_Chain_Implicit_and_Inverse.pdf | 63 |
| `handout04` | Calculus_AB_Handout_04_Contextual_Applications.pdf | 81 |
| `handout05` | Calculus_AB_Handout_05_Analytical_Applications.pdf | 105 |
| `handout06` | Calculus_AB_Handout_06_Integration_and_Accumulation.pdf | 102 |
| `handout07` | Calculus_AB_Handout_07_Differential_Equations.pdf | 99 |
| `handout08` | Calculus_AB_Handout_08_Applications_of_Integration.pdf | 127 |
| `handout09` | Calculus_BC_Handout_09_BC_Topics_in_Units_6-8.pdf | 127 |
| `handout10` | Calculus_BC_Handout_10_Parametric_Polar_and_Vector_Functions.pdf | 123 |
| `handout11` | Calculus_BC_Handout_11_Sequences_Series_and_Convergence_Tests.pdf | 137 |
| `handout12` | Calculus_BC_Handout_12_Taylor_Polynomials_and_Power_Series.pdf | 131 |
| `ab-midterm-1` | Calculus_AB_Midterm_Units_1-4.pdf and its answer key | 11 + 4 |
| `ab-midterm-2` | Calculus_AB_Midterm_Units_5-8.pdf and its answer key | 13 + 5 |
| `ab-final` | Calculus_AB_Final_Exam.pdf and its answer key | 10 + 5 |
| `bc-final` | Calculus_BC_Final_Exam.pdf and its answer key | 13 + 7 |

Each folder stands alone:

- `main.typ` (or `exam.typ` and `key.typ`, or `main_exam.typ` and `main_key.typ`) is the file to compile. It includes the other `.typ` files.
- `tpl.typ` holds the page style and the shared macros.
- `l01.typ`, `l02.typ`, ... are the lessons. `toolkit.typ`, `summary.typ` and `review.typ` are the opening toolkit, the quick reference and the mixed review. `answers.typ` and `ans_*.typ` are the answers.
- `fig/` holds the figures as SVG files.
- `src/` holds the figure scripts (`figs*.py`), their helper library (`figlib.py`) and the build script.

## Setup

Python 3.13 with these packages:

```
pip install typst==0.15.2 pypdfium2 pillow pypdf matplotlib==3.11.2 numpy scipy
```

The `typst` package contains the compiler, so no separate Typst install is needed.

Fonts: nothing to install. The text uses New Computer Modern, which comes with Typst. The figures use Computer Modern and DejaVu Serif, which come with matplotlib.

## Build

Run these from `calculus/src/`.

Handouts (writes `out.pdf` in the handout folder, and page previews in `pages/`):

```
python handout01/src/render.py
```

Use the same command for `handout02` to `handout12`.

Exams:

```
python ab-midterm-1/src/build.py exam
python ab-midterm-1/src/build.py key
python ab-midterm-2/src/render.py exam key
python ab-final/src/render.py
python ab-final/src/split.py
python bc-final/build.py
```

The two midterms and the BC final write `exam.pdf` and `key.pdf` in their own folders. For the AB final, `render.py` writes one `out.pdf`, and `split.py` cuts it into the exam and the answer key.

To compile without the build script, set the Typst root to the folder itself, because the figures are loaded from `/fig/`:

```
python -c "import typst; typst.compile('handout01/main.typ', output='handout01/out.pdf', root='handout01')"
```

## Figures

The SVG files are already in `fig/`, so this step is only needed after changing a figure. Run every `figs*.py` script in the folder's `src/`:

```
python handout01/src/figs.py
python handout08/src/figs_A.py
```

Handouts 1 to 3 and the exams have one `figs.py`. The other handouts have `figs_A.py`, `figs_B.py` and so on. Each script writes into `fig/`.

## Notes

- Build output (PDFs, previews) is ignored by Git in this folder. The finished PDFs are in `calculus/` and `calculus/exams/`.
- The published Handout 12 PDF was compiled with `typst==0.15.0`. Version 0.15.2 gives the same text and page breaks, with small shifts in a few boxes and labels.
