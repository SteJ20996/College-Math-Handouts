#import "common.typ": *
#set document(title: "AP Calculus AB Midterm Exam: Units 1-4")
#show: setup.with([Midterm Exam: Units 1 to 4])

// ---------------- Cover ----------------
#v(0.15in)
#align(center)[
  #text(size: 13pt, fill: gray-c, tracking: 2pt, weight: "bold")[AP CALCULUS AB]
  #v(10pt)
  #text(size: 30pt, weight: "bold", fill: accent)[Midterm Exam]
  #v(2pt)
  #text(size: 17pt, weight: "bold", fill: accent)[Units 1 to 4: Limits, Derivatives, and Rates of Change]
  #v(18pt)
  #line(length: 50%, stroke: 1pt + accent)
]
#v(14pt)
#align(center, text(size: 11pt)[Name: #box(width: 2.6in, repeat[\_]) #h(20pt) Date: #box(width: 1.3in, repeat[\_])])
#v(10pt)
#align(center, block(width: 92%)[
  #set align(left)
  #table(
    columns: (1.25fr, 0.9fr, 1fr, 0.8fr, 0.8fr),
    align: (left + horizon, center + horizon, center + horizon, center + horizon, center + horizon),
    inset: (x: 7pt, y: 5pt),
    stroke: 0.5pt + rgb("#9aa7b4"),
    fill: (x, y) => if y == 0 { accent-light } else { none },
    [*Part*], [*Questions*], [*Calculator*], [*Time*], [*Points*],
    [Section I, Part A \ Multiple choice], [1 to 16], [Not allowed], [40 min], [16],
    [Section I, Part B \ Multiple choice], [17 to 24], [Required], [20 min], [8],
    [Section II, Part A \ Free response], [1], [Required], [15 min], [9],
    [Section II, Part B \ Free response], [2 to 4], [Not allowed], [45 min], [27],
    [*Total*], [*28*], [], [*120 min*], [*60*],
  )
])
#v(10pt)
#align(center, block(width: 92%, fill: accent-light, inset: 13pt, radius: 4pt)[
  #set align(left)
  #set par(justify: false)
  #text(weight: "bold", fill: accent)[Instructions]
  #v(2pt)
  - Work the parts in order. Put the calculator away during the two parts marked *Not allowed*.
  - *Multiple choice.* Choose the one best answer and mark it on the answer sheet on the next page. Each question is worth 1 point, and there is no penalty for a wrong answer, so answer every question.
  - *Free response.* Show all of your work. A correct answer with no supporting work may earn little or no credit. Give calculator answers correct to three decimal places, and give units where the question is about a real situation.
  - Unless a question says otherwise, the domain of a function $f$ is the set of all real numbers $x$ for which $f(x)$ is a real number. Angles are in radians.
  - *Score.* As on the AP exam, each section counts for half: \ score out of 100 $= 50 times display("Section I points"/24) + 50 times display("Section II points"/36)$.
])

#pagebreak()

// ---------------- Answer sheet ----------------
#heading(level: 1, outlined: false)[Section I Answer Sheet]
#v(4pt)
Fill in one letter for each question.
#v(8pt)
#let bubble(l) = box(width: 18pt, height: 18pt, radius: 9pt, stroke: 0.7pt + gray-c, align(center + horizon, text(size: 9pt, fill: gray-c, l)))
#let row(n) = (text(weight: "bold")[#n], bubble("A"), bubble("B"), bubble("C"), bubble("D"))
#grid(columns: (1fr, 1fr), column-gutter: 30pt,
  [#text(weight: "bold", fill: accent)[Part A (no calculator)] #v(4pt)
   #table(columns: 5, stroke: none, inset: (x: 6pt, y: 4.5pt), align: center + horizon, ..range(1, 17).map(row).flatten())],
  [#text(weight: "bold", fill: accent)[Part B (calculator)] #v(4pt)
   #table(columns: 5, stroke: none, inset: (x: 6pt, y: 4.5pt), align: center + horizon, ..range(17, 25).map(row).flatten())
   #v(20pt)
   #block(width: 100%, stroke: 0.6pt + gray-c, inset: 10pt, radius: 3pt)[
     #set par(justify: false)
     #text(size: 10pt)[For the teacher] \
     #v(4pt)
     #text(size: 10pt)[Section I: #box(width: 0.5in, repeat[\_]) / 24] \
     #v(4pt)
     #text(size: 10pt)[Section II: #box(width: 0.5in, repeat[\_]) / 36] \
     #v(4pt)
     #text(size: 10pt)[Score: #box(width: 0.5in, repeat[\_]) / 100]
   ]])

// ---------------- Section I Part A ----------------
#sectionhead([Section I, Part A: Multiple Choice], [#nocalc #h(4pt) *Questions 1 to 16. Time: 40 minutes. A calculator may not be used in this part.* Choose the best answer for each question.])

#mc(1, [What is $lim_(x -> 3) (x^2 - 9)/(x^2 - x - 6)$?], [$0$], [$6/5$], [$3/2$], [nonexistent])

#mc(2, [The graph of the function $g$ is shown at the right. What is the value of
  $ lim_(x -> -1) g(x) + lim_(x -> 2^+) g(x) + g(2) ? $], [$3$], [$4$], [$5$], [$6$], wide: true, figure: fig("q02_g", width: 100%))

#mc(3, [What is $lim_(x -> 0) (sin(4x))/(3x)$?], [$0$], [$3/4$], [$1$], [$4/3$])

#mc(4, [What is $lim_(x -> infinity) (5x^3 - 2x)/(4 - 2x^3)$?], [$-5/2$], [$0$], [$5/4$], [$5/2$])

#mc(5, [What is $lim_(h -> 0) (sin(pi/3 + h) - sqrt(3)/2)/h$?], [$-sqrt(3)/2$], [$-1/2$], [$1/2$], [$sqrt(3)/2$])

#mc(6, [Let $f$ be the function defined by
  $ f(x) = cases(k x^2 - 3 & "for" x <= 2, 4x + k & "for" x > 2) $
  where $k$ is a constant. For what value of $k$ is $f$ continuous at $x = 2$?], [$5/3$], [$11/5$], [$11/3$], [$11$])

#mc(7, [The graph of the function $f$ is shown at the right for $-4 <= x <= 5$. At how many values of $x$ in the open interval $-4 < x < 5$ is $f$ not differentiable?], [$1$], [$2$], [$3$], [$4$], wide: true, figure: fig("q07_f", width: 100%), fw: 42%)

#mc(8, [If $y = x^2 e^(3x)$, then $dif y\/dif x =$], [$x e^(3x)(2 + 3x)$], [$x e^(3x)(2 + x)$], [$6x e^(3x)$], [$2x e^(3x)$], wide: true)

#mc(9, [Let $f(x) = (sin x)/(1 + cos x)$. What is $f'(pi/3)$?], [$1/2$], [$2/3$], [$4/3$], [$2$])

#mc(10, [The table gives selected values of the differentiable functions $f$ and $g$ and their derivatives.
  #vtable(([$x$], [$1$], [$2$], [$3$]), ([$f(x)$], [$3$], [$1$], [$2$]), ([$f'(x)$], [$-2$], [$5$], [$4$]), ([$g(x)$], [$2$], [$3$], [$1$]), ([$g'(x)$], [$6$], [$-1$], [$3$]))
  If $h(x) = f(g(x))$, what is $h'(1)$?], [$-12$], [$5$], [$24$], [$30$])

#mc(11, [What is the slope of the line tangent to the curve $x^2 + x y + y^3 = 7$ at the point $(2, 1)$?], [$-1$], [$-1/5$], [$1/5$], [$1$])

#mc(12, [Let $f(x) = x^3 + 3x + 1$, and let $g$ be the inverse function of $f$. What is the value of $g'(5)$?], [$1/78$], [$1/6$], [$6$], [$78$])

#mc(13, [If $y = arcsin(x/2)$, what is the value of $dif y\/dif x$ at $x = 1$?], [$sqrt(3)/3$], [$(2 sqrt(3))/3$], [$sqrt(3)$], [$2$])

#mc(14, [A particle moves along the $x$-axis so that its position at time $t >= 0$ is $x(t) = t e^(-t)$. For which values of $t > 0$ is the speed of the particle increasing?], [$0 < t < 1$ only], [$t > 2$ only], [$1 < t < 2$ only], [$0 < t < 1$ and $t > 2$], wide: true)

#mc(15, [What is $lim_(x -> 0) (e^(3x) - 1 - 3x)/x^2$?], [$0$], [$3/2$], [$3$], [$9/2$])

#mc(16, [Let $f(x) = root(3, x)$. The line tangent to the graph of $f$ at $x = 8$ is used to approximate $root(3, 8.6)$. Which of the following gives the approximation and tells whether the approximation is greater than or less than $root(3, 8.6)$?], [The approximation is $2.05$, which is less than $root(3, 8.6)$.], [The approximation is $2.05$, which is greater than $root(3, 8.6)$.], [The approximation is $2.1$, which is less than $root(3, 8.6)$.], [The approximation is $2.1$, which is greater than $root(3, 8.6)$.], stack: true)

#align(center, text(fill: gray-c, style: "italic")[End of Part A. Do not go on to Part B until you are told to.])

// ---------------- Section I Part B ----------------
#sectionhead([Section I, Part B: Multiple Choice], [#calc #h(4pt) *Questions 17 to 24. Time: 20 minutes. A graphing calculator is required for some questions in this part.* If the exact answer is not one of the choices, pick the choice closest to it.])

#mc(17, [What is $lim_(x -> 0) (2^x - 1)/x$?], [$0$], [$0.301$], [$0.693$], [$1.443$])

#mc(18, [The height $H(t)$ of a plant, in centimeters, is measured $t$ days after the plant is planted. Some of the measurements are shown in the table.
  #vtable(([$t$ (days)], [$0$], [$2$], [$5$], [$9$], [$12$]), ([$H(t)$ (cm)], [$4.0$], [$5.2$], [$7.6$], [$10.0$], [$11.2$]))
  Using the data in the table, what is the best estimate of $H'(7)$?], [$0.6$ cm per day], [$0.8$ cm per day], [$1.2$ cm per day], [$2.4$ cm per day], wide: true)

#mc(19, [The function $f$ is continuous on the closed interval $[0, 4]$. Selected values of $f$ are given in the table.
  #vtable(([$x$], [$0$], [$1$], [$2$], [$3$], [$4$]), ([$f(x)$], [$3$], [$-1$], [$2$], [$2$], [$-2$]))
  What is the least number of solutions that the equation $f(x) = 0$ must have on $[0, 4]$?], [$1$], [$2$], [$3$], [$4$])

#mc(20, [Let $f(x) = sqrt(x) ln(x + 1)$. The line tangent to the graph of $f$ at $x = 3$ crosses the $x$-axis at what value of $x$?], [$-2.882$], [$0.118$], [$2.882$], [$5.882$])

#mc(21, [The amount of a medicine in a patient's blood $t$ hours after a dose is $A(t) = 40 t e^(-0.3 t)$ milligrams. At what rate is the amount of medicine changing at time $t = 5$ hours?], [$-4.463$ mg per hour], [$-0.446$ mg per hour], [$4.463$ mg per hour], [$44.626$ mg per hour], wide: true)

#mc(22, [Let $f(x) = x^3 + x + e^x$, and let $g$ be the inverse function of $f$. What is the value of $g'(5)$?], [$0.004$], [$0.141$], [$1.041$], [$7.082$])

#mc(23, [A particle moves along a line so that its position at time $t$ seconds is $s(t) = display(t^2/4) + 3 sin t$ meters, for $0 <= t <= 6$. What is the position of the particle the first time after $t = 0$ that it changes direction?], [$1.729$ m], [$1.892$ m], [$2.847$ m], [$3.741$ m])

#mc(24, [Water drains out of a tank shaped like a cone with its vertex at the bottom. The tank is $5$ meters tall, and the radius of its top is $3$ meters, as shown. Water leaves the tank at the constant rate of $0.8$ cubic meters per minute. At what rate is the depth $h$ of the water falling when the water is $2.4$ meters deep? #h(2pt) (The volume of a cone is $V = display(1/3) pi r^2 h$.)], [$0.016$ m per min], [$0.028$ m per min], [$0.041$ m per min], [$0.123$ m per min], wide: true, figure: fig("q24_cone", width: 100%), fw: 30%)

#align(center, text(fill: gray-c, style: "italic")[End of Section I.])

// ---------------- Section II ----------------
#let space(h) = v(h)

#sectionhead([Section II, Part A: Free Response], [#calc #h(4pt) *Question 1. Time: 15 minutes. A graphing calculator is required.* Show your set-up, and give answers correct to three decimal places.])

#frq(1, 9)[
  #grid(columns: (1fr, 37%), column-gutter: 14pt, align: (top, horizon),
  [A hot-air balloon is launched from level ground and rises straight up. Its height above the ground $t$ minutes after launch is
  $ h(t) = 30 ln(1 + t^2) "meters", quad 0 <= t <= 10. $
  An observer stands on the ground $150$ meters from the launch point, as shown. Let $theta$ be the angle of elevation from the observer to the balloon.],
  fig("frq1_balloon", width: 100%))
  #qp("a", space: 1.25in)[Find $h'(4)$. Using correct units, explain the meaning of $h'(4)$ in the context of the problem.]
  #qp("b", space: 1.05in)[Is the upward velocity of the balloon increasing or decreasing at time $t = 4$? Give a reason for your answer.]
  #qp("c", space: 1.45in)[Find the rate at which $theta$ is changing at time $t = 4$. Indicate units of measure.]
  #qp("d", space: 1.2in)[Use the line tangent to the graph of $h$ at $t = 4$ to approximate $h(4.2)$. Is this approximation greater than or less than $h(4.2)$? Give a reason for your answer.]
]

#sectionhead([Section II, Part B: Free Response], [#nocalc #h(4pt) *Questions 2 to 4. Time: 45 minutes. A calculator may not be used in this part.* Show all of your work. Answers may be left in exact form.])

#frq(2, 9)[
  The functions $f$ and $g$ are twice differentiable for all real numbers. The table gives values of $f$, $g$, and their derivatives at selected values of $x$.
  #vtable(([$x$], [$1$], [$2$], [$3$], [$4$]), ([$f(x)$], [$-2$], [$1$], [$4$], [$6$]), ([$f'(x)$], [$4$], [$2$], [$3$], [$5$]), ([$g(x)$], [$5$], [$2$], [$1$], [$4$]), ([$g'(x)$], [$-4$], [$-2$], [$1$], [$3$]))
  #qp("a", space: 0.85in)[Let $p(x) = f(x) g(x)$. Find $p'(2)$.]
  #qp("b", space: 0.85in)[Let $k(x) = f(g(x))$. Find $k'(3)$.]
  #qp("c", space: 0.85in)[The function $f$ is one-to-one, so it has an inverse function $f^(-1)$. Find $(f^(-1))'(4)$.]
  #qp("d", space: 0.85in)[Explain why there must be a value $c$, with $1 < c < 2$, such that $g(c) = 3$.]
  #qp("e", space: 0.9in)[Find $lim_(x -> 2) (f(x) - 1)/(g(x) - 2)$. Show the work that leads to your answer.]
]

#pagebreak()
#frq(3, 9)[
  A particle moves along the $x$-axis. Its position at time $t$ seconds is
  $ x(t) = 2t^3 - 27t^2 + 84t + 5 "meters", quad 0 <= t <= 8. $
  #qp("a", space: 1.4in)[Find the velocity $v(t)$ of the particle. At what times in the interval $0 < t < 8$ is the particle at rest?]
  #qp("b", space: 1.4in)[Is the speed of the particle increasing or decreasing at time $t = 3$? Give a reason for your answer.]
  #qp("c", space: 1.8in)[Find the total distance traveled by the particle from $t = 0$ to $t = 8$.]
  #qp("d", space: 1.4in)[At what time $t$, for $0 <= t <= 8$, does the velocity $v(t)$ reach its minimum value? What is the speed of the particle at that time?]
]

#pagebreak()
#frq(4, 9)[
  Consider the curve given by $x^2 y + y^3 = 10$.
  #qp("a", space: 1.2in)[Show that $display((dif y)/(dif x) = (-2x y)/(x^2 + 3y^2))$.]
  #qp("b", space: 1.3in)[Write an equation for the line tangent to the curve at the point $(1, 2)$. Use it to approximate the $y$-coordinate of the point on the curve near $(1, 2)$ whose $x$-coordinate is $1.1$.]
  #qp("c", space: 1.2in)[Find the coordinates of the point on the curve at which the tangent line is horizontal.]
  #qp("d", space: 0.9in)[Explain why the curve has no point at which the tangent line is vertical.]
  #qp("e", space: 1.0in)[A particle moves along the curve. At the instant the particle is at the point $(1, 2)$, its $x$-coordinate is increasing at the rate of $3$ units per second. At what rate is its $y$-coordinate changing at that instant?]
]

#align(center, text(fill: gray-c, style: "italic")[End of the exam.])
