# College-Math-Handouts

Handouts for three college-level math courses, written for students who are new to each subject. Every handout is in English and has worked examples, practice problems after each new idea, and answers at the back. Each subject also has midterm and final exams with answers, in its exams/ folder.

| Folder | Course | Contents |
|---|---|---|
| [calculus/](calculus/) | AP Calculus AB (1–8) and BC (9–12) | 12 handouts, 4 exams with answer keys |
| [statistics/](statistics/) | Statistics (AP Statistics scope) | 10 handouts, 3 exams with answers |
| [linear-algebra/](linear-algebra/) | Introductory Linear Algebra | 8 handouts, 3 exams with answer keys |

## Source files

Each subject folder has a `src/` folder with the source for every handout and exam, one subfolder each. Each `src/README.md` lists the requirements and full build steps.

| Subject | Written in | Source | How to build one handout |
|---|---|---|---|
| Calculus | Typst (figures: Python/matplotlib SVG) | [calculus/src/](calculus/src/README.md) | From `calculus/src/`: `python handout01/src/render.py` |
| Statistics | Python (ReportLab, matplotlib) | [statistics/src/](statistics/src/README.md) | In one folder: `python3 figures.py` then `python3 build.py` |
| Linear Algebra | LaTeX (figures: Python/matplotlib) | [linear-algebra/src/](linear-algebra/src/README.md) | In one folder: `mkdir -p fig`, `python3 figs.py`, then `latexmk -pdf main.tex` |

## Calculus

| No. | Course | Title | Pages |
|---|---|---|---|
| 1 | AB | [Limits and Continuity](calculus/Calculus_AB_Handout_01_Limits_and_Continuity.pdf) | 62 |
| 2 | AB | [The Derivative: Definition and Basic Rules](calculus/Calculus_AB_Handout_02_Derivative_Definition_and_Basic_Rules.pdf) | 60 |
| 3 | AB | [The Chain Rule: Composite, Implicit, and Inverse Functions](calculus/Calculus_AB_Handout_03_Chain_Implicit_and_Inverse.pdf) | 63 |
| 4 | AB | [Contextual Applications of Differentiation](calculus/Calculus_AB_Handout_04_Contextual_Applications.pdf) | 81 |
| 5 | AB | [Analytical Applications of Differentiation](calculus/Calculus_AB_Handout_05_Analytical_Applications.pdf) | 105 |
| 6 | AB | [Integration and Accumulation of Change](calculus/Calculus_AB_Handout_06_Integration_and_Accumulation.pdf) | 102 |
| 7 | AB | [Differential Equations](calculus/Calculus_AB_Handout_07_Differential_Equations.pdf) | 99 |
| 8 | AB | [Applications of Integration](calculus/Calculus_AB_Handout_08_Applications_of_Integration.pdf) | 127 |
| 9 | BC | [BC Topics in Integration and Differential Equations](calculus/Calculus_BC_Handout_09_BC_Topics_in_Units_6-8.pdf) | 127 |
| 10 | BC | [Parametric Equations, Polar Coordinates, and Vector-Valued Functions](calculus/Calculus_BC_Handout_10_Parametric_Polar_and_Vector_Functions.pdf) | 123 |
| 11 | BC | [Sequences, Series, and Convergence Tests](calculus/Calculus_BC_Handout_11_Sequences_Series_and_Convergence_Tests.pdf) | 137 |
| 12 | BC | [Taylor Polynomials and Power Series](calculus/Calculus_BC_Handout_12_Taylor_Polynomials_and_Power_Series.pdf) | 131 |

### Calculus exams

| Exam | Covers | Exam | Answer key |
|---|---|---|---|
| AB Midterm 1 | Handouts 1–4 (Units 1–4) | [Exam](calculus/exams/Calculus_AB_Midterm_Units_1-4.pdf) (11 pp.) | [Key](calculus/exams/Calculus_AB_Midterm_Units_1-4_Answer_Key.pdf) (4 pp.) |
| AB Midterm 2 | Handouts 5–8 (Units 5–8) | [Exam](calculus/exams/Calculus_AB_Midterm_Units_5-8.pdf) (13 pp.) | [Key](calculus/exams/Calculus_AB_Midterm_Units_5-8_Answer_Key.pdf) (5 pp.) |
| AB Final Exam | Handouts 1–8 (Units 1–8) | [Exam](calculus/exams/Calculus_AB_Final_Exam.pdf) (10 pp.) | [Key](calculus/exams/Calculus_AB_Final_Exam_Answer_Key.pdf) (5 pp.) |
| BC Final Exam | Handouts 1–12 (AP Units 1–10) | [Exam](calculus/exams/Calculus_BC_Final_Exam.pdf) (13 pp.) | [Key](calculus/exams/Calculus_BC_Final_Exam_Answer_Key.pdf) (7 pp.) |

## Statistics

| No. | Title | Pages |
|---|---|---|
| 1 | [Exploring One-Variable Data](statistics/Statistics_Handout_01_One_Variable_Data.pdf) | 36 |
| 2 | [Measuring Position and the Normal Distribution](statistics/Statistics_Handout_02_Normal_Distribution.pdf) | 36 |
| 3 | [Two-Variable Data and Regression](statistics/Statistics_Handout_03_Two_Variable_Data_and_Regression.pdf) | 36 |
| 4 | [Collecting Data](statistics/Statistics_Handout_04_Collecting_Data.pdf) | 36 |
| 5 | [Probability](statistics/Statistics_Handout_05_Probability.pdf) | 34 |
| 6 | [Random Variables, Binomial and Geometric Distributions](statistics/Statistics_Handout_06_Random_Variables_Binomial_Geometric.pdf) | 34 |
| 7 | [Sampling Distributions](statistics/Statistics_Handout_07_Sampling_Distributions.pdf) | 28 |
| 8 | [Inference for Proportions](statistics/Statistics_Handout_08_Inference_for_Proportions.pdf) | 33 |
| 9 | [Inference for Means](statistics/Statistics_Handout_09_Inference_for_Means.pdf) | 34 |
| 10 | [Chi-Square Tests and Inference for Slope](statistics/Statistics_Handout_10_Chi_Square_and_Inference_for_Slope.pdf) | 42 |

### Statistics exams

Answers and scoring rubrics are at the back of each exam PDF.

| Exam | Covers | PDF |
|---|---|---|
| Midterm 1 | Handouts 1–5 | [Exam](statistics/exams/Statistics_Midterm_1_Handouts_1-5.pdf) (21 pp.) |
| Midterm 2 | Handouts 6–10 | [Exam](statistics/exams/Statistics_Midterm_2_Handouts_6-10.pdf) (22 pp.) |
| Final Exam | Handouts 1–10 | [Exam](statistics/exams/Statistics_Final_Exam_Handouts_1-10.pdf) (23 pp.) |

## Linear Algebra

| No. | Title | Pages |
|---|---|---|
| 1 | [Linear Systems and Row Reduction](linear-algebra/Linear_Algebra_Handout_01_Linear_Systems_and_Row_Reduction.pdf) | 60 |
| 2 | [Vectors, Span and Linear Independence](linear-algebra/Linear_Algebra_Handout_02_Vectors_Span_and_Independence.pdf) | 66 |
| 3 | [Linear Transformations and Matrix Algebra](linear-algebra/Linear_Algebra_Handout_03_Linear_Transformations_and_Matrix_Algebra.pdf) | 56 |
| 4 | [Inverses and Determinants](linear-algebra/Linear_Algebra_Handout_04_Inverses_and_Determinants.pdf) | 67 |
| 5 | [Vector Spaces, Basis and Dimension](linear-algebra/Linear_Algebra_Handout_05_Vector_Spaces_Basis_and_Dimension.pdf) | 71 |
| 6 | [Eigenvalues and Diagonalization](linear-algebra/Linear_Algebra_Handout_06_Eigenvalues_and_Diagonalization.pdf) | 63 |
| 7 | [Orthogonality and Least Squares](linear-algebra/Linear_Algebra_Handout_07_Orthogonality_and_Least_Squares.pdf) | 60 |
| 8 | [Symmetric Matrices and the Singular Value Decomposition](linear-algebra/Linear_Algebra_Handout_08_Symmetric_Matrices_and_SVD.pdf) | 49 |

### Linear Algebra exams

| Exam | Covers | Exam | Answer key |
|---|---|---|---|
| Midterm 1 | Handouts 1–4 | [Exam](linear-algebra/exams/Linear_Algebra_Midterm_1_Handouts_1-4.pdf) (13 pp.) | [Key](linear-algebra/exams/Linear_Algebra_Midterm_1_Answer_Key.pdf) (13 pp.) |
| Midterm 2 | Handouts 5–8 | [Exam](linear-algebra/exams/Linear_Algebra_Midterm_2_Handouts_5-8.pdf) (12 pp.) | [Key](linear-algebra/exams/Linear_Algebra_Midterm_2_Answer_Key.pdf) (10 pp.) |
| Final Exam | Handouts 1–8 | [Exam](linear-algebra/exams/Linear_Algebra_Final_Exam_Handouts_1-8.pdf) (14 pp.) | [Key](linear-algebra/exams/Linear_Algebra_Final_Exam_Answer_Key.pdf) (15 pp.) |
