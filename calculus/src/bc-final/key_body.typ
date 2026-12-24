#import "preamble.typ": *

#set par(justify: false)
#let K(n, letter, body) = ans(str(n) + ".", [*(#letter)* #h(3pt) #body])

#anshead[Section I: Answer Key]
#block(breakable: false, align(center, table(
  columns: (24pt,) * 13, inset: (x: 4pt, y: 5pt), align: center + horizon, stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if y == 0 or y == 2 { accent-light } else { none },
  [1], [2], [3], [4], [5], [6], [7], [8], [9], [10], [11], [12], [13],
  [B], [D], [A], [C], [B], [A], [C], [D], [B], [C], [A], [D], [B],
  [14], [15], [16], [17], [18], [19], [20], [21], [22], [23], [24], [25], [26],
  [C], [A], [D], [B], [C], [D], [A], [C], [B], [D], [A], [C], [B],
)))
#v(2pt)
#text(size: 9.5pt, fill: gray-c)[Each answer appears 6 or 7 times: (A) 6, (B) 7, (C) 7, (D) 6.]

#set text(size: 10pt)
#show math.equation.where(block: false): it => box(it)
#columns(2, gutter: 18pt)[
#block(sticky: true, above: 8pt, below: 5pt, text(weight: "bold", fill: purple-c)[Part A (no calculator)])
#K(1, "B")[Factor: $display(((x - 3)(x + 1))/((x + 1)(x + 2))) = display((x - 3)/(x + 2))$ for $x != -1$. \ At $x = -1$: $display((-4)/1) = -4$. (A) loses the sign. (C) treats $display(0/0)$ as $0$. (D): the hole does not stop the limit from existing.]
#K(2, "D")[Both pieces must give the same value at $x = 2$: $e^0 + k = 2k - 1$, so $1 + k = 2k - 1$ and $k = 2$. (B) uses $e^0 = 0$. (A) uses $k x + 1$ for the right piece. (C) has the wrong sign.]
#K(3, "A")[This is the definition of $f'(display(pi/4))$ for $f(x) = tan x$, since $tan(display(pi/4)) = 1$. \ $f'(display(pi/4)) = sec^2(display(pi/4)) = (sqrt(2))^2 = 2$. (C) is $sec(display(pi/4))$, without the square. (B) is $tan(display(pi/4))$. (D) treats the limit as $display(0/0) = 0$.]
#K(4, "C")[Differentiate: $3x^2 + 2y + 2x y' - 2y y' = 0$, so \ $y' = display((3x^2 + 2y)/(2y - 2x)) = display((12 + 6)/(6 - 4)) = 9$. (A) forgets the term $2x y'$ from the product rule. (B) forgets the term $2y$. (D) has the wrong sign.]
#K(5, "B")[$display(0/0)$, so use L'Hôpital's rule twice: \ $display((display(2/(1 + 2x)) - 2)/(2x)) -> display((-display(4/(1 + 2x)^2))/2) -> -2$. (A) has the wrong sign. (C) forgets the $2$ from $(x^2)'' = 2$. (D) stops at $display(0/0)$.]
#K(6, "A")[$f'(x) = 3x^2 - 12 = 3(x - 2)(x + 2)$, so the critical points are $x = -2$ and $x = 2$. \ $f(-5) = -60$, $f(-2) = 21$, $f(2) = -11$, $f(3) = -4$. \ The least value is $-60$, at the endpoint $x = -5$. (B) checks only the critical points. (C) is $f(3)$. (D) is $f(-2)$.]
#K(7, "C")[With upper vertices $(plus.minus x, 27 - x^2)$, $x > 0$, the area is $A(x) = 2x(27 - x^2) = 54x - 2x^3$. \ $A'(x) = 54 - 6x^2 = 0$ at $x = 3$; $A'$ changes from positive to negative there, so $A$ is greatest at $x = 3$. \ $A(3) = 6 dot 18 = 108$. (A) uses a width of $x$, not $2x$. (B) is the value of $x$. (D) uses a height of $27$.]
#K(8, "D")[With $Delta x = display(3/n)$ and $x_k = 1 + display((3k)/n)$, the sum is a right Riemann sum for $integral_1^4 sqrt(x) dif x$. \ $= display(2/3) (4^(3\/2) - 1) = display(2/3) (8 - 1) = display(14/3)$. (B) is $integral_0^4 sqrt(x) dif x$, which starts at $x = 0$ in place of $x = 1$. (A) is $integral_0^1 sqrt(1 + 3x) dif x$, which uses $Delta x = display(1/n)$. (C) doubles the answer.]
#K(9, "B")[Parts with $u = x + 1$, $dif v = sin(display(x/2)) dif x$, $v = -2 cos(display(x/2))$: \ $-2(x + 1) cos(display(x/2)) + integral 2 cos(display(x/2)) dif x$ \ $= -2(x + 1) cos(display(x/2)) + 4 sin(display(x/2)) + C$. (A) has the wrong sign on the last term. (C) has the wrong sign on $v$. (D) multiplies by $display(1/2)$ where it should divide.]
#K(10, "C")[Partial fractions: $display(4/(x(x + 4))) = display(1/x) - display(1/(x + 4))$. \ $integral_1^b = [ln display(x/(x + 4))]_1^b = ln display(b/(b + 4)) - ln display(1/5)$. \ As $b -> oo$: $0 + ln 5 = ln 5$. (A) uses $display(1/4)$ in place of $display(1/5)$ at $x = 1$. (B) drops the logarithm. (D): each part diverges, but the difference converges.]
#K(11, "A")[Separate: $e^y dif y = x dif x$, so $e^y = display(x^2/2) + C$. \ $f(0) = 0$ gives $C = 1$, so $y = ln(1 + display(x^2/2))$. \ $f(2) = ln(1 + 2) = ln 3$. (B) leaves out $C$. (C) forgets the $display(1/2)$. (D) forgets the logarithm.]
#K(12, "D")[$0.02 P (900 - P) = 18 P (1 - display(P/900))$: a logistic equation with carrying capacity $900$. Since $0 < P(0) < 900$, $P(t) -> 900$. $P$ grows fastest at half the carrying capacity, $P = 450$. (B) uses $0.02 dot 900 = 18$. (A) halves twice. (C) confuses the limit with the point of fastest growth.]
#K(13, "B")[The graphs meet where $sqrt(x) = display(x/3)$: $x = 0$ and $x = 9$. On $0 < x < 9$, $sqrt(x) > display(x/3)$. \ $integral_0^9 (sqrt(x) - display(x/3)) dif x = [display(2/3) x^(3\/2) - display(x^2/6)]_0^9 = 18 - display(27/2) = display(9/2)$. (C) is the area under $y = sqrt(x)$ alone. (A) is the area under $y = display(x/3)$ alone. (D) doubles the answer.]
#K(14, "C")[$display((dif y)/(dif x)) = display((2t + 2)/(3t^2 - 1))$. At $t = 1$: $display(4/2) = 2$. (A) divides the other way. (B) is $display((dif y)/(dif t))$ alone. (D) is $y(1)$.]
#K(15, "A")[$v(t) = vt(3t^2 - 2, 2t^(-1\/2))$ and $a(t) = vt(6t, -t^(-3\/2))$. At $t = 1$: $vt(6, -1)$. (B) is the velocity. (C) loses the sign. (D) is the position.]
#K(16, "D")[I: a $p$-series with $p = display(3/2) > 1$ converges. II: the terms tend to $plus.minus 1$, not $0$, so it diverges by the $n$th term test. III: ratio test, $display(3/(n + 1)) -> 0 < 1$, converges.]
#K(17, "B")[$cos(3x) = 1 - display((3x)^2/(2!)) + dots.c = 1 - display(9/2) x^2 + dots.c$ \ Times $x^2$: the $x^4$ term is $-display(9/2) x^4$. (A) forgets the $2!$. (C) uses $3x^2$ in place of $(3x)^2$. (D) has the wrong sign.]
#K(18, "C")[Ratio test: $display(abs(2x - 1)/5) < 1$, so $-5 < 2x - 1 < 5$, that is $-2 < x < 3$. \ $x = 3$: $sum display(1/n)$ diverges (harmonic). \ $x = -2$: $sum display((-1)^n/n)$ converges by the alternating series test. \ The interval is $-2 <= x < 3$.]

#block(sticky: true, above: 10pt, below: 5pt, text(weight: "bold", fill: purple-c)[Part B (calculator)])
#K(19, "D")[Parallel tangents: $f'(x) = g'(x)$, that is $3x^2 - 2 = display(1/3) e^(x\/3)$. The calculator gives $x = 0.904$, the only solution in $0 < x < 2$. (A) solves $f'(x) = 0$. (B) forgets the factor $display(1/3)$ from the chain rule. (C) solves $f(x) = g(x)$.]
#K(20, "A")[Solve $1 + b^3 + b = 4$: $b = 1.21341$ (the only real solution). \ Differentiate: $3x^2 + 3y^2 y' + y' = 0$, so $y' = -display((3x^2)/(3y^2 + 1))$. \ At $(1, b)$: $y' = -0.554$. (B) forgets the $y'$ from the term $y$. (C) is $b$. (D) has the wrong sign.]
#K(21, "C")[$v(0) = 3 > 0$. The first zero of $v$ for $t > 0$ is $t = 1.915$, and $v$ changes from positive to negative there. (A) solves $t^2 = 3$. (B) is where $v'(t) = 0$. (D) is the second change of direction.]
#K(22, "B")[$f'$ has three zeros in $(0, 3)$: $x = 1.133$, $2.308$, $2.669$. $f'$ changes from positive to negative at $1.133$ and $2.669$ (relative maxima) and from negative to positive at $2.308$ (a relative minimum). (C) counts all critical points.]
#K(23, "D")[$200 + integral_0^8 (r(t) - 45) dif t = 200 + 49.968 = 249.97$ liters. (A) leaves out the $200$ liters at the start. (C) leaves out the drain. (B) leaves out both constant rates.]
#K(24, "A")[The graphs meet at $x = plus.minus b$ with $b = 1.26542$, and $2 cos x >= x^2 - 1$ between them. Washers about $y = -2$: \ $pi integral_(-b)^b [(2 cos x + 2)^2 - (x^2 + 1)^2] dif x = 78.732$. (B) uses the radii $2 cos x$ and $x^2 - 1$, without the shift to $y = -2$. (C) squares the difference of the radii. (D) revolves about $y = 2$.]
#K(25, "C")[Distance $= integral_0^3 sqrt((1 + cos(t^2))^2 + (3e^(-t))^2) dif t = 4.924$. (A) is the length of the displacement vector. (B) adds the two integrals. (D) is the speed at $t = 3$.]
#K(26, "B")[$ln(1 + x) = sum_(n = 1)^oo display(((-1)^(n + 1) x^n)/n)$ for $-1 < x <= 1$. At $x = 0.6$ the sum is $ln 1.6 = 0.470$. (A) is $ln 0.4$. (C) is the geometric sum $display(0.6/1.6)$. (D): $0.6$ is inside the interval of convergence.]
]

#v(8pt)
#anshead[Section II: Free Response, Solutions and Scoring]
#text(size: 9.5pt, fill: gray-c)[Each question is worth 9 points. Points in brackets. Accept equivalent forms. On Question 1, decimal answers must be correct to three decimal places.]

#let Q(n, title) = block(sticky: true, above: 12pt, below: 5pt, text(weight: "bold", fill: accent, size: 11pt)[Question #n #h(4pt) #text(weight: "regular", size: 9.5pt, fill: gray-c)[#title]])
#set enum(numbering: "(a)", spacing: 0.9em)

#Q(1, [Polar curves (Unit 9), calculator])
+ Area of $R = display(1/2) integral_0^(pi\/2) [(2 + sin(2theta))^2 - 2^2] dif theta = 2.393$. \ The exact value is $2 + display(pi/8)$. #pts[1~pt: integrand; 1~pt: limits and the constant $display(1/2)$; 1~pt: answer]
+ $display((dif r)/(dif theta)) = 2 cos(2theta)$, so at $theta = 0.4$, $display((dif r)/(dif theta)) = 2 cos(0.8) = 1.393$. \ Since $r > 0$ and $display((dif r)/(dif theta)) > 0$ there, the distance $r$ from the origin is increasing: the point is moving *away from* the origin. #pts[1~pt: value; 1~pt: answer with reason]
+ With $x = r cos theta$ and $y = r sin theta$: \ $display((dif y)/(dif x)) = display((r' sin theta + r cos theta)/(r' cos theta - r sin theta))$. \ At $theta = display(pi/6)$: $r = 2 + display(sqrt(3)/2)$, $r' = 1$, so \ $display((dif y)/(dif theta)) = 2.98205$ and $display((dif x)/(dif theta)) = -0.56699$. \ The slope is $-5.259$. #pts[1~pt: expression for the slope; 1~pt: answer]
+ The tangent line is horizontal where $display((dif y)/(dif theta)) = 0$ and $display((dif x)/(dif theta)) != 0$, with $y = (2 + sin(2theta)) sin theta$. \ The calculator gives $display((dif y)/(dif theta)) = 0$ at $theta = 1.135$ in $(0, display(pi/2))$, and there $display((dif x)/(dif theta)) = -3.050 != 0$. \ $y = (2 + sin(2.270)) sin(1.135) = 2.507$. #pts[1~pt: sets $display((dif y)/(dif theta)) = 0$; 1~pt: $theta = 1.135$ and $y = 2.507$]

#Q(2, [Graph of $f$ and $g(x) = integral_0^x f(t) dif t$ (Units 3, 4, 5, 6, 8), no calculator])
Areas from the graph: $integral_(-4)^(-3) f = -display(1/2)$, $integral_(-3)^(-1) f = 2$, $integral_(-1)^0 f = display(3/2)$, $integral_0^1 f = display(1/2)$, $integral_1^5 f = -2pi$ (the lower half of a disc of radius $2$).
+ $integral_(-4)^5 f(x) dif x = -display(1/2) + 2 + display(3/2) + display(1/2) - 2pi = display(7/2) - 2pi$. \ Average value $= display(1/9) (display(7/2) - 2pi) = display(7/18) - display((2pi)/9)$. #pts[1~pt: definite integral; 1~pt: answer]
+ $g'(x) = f(x)$, and $f(x) = 0$ in $(-4, 5)$ only at $x = -3$ and $x = 1$. \ At $x = -3$, $f$ changes from negative to positive, so $g$ has a relative minimum. \ At $x = 1$, $f$ changes from positive to negative, so $g$ has a relative maximum. #pts[1~pt: $x = -3$ and $x = 1$; 1~pt: classification; 1~pt: justification]
+ $g(0) = 0$, so the limit has the form $display(0/0)$. L'Hôpital's rule: $display((f(x) - 1)/(2x))$, again $display(0/0)$ because $f(0) = 1$. On $-1 < x < 1$, $f(x) = 1 - x$, so $display((f(x) - 1)/(2x)) = -display(1/2)$. \ The limit is $-display(1/2)$. #pts[1~pt: L'Hôpital's rule; 1~pt: answer]
+ $k'(x) = g'(x^2 - 1) dot 2x = 2x f(x^2 - 1)$. \ $k'(2) = 4 f(3) = 4(-2) = -8$. #pts[1~pt: chain rule with $g' = f$; 1~pt: answer]

#Q(3, [Differential equation and Taylor polynomial (Units 5, 7, 10), no calculator])
+ Step size $0.5$. \ At $(0, 2)$: $display((dif y)/(dif x)) = display(3/2)$, so $f(0.5) approx 2 + 0.5 dot display(3/2) = display(11/4)$. \ At $(0.5, display(11/4))$: $display((dif y)/(dif x)) = display(2.5/2.75) = display(10/11)$, so $f(1) approx display(11/4) + 0.5 dot display(10/11) = display(141/44) approx 3.205$. #pts[1~pt: Euler steps; 1~pt: answer]
+ $display((dif^2 y)/(dif x^2)) = display((-y - (3 - x) display((dif y)/(dif x)))/y^2) = display((-y - display((3 - x)^2/y))/y^2) = -display((y^2 + (3 - x)^2)/y^3)$. \ $f(0) = 2$, $f'(0) = display(3/2)$, $f''(0) = -display((4 + 9)/8) = -display(13/8)$. \ $P_2(x) = 2 + display(3/2) x - display(13/16) x^2$, so $f(1) approx P_2(1) = display(43/16)$. #pts[1~pt: second derivative; 1~pt: $P_2(x)$; 1~pt: approximation]
+ $y dif y = (3 - x) dif x$ \ $display(y^2/2) = 3x - display(x^2/2) + C$. \ At $(0, 2)$: $2 = C$. \ $y^2 = 6x - x^2 + 4$. Since $y = 2 > 0$ at the initial point, \ $y = sqrt(6x - x^2 + 4)$. #pts[1~pt: separation; 1~pt: antiderivatives and constant; 1~pt: solving for $y$]
+ $f'(x) = display((3 - x)/f(x))$ with $f(x) > 0$, so $f'$ has the sign of $3 - x$: positive for $x < 3$ and negative for $x > 3$. So $f$ has a relative maximum at $x = 3$. #pts[1~pt: answer with justification]

#Q(4, [Power series (Unit 10), no calculator])
+ Ratio test: $abs(display((a_(n + 1))/(a_n))) = display(abs(x)/2) dot display(n/(n + 1)) -> display(abs(x)/2)$. It converges when $abs(x) < 2$. \ $x = 2$: $sum display((-1)^(n + 1)/n)$; the terms $display(1/n)$ decrease to $0$, so it converges by the alternating series test. \ $x = -2$: $sum display(((-1)^(n + 1) (-1)^n)/n) = -sum display(1/n)$, the harmonic series: diverges. \ The interval of convergence is $-2 < x <= 2$. #pts[1~pt: ratio limit; 1~pt: $-2 < x < 2$; 1~pt: both endpoints with reasons]
+ $f'(x) = display(1/2) - display(x/4) + display(x^2/8) - dots.c + display(((-1)^(n + 1) x^(n - 1))/2^n) + dots.c$ \ At $x = 1$: a geometric series with first term $display(1/2)$ and ratio $-display(1/2)$, so $f'(1) = display((1\/2)/(1 + 1\/2)) = display(1/3)$. #pts[1~pt: terms and general term; 1~pt: value]
+ $f(1) approx display(1/2) - display(1/8) = display(3/8)$. \ The series for $f(1)$ is $sum display((-1)^(n + 1)/(n dot 2^n))$: it alternates, and its terms $display(1/(n dot 2^n))$ decrease to $0$. By the alternating series error bound, the error is at most the first unused term, $display(1/(3 dot 8)) = display(1/24) < display(1/20)$. \ The first unused term, $+display(1/24)$, is positive, so $f(1) > display(3/8)$: the approximation is *less than* $f(1)$. #pts[1~pt: approximation; 1~pt: error bound; 1~pt: less than, with reason]
+ The coefficient of $x^5$ is $display(1/(5 dot 2^5)) = display(1/160) = display((f^((5)) (0))/(5!))$, so $f^((5)) (0) = display(120/160) = display(3/4)$. #pts[1~pt: answer]

#v(10pt)
#anshead[Exam Blueprint]
#set text(size: 10.5pt)
*Format.* The AP Calculus BC exam from May 2027 has 42 multiple-choice questions (Part A: 29 in 62 minutes, no calculator; Part B: 13 in 38 minutes, graphing calculator) and 6 free-response questions (Part A: 2 in 30 minutes, graphing calculator; Part B: 4 in 60 minutes, no calculator), 3 hours 10 minutes in all. This final keeps the four parts, their order, and the time per question, and cuts the number of questions to fit two hours.

#align(center, table(
  columns: 4, align: center + horizon, inset: (x: 8pt, y: 6pt), stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if y == 0 { accent-light } else { none },
  [*Part*], [*Questions*], [*Time*], [*Time per question (AP exam)*],
  [I, Part A], [18], [38 min], [2.1 min (2.1 min)],
  [I, Part B], [8], [22 min], [2.75 min (2.9 min)],
  [II, Part A], [1], [15 min], [15 min (15 min)],
  [II, Part B], [3], [45 min], [15 min (15 min)],
  [*Total*], [*30*], [*120 min*], [],
))

*Scoring.* Section I: 1 point per question, 26 points. Section II: 9 points per question, 36 points. As on the AP exam, each section counts for half: total $= display(36/26) times$ (Section I) $+$ (Section II), out of 72.

*Unit coverage.* The AP ranges are the BC exam weightings for the multiple-choice section in College Board's Course and Exam Description.

#block(breakable: false, align(center, table(
  columns: (2.55in, auto, auto, auto, auto), align: (left, center, center, center, center), inset: (x: 7pt, y: 5pt), stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if y == 0 { accent-light } else { none },
  [*Unit*], [*MC questions*], [*MC share*], [*AP range*], [*FRQ parts*],
  [1 Limits and Continuity], [1, 2], [7.7%], [5–10%], [],
  [2 Differentiation: Definition and Basic Rules], [3, 19], [7.7%], [5–10%], [],
  [3 Composite, Implicit, and Inverse Functions], [4, 20], [7.7%], [5–10%], [Q2(d)],
  [4 Contextual Applications of Differentiation], [5, 21], [7.7%], [5–10%], [Q2(c)],
  [5 Analytical Applications of Differentiation], [6, 7, 22], [11.5%], [10–15%], [Q2(b), Q3(d)],
  [6 Integration and Accumulation of Change], [8, 9, 10, 23], [15.4%], [15–20%], [Q2],
  [7 Differential Equations], [11, 12], [7.7%], [5–10%], [Q3(a)(c)],
  [8 Applications of Integration], [13, 24], [7.7%], [5–10%], [Q2(a)],
  [9 Parametric, Polar, and Vector-Valued Functions], [14, 15, 25], [11.5%], [10–15%], [Q1],
  [10 Infinite Sequences and Series], [16, 17, 18, 26], [15.4%], [15–20%], [Q3(b), Q4],
)))

*Handouts.* Every question uses only what Handouts 1 to 12 teach. The BC-only topics (integration by parts, partial fractions, improper integrals, Euler's method, logistic growth, parametric, polar and vector functions, series) come from Handouts 7 and 9 to 12.

*Figures.* Both figures, the polar region in Question 1 and the graph of $f$ in Question 2, were drawn for this exam with Python (matplotlib) in the style of the handouts, because each one has to show this exam's own curves and values. No outside images are used, so no image credits are needed.

*Originality.* Every question was written for this exam, with its own functions, numbers, and wording. Question types follow the AP course framework, but no question is copied from a College Board exam. Items close to well-known textbook examples were replaced, and no question repeats one of the three AB exams in this series.
