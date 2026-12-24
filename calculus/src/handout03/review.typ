#import "tpl.typ": *

#part([Mixed Review: AP-Style Questions], about: [Questions in the style of the AP Calculus AB exam, mixing all eleven lessons. No calculator unless a question carries the calculator label. Choose the best answer for each multiple-choice question.])

== Section I: Multiple Choice

#set enum(numbering: "1.", spacing: 1.3em)
#let mc(q, a, b, c, d, wide: false, stack: false) = block(breakable: false)[#q #v(2pt) #if stack { grid(columns: 1, row-gutter: 6pt, [(A) #a], [(B) #b], [(C) #c], [(D) #d]) } else if wide { choices2(a, b, c, d) } else { choices(a, b, c, d) }]

+ #mc([$display(d/(d x)) [(3x^2 - 5)^4] =$], [$4(3x^2 - 5)^3$], [$24x(3x^2 - 5)^3$], [$6x(3x^2 - 5)^3$], [$4(6x)^3$], wide: true)
+ #mc([If $f(x) = e^(-2x)$, then $f'(0) =$], [$-2$], [$1$], [$display(-1/2)$], [$2$])
+ #mc([If $y = ln(x^2 + 1)$, then $display((d y)/(d x))$ at $x = 1$ is], [$display(1/2)$], [$2$], [$1$], [$ln 2$])
+ #mc([$display(d/(d x)) [sin^2(3x)] =$], [$2 sin(3x) cos(3x)$], [$2 cos(3x)$], [$6 sin(3x) cos(3x)$], [$6 sin(3x)$], wide: true)

#block(breakable: false)[Questions 5 and 6 refer to the table of values of the differentiable functions $f$ and $g$.
#align(center, table(
  columns: 5, align: center + horizon, inset: (x: 10pt, y: 6pt), stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if y == 0 { accent-light } else { none },
  [$x$], [$f(x)$], [$f'(x)$], [$g(x)$], [$g'(x)$],
  [$2$], [$3$], [$5$], [$3$], [$-2$],
  [$3$], [$2$], [$4$], [$1$], [$-7$],
))]

#set enum(start: 5)
+ #mc([If $h(x) = f(g(x))$, then $h'(2) =$], [$-10$], [$-8$], [$-6$], [$12$])
+ #mc([The function $g$ has an inverse. The value of $(g^(-1))'(1)$ is], [$display(-1/2)$], [$display(1/7)$], [$-7$], [$display(-1/7)$])
+ #mc([$display(d/(d x)) [3^(2x)] =$], [$2x dot 3^(2x - 1)$], [$3^(2x) ln 3$], [$2 ln 3 dot 3^(2x)$], [$2 dot 3^(2x)$], wide: true)
+ #mc([If $x^2 - 3x y + y^2 = -1$, then $display((d y)/(d x))$ at the point $(1, 1)$ is], [$-1$], [$1$], [$display(1/5)$], [$-5$])
+ #mc([$display(d/(d x)) [arctan(2x)] =$], [$display(1/(1 + 4x^2))$], [$2 sec^2(2x)$], [$display(2/(1 + 2x^2))$], [$display(2/(1 + 4x^2))$])

#block(breakable: false)[Questions 10 and 11 refer to the graph of $f$, which is made of line segments.
#fig("h11_review", width: 52%)]

#set enum(start: 10)
+ #mc([If $h(x) = f(x^2)$, then $h'(1) =$], [$-2$], [$-1$], [$2$], [$6$])
+ #mc([If $k(x) = [f(x)]^2$, then $k'(4) =$], [$1$], [$2$], [$4$], [$8$])
+ #mc([If $f(x) = sin(2x)$, then $f'''(x) =$], [$8 cos(2x)$], [$-8 cos(2x)$], [$-4 sin(2x)$], [$8 sin(2x)$], wide: true)
+ #mc([Let $f(x) = x^3 + 2x + 1$, and let $g$ be the inverse of $f$. What is $g'(4)$?], [$display(1/50)$], [$display(1/5)$], [$5$], [$display(1/38)$])
+ #mc([An equation of the line tangent to the graph of $y = arcsin x$ at $x = 0$ is], [$y = 0$], [$y = 2x$], [$y = x$], [$display(y = x + pi/2)$])
+ #mc([If $x^2 + y^2 = 16$, then $display((d^2 y)/(d x^2)) =$], [$display(-16/y^3)$], [$display(-x/y)$], [$display(16/y^3)$], [$display(-(x + y)/y^2)$])
+ #mc([#calc #h(3pt) If $f(x) = sqrt(1 + e^x)$, then $f'(1)$ is closest to], [$0.555$], [$0.705$], [$1.359$], [$1.928$])
+ #mc([A particle moves on a line with position $s(t) = sin(pi t)$. What is its acceleration at $t = display(1/2)$?], [$0$], [$-pi$], [$pi^2$], [$-pi^2$])

#v(10pt)
== Section II: Free Response

#set enum(numbering: "(a)", spacing: 1.1em, start: 1)
#let frq(n, body) = block(width: 100%, above: 14pt, below: 10pt, breakable: false)[#text(weight: "bold", fill: accent, size: 11.5pt)[Question #n] #v(4pt) #body]

#frq(1)[
  Consider the curve given by $y^2 + 2x y - 2x^3 = 1$.
  + Show that $display((d y)/(d x) = (3x^2 - y)/(x + y))$.
  + Two points on the curve have $x$-coordinate $1$. Find them, and write an equation of the tangent line at each one.
  + The curve has exactly one point where the tangent line is vertical. Find both coordinates of that point.
  + Find $display((d^2 y)/(d x^2))$ at the point $(1, 1)$. Near this point, does the curve bend up or down?
]

#frq(2)[
  The functions $f$ and $g$ are differentiable for all real numbers, and $g$ has an inverse. Selected values are given in the table.
  #align(center, table(
    columns: 5, align: center + horizon, inset: (x: 10pt, y: 6pt), stroke: 0.5pt + rgb("#9aa7b4"),
    fill: (x, y) => if y == 0 { accent-light } else { none },
    [$x$], [$f(x)$], [$f'(x)$], [$g(x)$], [$g'(x)$],
    [$1$], [$3$], [$-2$], [$3$], [$-5$],
    [$2$], [$4$], [$1$], [$2$], [$-1$],
    [$3$], [$2$], [$6$], [$1$], [$-4$],
  ))
  + Let $h(x) = f(g(x))$. Find $h'(1)$.
  + Let $k(x) = sqrt(f(x))$. Find $k'(2)$.
  + Find $(g^(-1))'(3)$.
  + Write an equation of the line tangent to the graph of $y = f(g(x))$ at $x = 3$.
]

#frq(3)[
  A particle moves along the $x$-axis. Its position at time $t >= 0$ is $x(t) = ln(t^2 + 1) - t$.
  + Find the velocity $v(t)$. Write it as a single fraction.
  + At what time is the particle at rest? Is it ever moving in the positive direction? Explain.
  + Find the acceleration $a(t)$ and the value $a(2)$.
  + What is the acceleration at the time when the particle is at rest?
]

#frq(4)[
  Let $f(x) = 2x + arctan x$.
  + Find $f'(x)$. Explain why $f$ has an inverse function.
  + Let $g = f^(-1)$. Find $g(0)$ and $g'(0)$.
  + Find the value of $g'$ at $x = 2 + display(pi/4)$.
  + Let $h(x) = f(x^2)$. Write an equation of the line tangent to the graph of $h$ at $x = 1$.
]

#v(6pt)
#tipbox(title: "Writing Free-Response Answers")[
  - Show the setup before the number. For example, write $h'(1) = f'(g(1)) dot g'(1)$ first, then put in the values from the table.
  - A tangent line can stay in point-slope form, such as $y - 3 = 8(x - 3)$. You do not need to simplify it.
  - For the derivative of an inverse at $x = b$, first find the $a$ with $f(a) = b$. Then use #box($display((f^(-1))'(b) = 1/(f'(a)))$).
  - When a question says "explain", give the reason in words, such as "$f'(x) > 0$ for every $x$, so $f$ is always increasing".
  - On the AP exam, a calculator answer should be correct to three decimal places.
]
