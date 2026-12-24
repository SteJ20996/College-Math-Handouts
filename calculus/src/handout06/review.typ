#import "tpl.typ": *

#part([Mixed Review: AP-Style Questions], about: [Questions in the style of the AP Calculus AB exam, mixing all twelve lessons. No calculator unless a question carries the calculator label. Choose the best answer for each multiple-choice question.])

#tipbox(title: "Writing Free-Response Answers")[
  - Give *units* with every answer in context. An integral of a rate in gallons per hour, over hours, is in gallons.
  - Every indefinite integral ends with $+ C$. A definite integral is a number, so it has no $+ C$.
  - For a Riemann or trapezoidal sum, *show the setup*: write each width times each height before you add.
  - To say a sum is an overestimate or an underestimate, give the reason: "The left sum is an underestimate *because $R$ is increasing* on $[0, 12]$." For a trapezoidal sum, use concavity.
  - For $g(x) = integral_a^x f(t) dif t$, say $g' = f$ in your reasons: "$g$ has a relative maximum at $x = 3$ *because $g' = f$* changes from positive to negative there."
  - In a substitution, change the limits to $u$-values, or put $x$ back. Never mix the two.
]

== Section I: Multiple Choice

#set enum(numbering: "1.", spacing: 2.3em)
#let mc(q, a, b, c, d, wide: false, stack: false) = block(breakable: false)[#q #v(2pt) #if stack { grid(columns: 1, row-gutter: 6pt, [(A) #a], [(B) #b], [(C) #c], [(D) #d]) } else if wide { choices2(a, b, c, d) } else { choices(a, b, c, d) }]

+ #mc([What is $integral (6x^2 + 4 cos x) dif x$?], [$12x - 4 sin x + C$], [$2x^3 + 4 sin x + C$], [$2x^3 - 4 sin x + C$], [$6x^3 + 4 sin x + C$], wide: true)
+ #mc([What is the value of $integral_1^4 3 sqrt(x) dif x$?], [$display(-3/4)$], [$display(21/2)$], [$16$], [$14$])
+ #mc([It is known that $integral_0^5 f(x) dif x = 7$, $integral_2^5 f(x) dif x = 3$, and $integral_0^2 g(x) dif x = -4$. What is the value of $integral_0^2 (3 f(x) - 2 g(x)) dif x$?], [$20$], [$4$], [$38$], [$12$])
+ #mc([The function $f$ is continuous. Selected values of $f$ are given in the table.
  #vtable(([$x$], [$0$], [$1$], [$3$], [$6$], [$8$]), ([$f(x)$], [$3$], [$5$], [$4$], [$8$], [$6$]))
  What is the right Riemann sum approximation of $integral_0^8 f(x) dif x$ that uses the four subintervals given by the table?], [$23$], [$41$], [$49$], [$45$])
+ #mc([Which of the following is equal to $display(lim_(n -> oo) sum_(i = 1)^n (1 + (3i)/n)^2 dot 3/n)$?], [$integral_0^3 x^2 dif x$], [$integral_1^4 x^2 dif x$], [$integral_0^1 (1 + 3x)^2 dif x$], [$integral_1^4 (1 + x)^2 dif x$])
+ #mc([The function $f$ is increasing and concave down on $[0, 4]$. Let $L$, $R$, $T$, and $M$ be the left, right, trapezoidal, and midpoint sums for $integral_0^4 f(x) dif x$, all with four equal subintervals, and let $I = integral_0^4 f(x) dif x$. Which statement is true?], [$M < I < T$], [$R < I < T$], [$L < T < I < M$], [$T < M < I$])

#v(6pt)
#block(breakable: false, above: 14pt)[Questions 7, 8, and 9 refer to the graph of the continuous function $f$ shown below, for $0 <= x <= 8$. The graph is made of line segments. Let $display(g(x) = integral_0^x f(t) dif t)$.
#fig("n13_mcgraph", width: 60%, caption: [The graph of $y = f(x)$ for Questions 7 to 9. It meets the $x$-axis at $x = 0$, $x = 3$, and $x = 6$.])]

#set enum(start: 7)
+ #mc([What is the value of $g(5)$?], [$1$], [$-3$], [$7$], [$4$])
+ #mc([At which value of $x$ does $g$ have a relative minimum on the open interval $(0, 8)$?], [$1$], [$3$], [$4$], [$6$])
+ #mc([On which interval is $g$ both decreasing and concave up?], [$(3, 4)$], [$(4, 5)$], [$(5, 6)$], [$(6, 8)$])
+ #mc([What is $display(d/(d x) integral_1^(x^3) sqrt(1 + t^2) dif t)$?], [$3x^2 sqrt(1 + x^6)$], [$sqrt(1 + x^6)$], [$3x^2 sqrt(1 + x^2)$], [$3x^2 sqrt(1 + x^6) - sqrt(2)$], wide: true)
+ #mc([What is $integral x^2 sqrt(x^3 + 1) dif x$?], [$display(2/3) (x^3 + 1)^(3/2) + C$], [$display(1/6) (x^3 + 1)^(-1/2) + C$], [$display(3/2) (x^3 + 1)^(3/2) + C$], [$display(2/9) (x^3 + 1)^(3/2) + C$], wide: true)
+ #mc([Using the substitution $u = x^2 + 1$, which of the following is equal to $integral_0^2 x (x^2 + 1)^3 dif x$?], [$display(1/2) integral_0^2 u^3 dif u$], [$display(1/2) integral_1^5 u^3 dif u$], [$2 integral_1^5 u^3 dif u$], [$integral_1^5 u^3 dif u$])
+ #mc([What is the value of $display(integral_1^3 1/(x^2 - 2x + 5) dif x)$?], [$display(pi/4)$], [$display(pi/16)$], [$display(pi/8)$], [$display(1/2) ln 2$])
+ #mc([#calc #h(3pt) Water flows into a pool at a rate of $R(t)$ gallons per hour, where $t$ is measured in hours. Selected values of $R(t)$ are given in the table.
  #vtable(([$t$ (hours)], [$0$], [$1.5$], [$4$], [$6$], [$9$]), ([$R(t)$ (gal/hr)], [$20$], [$26$], [$35$], [$31$], [$18$]))
  Using a trapezoidal sum with the four subintervals given by the table, what is the approximate amount of water that flows into the pool from $t = 0$ to $t = 9$?], [$111$ gallons], [$250.25$ gallons], [$242.5$ gallons], [$258$ gallons])
+ #mc([#calc #h(3pt) The derivative of a function $f$ is $f'(x) = sqrt(x^3 + 1)$, and $f(1) = 4$. What is the value of $f(3)$?], [$6.230$], [$5.292$], [$9.292$], [$10.230$])
+ #mc([#calc #h(3pt) Let $display(g(x) = integral_0^x sin(t^2) dif t)$. What is the value of $g(2)$?], [$0.805$], [$-0.757$], [$0.909$], [$-2.615$])
+ #mc([#calc #h(3pt) For what value of $k > 0$ is $display(integral_0^k sqrt(1 + t^3) dif t = 5)$?], [$2.884$], [$2.753$], [$2.499$], [$2.000$])

#v(10pt)
#set enum(spacing: 1.3em)
== Section II: Free Response

#set enum(numbering: "(a)", spacing: 1.1em, start: 1)
#let frq(n, body) = block(width: 100%, above: 14pt, below: 10pt, breakable: false)[#text(weight: "bold", fill: accent, size: 11.5pt)[Question #n] #v(4pt) #body]

#frq(1)[
  Water is pumped into a tank at a rate of $R(t)$ gallons per hour, where $t$ is measured in hours and $0 <= t <= 12$. The function $R$ is differentiable, increasing, and concave down. Selected values of $R(t)$ are given in the table.
  #vtable(([$t$ (hours)], [$0$], [$2$], [$5$], [$9$], [$12$]), ([$R(t)$ (gal/hr)], [$30$], [$38$], [$46$], [$52$], [$54$]))
  + Explain the meaning of $integral_0^12 R(t) dif t$ in the context of the problem, with units. Then use a left Riemann sum with the four subintervals given by the table to approximate $integral_0^12 R(t) dif t$. Show the computation.
  + Is the approximation in part (a) an overestimate or an underestimate of $integral_0^12 R(t) dif t$? Explain your reasoning.
  + Use a trapezoidal sum with the four subintervals given by the table to approximate $integral_0^12 R(t) dif t$. Is this approximation an overestimate or an underestimate? Explain your reasoning.
  + At time $t = 0$, the tank holds $300$ gallons of water. Water is also drained from the tank at a constant rate of $45$ gallons per hour. Use your answer from part (c) to estimate the amount of water in the tank at time $t = 12$. Is the amount of water in the tank increasing or decreasing at time $t = 5$? Give a reason.
]

#frq(2)[
  The continuous function $f$ is defined on the closed interval $[-4, 4]$. Its graph is shown. On $[-4, 0]$ it is a semicircle below the $x$-axis, and on $[0, 4]$ it is made of two line segments. Let $display(g(x) = integral_0^x f(t) dif t)$.
  #fig("n13_frq2", width: 58%, caption: [The graph of $y = f(x)$ for Question 2: a semicircle of radius $2$ centered at $(-2, 0)$, then segments through $(0, 0)$, $(2, 2)$, and $(4, -2)$.])
  + Find $g(4)$ and $g(-4)$.
  + Find $g'(-2)$ and $g''(3)$.
  + Find the $x$-coordinates of all relative extrema and all points of inflection of the graph of $g$ on the open interval $-4 < x < 4$. Justify your answers.
  + Find the absolute maximum value and the absolute minimum value of $g$ on the closed interval $[-4, 4]$. Justify your answer.
]

#frq(3)[
  Let $f(t) = 2 cos t - 1$, and let $display(F(x) = integral_0^x f(t) dif t)$ for $0 <= x <= 2 pi$.
  + Use the Fundamental Theorem of Calculus to write $F(x)$ without an integral sign. Then find the exact value of $F(display(pi/2))$.
  + On what open intervals is $F$ increasing? Justify your answer.
  + Let $display(H(x) = integral_0^(x^2) f(t) dif t)$. Find $H'(x)$, and find the exact value of $H'(sqrt(pi))$.
  + Find the absolute maximum value of $F$ on the closed interval $[0, 2 pi]$. Justify your answer.
]

#frq(4)[
  The functions $f$ and $g$ are continuous for all $x$, with
  $ integral_0^6 f(x) dif x = 10, quad integral_0^2 f(x) dif x = 4, quad integral_0^6 g(x) dif x = -3. $
  The function $h$ is differentiable for all $x$, and $h'$ is continuous. Selected values of $h$ and $h'$ are given in the table.
  #vtable(([$x$], [$1$], [$2$], [$4$], [$9$]), ([$h(x)$], [$5$], [$-1$], [$3$], [$8$]), ([$h'(x)$], [$2$], [$-3$], [$1$], [$6$]))
  + Find $integral_2^6 f(x) dif x$ and $integral_6^0 (2 f(x) - 3 g(x)) dif x$.
  + Use the substitution $u = 2x$ to find $integral_0^3 f(2x) dif x$.
  + Find $integral_1^2 h'(2x) dif x$ and $integral_1^3 x h'(x^2) dif x$. Show the substitution you use.
  + Use the substitution $u = x^2 + 9$ to find the exact value of $display(integral_0^4 x/sqrt(x^2 + 9) dif x)$. Write the new integral with its $u$-limits.
]
