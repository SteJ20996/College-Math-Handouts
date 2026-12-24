#import "preamble.typ": *
#show: setup.with("Final Exam")

#v(0in)
#align(center)[
  #text(size: 13pt, fill: gray-c, tracking: 2pt, weight: "bold")[AP CALCULUS BC]
  #v(10pt)
  #text(size: 30pt, weight: "bold", fill: accent)[Final Exam]
  #v(4pt)
  #text(size: 14pt, fill: gray-c)[Units 1 to 10 #h(6pt) · #h(6pt) Two hours]
  #v(20pt)
  #line(length: 50%, stroke: 1pt + accent)
]
#v(12pt)
#align(center, text(size: 11pt)[Name: #box(width: 2.6in, repeat[\_]) #h(20pt) Date: #box(width: 1.3in, repeat[\_])])
#v(12pt)

#[
#set par(justify: false)
#set text(size: 10pt)
#align(center, table(
  columns: (0.85in, 2.0in, 0.85in, 2.15in, 0.8in),
  align: center + horizon, inset: (x: 5pt, y: 6pt), stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if y == 0 { accent-light } else { none },
  [*Section*], [*Questions*], [*Time*], [*Calculator*], [*Weight*],
  [I, Part A], [18 multiple choice (1–18)], [38 min], [Not allowed], [$34.6%$],
  [I, Part B], [8 multiple choice (19–26)], [22 min], [Graphing calculator required], [$15.4%$],
  [II, Part A], [1 free response (Q1)], [15 min], [Graphing calculator required], [$12.5%$],
  [II, Part B], [3 free response (Q2–Q4)], [45 min], [Not allowed], [$37.5%$],
  [*Total*], [*30 questions*], [*120 min*], [], [$100%$],
))
]

#v(10pt)
#block(width: 100%, fill: accent-light, inset: 12pt, radius: 4pt)[
  #set par(justify: false)
  #set text(size: 10.5pt)
  #set list(spacing: 0.6em)
  #text(weight: "bold", fill: accent)[Instructions]
  #v(2pt)
  - This exam has the same four parts as the AP Calculus BC exam, in the same order, with fewer questions so that it fits in two hours.
  - In Section I, choose the best answer for each question. There is no penalty for a wrong answer, so answer every question.
  - In Section II, show all of your work. Answers without supporting work may not earn credit. Write any expression that you evaluate on a calculator.
  - Use radian mode. On calculator questions, give decimal answers correct to three decimal places unless a question says otherwise.
  - Unless a question says otherwise, the domain of a function $f$ is the set of all real numbers $x$ for which $f(x)$ is a real number.
  - When a time limit ends, put down your calculator if the next part does not allow one. You may not go back to an earlier part.
]

#v(1fr)
#align(center, table(
  columns: (auto, auto, auto, auto, auto, auto),
  align: center + horizon, inset: (x: 9pt, y: 6pt), stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if y == 0 { accent-light } else { none },
  [*For the grader*], [*Section I*], [*Q1*], [*Q2*], [*Q3*], [*Q4*],
  [Score], [#h(28pt) / 26], [#h(14pt) / 9], [#h(14pt) / 9], [#h(14pt) / 9], [#h(14pt) / 9],
))
#v(4pt)
#align(center, text(size: 9.5pt, fill: gray-c)[Total out of 72: #h(4pt) $display(36/26) times$ (Section I) $+$ (Section II) $=$ #box(width: 0.8in, repeat[\_])])

#include "exam_s1.typ"
#include "exam_s2.typ"
