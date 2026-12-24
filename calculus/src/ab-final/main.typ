#import "tpl.typ": *

#set document(title: "AP Calculus AB Final Exam")
#let runhead = state("runhead", "Final Exam")
#set page(
  paper: "us-letter",
  margin: (x: 0.85in, top: 0.95in, bottom: 0.85in),
  header: context {
    if here().page() > 1 {
      set text(size: 8.5pt, fill: gray-c)
      [AP Calculus AB #h(1fr) #runhead.get()]
      v(-6pt)
      line(length: 100%, stroke: 0.4pt + rgb("#c5ced6"))
    }
  },
  footer: context {
    if here().page() > 1 {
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
#show grid: it => block(breakable: false, it)
#set enum(spacing: 0.9em)
#set list(spacing: 0.75em, indent: 4pt)
#show table: set text(size: 10.5pt)

#let banner(title, sub) = {
  block(width: 100%, fill: rgb("#2c3e50"), inset: (x: 14pt, y: 11pt), radius: 4pt, below: 8pt)[
    #set text(fill: white)
    #text(size: 15pt, weight: "bold")[#title]
    #v(-3pt)
    #text(size: 10pt)[#sub]
  ]
}
#let mc(q, a, b, c, d, wide: false, stack: false) = block(breakable: false)[#q #v(2pt) #if stack { grid(columns: 1, row-gutter: 6pt, [(A) #a], [(B) #b], [(C) #c], [(D) #d]) } else if wide { choices2(a, b, c, d) } else { choices(a, b, c, d) }]
#let frq(n, pts, body) = block(width: 100%, above: 4pt, below: 8pt, breakable: true)[#block(sticky: true, below: 8pt, text(weight: "bold", fill: accent, size: 12pt)[Question #n] + h(6pt) + text(size: 9.5pt, fill: gray-c)[(#pts points)]) #body]
#let work(h) = block(width: 100%, height: h, above: 4pt, below: 8pt, stroke: (left: 0.6pt + rgb("#c5ced6")), inset: (left: 6pt, top: 2pt), text(size: 8.5pt, fill: gray-c)[Work space])

// ---------------- Cover ----------------
#v(0.5in)
#align(center)[
  #text(size: 13pt, fill: gray-c, tracking: 2pt, weight: "bold")[AP CALCULUS AB]
  #v(10pt)
  #text(size: 32pt, weight: "bold", fill: accent)[Final Exam]
  #v(2pt)
  #text(size: 15pt, fill: gray-c)[Units 1 to 8 #h(6pt) | #h(6pt) Total time: 1 hour 57 minutes]
  #v(20pt)
  #line(length: 50%, stroke: 1pt + accent)
]
#v(14pt)
#align(center, table(
  columns: (auto, auto, auto, auto, auto),
  align: center + horizon, inset: (x: 9pt, y: 7pt), stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if y == 0 { accent-light } else { none },
  [*Section*], [*Questions*], [*Time*], [*Graphing calculator*], [*Weight*],
  [I, Part A: Multiple choice], [1 to 17], [36 minutes], [Not allowed], table.cell(rowspan: 2)[50%],
  [I, Part B: Multiple choice], [18 to 24], [21 minutes], [Required],
  [II, Part A: Free response], [Question 1], [15 minutes], [Required], table.cell(rowspan: 2)[50%],
  [II, Part B: Free response], [Questions 2 to 4], [45 minutes], [Not allowed],
))
#v(10pt)
#block(width: 100%, fill: accent-light, inset: 14pt, radius: 4pt)[
  #set par(justify: false)
  #text(weight: "bold", fill: accent)[Instructions]
  #v(2pt)
  - Each multiple-choice question has exactly one correct answer. Circle your answers on the answer sheet at the end of Section I. There is no penalty for a wrong answer, so answer every question.
  - A graphing calculator is required in Section I, Part B and in Section II, Part A, and is not allowed in the other two parts. Use *radian mode*. Unless a question says otherwise, give decimal answers correct to *three decimal places*.
  - In Section II, show all of your work. Write the integral, derivative, or equation that you use before the final number, and give *units* with every answer in context. An answer with no supporting work may earn no credit.
  - Unless a question says otherwise, the domain of a function $f$ is the set of all real numbers $x$ for which $f(x)$ is a real number. An inverse trigonometric function may be written either way: $arcsin x = sin^(-1) x$.
  - Each multiple-choice question is worth 1 point (24 points). Each free-response question is worth 9 points (36 points). Score $= display(50/24) dot ("MC points") + display(50/36) dot ("FR points")$, out of 100.
]
#v(1fr)
#align(center, text(size: 10.5pt, fill: gray-c)[Name: #box(width: 2.4in, repeat[\_]) #h(20pt) Date: #box(width: 1.3in, repeat[\_])])

// ---------------- Section I Part A ----------------
#runhead.update("Section I, Part A: No Calculator")
#pagebreak()
#banner([Section I, Part A: Multiple Choice], [17 questions #h(4pt) | #h(4pt) 36 minutes #h(4pt) | #h(4pt) No calculator])

#set enum(numbering: "1.", spacing: 2.6em)
+ #mc([What is $display(lim_(x -> infinity) (6x^3 - 4x^2 + 5)/(1 + 3x - 2x^3))$?], [$-3$], [$0$], [$3$], [$6$])
+ #mc([What is $display(lim_(x -> -4) (x^2 + x - 12)/(x^2 + 4x))$?], [$-display(7/4)$], [$0$], [$display(7/4)$], [nonexistent])
+ #mc([If $f(x) = x^2 cos x$, then $f'(pi) =$], [$-pi^2$], [$-2pi$], [$2pi$], [$pi^2$])
+ #mc([$display(integral_1^8 (root(3, x) - 3/x^2) dif x) =$], [$display(69/8)$], [$display(45/4)$], [$display(111/8)$], [$15$])
+ #mc([Let $f$ be the function defined by $f(x) = cases(a x^2 + 1 & "for" x < 2, 5x - a & "for" x >= 2)$. For what value of $a$ is $f$ continuous at $x = 2$?], [$1$], [$display(9/5)$], [$display(9/4)$], [$3$])
+ #mc([If $display(integral_1^5 f(x) dif x) = 7$ and $display(integral_3^5 f(x) dif x) = -2$, what is the value of $display(integral_1^3 (2f(x) + 1) dif x)$?], [$12$], [$18$], [$19$], [$20$])
+ #mc([If $f(x) = arctan(3x)$, then $f'(display(1/3)) =$], [$display(1/2)$], [$display(3/4)$], [$display(3/2)$], [$3$])
+ #mc([What is $display(lim_(h -> 0) (sqrt(9 + h) - 3)/h)$?], [$-display(1/6)$], [$0$], [$display(1/9)$], [$display(1/6)$])
+ #mc([The point $(1, 2)$ lies on the curve $x^2 + x y + y^2 = 7$. What is the value of $display((d y)/(d x))$ at this point?], [$-display(5/4)$], [$-1$], [$-display(4/5)$], [$display(4/5)$])
+ #mc([Let $f(x) = display((x^2 - 1)/(x^2 - 3x + 2))$. Which of the following describes the discontinuities of $f$?], [vertical asymptotes at $x = 1$ and $x = 2$], [removable discontinuities at $x = 1$ and $x = 2$], [a removable discontinuity at $x = 2$ and a vertical asymptote at $x = 1$], [a removable discontinuity at $x = 1$ and a vertical asymptote at $x = 2$], stack: true)
+ #block(breakable: false)[The function $f$ is differentiable and one-to-one. Selected values of $f$ and $f'$ are given in the table. If $g$ is the inverse function of $f$, what is $g'(7)$?
  #v(2pt)
  #vtable(([$x$], [$1$], [$2$], [$3$], [$4$]), ([$f(x)$], [$2$], [$5$], [$7$], [$10$]), ([$f'(x)$], [$4$], [$3$], [$5$], [$2$]))
  #choices([$display(1/5)$], [$display(1/3)$], [$display(1/2)$], [$5$])]
+ #mc([$display(integral_0^(pi/3) sin x cos^2 x dif x) =$], [$display(1/24)$], [$display(7/24)$], [$display(1/3)$], [$display(7/8)$])
+ #mc([If $f(x) = sin^3 (2x)$, then $f'(display(pi/6)) =$], [$display(3/8)$], [$display(9/8)$], [$display((3 sqrt(3))/4)$], [$display(9/4)$])
+ #mc([Let $f(x) = x^3 - 3x$. What value of $c$ satisfies the conclusion of the Mean Value Theorem for $f$ on the interval $[0, 2]$?], [$display(sqrt(3)/3)$], [$display((2 sqrt(3))/3)$], [$sqrt(2)$], [$sqrt(3)$])
+ #mc([Let $f(x) = x^4 - 6x^3 + 12x^2 - 5x + 1$. On which of the following intervals is the graph of $f$ concave down?], [$(1, 2)$ only], [$(0, 3)$ only], [$(-infinity, 1)$ and $(2, infinity)$], [$(-infinity, 0)$ only], wide: true)
+ #mc([The function $f$ is continuous on the closed interval $[1, 5]$, with $f(1) = 4$, $f(3) = -2$, and $f(5) = 6$. Which of the following must be true?], [$f(2) = 1$], [The equation $f(x) = 0$ has at least two solutions in $[1, 5]$.], [The equation $f(x) = 0$ has exactly two solutions in $[1, 5]$.], [$f(x) = 7$ for some $x$ in $[1, 5]$.], stack: true)
+ #mc([What is $display(lim_(x -> 0) (1 - cos(4x))/(x sin x))$?], [$0$], [$2$], [$4$], [$8$])

#v(8pt)
#align(center, text(size: 10pt, fill: gray-c, style: "italic")[End of Part A. Do not go on to Part B until you are told to do so.])

// ---------------- Section I Part B ----------------
#runhead.update("Section I, Part B: Calculator")
#pagebreak()
#banner([Section I, Part B: Multiple Choice], [7 questions #h(4pt) | #h(4pt) 21 minutes #h(4pt) | #h(4pt) Graphing calculator required])
#text(size: 10pt, fill: gray-c, style: "italic")[If the exact answer is not one of the choices, pick the choice closest to it.]

#set enum(numbering: "1.", start: 18, spacing: 1.75em)
+ #mc([Let $F$ be a function such that $F'(x) = ln(x^2 + 2)$ and $F(1) = 3$. What is the value of $F(4)$?], [$5.890$], [$6.204$], [$9.204$], [$11.671$])
+ #mc([A snowball keeps the shape of a sphere as it melts. Its volume decreases at the constant rate of $6$ cubic centimeters per minute. At the instant when its radius is $3.5$ centimeters, at what rate is its surface area changing, in square centimeters per minute? (The volume of a sphere is $V = display(4/3) pi r^3$ and its surface area is $S = 4 pi r^2$.)], [$-3.429$], [$-1.714$], [$-0.429$], [$-0.039$])
+ #mc([The derivative of a function $f$ is $f'(x) = e^(sin x) - 1.5$ for $0 < x < 2pi$. At what value of $x$ does $f$ have a relative maximum?], [$0.405$], [$0.417$], [$1.571$], [$2.724$])
+ #mc([A particle moves along the $x$-axis with velocity $v(t) = ln(1 + t^2) - 1.2$ for $0 <= t <= 3$. What is the total distance traveled by the particle from $t = 0$ to $t = 3$?], [$0.194$], [$1.523$], [$1.939$], [$3.406$])
+ #mc([Let $g(x) = display(integral_0^x sqrt(4 + t^3) dif t)$ for $x >= 0$. For what value of $x$ is $g(x) = 5$?], [$1.710$], [$2.051$], [$2.500$], [$2.759$])
+ #mc([What is the area of the region enclosed by the graphs of $y = 3 - x^2$ and $y = 2^x$?], [$1.224$], [$3.694$], [$6.115$], [$7.388$])
+ #mc([Let $R$ be the region bounded by the graph of $y = display(2/(1 + x^2))$, the $x$-axis, the $y$-axis, and the vertical line $x = 2$. What is the volume of the solid generated when $R$ is revolved about the horizontal line $y = -1$?], [$7.443$], [$9.470$], [$23.383$], [$29.666$])

#v(8pt)
#align(center, text(size: 10pt, fill: gray-c, style: "italic")[End of Part B. Record your answers on the answer sheet on the next page.])

#runhead.update("Section I: Answer Sheet")
#pagebreak()
#banner([Section I Answer Sheet], [Circle one letter for each question. Each correct answer earns 1 point.])
#v(6pt)
#let bub(l) = box(width: 18pt, height: 18pt, radius: 9pt, stroke: 0.7pt + gray-c, align(center + horizon, text(size: 9.5pt, fill: gray-c, l)))
#let row(i) = ([*#i*], ..("A", "B", "C", "D").map(bub))
#align(center, grid(columns: 2, column-gutter: 46pt,
  table(columns: 5, align: center + horizon, inset: (x: 7pt, y: 7pt), stroke: none, ..range(1, 13).map(row).flatten()),
  table(columns: 5, align: center + horizon, inset: (x: 7pt, y: 7pt), stroke: none, ..range(13, 25).map(row).flatten())))
#v(16pt)
#align(center, block(width: 70%, stroke: 0.6pt + rgb("#9aa7b4"), inset: 12pt, radius: 4pt)[Part A correct: #box(width: 0.7in, repeat[\_]) of 17 #h(18pt) Part B correct: #box(width: 0.7in, repeat[\_]) of 7])

// ---------------- Section II Part A ----------------
#runhead.update("Section II, Part A: Calculator")
#pagebreak()
#banner([Section II, Part A: Free Response], [1 question #h(4pt) | #h(4pt) 15 minutes #h(4pt) | #h(4pt) Graphing calculator required])
#set enum(numbering: "(a)", spacing: 0.9em, start: 1)

#frq(1, 9)[
  An indoor ice-skating rink is open for a holiday session. For $0 <= t <= 8$, where $t$ is the number of hours after the session starts, skaters come onto the ice at the rate
  $ E(t) = 150 + 80 sin(display((pi t)/7)) "skaters per hour" $
  and skaters leave the ice at the rate $L(t) = 18t + 40$ skaters per hour. At time $t = 0$, a skating class of $35$ skaters is already on the ice.
  + How many skaters come onto the ice during the time interval $0 <= t <= 8$?
    #work(1.1in)
  + Is the number of skaters on the ice increasing or decreasing at time $t = 6$? Give a reason for your answer.
    #work(1.15in)
  + Find $E'(3)$. Using correct units, explain the meaning of $E'(3)$ in the context of the problem.
    #work(1.15in)
  + At what time $t$, for $0 <= t <= 8$, is the number of skaters on the ice the greatest? Find this greatest number of skaters. Justify your answer.
    #work(1.45in)
]

// ---------------- Section II Part B ----------------
#runhead.update("Section II, Part B: No Calculator")
#pagebreak()
#banner([Section II, Part B: Free Response], [3 questions #h(4pt) | #h(4pt) 45 minutes #h(4pt) | #h(4pt) No calculator])
#set enum(numbering: "(a)", start: 1)

#frq(2, 9)[
  A drone moves straight up and down above a field. Its vertical velocity is given by a twice-differentiable function $v$, where $v(t)$ is measured in meters per second and $t$ is measured in seconds. A positive velocity means the drone is moving up. Selected values of $v(t)$ are shown in the table.
  #vtable(([$t$ (seconds)], [$0$], [$3$], [$7$], [$10$], [$15$]), ([$v(t)$ (meters per second)], [$2$], [$8$], [$5$], [$-1$], [$4$]))
  + Use the data in the table to estimate $v'(5)$. Show the computation that leads to your answer, and give units.
    #work(0.9in)
  + Must there be a time $t$, for $7 < t < 10$, at which $v'(t) = -2$? Justify your answer.
    #work(1.0in)
  + Use a right Riemann sum with the four subintervals indicated by the table to approximate $inline(integral_0^15 v(t) dif t)$. Using correct units, explain the meaning of $inline(integral_0^15 v(t) dif t)$ in the context of the problem.
    #work(1.2in)
  + The drone is $12$ meters above the field at time $t = 0$. Use your answer from part (c) to estimate the height of the drone at $t = 15$. Then, given that $v'(10) = 2$, decide whether the speed of the drone is increasing or decreasing at $t = 10$. Give a reason for your answer.
    #work(1.2in)
]

#pagebreak()
#frq(3, 9)[
  #grid(columns: (1fr, 44%), column-gutter: 14pt, align: (top, horizon),
  [The graph of the continuous function $f$ on the closed interval $[-4, 4]$ is shown at the right. On $[-4, -2]$ the graph is a quarter of a circle with center $(-2, 0)$ and radius $2$. On $[-2, 2]$ and on $[2, 4]$ the graph is a line segment. Let $g$ be the function defined by
  $ g(x) = integral_0^x f(t) dif t. $],
  fig("frq3", width: 100%, caption: [The graph of $f$ for Question 3.]))
  + Find $g(3)$ and $g(-2)$.
    #work(1.0in)
  + Find the absolute minimum value of $g$ on the interval $[-4, 4]$. Justify your answer.
    #work(1.35in)
  + Find the $x$-coordinate of each point of inflection of the graph of $g$ on the open interval $(-4, 4)$. Give a reason for your answer.
    #work(1.0in)
  + Let $h(x) = x dot g(x)$. Find $h'(2)$.
    #work(0.9in)
]

#pagebreak()
#frq(4, 9)[
  #grid(columns: (1fr, 27%), column-gutter: 14pt, align: (top, horizon),
  [Consider the differential equation
  $ (d y)/(d x) = 2x(3 - y). $
  + On the axes provided, sketch a slope field for the given differential equation at the nine points indicated.],
  fig("frq4", width: 100%, caption: [Axes for part (a).]))
  #work(0.35in)
  #set enum(start: 2)
  + Let $y = f(x)$ be the particular solution to the differential equation with the initial condition $f(1) = 1$. Write an equation for the line tangent to the graph of $f$ at $x = 1$, and use it to approximate $f(1.2)$.
    #work(0.95in)
  + Find $display((d^2 y)/(d x^2))$ in terms of $x$ and $y$. Is the approximation in part (b) an overestimate or an underestimate of $f(1.2)$? Give a reason for your answer.
    #work(1.2in)
  + Find $y = f(x)$, the particular solution to the differential equation with the initial condition $f(1) = 1$.
    #work(1.25in)
]


#runhead.update("Final Exam: Answer Key")
#pagebreak()
#counter(page).update(1)
#include "key.typ"
