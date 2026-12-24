#import "tpl.typ": *

#let pts(t) = text(size: 8.5pt, fill: gray-c)[\[#t\]]

#anshead[Mixed Review, Section I: Answer Key]

#align(center, table(
  columns: 9, inset: (x: 5pt, y: 5pt), align: center + horizon, stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if y == 0 or y == 2 { accent-light } else { none },
  [1], [2], [3], [4], [5], [6], [7], [8], [9],
  [B], [A], [D], [C], [B], [C], [A], [D], [A],
  [10], [11], [12], [13], [14], [15], [16], [17], [],
  [C], [B], [D], [C], [A], [B], [D], [C], [],
))

#block[
#ans("1.")[*(B)* #h(3pt) Average rate: $display((27 - 0)/(3 - 0) = 9)$. \ $f'(c) = 3c^2 = 9$, so $c = sqrt(3)$, which is in $(0, 3)$.]
#ans("2.")[*(A)* #h(3pt) $f'(x) = 3x^2 - 6x - 9$ \ $= 3(x - 3)(x + 1) = 0$ at $x = -1$ and $x = 3$.]
#ans("3.")[*(D)* #h(3pt) $f'(x) = 4x(x - 2)(x + 2)$. Signs: $-$ on $(-oo, -2)$, $+$ on $(-2, 0)$, $-$ on $(0, 2)$, $+$ on $(2, oo)$.]
#ans("4.")[*(C)* #h(3pt) On $[2, 5]$: $display((2 - 8)/(5 - 2) = -2)$. The other averages are $2$, $display(-2/5)$, and $3$.]
#ans("5.")[*(B)* #h(3pt) $f'$ changes from $-$ to $+$ at $x = -3$ (relative minimum). At $x = 1$, $f'$ is positive on both sides (the factor $(x - 1)^2$ does not change sign): no extremum.]
#ans("6.")[*(C)* #h(3pt) $f''(x) = 6x - 12$ changes sign at $x = 2$, and $f(2) = 8 - 24 + 2 = -14$.]
#ans("7.")[*(A)* #h(3pt) Second Derivative Test: $f'(2) = 0$ and $f''(2) < 0$, so $f$ has a relative maximum at $x = 2$.]
#ans("8.")[*(D)* #h(3pt) $f'(x) = 6(x - 2)(x + 1)$. Candidates: \ $f(-2) = -3$, $f(-1) = 8$, $f(2) = -19$, $f(3) = -8$. \ The smallest is $-19$.]
#ans("9.")[*(A)* #h(3pt) $f'$ changes from positive to negative only at $x = -2$. (At $x = 1$ it does not change sign; at $x = 3$ it goes from $-$ to $+$.)]
#ans("10.")[*(C)* #h(3pt) $f'$ changes from decreasing to increasing or back at $x = -1$, $x = 1$, and $x = 2$, so $f''$ changes sign there: $3$ points.]
#ans("11.")[*(B)* #h(3pt) Decreasing: $f' < 0$ on $(-2, 1)$ and $(1, 3)$. Concave up: $f'$ increasing on $(-1, 1)$ and $(2, 4)$. Both: $(-1, 1)$ and $(2, 3)$.]
#ans("12.")[*(D)* #h(3pt) $display((d y)/(d x) = -(2x + y)/(x + 2y))$. Top $= 0$: $y = -2x$, so $3x^2 = 12$ and $x = plus.minus 2$. Bottom $!= 0$ at both points. (Choice A gives the vertical tangents.)]
#ans("13.")[*(C)* #h(3pt) $display(y' = -x/y = -3/4)$. \ $display(y'' = -(y - x y')/y^2 = -(4 + 9/4)/16 = -25/64)$.]
#ans("14.")[*(A)* #h(3pt) Average rate: $display((e^2 - 1)/2 approx 3.195)$. \ $e^c = 3.195$ gives \ $display(c = ln((e^2 - 1)/2) approx 1.161)$, which is in $(0, 2)$.]
#ans("15.")[*(B)* #h(3pt) $cos(x^2) = 0$ at $x approx 1.253$, $2.171$, $2.802$ on $(0, 3)$. $f'$ goes from $+$ to $-$ at $1.253$ and $2.802$: two relative maxima.]
#ans("16.")[*(D)* #h(3pt) $f''(x) = e^x - 6x$. It is negative between its zeros $x approx 0.204$ and $x approx 2.833$.]
#ans("17.")[*(C)* #h(3pt) Minimize $D = x^2 + e^(2x)$ (the square of the distance). $D' = 2x + 2e^(2x) = 0$ at $x approx -0.426$. Distance $= sqrt(D) approx 0.780$.]
]

#anshead[Mixed Review, Section II: Free Response]

#set enum(numbering: "(a)", spacing: 0.9em)
#block(sticky: true, above: 10pt, below: 4pt)[*Question 1*]
+ $f' > 0$ on $(-3, 0)$ and $(2, 4)$, so $f$ is increasing on $(-3, 0)$ and $(2, 4)$. #pts[1~pt: intervals; 1~pt: reason with $f' > 0$]
+ Relative minima at $x = -3$ and $x = 2$, because $f'$ changes from negative to positive there. Relative maximum at $x = 0$, because $f'$ changes from positive to negative there. #pts[1~pt: each type with its reason]
+ $f''(-1)$ is the slope of the segment from $(-2, 2)$ to $(1, -1)$: $display(f''(-1) = (-1 - 2)/(1 - (-2)) = -1)$. \ $f'$ is decreasing on $(-2, 1)$, so $f$ is concave down on $(-2, 1)$. \ $f'$ changes from increasing to decreasing at $x = -2$ and from decreasing to increasing at $x = 1$, so the points of inflection are at $x = -2$ and $x = 1$. #pts[1~pt: $f''(-1)$; 1~pt: interval; 1~pt: inflection points with reason]
+ Candidates: the endpoints and the critical points $-3$, $0$, $2$. \ $f(-4) = 3$, $f(-3) = 2$, $f(0) = 5$, \ $f(2) = 4$, $f(4) = 6$. \ Absolute maximum: $6$, at $x = 4$. \ Absolute minimum: $2$, at $x = -3$. #pts[1~pt: candidates; 1~pt: both answers]

#block(sticky: true, above: 10pt, below: 4pt)[*Question 2*]
+ Volume: $x^2 h = 32000$, so $display(h = 32000/x^2)$. \ Area: $S = x^2 + 4x h$ \ $display(= x^2 + 4x dot 32000/x^2 = x^2 + 128000/x)$. \ Domain: $x > 0$. #pts[1~pt: constraint; 1~pt: $S(x)$; 1~pt: domain]
+ $display(S'(x) = 2x - 128000/x^2)$. \ $S'(x) = 0$: $2x^3 = 128000$, so $x^3 = 64000$ and $x = 40$. #pts[1~pt: $S'$; 1~pt: $x = 40$]
+ $display(S''(x) = 2 + 256000/x^3 > 0)$ for all $x > 0$. \ So $S$ is concave up on its whole domain, and $x = 40$ is the only critical point. The relative minimum there is the absolute minimum. \ (Or: $S' < 0$ for $0 < x < 40$ and $S' > 0$ for $x > 40$.) #pts[1~pt: $S'' > 0$ or sign of $S'$; 1~pt: absolute minimum with reason]
+ Base $40$~cm by $40$~cm, height \ $display(h = 32000/1600 = 20)$~cm. \ Least material: $S(40) = 1600 + 3200 = 4800$~cm#super[2]. #pts[1~pt: dimensions; 1~pt: area with units]

#block(sticky: true, above: 10pt, below: 4pt)[*Question 3*]
+ Yes. $f$ is differentiable, so it is continuous on $[2, 4]$ and differentiable on $(2, 4)$. \ $display((f(4) - f(2))/(4 - 2) = (-6 - 14)/2 = -10)$. \ By the Mean Value Theorem there is a $c$ in $(2, 4)$ with $f'(c) = -10$. #pts[1~pt: average rate; 1~pt: conditions and conclusion]
+ Yes. $f$ is continuous on $[4, 5]$, and \ $f(4) = -6 < 0 < 5 = f(5)$. \ By the Intermediate Value Theorem there is an $r$ in $(4, 5)$ with $f(r) = 0$. #pts[1~pt: $f(4) < 0 < f(5)$; 1~pt: IVT with continuity]
+ $f'(1) = 0$ and $f''(1) = -18 < 0$, so by the Second Derivative Test $f$ has a relative maximum at $x = 1$. \ $f'(4) = 0$ and $f''(4) = 18 > 0$, so $f$ has a relative minimum at $x = 4$. #pts[1~pt: each point with its reason]
+ Yes. $f$ is twice differentiable, so $f'$ is differentiable and continuous on $[1, 4]$. \ $display((f'(4) - f'(1))/(4 - 1) = (0 - 0)/3 = 0)$. \ By the Mean Value Theorem (Rolle's Theorem) applied to $f'$, there is a $k$ in $(1, 4)$ with $f''(k) = 0$. #pts[1~pt: apply MVT to $f'$; 1~pt: conclusion]

#block(sticky: true, above: 10pt, below: 4pt)[*Question 4*]
+ Differentiate: \ $display(2y y' - 2y - 2x y' + 6x = 0)$. \ $y'(2y - 2x) = 2y - 6x$, so $display(y' = (y - 3x)/(y - x))$. \ At $(1, -1)$: $display(y' = (-1 - 3)/(-1 - 1) = 2)$. #pts[1~pt: implicit derivative; 1~pt: slope]
+ Top $= 0$: $y = 3x$. Substitute: \ $9x^2 - 6x^2 + 3x^2 = 6x^2 = 6$, \ so $x = plus.minus 1$. Points $(1, 3)$ and $(-1, -3)$. \ Bottom $y - x = plus.minus 2 != 0$ there. #pts[1~pt: $y = 3x$; 1~pt: both points]
+ Bottom $= 0$: $y = x$. Substitute: \ $x^2 - 2x^2 + 3x^2 = 2x^2 = 6$, \ so $x = plus.minus sqrt(3)$. Points $(sqrt(3), sqrt(3))$ and $(-sqrt(3), -sqrt(3))$. Top $y - 3x = minus.plus 2 sqrt(3) != 0$ there. #pts[1~pt: $y = x$; 1~pt: both points]
+ Quotient Rule: $display(y'' = ((y' - 3)(y - x) - (y - 3x)(y' - 1))/(y - x)^2)$. \ At $(1, 3)$: $y' = 0$, so \ $display(y'' = ((-3)(2) - 0)/2^2 = -3/2)$. \ Since $y' = 0$ and $y'' < 0$ there, $y$ has a relative maximum at $(1, 3)$ (Second Derivative Test). #pts[1~pt: $y''$; 1~pt: conclusion with reason]
