#import "tpl.typ": *
#let pts(t) = text(size: 8.5pt, fill: gray-c)[\[#t\]]

#part([Answer Key and Scoring Guide], about: [For the teacher. Answers to all 24 multiple-choice questions with short solutions, and full solutions to the four free-response questions with a 9-point scoring guide for each. The Unit column gives the AP Calculus AB unit that each question tests.])

== Multiple-Choice Answers

#align(center, table(
  columns: 6, align: center + horizon, inset: (x: 10pt, y: 4.5pt), stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if y == 0 { accent-light } else if x == 3 { rgb("#f4f6f7") } else { none },
  [*Question*], [*Answer*], [*Unit*], [*Question*], [*Answer*], [*Unit*],
  [1], [*A*], [1], [13], [*D*], [3],
  [2], [*C*], [1], [14], [*B*], [5],
  [3], [*B*], [2], [15], [*A*], [5],
  [4], [*A*], [6], [16], [*B*], [1],
  [5], [*B*], [1], [17], [*D*], [4],
  [6], [*D*], [6], [18], [*C*], [6],
  [7], [*C*], [3], [19], [*A*], [4],
  [8], [*D*], [2], [20], [*D*], [5],
  [9], [*C*], [3], [21], [*C*], [8],
  [10], [*D*], [1], [22], [*B*], [6],
  [11], [*A*], [3], [23], [*B*], [8],
  [12], [*B*], [6], [24], [*C*], [8],
))

#set text(size: 10pt)
#set par(justify: false)
#show math.equation.where(block: false): it => box(it)
#columns(2, gutter: 18pt)[
#anshead[Section I, Part A]
#ans("1.")[*(A)* #h(3pt) Divide by $x^3$: the limit is the ratio of leading coefficients, $display(6/(-2)) = -3$. (C drops the sign.)]
#ans("2.")[*(C)* #h(3pt) Factor: $display(((x + 4)(x - 3))/(x(x + 4))) = display((x - 3)/x)$ for $x != -4$, so the limit is $display((-7)/(-4)) = display(7/4)$. (D comes from substituting $x = -4$ first and stopping at $display(0/0)$.)]
#ans("3.")[*(B)* #h(3pt) $f'(x) = 2x cos x - x^2 sin x$, so $f'(pi) = 2pi(-1) - pi^2 dot 0 = -2pi$.]
#ans("4.")[*(A)* #h(3pt) $[display(3/4) x^(4/3) + display(3/x)]_1^8 = (12 + display(3/8)) - (display(3/4) + 3) = display(69/8)$. (C makes a sign error in the second term. B leaves out the second term.)]
#ans("5.")[*(B)* #h(3pt) The two pieces must meet at $x = 2$: $4a + 1 = 10 - a$, so $5a = 9$ and $a = display(9/5)$. (C ignores the $-a$ in the second piece. D makes a sign error, $4a + 1 = 10 + a$.)]
#ans("6.")[*(D)* #h(3pt) $integral_1^3 f(x) dif x = 7 - (-2) = 9$. So $integral_1^3 (2f(x) + 1) dif x = 2(9) + (3 - 1) = 20$. (B forgets the $+1$ term. C adds $1$ instead of $integral_1^3 1 dif x = 2$.)]
#ans("7.")[*(C)* #h(3pt) $f'(x) = display(1/(1 + (3x)^2)) dot 3 = display(3/(1 + 9x^2))$, so $f'(display(1/3)) = display(3/2)$. (A forgets the inner factor $3$.)]
#ans("8.")[*(D)* #h(3pt) This is $f'(9)$ for $f(x) = sqrt(x)$: $f'(x) = display(1/(2 sqrt(x)))$, so $f'(9) = display(1/6)$. (Or multiply by the conjugate.)]
#ans("9.")[*(C)* #h(3pt) $2x + y + x y' + 2y y' = 0$. At $(1, 2)$: $4 + 5y' = 0$, so $y' = -display(4/5)$. (B forgets the product rule on $x y$.)]
#ans("10.")[*(D)* #h(3pt) $f(x) = display(((x - 1)(x + 1))/((x - 1)(x - 2)))$. The factor $x - 1$ cancels, so $x = 1$ is a removable discontinuity (a hole). At $x = 2$ the denominator is $0$ and the numerator is $3$, so $x = 2$ is a vertical asymptote.]
#ans("11.")[*(A)* #h(3pt) $f(3) = 7$, so $g(7) = 3$ and $g'(7) = display(1/(f'(g(7)))) = display(1/(f'(3))) = display(1/5)$.]
#ans("12.")[*(B)* #h(3pt) $u = cos x$, $d u = -sin x dif x$: $integral_(1/2)^1 u^2 dif u = [display(u^3/3)]_(1/2)^1 = display(1/3) - display(1/24) = display(7/24)$. (D forgets the $display(1/3)$.)]
#ans("13.")[*(D)* #h(3pt) $f'(x) = 3 sin^2 (2x) dot cos(2x) dot 2 = 6 sin^2 (2x) cos(2x)$. At $x = display(pi/6)$: $6 dot display(3/4) dot display(1/2) = display(9/4)$. (B forgets the inner factor $2$.)]
#ans("14.")[*(B)* #h(3pt) $display((f(2) - f(0))/(2 - 0)) = display((2 - 0)/2) = 1$. $f'(c) = 3c^2 - 3 = 1$ gives $c^2 = display(4/3)$, $c = display(2/sqrt(3)) = display((2 sqrt(3))/3)$, which is in $(0, 2)$.]
#ans("15.")[*(A)* #h(3pt) $f''(x) = 12x^2 - 36x + 24 = 12(x - 1)(x - 2)$, which is negative only for $1 < x < 2$. (C is where the graph is concave up.)]
#ans("16.")[*(B)* #h(3pt) $f$ is continuous, $f(1) = 4 > 0 > f(3) = -2$ and $f(3) < 0 < f(5) = 6$. By the Intermediate Value Theorem, $f$ has a zero in $(1, 3)$ and another in $(3, 5)$. Nothing forces exactly two zeros (C), a value $f(2) = 1$ (A), or a value $7$, which is above every given value (D).]
#ans("17.")[*(D)* #h(3pt) Form $display(0/0)$. L'Hospital's Rule: $display((4 sin(4x))/(sin x + x cos x))$, still $display(0/0)$; again: $display((16 cos(4x))/(2 cos x - x sin x)) -> display(16/2) = 8$. (C uses $display((4x)^2/4)$ in place of $display((4x)^2/2)$ for $1 - cos(4x)$ near $0$.)]

#anshead[Section I, Part B]
#ans("18.")[*(C)* #h(3pt) $F(4) = F(1) + integral_1^4 ln(x^2 + 2) dif x$ \ $approx 3 + 6.204 = 9.204$. (B leaves out $F(1)$.)]
#ans("19.")[*(A)* #h(3pt) $display((d V)/(d t)) = 4 pi r^2 display((d r)/(d t))$ and $display((d S)/(d t)) = 8 pi r display((d r)/(d t))$, so $display((d S)/(d t)) = display(2/r) dot display((d V)/(d t)) = display(2/3.5) (-6) approx -3.429$. (D is $display((d r)/(d t))$.)]
#ans("20.")[*(D)* #h(3pt) $f'(x) = 0$ when $sin x = ln 1.5$: $x approx 0.417$ and $x approx 2.724$. $f'$ is positive between them and negative after $2.724$, so $f$ has a relative maximum at $x approx 2.724$ ($0.417$ is a relative minimum).]
#ans("21.")[*(C)* #h(3pt) $integral_0^3 abs(ln(1 + t^2) - 1.2) dif t approx 1.939$. ($v$ changes sign at $t approx 1.523$, choice B. A is the size of the displacement, $abs(integral_0^3 v(t) dif t)$. D leaves out the $-1.2$.)]
#ans("22.")[*(B)* #h(3pt) $g$ is increasing, since $g'(x) = sqrt(4 + x^3) > 0$. Solve $integral_0^x sqrt(4 + t^3) dif t = 5$ with the calculator: $x approx 2.051$. (D solves $g'(x) = 5$ instead.)]
#ans("23.")[*(B)* #h(3pt) The graphs meet at $x = A approx -1.636576$ (stored) and $x = 1$. \ Area $= integral_A^1 (3 - x^2 - 2^x) dif x approx 3.694$. (A integrates only from $0$ to $1$. C is the area under the parabola alone.)]
#ans("24.")[*(C)* #h(3pt) Washers with $R = display(2/(1 + x^2)) + 1$ and $r = 1$: \ $V = pi integral_0^2 ((display(2/(1 + x^2)) + 1)^2 - 1^2) dif x approx 23.383$. (A leaves out $pi$. B revolves about the $x$-axis, the same as the mistake $pi (R - r)^2$. D forgets the hole.)]
]

#pagebreak()
== Free-Response Solutions and Scoring

#set enum(numbering: "(a)", spacing: 0.9em)
#block(sticky: true, above: 10pt, below: 4pt)[*Question 1* (calculator) #h(4pt) #text(size: 9pt, fill: gray-c)[Units 4, 5, 8]]
+ $integral_0^8 E(t) dif t approx 1538.854$. About $1538.854$ skaters (about $1539$) come onto the ice. #pts[1~pt: integral; 1~pt: answer]
+ $E(6) - L(6) approx 184.711 - 148 = 36.711 > 0$. Skaters come onto the ice faster than they leave, so the number of skaters is increasing at $t = 6$. #pts[1~pt: compares $E(6)$ and $L(6)$; 1~pt: increasing with reason]
+ $E'(3) = display((80 pi)/7) cos(display((3 pi)/7)) approx 7.989$. At $t = 3$ hours, the rate at which skaters come onto the ice is increasing at $7.989$ skaters per hour per hour. #pts[1~pt: value; 1~pt: meaning with units]
+ Let $N(t) = 35 + integral_0^t (E(s) - L(s)) dif s$. $N'(t) = E(t) - L(t) = 0$ at $t = T approx 6.702588$ (stored). $N' > 0$ for $0 <= t < T$ and $N' < 0$ for $T < t <= 8$. \ Candidates: $N(0) = 35$, $N(T) approx 722.884$, $N(8) approx 677.854$. \ The number of skaters on the ice is greatest at $t approx 6.703$ hours, with about $722.884$ (about $723$) skaters. #pts[1~pt: sets $E(t) = L(t)$; 1~pt: justifies (candidates or sign change); 1~pt: answer]

#block(sticky: true, above: 12pt, below: 4pt)[*Question 2* (no calculator) #h(4pt) #text(size: 9pt, fill: gray-c)[Units 2, 4, 5, 6, 8]]
+ $v'(5) approx display((v(7) - v(3))/(7 - 3)) = display((5 - 8)/4) = -display(3/4)$ meters per second per second. #pts[1~pt: estimate with units]
+ $v$ is differentiable, so it is continuous on $[7, 10]$ and differentiable on $(7, 10)$. $display((v(10) - v(7))/(10 - 7)) = display((-1 - 5)/3) = -2$. By the Mean Value Theorem, yes, there is a time $t$ in $(7, 10)$ with $v'(t) = -2$. #pts[1~pt: difference quotient; 1~pt: conclusion using the Mean Value Theorem with its conditions]
+ $3(8) + 4(5) + 3(-1) + 5(4) = 24 + 20 - 3 + 20 = 61$. \ $integral_0^15 v(t) dif t$ is the change in the drone's height, in meters, from $t = 0$ to $t = 15$ seconds: the drone ends about $61$ meters higher than it started. #pts[1~pt: form of the right sum; 1~pt: value; 1~pt: meaning with units]
+ Height at $t = 15$ $approx 12 + 61 = 73$ meters. \ At $t = 10$, $v(10) = -1 < 0$ and $v'(10) = 2 > 0$. The velocity and the acceleration have opposite signs, so the speed is decreasing. #pts[1~pt: height; 1~pt: decreasing; 1~pt: reason with both signs]

#block(sticky: true, above: 12pt, below: 4pt)[*Question 3* (no calculator) #h(4pt) #text(size: 9pt, fill: gray-c)[Units 2, 5, 6]]
Areas from the graph: $integral_(-4)^(-2) f = pi$ (quarter circle), $integral_(-2)^0 f = 2$, $integral_0^2 f = -2$, $integral_2^3 f = -1$, $integral_3^4 f = 1$.
+ $g(3) = -2 + (-1) = -3$. \ $g(-2) = -integral_(-2)^0 f(t) dif t = -2$. #pts[1~pt: $g(3)$; 1~pt: $g(-2)$]
+ $g'(x) = f(x) = 0$ at $x = 0$ and $x = 3$. \ $g(-4) = -integral_(-4)^0 f(t) dif t = -(pi + 2)$, $g(0) = 0$, $g(3) = -3$, $g(4) = -2$. \ Since $pi + 2 > 3$, the absolute minimum value is $-2 - pi$, at $x = -4$. #pts[1~pt: critical points; 1~pt: values at critical points and endpoints; 1~pt: answer]
+ $g''(x) = f'(x)$. $f$ changes from increasing to decreasing at $x = -2$ and from decreasing to increasing at $x = 2$, so $g''$ changes sign at both. The graph of $g$ has points of inflection at $x = -2$ and $x = 2$. #pts[1~pt: both values; 1~pt: reason]
+ $h'(x) = g(x) + x g'(x) = g(x) + x f(x)$. \ $h'(2) = g(2) + 2f(2) = -2 + 2(-2) = -6$. #pts[1~pt: product rule; 1~pt: answer]

#block(sticky: true, above: 12pt, below: 4pt)[*Question 4* (no calculator) #h(4pt) #text(size: 9pt, fill: gray-c)[Units 3, 4, 7]]
#grid(columns: (1fr, 30%), column-gutter: 12pt, align: (top, horizon),
[
+ Slopes $2x(3 - y)$: \ at $x = 0$ and at $y = 3$ all slopes are $0$; \ $(1, 2)$: $2$; #h(4pt) $(1, 4)$: $-2$; \ $(-1, 2)$: $-2$; #h(4pt) $(-1, 4)$: $2$. #pts[1~pt: zero slopes; 1~pt: nonzero slopes]
], fig("frq4ans", width: 100%, caption: [Slope field for 4(a).]))
#set enum(start: 2)
+ At $(1, 1)$, $display((d y)/(d x)) = 2(1)(3 - 1) = 4$. Tangent line: $y = 1 + 4(x - 1)$. \ $f(1.2) approx 1 + 4(0.2) = 1.8$. #pts[1~pt: tangent line and approximation]
+ $display((d^2 y)/(d x^2)) = 2(3 - y) + 2x(-display((d y)/(d x))) = 2(3 - y) - 4x^2 (3 - y)$ \ $= 2(3 - y)(1 - 2x^2)$. \ At $(1, 1)$: $2(2)(1 - 2) = -4 < 0$. For $1 <= x <= 1.2$, $x^2 > display(1/2)$ and $y < 3$, so $display((d^2 y)/(d x^2)) < 0$ there. The graph of $f$ is concave down on $[1, 1.2]$, so the tangent line lies above it. The approximation $1.8$ is an *overestimate*. #pts[1~pt: second derivative; 1~pt: overestimate with reason]
+ $display((d y)/(3 - y)) = 2x dif x$, so $-ln abs(3 - y) = x^2 + C$. \ At $(1, 1)$: $-ln 2 = 1 + C$, so $C = -1 - ln 2$. \ $ln abs(3 - y) = 1 + ln 2 - x^2$, and $3 - y = 2e^(1 - x^2)$ (positive, since $3 - y = 2$ at $x = 1$). \ $f(x) = 3 - 2e^(1 - x^2)$. #pts[1~pt: separates variables; 1~pt: antiderivatives; 1~pt: constant from the initial condition; 1~pt: solves for $y$]
\
#text(size: 9pt, fill: gray-c)[Check: $f(1.2) = 3 - 2e^(-0.44) approx 1.712 < 1.8$, which agrees with part (c).]

#v(10pt)
#set text(size: 10pt)
== Unit Coverage
#text(size: 9.5pt, fill: gray-c)[Share of score $= display(50/24) dot$ (MC questions) $+ display(50/36) dot$ (FR points), in percent. AP weights are the ranges College Board gives for the multiple-choice section of the AP Calculus AB exam. By share of score, Unit 2 is a little below its range on this exam, and Unit 3 is a little above.]
#v(2pt)
#align(center, table(
  columns: 5, align: (left, center, center, center, center), inset: (x: 8pt, y: 4.5pt), stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if y == 0 { accent-light } else { none },
  [*Unit*], [*MC questions*], [*FR points*], [*Share of score*], [*AP weight*],
  [1 Limits and Continuity], [1, 2, 5, 10, 16], [0], [10.4%], [10 to 15%],
  [2 Differentiation: Definition and Basic Rules], [3, 8], [3], [8.3%], [10 to 15%],
  [3 Composite, Implicit, and Inverse Functions], [7, 9, 11, 13], [2], [11.1%], [5 to 10%],
  [4 Contextual Applications of Differentiation], [17, 19], [7], [13.9%], [10 to 15%],
  [5 Analytical Applications of Differentiation], [14, 15, 20], [9], [18.8%], [15 to 20%],
  [6 Integration and Accumulation of Change], [4, 6, 12, 18, 22], [5], [17.4%], [15 to 20%],
  [7 Differential Equations], [none], [6], [8.3%], [5 to 10%],
  [8 Applications of Integration], [21, 23, 24], [4], [11.8%], [10 to 15%],
))
#text(size: 9.5pt, fill: gray-c)[FR points by unit: Unit 2: 2(a) 1, 3(d) 2. Unit 3: 4(c) 2. Unit 4: 1(b) 2, 1(c) 2, 2(d) 2, 4(b) 1. Unit 5: 1(d) 2, 2(b) 2, 3(b) 3, 3(c) 2. Unit 6: 2(c) 3, 3(a) 2. Unit 7: 4(a) 2, 4(d) 4. Unit 8: 1(a) 2, 1(d) 1, 2(d) 1.]

#v(6pt)
#text(size: 9.5pt, fill: gray-c)[*Figures.* The graph in Question 3 and the axes and slope field in Question 4 were drawn for this exam from its own functions, because each figure must show this exam's numbers. No outside images are used.]
