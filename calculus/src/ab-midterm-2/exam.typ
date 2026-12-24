#import "head.typ": *
#show: setup.with("Midterm Exam, Units 5 to 8")

#v(0.25in)
#align(center)[
  #text(size: 13pt, fill: gray-c, tracking: 2pt, weight: "bold")[AP CALCULUS AB]
  #v(10pt)
  #text(size: 30pt, weight: "bold", fill: accent)[Midterm Exam]
  #v(2pt)
  #text(size: 17pt, weight: "bold", fill: accent)[Units 5 to 8]
  #v(4pt)
  #text(size: 12.5pt, fill: gray-c)[Analytical Applications of Differentiation · Integration and Accumulation of Change · Differential Equations · Applications of Integration]
  #v(20pt)
  #line(length: 50%, stroke: 1pt + accent)
]
#v(14pt)
#align(center, table(columns: (auto, auto, auto, auto, auto), inset: (x: 9pt, y: 6pt), align: center + horizon,
  stroke: 0.5pt + rgb("#9aa7b4"), fill: (x, y) => if y == 0 { accent-light } else { none },
  [*Section*], [*Questions*], [*Time*], [*Calculator*], [*Points*],
  [I, Part A: multiple choice], [1 to 15], [30 minutes], [not allowed], [30],
  [I, Part B: multiple choice], [16 to 23], [20 minutes], [required], [16],
  [II, Part A: free response], [1 and 2], [30 minutes], [required], [18],
  [II, Part B: free response], [3 and 4], [30 minutes], [not allowed], [18],
  [*Total*], [*27*], [*110 minutes*], [], [*82*],
))
#v(30pt)
#align(center, text(size: 10pt, fill: gray-c)[Name: #box(width: 2.2in, repeat[\_]) #h(20pt) Date: #box(width: 1.2in, repeat[\_]) #h(20pt) Score: #box(width: 0.6in, repeat[\_]) / 82])

#v(1fr)
#align(center, text(size: 10pt, fill: gray-c)[Do not open this exam until you are told to begin.])
#pagebreak()
#align(center, block(width: 86%, fill: accent-light, inset: 14pt, radius: 4pt)[
  #set align(left)
  #set par(justify: false)
  #text(weight: "bold", fill: accent)[Instructions]
  #v(2pt)
  - The whole exam takes about two hours: 110 minutes of working time plus a few minutes between parts. Do the parts in order. Put the calculator away for the parts marked "not allowed".
  - *Multiple choice:* each question is worth 2 points. There is no penalty for a wrong answer, so answer every question. Write your answers on the answer sheet below.
  - *Free response:* each question is worth 9 points. Show your work in the space after each part. Answers without supporting work may not earn credit.
  - On calculator questions, write the integral or equation you evaluate before the number. Give decimal answers correct to three decimal places, and use radian mode.
  - Every graph in this exam was drawn for this exam from its own functions and values.
  - Unless a question says otherwise, the domain of a function $f$ is the set of all real numbers $x$ for which $f(x)$ is a real number.
])
#v(10pt)
#block(breakable: false)[
== Section I Answer Sheet
Write the letter of your answer for each question.
#v(4pt)
#align(center, table(columns: 12, inset: (x: 8pt, y: 7pt), align: center + horizon, stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if y == 0 or y == 2 { accent-light } else { none },
  ..range(1, 13).map(i => [*#i*]), ..range(1, 13).map(i => [#h(14pt)]),
  ..range(13, 24).map(i => [*#i*]), table.cell(rowspan: 2, fill: rgb("#d5dbe0"))[], ..range(13, 24).map(i => [#h(14pt)]),
))]


#include "questions.typ"
