#import "tpl.typ": *

#set document(title: "AP Calculus BC Handout 11: Sequences, Series, and Convergence Tests")
#set page(
  paper: "us-letter",
  margin: (x: 0.85in, top: 0.95in, bottom: 0.85in),
  header: context {
    if counter(page).get().first() > 1 {
      set text(size: 8.5pt, fill: gray-c)
      [AP Calculus BC #h(1fr) Handout 11: Sequences, Series, and Convergence Tests]
      v(-6pt)
      line(length: 100%, stroke: 0.4pt + rgb("#c5ced6"))
    }
  },
  footer: context {
    if counter(page).get().first() > 1 {
      set text(size: 9pt, fill: gray-c)
      align(center, counter(page).display())
    }
  },
)
#set text(font: "New Computer Modern", size: 11pt, lang: "en")
#set par(justify: true, leading: 0.78em, spacing: 1.05em)
#show math.equation.where(block: false): it => {
  if it.has("label") and it.label == <di> { it } else { box[#math.equation(math.display(it.body), block: false)<di>] }
}
#show math.equation: set text(top-edge: "bounds", bottom-edge: "bounds")
#show math.equation.where(block: true): set block(above: 10pt, below: 10pt)
#show heading.where(level: 1): set text(size: 17pt, weight: "bold")
#show heading.where(level: 2): it => block(above: 14pt, below: 8pt, text(size: 12.5pt, weight: "bold", fill: accent, it.body))
#show heading.where(level: 3): it => block(above: 10pt, below: 6pt, text(size: 11pt, weight: "bold", it.body))
#show grid: it => block(breakable: false, it)
#set enum(spacing: 0.9em)
#set list(spacing: 0.75em, indent: 4pt)
#show table: set text(size: 10.5pt)

// ---------------- Title page ----------------
#v(0.35in)
#align(center)[
  #text(size: 13pt, fill: gray-c, tracking: 2pt, weight: "bold")[AP CALCULUS BC]
  #v(10pt)
  #text(size: 28pt, weight: "bold", fill: accent, hyphenate: false)[Sequences, Infinite Series, \ and Convergence Tests]
  #v(4pt)
  #text(size: 16pt, weight: "bold", fill: accent)[From Lists of Numbers to Infinite Sums]
  #v(6pt)
  #text(size: 15pt, fill: gray-c)[Handout 11 of 12]
  #v(26pt)
  #line(length: 50%, stroke: 1pt + accent)
  #v(18pt)
  #block(width: 78%)[
    #set par(justify: false)
    #text(size: 12pt)[A step-by-step guide to sequences and infinite series. You will learn what it means for an endless sum to add up to a number, find the sums of geometric and telescoping series, and decide whether a series converges with the $n$th term test, the integral test, $p$-series, the comparison tests, the alternating series test, and the ratio test. Each lesson starts with a plain explanation, then worked examples with short checks after each new idea, common mistakes, and practice that goes from easy to hard.]
  ]
]
#v(0.15in)
#align(center, block(width: 80%, fill: accent-light, inset: 14pt, radius: 4pt)[
  #set align(left)
  #set par(justify: false)
  #text(weight: "bold", fill: accent)[What is inside]
  #v(2pt)
  - A toolkit of the rules from Handouts 1 to 10 that you will need
  - 13 lessons: sequences, series and partial sums, geometric and telescoping series, every AP convergence test, absolute and conditional convergence, the error bound, and choosing a test
  - Short Check stops inside every lesson, right after each new idea
  - A mixed Practice set at the end of every lesson
  - A two-page quick-reference summary
  - An AP-style mixed review (multiple choice and free response)
  - Full answers and solutions at the back
])
#v(1fr)
#align(center, text(size: 10pt, fill: gray-c)[Name: #box(width: 2.2in, repeat[\_]) #h(20pt) Date: #box(width: 1.2in, repeat[\_])])

#pagebreak()

// ---------------- How to use + contents ----------------
#heading(level: 1, outlined: false)[How to Use This Handout]
#v(4pt)
Handouts 1 to 8 covered the whole AP Calculus AB course. Handouts 9 to 12 add the topics that are only on the AP Calculus BC exam. This handout is about adding up *infinitely many numbers*. Lessons 1 and 2 study *sequences*, endless lists of numbers, and their limits. Lessons 3 and 4 define an *infinite series* as the limit of its partial sums and find the exact sums of telescoping and geometric series. Lessons 5 to 10 give the tests that decide whether a series converges (adds up to a number) or diverges: the $n$th term test, the integral test, $p$-series, the comparison tests, the alternating series test, and the ratio test. Lessons 11 to 13 cover absolute and conditional convergence, the error of an alternating partial sum, and how to pick the right test. Handout 12 uses these tests on power series. Read the Toolkit first.

#keybox(title: "How each lesson works")[
  + *Read the explanation.* Short paragraphs, one idea at a time.
  + *Study the worked examples.* Cover the solution and try each one yourself first.
  + *Stop at every Check box.* Each one comes right after a new idea. Do these few problems before you read on, and check them in the back.
  + *Read the Common Mistakes box.* These are the errors that cost the most points on tests.
  + *Do the Practice set at the end.* Problems start easy and get harder. Check your answers in the back after each set, not after each problem.
]

#tipbox(title: "Calculator policy")[
  Problems are meant to be done *without a calculator* unless they carry the #calc label. On the AP exam, about one third of the multiple-choice questions and one third of the free-response questions allow a graphing calculator. On calculator questions, write the expression you evaluate. Always use *radian mode*.
]

#v(2pt)
#show outline.entry: set block(spacing: 0.3em)
#outline(title: [Contents], depth: 1, indent: 0pt)

#include "toolkit.typ"
#include "l01.typ"
#include "l02.typ"
#include "l03.typ"
#include "l04.typ"
#include "l05.typ"
#include "l06.typ"
#include "l07.typ"
#include "l08.typ"
#include "l09.typ"
#include "l10.typ"
#include "l11.typ"
#include "l12.typ"
#include "l13.typ"
#include "summary.typ"
#include "review.typ"
#include "answers.typ"
