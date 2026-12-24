#import "head.typ": *
#show: setup.with("Midterm Exam, Units 5 to 8: Answer Key")
#set par(justify: false)
#let pt(n) = box(inset: (x: 3pt, y: 0.5pt), radius: 2pt, fill: green-light, stroke: 0.5pt + green-c, text(size: 8.5pt, fill: green-c, weight: "bold")[#n pt])
#let row(n, k, body) = block(breakable: false, below: 7pt)[#grid(columns: (30pt, 26pt, 1fr), column-gutter: 4pt, text(weight: "bold", fill: accent)[#n.], text(weight: "bold")[(#k)], body)]

#v(0.25in)
#align(center)[
  #text(size: 13pt, fill: gray-c, tracking: 2pt, weight: "bold")[AP CALCULUS AB]
  #v(8pt)
  #text(size: 26pt, weight: "bold", fill: accent)[Midterm Exam, Units 5 to 8]
  #v(2pt)
  #text(size: 17pt, weight: "bold", fill: accent)[Answer Key and Scoring Guide]
  #v(14pt)
  #line(length: 50%, stroke: 1pt + accent)
]
#v(8pt)
== Multiple-choice answers
#align(center, table(columns: 12, inset: (x: 7pt, y: 6pt), align: center + horizon, stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if y == 0 or y == 2 { accent-light } else { none },
  ..range(1, 13).map(i => [*#i*]),
  [B], [C], [A], [D], [B], [A], [C], [D], [A], [B], [D], [C],
  ..range(13, 24).map(i => [*#i*]), table.cell(rowspan: 2, fill: rgb("#d5dbe0"))[],
  [A], [C], [B], [B], [D], [A], [C], [C], [A], [D], [B],
))
#v(4pt)
Each multiple-choice answer is worth 2 points (46 points). Each free-response question is worth 9 points (36 points). Total: 82 points. Questions 1 to 15 are without a calculator; questions 16 to 23 need a calculator.

#tipbox(title: "Topic map")[
  - *Unit 5 (analytical applications of differentiation):* MC 2, 3, 8, 9, 20; FRQ 1(c), FRQ 3(b), 3(c).
  - *Unit 6 (integration and accumulation of change):* MC 1, 5, 6, 7, 14, 23; FRQ 3(a), 3(d).
  - *Unit 7 (differential equations):* MC 4, 10, 12, 16; FRQ 4.
  - *Unit 8 (applications of integration):* MC 11, 13, 15, 17, 18, 19, 21, 22; FRQ 1(a), 1(b), 1(d), FRQ 2.
]

== Multiple-choice solutions

#subp[Section I, Part A (no calculator)]
#row(1, "B", [$integral_1^4 3 x^(1/2) dif x = [2 x^(3/2)]_1^4 = 16 - 2 = 14$ and $integral_1^4 (-2 x^(-2)) dif x = [display(2/x)]_1^4 = display(1/2) - 2 = -display(3/2)$. Total $14 - display(3/2) = display(25/2)$.])
#row(2, "C", [$f'(x) = 6x^2 + 6x - 36 = 6(x + 3)(x - 2)$, which is negative for $-3 < x < 2$.])
#row(3, "A", [The average rate of change is $display((3 - 1)/(6 - (-2))) = display(1/4)$. Solve $f'(c) = display(1/(2 sqrt(c + 3))) = display(1/4)$: $sqrt(c + 3) = 2$, so $c = 1$.])
#row(4, "D", [$y' = -6 e^(-2x)$. Since $3 e^(-2x) = y - 1$, $y' = -2(y - 1) = 2 - 2y$.])
#row(5, "B", [By the chain rule, $F'(x) = sqrt((3x)^2 + 7) dot 3$, so $F'(1) = 3 sqrt(16) = 12$.])
#row(6, "A", [Let $u = x^2 + 1$, $dif u = 2x dif x$: $integral_1^2 3 u^2 dif u = [u^3]_1^2 = 8 - 1 = 7$.])
#row(7, "C", [$display(1/2) dot 2 (4 + 6) + display(1/2) dot 1 (6 + 5) + display(1/2) dot 4 (5 + 9) = 10 + 5.5 + 28 = 43.5$.])
#row(8, "D", [$f''$ changes sign at $x = 0$, $x = 1$ and $x = 4$ (odd powers). It does not change sign at $x = -2$, because $(x + 2)^2 >= 0$. Three points of inflection.])
#row(9, "A", [$f' < 0$ for $x < 0$ and $f' > 0$ for $x > 0$, so $f$ has a relative minimum at $x = 0$. Near $x = 3$, $f' > 0$ on both sides, so there is no extremum there.])
#row(10, "B", [Separate: $y^(-2) dif y = 2x dif x$, so $-display(1/y) = x^2 + C$. With $f(0) = display(1/3)$, $C = -3$, so $y = display(1/(3 - x^2))$ and $f(1) = display(1/2)$.])
#row(11, "D", [$x^2 - 2x = x + 4$ gives $x^2 - 3x - 4 = 0$, so $x = -1$ and $x = 4$. Area $= integral_(-1)^4 (4 + 3x - x^2) dif x = [4x + display((3x^2)/2) - display(x^3/3)]_(-1)^4 = display(56/3) - (-display(13/6)) = display(125/6)$.])
#row(12, "C", [The slopes are $0$ along the line $y = x$, positive below it and negative above it. At $(2, 0)$ the slope is $2$; at $(0, 2)$ it is $-2$. Only $display((dif y)/(dif x)) = x - y$ fits.])
#row(13, "A", [$V = pi integral_0^(pi/3) (2 sec x)^2 dif x = 4 pi [tan x]_0^(pi/3) = 4 pi sqrt(3)$.])
#row(14, "C", [$x^2 + 4x + 5 = (x + 2)^2 + 1$, so the integral is $[arctan(x + 2)]_(-2)^(-1) = arctan 1 - arctan 0 = display(pi/4)$.])
#row(15, "B", [$v(t) = (t - 1)(t - 5)$ changes sign at $t = 1$ and $t = 5$. With $F(t) = display(t^3/3) - 3t^2 + 5t$: $F(0) = 0$, $F(1) = display(7/3)$, $F(5) = -display(25/3)$, $F(6) = -6$. Distance $= display(7/3) + display(32/3) + display(7/3) = display(46/3)$.])

#subp[Section I, Part B (calculator)]
#row(16, "B", [$P(t) = 500 dot 2^(t/6)$, so $P(10) = 500 dot 2^(10/6) approx 1587.401$.])
#row(17, "D", [$integral_0^6 (20 + 8 sin(display(t/3))) dif t approx 153.988$ people (radian mode).])
#row(18, "A", [$display(1/3) integral_0^3 ln(1 + x^2) dif x approx display(3.40585/3) approx 1.135$.])
#row(19, "C", [$x(3) = 1 + integral_0^3 2 cos(display(t^2/3)) dif t approx 1 + 2.436 = 3.436$.])
#row(20, "C", [$f'(x) = 0$ at $x approx 0.409$ and $x approx 5.666$. $f'$ changes from positive to negative at $x approx 0.409$ (a relative maximum) and from negative to positive at $x approx 5.666$, so that is the relative minimum.])
#row(21, "A", [$V = display(sqrt(3)/4) integral_0^2 (display(3/(1 + x^2)))^2 dif x approx 2.937$.])
#row(22, "D", [The curves meet at $x = 0$ and $x = B approx 2.51286$, with $ln(x + 1)$ on top. $V = pi integral_0^B ((ln(x + 1))^2 - (display(x/2))^2) dif x approx 1.324$.])
#row(23, "B", [Solve $integral_1^x sqrt(t^3 + 1) dif t = 5$ with the calculator's solver: $x approx 2.753$.])

== Free-response solutions and scoring

#frqhead(1, 9)
Let $W(t)$ be the amount of water in the tank, in gallons. Then $W'(t) = R(t) - U(t)$.
#pp2("a", [$integral_0^10 R(t) dif t approx 198.717$ gallons.], [#pt(1) integral #h(4pt) #pt(1) answer])
#pp2("b", [$R(6) approx 19.051$ and $U(6) approx 12.899$, so $W'(6) = R(6) - U(6) approx 6.152 > 0$. The amount of water is *increasing* at $t = 6$, because water flows in faster than it is pumped out.], [#pt(1) considers $R(6) - U(6)$ #h(4pt) #pt(1) answer with reason])
#pp2("c", [$W'(t) = R(t) - U(t) = 0$ at $t = a approx 0.29151$ and $t = b approx 7.39503$. Candidates:
  #vtable(([$t$], [$0$], [$a approx 0.292$], [$b approx 7.395$], [$10$]), ([$W(t)$], [$150$], [$148.834$], [$237.822$], [$226.554$]))
  where $W(t) = 150 + integral_0^t (R(x) - U(x)) dif x$. The tank holds the greatest amount, about *237.822 gallons*, at $t approx 7.395$ hours. (Also: $W' > 0$ on $(a, b)$ and $W' < 0$ on $(b, 10)$.)],
  [#pt(1) sets $R(t) - U(t) = 0$ #h(4pt) #pt(1) candidates test or sign analysis #h(4pt) #pt(1) answer])
#pp2("d", [$150 + integral_0^10 (R(t) - U(t)) dif t - integral_10^T U(t) dif t = 150$, or equivalently $integral_10^T (8 + 2 sqrt(t)) dif t = integral_0^10 (R(t) - U(t)) dif t approx 76.554$.], [#pt(1) integral of $U$ from $10$ to $T$ #h(4pt) #pt(1) correct equation])

#pagebreak(weak: true)
#frqhead(2, 9)
The graphs meet where $6 - x^2 = e^(x/2)$: $x = A approx 1.86118$. On $(0, A)$, $f$ is above $g$.
#pp2("a", [Area $= integral_0^A (6 - x^2 - e^(x/2)) dif x approx 5.946$.], [#pt(1) integral with limits #h(4pt) #pt(1) answer])
#pp2("b", [The outer radius is $f(x) + 1 = 7 - x^2$; the inner radius is $g(x) + 1 = e^(x/2) + 1$.
  $ V = pi integral_0^A ((7 - x^2)^2 - (e^(x/2) + 1)^2) dif x approx 163.807. $], [#pt(1) limits and constant #h(4pt) #pt(1) integrand #h(4pt) #pt(1) answer])
#pp2("c", [The base is $f(x) - g(x)$ and the height is $2(f(x) - g(x))$, so the area of a cross section is $2(f(x) - g(x))^2$.
  $ V = integral_0^A 2 (6 - x^2 - e^(x/2))^2 dif x approx 46.039. $], [#pt(1) integrand #h(4pt) #pt(1) answer])
#pp2("d", [$integral_0^k (6 - x^2 - e^(x/2)) dif x = display(1/2) integral_0^A (6 - x^2 - e^(x/2)) dif x approx 2.97302$. The calculator's solver gives $k approx 0.634$.], [#pt(1) equation #h(4pt) #pt(1) answer])

#frqhead(3, 9)
Areas from the graph: the triangle on $[-4, -2]$ has area $2$ (above the axis); each quarter of the semicircle on $[-2, 0]$ and $[0, 2]$ has area $pi$ (below the axis); the triangle on $[2, 4]$ has area $2$ and the rectangle on $[4, 6]$ has area $4$ (above the axis).
#pp2("a", [$g(-4) = -integral_(-4)^0 f(t) dif t = -(2 - pi) = pi - 2$. #h(6pt) $g(4) = integral_0^4 f(t) dif t = -pi + 2 = 2 - pi$.], [#pt(1) $g(-4)$ #h(4pt) #pt(1) $g(4)$])
#pp2("b", [$g' = f$ is negative on $(-2, 2)$, so $g$ is decreasing there. $g' = f$ is increasing on $(0, 4)$, so $g$ is concave up there. Both hold on *$(0, 2)$*.], [#pt(1) interval #h(4pt) #pt(1) reason])
#pp2("c", [$g'(x) = f(x) = 0$ at $x = -2$ and $x = 2$. Candidates: $g(-4) = pi - 2 approx 1.14$, $g(-2) = -integral_(-2)^0 f(t) dif t = pi$, $g(2) = -pi$, $g(6) = -pi + 2 + 4 = 6 - pi$. Since $pi > 3$, $6 - pi < 3 < pi$. The absolute maximum value is *$pi$*, at $x = -2$.], [#pt(1) critical points #h(4pt) #pt(1) candidates test #h(4pt) #pt(1) answer])
#pp2("d", [On $[-2, 2]$, $f(x) = -sqrt(4 - x^2)$, so $f'(x) = display(x/sqrt(4 - x^2))$ and $g''(1) = f'(1) = display(1/sqrt(3)) = display(sqrt(3)/3)$. #linebreak() $h'(x) = g(x) + x f(x)$, so $h'(4) = (2 - pi) + 4 dot 2 = 10 - pi$.], [#pt(1) $g''(1)$ #h(4pt) #pt(1) $h'(4)$])

#frqhead(4, 9)
#pp2("a", [#grid(columns: (1fr, 34%), column-gutter: 12pt, align: (top, horizon),
  [Slopes $(1 + x)(3 - y)$: all $0$ at $x = -1$ and at $y = 3$; at $x = 0$: $2$ for $y = 1$ and $1$ for $y = 2$; at $x = 1$: $4$ for $y = 1$ and $2$ for $y = 2$.],
  fig("frq4_key", width: 100%))], [#pt(1) zero slopes #h(4pt) #pt(1) nonzero slopes])
#pp2("b", [$f'(1) = (1 + 1)(3 - 1) = 4$. Tangent line: $y = 1 + 4(x - 1)$. So $f(1.2) approx 1 + 4(0.2) = 1.8$.], [#pt(1) tangent line #h(4pt) #pt(1) approximation])
#pp2("c", [$display((dif^2 y)/(dif x^2)) = (3 - y) - (1 + x) display((dif y)/(dif x)) = (3 - y) - (1 + x)^2 (3 - y) = (3 - y)(1 - (1 + x)^2)$. For $1 <= x <= 1.2$, $(1 + x)^2 >= 4$, so $1 - (1 + x)^2 < 0$. Also $y < 3$, because the solution starts at $y = 1$ and cannot cross the equilibrium solution $y = 3$. So $display((dif^2 y)/(dif x^2)) < 0$ on $[1, 1.2]$. The graph of $f$ is concave down there, so the tangent line lies above the graph and $1.8$ is an *overestimate*.], [#pt(1) second derivative #h(4pt) #pt(1) overestimate with reason])
#pp2("d", [Separate: $display(1/(3 - y)) dif y = (1 + x) dif x$. Integrate: $-ln abs(3 - y) = x + display(x^2/2) + C$. At $(1, 1)$: $-ln 2 = display(3/2) + C$, so $C = -ln 2 - display(3/2)$. Since $y < 3$ near $x = 1$, $abs(3 - y) = 3 - y$:
  $ 3 - y = 2 e^((3 - 2x - x^2)/2), quad y = 3 - 2 e^((3 - 2x - x^2)/2). $], [#pt(1) separates variables #h(4pt) #pt(1) antiderivatives and constant #h(4pt) #pt(1) answer])

#v(8pt)
#align(center, text(size: 9pt, fill: gray-c)[Figure note: every graph in the exam and this key was drawn for this exam from its own functions and values. No outside images are used.])
