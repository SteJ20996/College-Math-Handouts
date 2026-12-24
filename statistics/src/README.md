# Statistics handouts and exams: source

Python source that builds the Statistics PDFs in this repository.

| Folder | Builds |
|---|---|
| handout01 … handout10 | Statistics_Handout_01 … _10 |
| midterm1 | Statistics_Midterm_1_Handouts_1-5 |
| midterm2 | Statistics_Midterm_2_Handouts_6-10 |
| final | Statistics_Final_Exam_Handouts_1-10 |

## Requirements

- Python 3.11 or newer
- `pip install numpy scipy matplotlib reportlab pillow statsmodels` (statsmodels is only for the final exam; some scripts in `checks/` also need `pymupdf`)
- Fonts: Liberation (Serif, Sans, Mono) and DejaVu Sans, at the system paths set near the top of each `lib.py` (on Debian/Ubuntu: `apt install fonts-liberation fonts-dejavu-core`)

## Build

Run inside one folder:

```
python3 figures.py   # writes figure PNGs to a temporary build folder (skip if there is no figures.py, as in handout01)
python3 build.py     # writes the PDF
```

The PDF is written next to `build.py`. To write it elsewhere, pass a path: `python3 build.py out.pdf`.
`checks/` holds the scripts used to re-solve every answer and find blank space; they are not needed for a build.

## Images and data

Figures are drawn from each document's own data. The few photographs (midterm2/images, final/img) come from the scikit-image sample images, each with the license recorded in that package (public domain, CC0, or "no known copyright restrictions" for the coin photo); each exam's credits page (built from `back.py` or `content_k.py`) lists the source and license. Real data sets (Mauna Loa CO2, U.S. Census) are credited the same way.
