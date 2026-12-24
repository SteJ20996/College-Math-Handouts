#import "tpl.typ": *

#let pts(t) = text(size: 8.5pt, fill: gray-c)[\[#t\]]

#anshead[Mixed Review, Section I: Answer Key]

#align(center, table(
  columns: 9, inset: (x: 5pt, y: 5pt), align: center + horizon, stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if y == 0 or y == 2 { accent-light } else { none },
  [1], [2], [3], [4], [5], [6], [7], [8], [9],
  [B], [D], [A], [C], [B], [C], [A], [D], [C],
  [10], [11], [12], [13], [14], [15], [16], [17], [],
  [A], [D], [B], [C], [B], [D], [A], [C], [],
))

#block[
#ans("1.")[*(B)* #h(3pt) Antiderivative of $6x^2$ is $2x^3$; of $4 cos x$ is $4 sin x$. \ Answer: $2x^3 + 4 sin x + C$.]
#ans("2.")[*(D)* #h(3pt) $integral 3 x^(1/2) dif x = 2 x^(3/2)$. \ $lr([2 x^(3/2)])_1^4 = 2 dot 8 - 2 dot 1 = 14$.]
#ans("3.")[*(A)* #h(3pt) $integral_0^2 f(x) dif x = 7 - 3 = 4$. \ $3 dot 4 - 2 (-4) = 12 + 8 = 20$.]
#ans("4.")[*(C)* #h(3pt) Widths $1, 2, 3, 2$; right heights $5, 4, 8, 6$: \ $1 dot 5 + 2 dot 4 + 3 dot 8 + 2 dot 6$ \ $= 5 + 8 + 24 + 12 = 49$.]
#ans("5.")[*(B)* #h(3pt) $Delta x = display(3/n)$ and $x_i = 1 + display((3i)/n)$ run from $1$ to $4$, and the height is $x_i^2$. So the limit is $integral_1^4 x^2 dif x$ ($= 21$). Choice A has the wrong interval for $x^2$.]
#ans("6.")[*(C)* #h(3pt) $f$ increasing: $L < I < R$, and $T = display((L + R)/2) > L$. $f$ concave down: $T < I < M$. So $L < T < I < M$.]
#ans("7.")[*(A)* #h(3pt) Areas: $1 + 2 + 1 = 4$ on $[0, 3]$; \ $-1 - 2 = -3$ on $[3, 5]$. \ $g(5) = 4 - 3 = 1$.]
#ans("8.")[*(D)* #h(3pt) $g' = f$ changes from negative to positive only at $x = 6$. (At $x = 3$ it changes from positive to negative: a maximum.)]
#ans("9.")[*(C)* #h(3pt) Decreasing: $g' = f < 0$ on $(3, 6)$. Concave up: $f$ increasing on $(0, 1)$ and $(5, 8)$. Both: $(5, 6)$.]
#ans("10.")[*(A)* #h(3pt) FTC Part 1 with the chain rule: \ $sqrt(1 + (x^3)^2) dot 3x^2 = 3x^2 sqrt(1 + x^6)$.]
#ans("11.")[*(D)* #h(3pt) $u = x^3 + 1$, $dif u = 3x^2 dif x$: \ $display(1/3) integral u^(1/2) dif u = display(1/3 dot 2/3) u^(3/2) + C$ \ $= display(2/9) (x^3 + 1)^(3/2) + C$.]
#ans("12.")[*(B)* #h(3pt) $dif u = 2x dif x$, so $x dif x = display(1/2) dif u$. Limits: $x = 0 -> u = 1$, $x = 2 -> u = 5$. Answer: $display(1/2) integral_1^5 u^3 dif u$.]
#ans("13.")[*(C)* #h(3pt) $x^2 - 2x + 5 = (x - 1)^2 + 4$. \ $lr([1/2 arctan((x - 1)/2)])_1^3$ \ $= display(1/2) (arctan 1 - arctan 0) = display(pi/8)$.]
#ans("14.")[*(B)* #h(3pt) $1.5 dot display((20 + 26)/2) + 2.5 dot display((26 + 35)/2)$ \ $+ 2 dot display((35 + 31)/2) + 3 dot display((31 + 18)/2)$ \ $= 34.5 + 76.25 + 66 + 73.5$ \ $= 250.25$ gallons.]
#ans("15.")[*(D)* #h(3pt) $f(3) = f(1) + integral_1^3 sqrt(x^3 + 1) dif x$ \ $approx 4 + 6.230 = 10.230$.]
#ans("16.")[*(A)* #h(3pt) Calculator: $integral_0^2 sin(t^2) dif t approx 0.805$. ($-0.757$ is $g'(2) = sin 4$.)]
#ans("17.")[*(C)* #h(3pt) Solve $integral_0^k sqrt(1 + t^3) dif t - 5 = 0$ with the calculator: $k approx 2.499$. ($2.884$ solves $sqrt(1 + k^3) = 5$, a wrong setup.)]
]

#anshead[Mixed Review, Section II: Free Response]

#set enum(numbering: "(a)", spacing: 0.9em)
#block(sticky: true, above: 10pt, below: 4pt)[*Question 1*]
+ $integral_0^12 R(t) dif t$ is the total amount of water, in gallons, pumped into the tank from $t = 0$ to $t = 12$ hours. \ Left sum: \ $2 dot 30 + 3 dot 38 + 4 dot 46 + 3 dot 52$ \ $= 60 + 114 + 184 + 156$ \ $= 514$ gallons. #pts[1~pt: meaning with units; 1~pt: left sum]
+ Underestimate. $R$ is increasing on $[0, 12]$, so on each subinterval the left endpoint gives the smallest value of $R$, and each rectangle lies under the graph. #pts[1~pt: underestimate; 1~pt: reason]
+ $2 dot display((30 + 38)/2) + 3 dot display((38 + 46)/2)$ \ $+ 4 dot display((46 + 52)/2) + 3 dot display((52 + 54)/2)$ \ $= 68 + 126 + 196 + 159$ \ $= 549$ gallons. \ Underestimate. $R$ is concave down, so each trapezoid lies under the graph of $R$. #pts[1~pt: setup; 1~pt: value; 1~pt: underestimate with reason]
+ Amount at $t = 12$: \ $300 + integral_0^12 R(t) dif t - 45 dot 12$ \ $approx 300 + 549 - 540 = 309$ gallons. \ At $t = 5$ the water changes at the rate $R(5) - 45 = 46 - 45 = 1$~gal/hr. This is positive, so the amount is increasing at $t = 5$. #pts[1~pt: amount at $t = 12$; 1~pt: increasing with reason]

#block(sticky: true, above: 10pt, below: 4pt)[*Question 2*]
+ $g(4) = integral_0^4 f(t) dif t$ \ $= 2 + 1 - 1 = 2$ \ (triangle of area $2$ on $[0, 2]$, then $+1$ on $[2, 3]$ and $-1$ on $[3, 4]$). \ $g(-4) = integral_0^(-4) f(t) dif t = -integral_(-4)^0 f(t) dif t$. The semicircle area is $display(1/2) pi dot 2^2 = 2 pi$, below the axis, so $integral_(-4)^0 f(t) dif t = -2 pi$ and $g(-4) = 2 pi$. #pts[1~pt: $g(4)$; 1~pt: $g(-4)$]
+ $g'(x) = f(x)$, so $g'(-2) = f(-2) = -2$. \ $g''(x) = f'(x)$, so $g''(3)$ is the slope of the segment from $(2, 2)$ to $(4, -2)$: \ $g''(3) = display((-2 - 2)/(4 - 2)) = -2$. #pts[1~pt: each value]
+ $g' = f$ changes from negative to positive at $x = 0$, so $g$ has a relative minimum at $x = 0$. \ $g' = f$ changes from positive to negative at $x = 3$, so $g$ has a relative maximum at $x = 3$. \ $g'' = f'$ changes sign where $f$ changes from decreasing to increasing or back: at $x = -2$ (the bottom of the semicircle) and at $x = 2$ (the peak of $f$). So the graph of $g$ has points of inflection at $x = -2$ and $x = 2$. #pts[1~pt: minimum with reason; 1~pt: maximum with reason; 1~pt: inflection points with reason]
+ Candidates: the endpoints and the critical points $x = 0$ and $x = 3$. \ $g(-4) = 2 pi approx 6.28$, $g(0) = 0$, \ $g(3) = 2 + 1 = 3$, $g(4) = 2$. \ Absolute maximum: $2 pi$, at $x = -4$. \ Absolute minimum: $0$, at $x = 0$. #pts[1~pt: candidates with values; 1~pt: both answers]

#block(sticky: true, above: 10pt, below: 4pt)[*Question 3*]
+ An antiderivative of $2 cos t - 1$ is $2 sin t - t$. \ $F(x) = lr([2 sin t - t])_0^x = 2 sin x - x$. \ $F(display(pi/2)) = 2 sin display(pi/2) - display(pi/2) = 2 - display(pi/2)$. #pts[1~pt: $F(x)$; 1~pt: value]
+ $F'(x) = f(x) = 2 cos x - 1$. \ $F'(x) > 0$ when $cos x > display(1/2)$, that is on $(0, display(pi/3))$ and $(display((5 pi)/3), 2 pi)$. $F$ is increasing on these intervals because $F' = f > 0$ there. #pts[1~pt: $F' = f$; 1~pt: intervals with reason]
+ FTC Part 1 with the chain rule: \ $H'(x) = f(x^2) dot 2x$ \ $= 2x (2 cos(x^2) - 1)$. \ $H'(sqrt(pi)) = 2 sqrt(pi) (2 cos pi - 1)$ \ $= 2 sqrt(pi) (-3) = -6 sqrt(pi)$. #pts[1~pt: $H'(x)$; 1~pt: value]
+ Critical points: $F' = 0$ at $x = display(pi/3)$ and $x = display((5 pi)/3)$. Candidates: \ $F(0) = 0$, \ $F(display(pi/3)) = sqrt(3) - display(pi/3) approx 0.685$, \ $F(display((5 pi)/3)) = -sqrt(3) - display((5 pi)/3) approx -6.97$, \ $F(2 pi) = -2 pi approx -6.28$. \ Absolute maximum: $sqrt(3) - display(pi/3)$, at $x = display(pi/3)$. #pts[1~pt: critical points; 1~pt: candidate values; 1~pt: answer]

#block(sticky: true, above: 10pt, below: 4pt)[*Question 4*]
+ $integral_2^6 f(x) dif x = 10 - 4 = 6$. \ $integral_0^6 (2 f(x) - 3 g(x)) dif x$ \ $= 2 dot 10 - 3 (-3) = 29$, \ so reversing the limits gives \ $integral_6^0 (2 f(x) - 3 g(x)) dif x = -29$. #pts[1~pt: each value]
+ $u = 2x$, $dif u = 2 dif x$, so $dif x = display(1/2) dif u$. \ Limits: $x = 0 -> u = 0$, $x = 3 -> u = 6$. \ $integral_0^3 f(2x) dif x = display(1/2) integral_0^6 f(u) dif u$ \ $= display(1/2) dot 10 = 5$. #pts[1~pt: new integral with limits; 1~pt: value]
+ $u = 2x$: $integral_1^2 h'(2x) dif x = display(1/2) integral_2^4 h'(u) dif u$ \ $= display(1/2) (h(4) - h(2))$ \ $= display(1/2) (3 - (-1)) = 2$. \ $u = x^2$, $dif u = 2x dif x$: \ $integral_1^3 x h'(x^2) dif x = display(1/2) integral_1^9 h'(u) dif u$ \ $= display(1/2) (h(9) - h(1))$ \ $= display(1/2) (8 - 5) = display(3/2)$. #pts[1~pt: first value; 1~pt: second substitution; 1~pt: second value]
+ $u = x^2 + 9$, $dif u = 2x dif x$. \ Limits: $x = 0 -> u = 9$, $x = 4 -> u = 25$. \ $display(1/2) integral_9^25 u^(-1/2) dif u = lr([sqrt(u)])_9^25$ \ $= 5 - 3 = 2$. #pts[1~pt: new integral with $u$-limits; 1~pt: value]
