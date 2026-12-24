#import "tpl.typ": *

#part([Mixed Review: AP-Style Questions], about: [Questions in the style of the AP Calculus BC exam, mixing all twelve lessons with a few skills from earlier handouts. No calculator unless a question carries the calculator label. Choose the best answer for each multiple-choice question.])

== Section I: Multiple Choice

#set enum(numbering: "1.", spacing: 1.3em)
#let mc(q, a, b, c, d, wide: false, stack: false) = block(breakable: false)[#q #v(2pt) #if stack { grid(columns: 1, row-gutter: 6pt, [(A) #a], [(B) #b], [(C) #c], [(D) #d]) } else if wide { choices2(a, b, c, d) } else { choices(a, b, c, d) }]

+ #mc([What is $integral x e^x dif x$?], [$x e^x - e^x + C$], [$x e^x + e^x + C$], [$display(x^2/2) e^x + C$], [$x e^x + C$])
+ #mc([What is $integral display(3/((x - 1)(x + 2))) dif x$?], [$ln abs(display((x + 2)/(x - 1))) + C$], [$3 ln abs((x - 1)(x + 2)) + C$], [$ln abs((x - 1)(x + 2)) + C$], [$ln abs(display((x - 1)/(x + 2))) + C$], wide: true)
+ #mc([What is the value of the improper integral $integral_1^oo display(1/x^3) dif x$?], [$display(1/2)$], [$-display(1/2)$], [$1$], [The integral diverges.], wide: true)
+ #mc([Let $y = f(x)$ be the solution of the differential equation $display((dif y)/(dif x)) = x + y$ with the initial condition $f(0) = 1$. What is the approximation for $f(1)$ found by using Euler's method, starting at $x = 0$, with two steps of equal size?], [$1.5$], [$2$], [$2.25$], [$2.5$])
+ #mc([A population $P(t)$, where $t$ is measured in years, satisfies the differential equation $display((dif P)/(dif t)) = 0.2P - 0.0004P^2$. If $P(0) = 800$, what is $lim_(t -> oo) P(t)$?], [$250$], [$500$], [$800$], [The limit is infinite.], wide: true)
+ #mc([Which of the following gives the length of the graph of $y = ln x$ from $x = 1$ to $x = e$?], [$integral_1^e sqrt(1 + display(1/x^2)) dif x$], [$integral_1^e sqrt(1 + (ln x)^2) dif x$], [$integral_1^e (1 + display(1/x)) dif x$], [$integral_1^e sqrt(1 + display(1/x)) dif x$], wide: true)
+ #mc([What is $integral_2^3 display(x^2/(x^2 - 1)) dif x$?], [$display(1/2) ln(3/2)$], [$1 + display(1/2) ln(2/3)$], [$1 + display(1/2) ln(3/2)$], [$1 + ln(3/2)$])
+ #mc([What is $integral_0^1 x^2 e^x dif x$?], [$e - 2$], [$e$], [$2 - e$], [$5e - 2$])
+ #mc([What is $integral_(-1)^1 display(1/x^2) dif x$?], [$-2$], [$0$], [$2$], [The integral diverges.], wide: true)
+ #mc([Let $y = f(x)$ be the solution of the differential equation $display((dif y)/(dif x)) = x^2 + y$ with the initial condition $f(0) = 1$. Euler's method, starting at $x = 0$ with two steps of equal size, is used to approximate $f(1)$. Which of the following is true?], [$2.375$, an underestimate of $f(1)$], [$2.375$, an overestimate of $f(1)$], [$2$, an underestimate of $f(1)$], [$2$, an overestimate of $f(1)$], wide: true)
+ #mc([#calc #h(3pt) What is the length of the graph of $y = x^3$ from $x = 0$ to $x = 1$?], [$1.064$], [$1.414$], [$1.548$], [$2.000$])
+ #mc([#calc #h(3pt) The region bounded by the graph of $y = ln x$, the $x$-axis, and the vertical line $x = e$ is revolved about the $x$-axis. What is the volume of the solid generated?], [$0.718$], [$2.257$], [$3.142$], [$6.283$])
+ #mc([#calc #h(3pt) Let $y = f(x)$ be the solution of the differential equation $display((dif y)/(dif x)) = sqrt(x + y)$ with the initial condition $f(1) = 3$. What is the approximation for $f(2)$ found by using Euler's method, starting at $x = 1$, with two steps of equal size?], [$4.000$], [$5.000$], [$5.061$], [$5.173$])
+ #mc([#calc #h(3pt) The number of fish in a lake is modeled by $P(t) = display(1000/(1 + A e^(-k t)))$, where $t$ is measured in years and $A$ and $k$ are positive constants. There are $100$ fish at time $t = 0$ and $200$ fish at time $t = 2$. At what time $t$ does the model predict $800$ fish?], [$5.419$], [$6.000$], [$8.838$], [$8.959$])
+ #mc([#calc #h(3pt) What is the length of the curve $y = root(3, x)$ from the point $(0, 0)$ to the point $(8, 2)$?], [$8.246$], [$8.630$], [$10.000$], [$14.552$])
+ #mc([#calc #h(3pt) Let $R$ be the region bounded by the graph of $y = x^2$ and the horizontal line $y = 4$. What is the perimeter of $R$?], [$9.294$], [$11.307$], [$13.294$], [$16.000$])
+ #mc([#calc #h(3pt) For $b > 0$, the length of the graph of $y = x^2$ from $x = 0$ to $x = b$ is $5$. What is the value of $b$?], [$1.791$], [$2.084$], [$2.127$], [$2.286$])

#v(10pt)
#tipbox(title: "Writing Free-Response Answers")[
  - *Show the set-up* before the number: the integral with its limits, the $u$ and $dif v$ of a parts step, the $A$ and $B$ of partial fractions. Calculator answers: *three decimal places*.
  - *Improper integrals:* write the limit, such as $lim_(b -> oo) integral_1^b$; never put $oo$ into a formula. End with "converges to ..." or "diverges".
  - *Euler's method:* show the point, the slope there, and $Delta y = "slope" dot Delta x$ for each step. *Over or under:* give the sign of the second derivative on the *whole* interval, and say whether the tangent lines lie below or above the curve.
  - *Separation of variables:* separate, add $+ C$ at once, use the initial condition, then solve for $y$. *Logistic models:* name $k$ and $L$. Give *units* in context.
]

#set enum(spacing: 1.3em)
== Section II: Free Response

#set enum(numbering: "(a)", spacing: 0.85em, start: 1)
#let frq(n, body) = block(width: 100%, above: 12pt, below: 8pt, breakable: true)[#block(sticky: true, below: 8pt, text(weight: "bold", fill: accent, size: 11.5pt)[Question #n]) #body]

#frq(1)[
  The function $f$ has a continuous second derivative for all $x$. Selected values of $f$ and its derivative $f'$ are given in the table. It is known that $integral_0^3 f(x) dif x = 11$.
  #block(width: 100%, breakable: false)[#vtable(([$x$], [$0$], [$1$], [$2$], [$3$]), ([$f(x)$], [$1$], [$2$], [$5$], [$11$]), ([$f'(x)$], [$0$], [$2$], [$4$], [$8$]))]
  + Use integration by parts to find $integral_0^3 x f'(x) dif x$.
  + Find $integral_1^3 x f''(x) dif x$.
  Let $h(x) = display((ln x)/x^2)$ for $x > 0$.
  #set enum(start: 3)
  + Find $integral_1^oo h(x) dif x$ or show that the integral diverges.
  + Does $integral_0^1 h(x) dif x$ converge or diverge? Justify your answer.
]

#frq(2)[
  Consider the differential equation $display((dif y)/(dif x)) = (1 + x)(y - 1)$. Let $y = f(x)$ be the particular solution with the initial condition $f(0) = 3$.
  + Write an equation for the line tangent to the graph of $f$ at $x = 0$. Use it to approximate $f(0.2)$.
  + Use Euler's method, starting at $x = 0$ with two steps of equal size, to approximate $f(1)$. Show the work that leads to your answer.
  + Find $display((dif^2 y)/(dif x^2))$ in terms of $x$ and $y$. It is known that $f(x) > 1$ for $x >= 0$. Is the approximation in part (b) an underestimate or an overestimate of $f(1)$? Explain your reasoning.
  + Find $y = f(x)$, the particular solution of the differential equation with the initial condition $f(0) = 3$.
]

#frq(3)[
  The number of fish in a pond is modeled by a function $P$ that satisfies the logistic differential equation $display((dif P)/(dif t)) = 0.4P - 0.0002P^2$, where $t$ is the time in years and $P(0) = 500$.
  + Find $lim_(t -> oo) P(t)$. If instead $P(0) = 2500$, what would $lim_(t -> oo) P(t)$ be? Explain.
  + For what value of $P$ is the number of fish growing the fastest? Find the largest rate of growth. Use correct units.
  + Find $display((dif^2 P)/(dif t^2))$ in terms of $P$. Is the graph of $P$ concave up or concave down at the time when there are $1500$ fish? Give a reason for your answer.
  + The solution has the form $P(t) = display(L/(1 + A e^(-k t)))$. Find $L$, $k$, and $A$. At what time $t$ is the number of fish growing the fastest?
]

#frq(4)[
  #grid(columns: (1fr, 31%), column-gutter: 12pt, align: (top, horizon),
  [#calc #h(3pt) Let $f(x) = display(4/(x(x + 2)))$ for $x > 0$. Let $R$ be the region bounded by the graph of $f$, the $x$-axis, and the vertical lines $x = 1$ and $x = 3$.
  + Use partial fractions to find the exact area of $R$.
  + Find the volume of the solid generated when $R$ is revolved about the $x$-axis.
  + Find the perimeter of $R$.
  + Let $S$ be the unbounded region between the graph of $f$ and the $x$-axis for $x >= 1$. Find the area of $S$, or show that it is infinite.],
  fig("p13_frq4", width: 100%, caption: [Region $R$ for Question 4.]))
]
