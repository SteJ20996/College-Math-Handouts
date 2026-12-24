#import "tpl.typ": *

#let pts(t) = text(size: 8.5pt, fill: gray-c)[\[#t\]]

#anshead[Mixed Review, Section I: Answer Key]

#block(breakable: false, align(center, table(
  columns: 9, inset: (x: 5pt, y: 5pt), align: center + horizon, stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if y == 0 or y == 2 { accent-light } else { none },
  [1], [2], [3], [4], [5], [6], [7], [8], [9],
  [B], [C], [A], [D], [C], [B], [D], [A], [C],
  [10], [11], [12], [13], [14], [15], [16], [17], [],
  [A], [B], [D], [B], [C], [A], [B], [D], [],
)))

#block[
#ans("1.")[*(B)* #h(3pt) "Inversely proportional to $sqrt(Q)$" means $k$ divided by $sqrt(Q)$. Choice A is "proportional to $sqrt(Q)$", and C drops the square root.]
#ans("2.")[*(C)* #h(3pt) $y = 5x^2$ gives $y' = 10x$, and $display((2y)/x) = display((10x^2)/x) = 10x$. They match. For B: $y' = 2x$ but $display((2y)/x) = 2x + display(2/x)$.]
#ans("3.")[*(A)* #h(3pt) $y = c$ has $y' = 0$, so we need $x(c^2 - 9) = 0$ for *every* $x$. So $c^2 = 9$: $c = -3$ or $c = 3$. ($c = 0$ gives $-9x$, which is not always $0$. B forgets $c = -3$.)]
#ans("4.")[*(D)* #h(3pt) The slopes are $0$ along the line $y = x$, so A or D. At $(0, 1)$ the slope is positive: D gives $1 - 0 = 1$, A gives $-1$. (B is $0$ along $y = -x$; C is $0$ on both axes.)]
#ans("5.")[*(C)* #h(3pt) The segments are flat along $y = 0$ and $y = 2$. Between them the slopes are positive, so the curve through $(0, 1)$ rises toward $y = 2$. It cannot cross $y = 2$, so the limit is $2$.]
#ans("6.")[*(B)* #h(3pt) Slope at $(1, 3)$: $1^2 - 2 dot 3 = -5$. \ $f(1.2) approx 3 + (-5)(0.2) = 2$. (A uses slope $+5$; C multiplies by $1.2$ instead of $0.2$; D drops the $2$ in $2y$.)]
#ans("7.")[*(D)* #h(3pt) $display(1/y) dif y = 3x^2 dif x$, so \ $ln abs(y) = x^3 + C$. Then $abs(y) = e^C e^(x^3)$, and $y = A e^(x^3)$ with $A = plus.minus e^C$ (and $A = 0$ gives $y = 0$). This is $y = C e^(x^3)$. A puts $C$ in the wrong place; B differentiates $3x^2$ instead of integrating.]
#ans("8.")[*(A)* #h(3pt) Doubling time $display((ln 2)/k) = 10$, so $k = display((ln 2)/10)$. \ $(d P)/(d t) = k P = display((ln 2)/10) dot 5000$ \ $= 500 ln 2 approx 346.6$ people per year.]
#ans("9.")[*(C)* #h(3pt) $(d^2 y)/(d x^2) = 1 + 2y (d y)/(d x)$. \ At $(1, 2)$: $(d y)/(d x) = 1 + 4 = 5$, so \ $(d^2 y)/(d x^2) = 1 + 2 dot 2 dot 5 = 21$. (A forgets the factor $(d y)/(d x)$.)]
#ans("10.")[*(A)* #h(3pt) $display(1/y) dif y = cos x dif x$, so \ $ln abs(y) = sin x + C$. At $(0, 4)$: $ln 4 = C$. So $abs(y) = 4 e^(sin x)$, and $y > 0$ at the start: $y = 4 e^(sin x)$. (C uses $C = 4$ instead of $ln 4$.)]
#ans("11.")[*(B)* #h(3pt) $y^(-2) dif y = 2x dif x$, so \ $-display(1/y) = x^2 + C$. At $(0, display(1/4))$: $C = -4$. \ $y = display(1/(4 - x^2))$. It is undefined at $x = plus.minus 2$. The domain is the one open interval that contains $x = 0$: $-2 < x < 2$.]
#ans("12.")[*(D)* #h(3pt) At $(1, 2)$: $(d y)/(d x) = 2 - 2 = 0$, a critical point. \ $(d^2 y)/(d x^2) = (d y)/(d x) - 2 = 0 - 2 = -2 < 0$. By the Second Derivative Test, $f$ has a relative maximum at $x = 1$.]
#ans("13.")[*(B)* #h(3pt) $display(1/(y - 2)) dif y = x dif x$, so \ $ln abs(y - 2) = display(x^2/2) + C$. At $(0, 1)$: $ln 1 = 0 = C$. \ $abs(y - 2) = e^(inline(x^2/2))$. At the start $y - 2 = -1 < 0$, so $y - 2 = -e^(inline(x^2/2))$. (A keeps the wrong sign: it gives $y(0) = 3$.)]
#ans("14.")[*(C)* #h(3pt) $f(2) = 3 + integral_0^2 e^(-x^2) dif x$ \ $approx 3 + 0.882 = 3.882$. (B uses $e^(-4)$, the slope at $x = 2$, instead of the integral.)]
#ans("15.")[*(A)* #h(3pt) $A = 80 e^(k t)$ with $k = -display((ln 2)/5)$, so \ $A(12) = 80 (display(1/2))^(12/5) approx 15.16$ grams. (D uses $k > 0$; C uses the exponent $display(5/12)$ instead of $display(12/5)$.)]
#ans("16.")[*(B)* #h(3pt) $500 e^(3k) = 800$, so $k = display((ln 1.6)/3)$. \ $500 e^(k t) = 2000$ gives $e^(k t) = 4$, \ $t = display((ln 4)/k) approx 8.85$ hours. (D forgets the $500$: it solves $e^(k t) = 2000$.)]
#ans("17.")[*(D)* #h(3pt) $T = 70 + 280 e^(-k t)$. From $T(10) = 250$: $e^(-10k) = display(180/280) = display(9/14)$. \ $T(30) = 70 + 280 (display(9/14))^3 approx 144.39$. (A uses $T = 350 e^(-k t)$, with no room temperature. B finds $k$ from $display(250/350)$, leaving out the room temperature, then uses the right formula.)]
]

#anshead[Mixed Review, Section II: Free Response]

#tipbox(title: "How separation of variables is scored")[On the AP exam, a solution with *no constant of integration* earns at most the separation and antiderivative points of that part. A solution with *no separation of variables* earns no points for that part.]

#set enum(numbering: "(a)", spacing: 0.9em)
#block(sticky: true, above: 10pt, below: 4pt)[*Question 1*]
+ Slopes $2(x - 1) sqrt(y)$: \ row $y = 4$: $-4$, $0$, $4$, $8$; \ row $y = 1$: $-2$, $0$, $2$, $4$; \ row $y = 0$: $0$, $0$, $0$, $0$ \ (for $x = 0$, $1$, $2$, $3$).
  #fig("p10_frq1ans", width: 85%, caption: [Completed slope field for Question 1(a).])
  #pts[1~pt: zero slopes and nonzero slopes correct]
+ Product rule and chain rule, then replace $(d y)/(d x)$: \ $(d^2 y)/(d x^2) = 2 sqrt(y) + 2(x - 1) dot display(1/(2 sqrt(y))) dot (d y)/(d x)$ \ $= 2 sqrt(y) + display((x - 1)/sqrt(y)) dot 2(x - 1) sqrt(y)$ \ $= 2 sqrt(y) + 2(x - 1)^2$. \ For $y > 0$ the first term is positive and the second is never negative, so $(d^2 y)/(d x^2) > 0$. Every solution curve is concave up wherever $y > 0$. #pts[1~pt: second derivative; 1~pt: explanation]
+ Slope at $(2, 1)$: $2(2 - 1) sqrt(1) = 2$. \ Tangent line: $y = 1 + 2(x - 2)$. \ $f(2.2) approx 1 + 2(0.2) = 1.4$. \ For $2 <= x <= 2.2$ the slope is positive, so $y$ rises from $1$ and stays positive. By (b), the graph of $f$ is concave up on $[2, 2.2]$, so the tangent line lies below it. The approximation is an *underestimate*. #pts[1~pt: tangent line and approximation; 1~pt: underestimate with reason]
+ $display(1/sqrt(y)) dif y = 2(x - 1) dif x$ \ $2 sqrt(y) = (x - 1)^2 + C$ \ At $(2, 1)$: $2 = 1 + C$, so $C = 1$. \ $sqrt(y) = display(((x - 1)^2 + 1)/2)$. \ The right side is always positive, so we can square: \ $f(x) = display(((x - 1)^2 + 1)^2/4)$. #pts[1~pt: separation; 1~pt: antiderivatives; 1~pt: constant of integration and uses initial condition; 1~pt: solves for $y$. With no constant of integration: at most 2 of these 4 points.]

#block(sticky: true, above: 10pt, below: 4pt)[*Question 2*]
+ $T'(5) approx display((T(10) - T(0))/(10 - 0))$ \ $= display((142 - 198)/10) = -5.6$ \ degrees Fahrenheit per minute. \ Then $-5.6 approx -k (166 - 70) = -96 k$, \ so $k approx display(5.6/96) approx 0.0583$. #pts[1~pt: estimate with units; 1~pt: estimate of $k$]
+ $T'(t) = -128 k e^(-k t)$, and \ $-k (T - 70) = -k dot 128 e^(-k t)$. They match. $T(0) = 70 + 128 = 198$. \ $166 = 70 + 128 e^(-5k)$ gives \ $e^(-5k) = display(96/128) = display(3/4)$, \ so $k = display(1/5) ln display(4/3) approx 0.0575$. #pts[1~pt: verifies; 1~pt: exact $k$]
+ $(d^2 T)/(d t^2) = -k (d T)/(d t) = -k (-k (T - 70))$ \ $= k^2 (T - 70)$. \ For $T > 70$ this is positive, so the graph of $T$ is concave up. $T'$ is negative and increasing toward $0$, so the tea cools more and more slowly as time goes on. #pts[1~pt: second derivative; 1~pt: concave up with meaning]
+ $e^(-k t) -> 0$, so $lim_(t -> oo) T(t) = 70$. In the long run the tea's temperature gets close to the room temperature, $70$ degrees Fahrenheit. \ $100 = 70 + 128 e^(-k t)$ gives $e^(-k t) = display(30/128)$, \ $t = display(1/k) ln display(128/30)$, with $k = display(1/5) ln display(4/3)$: \ $t approx 25.216$ minutes. #pts[1~pt: limit with meaning; 1~pt: equation; 1~pt: answer]

#block(sticky: true, above: 10pt, below: 4pt)[*Question 3*]
+ $(d^2 y)/(d x^2) = 2 e^y + 2x e^y (d y)/(d x)$ \ $= 2 e^y + 2x e^y (2x e^y)$ \ $= 2 e^y + 4x^2 e^(2y)$. \ At $(0, 0)$: $(d y)/(d x) = 0$ and $(d^2 y)/(d x^2) = 2 > 0$. By the Second Derivative Test, $f$ has a relative minimum at $x = 0$. #pts[1~pt: second derivative; 1~pt: relative minimum with reason]
+ $e^(-y) dif y = 2x dif x$ \ $-e^(-y) = x^2 + C$ \ At $(0, 0)$: $-1 = 0 + C$, so $C = -1$. \ $e^(-y) = 1 - x^2$ \ $-y = ln(1 - x^2)$ \ $f(x) = -ln(1 - x^2)$. #pts[1~pt: separation; 1~pt: antiderivatives; 1~pt: constant of integration; 1~pt: uses initial condition; 1~pt: solves for $y$. With no constant of integration: at most 2 of these 5 points.]
+ $ln(1 - x^2)$ needs $1 - x^2 > 0$, so $-1 < x < 1$. This open interval contains the initial value $x = 0$, and $f$ is differentiable on it. As $x -> plus.minus 1$, $f(x) -> oo$. Domain: $-1 < x < 1$. #pts[1~pt: domain; 1~pt: reason]

#block(sticky: true, above: 10pt, below: 4pt)[*Question 4*]
+ Separation gives $P = P_0 e^(k t)$, and $P_0 = 2000$: $P(t) = 2000 e^(k t)$. \ $5000 = 2000 e^(4k)$ gives $e^(4k) = display(5/2)$, \ $k = display(1/4) ln display(5/2) approx 0.2291$. #pts[1~pt: $P(t)$; 1~pt: exact $k$]
+ Doubling: $e^(k t) = 2$, so \ $t = display((ln 2)/k) approx 3.026$ hours. \ $P(10) = 2000 e^(10 k) = 2000 (display(5/2))^(5/2)$ \ $approx 19764$ bacteria. #pts[1~pt: doubling time; 1~pt: $P(10)$]
+ $(d P)/(d t) = k P = 10000 k$ \ $approx 2290.7$ bacteria per hour. \ $2000 e^(k t) = 10000$ gives $e^(k t) = 5$, \ $t = display((ln 5)/k) approx 7.026$ hours. #pts[1~pt: uses the equation $P' = k P$; 1~pt: rate with units; 1~pt: time]
+ $(d^2 P)/(d t^2) = k (d P)/(d t) = k (k P) = k^2 P$. \ $k^2 > 0$ and $P = 2000 e^(k t) > 0$ for all $t$, so $(d^2 P)/(d t^2) > 0$ and the graph of $P$ is concave up for all $t$. #pts[1~pt: second derivative; 1~pt: reason]
