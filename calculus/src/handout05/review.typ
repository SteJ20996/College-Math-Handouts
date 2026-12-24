#import "tpl.typ": *

#part([Mixed Review: AP-Style Questions], about: [Questions in the style of the AP Calculus AB exam, mixing all twelve lessons. No calculator unless a question carries the calculator label. Choose the best answer for each multiple-choice question.])

#tipbox(title: "Writing Free-Response Answers")[
  - Name the derivative in every reason: "$f$ has a relative maximum at $x = 0$ because $f'$ changes from positive to negative there."
  - When you are given the graph of $f'$, use the *sign* of $f'$ for increasing and decreasing, and whether $f'$ is *going up or down* for concavity.
  - For an absolute extremum on a closed interval, list every candidate (critical points and endpoints) with its value of $f$.
  - Before you use the Mean Value Theorem, say that the function is continuous on the closed interval and differentiable on the open interval.
  - In an optimization answer, explain why your value is the absolute (not only a relative) maximum or minimum, and give units.
]

== Section I: Multiple Choice

#set enum(numbering: "1.", spacing: 2.3em)
#let mc(q, a, b, c, d, wide: false, stack: false) = block(breakable: false)[#q #v(2pt) #if stack { grid(columns: 1, row-gutter: 6pt, [(A) #a], [(B) #b], [(C) #c], [(D) #d]) } else if wide { choices2(a, b, c, d) } else { choices(a, b, c, d) }]

+ #mc([Let $f(x) = x^3$. What value of $c$ satisfies the conclusion of the Mean Value Theorem for $f$ on the interval $[0, 3]$?], [$1$], [$sqrt(3)$], [$display(3/2)$], [$3$])
+ #mc([What are the critical points of $f(x) = x^3 - 3x^2 - 9x + 5$?], [$x = -1$ and $x = 3$], [$x = 1$ and $x = -3$], [$x = 3$ only], [$x = 1$ only], wide: true)
+ #mc([On which intervals is $f(x) = x^4 - 8x^2$ increasing?], [$(-oo, -2)$ and $(0, 2)$], [$(-2, 2)$], [$(2, oo)$ only], [$(-2, 0)$ and $(2, oo)$], wide: true)
+ #mc([The function $f$ is differentiable for all $x$. Selected values of $f$ are given in the table.
  #align(center, table(
    columns: 5, align: center + horizon, inset: (x: 12pt, y: 5pt), stroke: 0.5pt + rgb("#9aa7b4"),
    fill: (x, y) => if x == 0 { accent-light } else { none },
    [$x$], [$0$], [$2$], [$5$], [$6$],
    [$f(x)$], [$4$], [$8$], [$2$], [$5$],
  ))
  On which interval does the Mean Value Theorem guarantee a number $c$ with $f'(c) = -2$?], [$(0, 2)$], [$(0, 5)$], [$(2, 5)$], [$(5, 6)$])
+ #mc([The derivative of a function $f$ is $f'(x) = (x - 1)^2 (x + 3)$. Which statement is true?], [$f$ has a relative minimum at $x = -3$ and a relative maximum at $x = 1$.], [$f$ has a relative minimum at $x = -3$ and no other relative extremum.], [$f$ has a relative maximum at $x = -3$ and no other relative extremum.], [$f$ has a relative minimum at $x = 1$ and a relative maximum at $x = -3$.], stack: true)
+ #mc([What is the point of inflection of the graph of $f(x) = x^3 - 6x^2 + 2$?], [$(0, 2)$], [$(4, -30)$], [$(2, -14)$], [$(1, -3)$])
+ #mc([The function $f$ is twice differentiable, with $f'(2) = 0$ and $f''(2) = -3$. Which statement must be true?], [$f$ has a relative maximum at $x = 2$.], [$f$ has a relative minimum at $x = 2$.], [The graph of $f$ has a point of inflection at $x = 2$.], [$f$ is decreasing on an open interval that contains $x = 2$.], stack: true)
+ #mc([What is the absolute minimum value of $f(x) = 2x^3 - 3x^2 - 12x + 1$ on the closed interval $[-2, 3]$?], [$-3$], [$-8$], [$8$], [$-19$])

#block(breakable: false, above: 14pt)[Questions 9, 10, and 11 refer to the graph of $y = f'(x)$, the *derivative* of a function $f$, for $-3 <= x <= 4$. The graph of $f'$ has horizontal tangent lines at $x = -1$, $x = 1$, and $x = 2$, and it meets the $x$-axis only at $x = -2$, $x = 1$, and $x = 3$.
#fig("m13_fprime", width: 62%, caption: [The graph of $y = f'(x)$ for Questions 9 to 11. It touches the $x$-axis at $x = 1$ without crossing it.])]

#set enum(start: 9)
+ #mc([At which value of $x$ does $f$ have a relative maximum?], [$-2$], [$-1$], [$1$], [$3$])
+ #mc([How many points of inflection does the graph of $f$ have on the interval $-3 < x < 4$?], [$1$], [$2$], [$3$], [$4$])
+ #mc([On which interval or intervals is $f$ both decreasing and concave up?], [$(-2, -1)$], [$(-1, 1)$ and $(2, 3)$], [$(1, 2)$], [$(-2, 3)$], wide: true)
+ #mc([At which points does the curve $x^2 + x y + y^2 = 12$ have a horizontal tangent line?], [$(4, -2)$ and $(-4, 2)$], [$(2, 2)$ and $(-2, -2)$], [$(0, 2 sqrt(3))$ and $(0, -2 sqrt(3))$], [$(2, -4)$ and $(-2, 4)$], wide: true)
+ #mc([For the circle $x^2 + y^2 = 25$, what is the value of $display((d^2 y)/(d x^2))$ at the point $(3, 4)$?], [$display(-3/4)$], [$display(25/64)$], [$display(-25/64)$], [$display(-1/4)$])
+ #mc([#calc #h(3pt) Let $f(x) = e^x$. What value of $c$ satisfies the conclusion of the Mean Value Theorem for $f$ on the interval $[0, 2]$?], [$1.161$], [$3.195$], [$1.000$], [$0.581$])
+ #mc([#calc #h(3pt) The derivative of a function $f$ is $f'(x) = cos(x^2)$. How many relative maxima does $f$ have on the open interval $(0, 3)$?], [$1$], [$2$], [$3$], [$4$])
+ #mc([#calc #h(3pt) The derivative of a function $f$ is $f'(x) = e^x - 3x^2$. On which interval is the graph of $f$ concave down?], [$(-0.459, 0.910)$], [$(0.910, 3.733)$], [$(2.833, oo)$], [$(0.204, 2.833)$], wide: true)
+ #mc([#calc #h(3pt) What is the shortest distance from the origin to a point on the curve $y = e^x$?], [$0.426$], [$1.000$], [$0.780$], [$0.653$])

#v(10pt)
#set enum(spacing: 1.3em)
== Section II: Free Response

#set enum(numbering: "(a)", spacing: 1.1em, start: 1)
#let frq(n, body) = block(width: 100%, above: 14pt, below: 10pt, breakable: false)[#text(weight: "bold", fill: accent, size: 11.5pt)[Question #n] #v(4pt) #body]

#frq(1)[
  The function $f$ is defined and differentiable on the closed interval $[-4, 4]$. The graph of its derivative $f'$ is shown. It consists of three line segments, and it crosses the $x$-axis at $x = -3$, $x = 0$, and $x = 2$. It is also known that
  $ f(-4) = 3, quad f(-3) = 2, quad f(0) = 5, quad f(2) = 4, quad f(4) = 6. $
  #fig("m13_frq1", width: 60%, caption: [The graph of $y = f'(x)$ for Question 1. It is made of three line segments.])
  + On what open intervals is $f$ increasing? Justify your answer.
  + Find the $x$-coordinate of each relative extremum of $f$ on $-4 < x < 4$. Classify each one as a relative maximum or a relative minimum, and justify your answer.
  + Find $f''(-1)$. Then find the open intervals on which the graph of $f$ is concave down, and the $x$-coordinates of its points of inflection. Justify your answers.
  + Find the absolute maximum value and the absolute minimum value of $f$ on $[-4, 4]$. Justify your answer.
]

#frq(2)[
  A storage box has a square base, an open top, and a volume of 32,000~cm#super[3]. Let $x$ be the side of the base and $h$ the height, both in centimeters. The box should use as little material as possible.
  + Show that the outside surface area of the box (base plus four sides) is $display(S(x) = x^2 + 128000/x)$, and give the domain of $S$.
  + Find $S'(x)$ and the critical point of $S$ in its domain.
  + Show that this critical point gives the absolute minimum of $S$ on its domain.
  + Find the dimensions of the box and the least amount of material, with units.
]

#frq(3)[
  The function $f$ is twice differentiable for all $x$. Selected values of $f$, $f'$, and $f''$ are given in the table.
  #align(center, table(
    columns: 6, align: center + horizon, inset: (x: 12pt, y: 5pt), stroke: 0.5pt + rgb("#9aa7b4"),
    fill: (x, y) => if x == 0 { accent-light } else { none },
    [$x$], [$0$], [$1$], [$2$], [$4$], [$5$],
    [$f(x)$], [$10$], [$21$], [$14$], [$-6$], [$5$],
    [$f'(x)$], [$24$], [$0$], [$-12$], [$0$], [$24$],
    [$f''(x)$], [$-30$], [$-18$], [$-6$], [$18$], [$30$],
  ))
  + Must there be a value $c$, with $2 < c < 4$, such that $f'(c) = -10$? Justify your answer.
  + Must there be a value $r$, with $4 < r < 5$, such that $f(r) = 0$? Justify your answer.
  + For each of $x = 1$ and $x = 4$, decide whether $f$ has a relative maximum, a relative minimum, or neither there. Justify your answers.
  + Must there be a value $k$, with $1 < k < 4$, such that $f''(k) = 0$? Justify your answer.
]

#frq(4)[
  Consider the curve given by $y^2 - 2x y + 3x^2 = 6$.
  + Show that $display((d y)/(d x) = (y - 3x)/(y - x))$. Then find the slope of the curve at the point $(1, -1)$.
  + Find all points on the curve where the tangent line is horizontal.
  + Find all points on the curve where the tangent line is vertical.
  + The point $(1, 3)$ is on the curve. Find the value of $display((d^2 y)/(d x^2))$ at $(1, 3)$. Near this point, think of the curve as the graph of $y$ as a function of $x$. Does $y$ have a relative maximum or a relative minimum at $(1, 3)$? Justify your answer.
]
