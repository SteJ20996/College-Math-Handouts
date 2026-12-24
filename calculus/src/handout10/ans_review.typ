#import "tpl.typ": *

#let pts(t) = text(size: 8.5pt, fill: gray-c)[\[#t\]]

#anshead[Mixed Review, Section I: Answer Key]

#block(breakable: false, align(center, table(
  columns: 9, inset: (x: 5pt, y: 5pt), align: center + horizon, stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if y == 0 or y == 2 { accent-light } else { none },
  [1], [2], [3], [4], [5], [6], [7], [8], [9],
  [A], [B], [A], [D], [C], [D], [C], [A], [B],
  [10], [11], [12], [13], [14], [15], [16], [17], [],
  [A], [C], [D], [C], [B], [B], [C], [D], [],
)))

#block[
#ans("1.")[*(A)* #h(3pt) Solve the first equation for $t$: $t = display((x + 1)/2)$. \ $y = 4 (display((x + 1)/2))^2 = (x + 1)^2$. (B has the sign of $1$ wrong. C forgets to divide by $2$ when solving for $t$. D forgets the $4$ in $y = 4t^2$.)]
#ans("2.")[*(B)* #h(3pt) $display((dif x)/(dif t)) = 2t = 4$ and $display((dif y)/(dif t)) = 3t^2 - 2 = 10$ at $t = 2$. \ $display((dif y)/(dif x)) = display(10/4) = display(5/2)$. (A divides the wrong way. C is $display((dif x)/(dif t))$. D is $display((dif y)/(dif t))$ alone.)]
#ans("3.")[*(A)* #h(3pt) $bold(r)'(t) = vt(2e^(2t), 3 cos(3t))$, \ $bold(r)''(t) = vt(4e^(2t), -9 sin(3t))$. \ $bold(r)''(0) = vt(4, 0)$. (B is $bold(r)'(0)$. C uses $-9 cos(3t)$ for the second component. D is $bold(r)(0)$.)]
#ans("4.")[*(D)* #h(3pt) $x = r cos theta = -2 dot display(1/2) = -1$, \ $y = r sin theta = -2 dot display(sqrt(3)/2) = -sqrt(3)$. \ Negative $r$ puts the point on the opposite ray, in Quadrant III. (A ignores the sign of $r$. B uses the sign on $x$ only. C swaps $cos$ and $sin$.)]
#ans("5.")[*(C)* #h(3pt) $x(1) = 1 + integral_0^1 6t^2 dif t = 1 + 2 = 3$. \ $y(1) = 3 + integral_0^1 e^t dif t = 3 + (e - 1) = e + 2$. (A leaves out $bold(r)(0)$. B forgets that $e^0 = 1$ is subtracted. D differentiates $6t^2$ instead of integrating it.)]
#ans("6.")[*(D)* #h(3pt) $display((dif y)/(dif t)) = 6t^2 - 6 = 0$ at $t = plus.minus 1$, and $display((dif x)/(dif t)) = 2t - 3$ is $-1$ and $-5$ there, not $0$. \ $t = 1$: $(-2, -4)$. $t = -1$: $(4, 4)$. Only $(4, 4)$ is listed. (A is the vertical tangent at $t = display(3/2)$. B is $t = 0$, where the slope is $2$. C writes $(t, y)$ at $t = 1$ instead of $(x, y)$.)]
#ans("7.")[*(C)* #h(3pt) $display((dif x)/(dif t)) = e^t$ and $display((dif y)/(dif t)) = 2t$: \ $s = integral_0^1 sqrt(e^(2t) + 4t^2) dif t$. (A squares $y$ instead of $display((dif y)/(dif t))$. B mixes the $y = f(x)$ formula with $dif t$. D has no square root.)]
#ans("8.")[*(A)* #h(3pt) $display((dif y)/(dif x)) = display((3t^2 + 1)/(2t)) = display(3/2) t + display(1/(2t))$. \ $display(dif/(dif t)) (display((dif y)/(dif x))) = display(3/2) - display(1/(2t^2)) = 1$ at $t = 1$. \ Divide by $display((dif x)/(dif t)) = 2$: $display((dif^2 y)/(dif x^2)) = display(1/2)$. (B forgets to divide by $display((dif x)/(dif t))$. C is $display((dif y)/(dif x))$. D is the wrong formula $display((dif^2 y)/(dif t^2)) slash display((dif^2 x)/(dif t^2)) = display((6t)/2)$.)]
#ans("9.")[*(B)* #h(3pt) One petal: $r = 0$ at $theta = plus.minus display(pi/4)$. \ $A = display(1/2) integral_(-pi/4)^(pi/4) 9 cos^2(2 theta) dif theta$ \ $= display(9/4) integral_(-pi/4)^(pi/4) (1 + cos(4 theta)) dif theta$ \ $= display(9/4) dot display(pi/2) = display((9 pi)/8)$. (A squares only the cosine, not the $3$. C forgets the $display(1/2)$. D is all four petals.)]
#ans("10.")[*(A)* #h(3pt) $r = 2 sin theta$, $display((dif r)/(dif theta)) = 2 cos theta$. At $theta = display(pi/3)$: $r = sqrt(3)$, $display((dif r)/(dif theta)) = 1$. \ $display((dif x)/(dif theta)) = r' cos theta - r sin theta = display(1/2) - display(3/2) = -1$. \ $display((dif y)/(dif theta)) = r' sin theta + r cos theta = sqrt(3)$. \ Slope $= display(sqrt(3)/(-1)) = -sqrt(3)$. (B divides the wrong way. C is $display((dif r)/(dif theta))$, not a slope. D is the slope of the ray $theta = display(pi/3)$.)]
#ans("11.")[*(C)* #h(3pt) $x'(1) = -1$, $x''(t) = 2t$, $x''(1) = 2$; $y'(1) = 2$, $y''(1) = 2$. \ $x' x'' + y' y'' = -2 + 4 = 2 > 0$, so the speed is increasing. (A uses the rule for a line on the $x$-part only. B: the sum is positive. D: $bold(v)(1) = vt(-1, 2) != vt(0, 0)$.)]
#ans("12.")[*(D)* #h(3pt) $x(2) = 2 + integral_0^2 cos(t^2) dif t$ \ $approx 2 + 0.461 = 2.461$. (A is $x'(2) = cos 4$. B leaves out $x(0) = 2$. C is $2 + cos 4$, which uses the rate in place of the integral.)]
#ans("13.")[*(C)* #h(3pt) $display((dif x)/(dif t)) = 2t$, $display((dif y)/(dif t)) = 3t^2 - 3$. The path is traced once ($x$ increases). \ $s = integral_0^2 sqrt(4t^2 + (3t^2 - 3)^2) dif t approx 7.605$. (A is the straight-line distance from $(0, 0)$ to $(4, 2)$; the path is longer. B is $integral_0^2 sqrt(1 + (3t^2 - 3)^2) dif t$. D is $integral_0^2 (abs(x'(t)) + abs(y'(t))) dif t$.)]
#ans("14.")[*(B)* #h(3pt) Distance $= integral_0^3 sqrt((2t - 2)^2 + (t^2 - 1)^2) dif t$ \ $approx 8.997$. (A is the length of the displacement $vt(3, 6)$. C is $integral_0^3 (abs(x') + abs(y')) dif t$. D has no square root.)]
#ans("15.")[*(B)* #h(3pt) The rays $theta = 0$ and $theta = pi$ lie on the $x$-axis, so \ $A = display(1/2) integral_0^pi e^(2 sin theta) dif theta approx 6.624$. (A forgets to square $r$. C goes from $0$ to $2 pi$, the region inside the whole curve. D forgets the $display(1/2)$.)]
#ans("16.")[*(C)* #h(3pt) $4 cos theta = 2$ at $theta = plus.minus display(pi/3)$. \ $A = display(1/2) integral_(-pi/3)^(pi/3) (16 cos^2 theta - 4) dif theta approx 7.653$ \ (exactly $display((4 pi)/3) + 2 sqrt(3)$). (A uses $(R - r)^2$. B goes from $0$ to $display(pi/3)$ only. D forgets the $display(1/2)$.)]
#ans("17.")[*(D)* #h(3pt) $r(2.5) = 1 + 2 cos 2.5 approx -0.602 < 0$ and $display((dif r)/(dif theta)) = -2 sin 2.5 approx -1.197 < 0$. \ The distance from the pole is $abs(r)$. Here $r$ is negative and getting more negative, so $abs(r)$ grows: the point moves away from the pole. (A is right only when $r > 0$. B: the sign of $r$ alone does not tell. C: $display((dif r)/(dif theta))$ is negative.)]
]

#anshead[Mixed Review, Section II: Free Response]

#set enum(numbering: "(a)", spacing: 0.9em)
#block(sticky: true, above: 10pt, below: 4pt)[*Question 1*]
+ $x'(2) = 4 - 4 = 0$, $y'(2) = 2 sin 4 approx -1.514$. \ Speed $= sqrt(0^2 + (2 sin 4)^2) approx 1.514$~#box[m/s]. \ $x''(t) = 2t - 2$, $y''(t) = 4t cos(t^2)$. \ $bold(a)(2) = vt(2, 8 cos 4) approx vt(2, -5.229)$~#box[m/s#super[2]]. #pts[1~pt: speed; 1~pt: acceleration vector]
+ $x'(2) x''(2) + y'(2) y''(2)$ \ $= 0 dot 2 + (2 sin 4)(8 cos 4) approx 7.915$. \ This is positive, so the speed is *increasing* at $t = 2$. (Both $y'(2)$ and $y''(2)$ are negative, and $x'(2) = 0$.) #pts[1~pt: $x' x'' + y' y''$; 1~pt: increasing with reason]
+ $x(3) = 1 + integral_0^3 (t^2 - 2t) dif t$ \ $= 1 + [display(t^3/3) - t^2]_0^3 = 1 + 0 = 1$. \ $y(3) = 4 + integral_0^3 2 sin(t^2) dif t$ \ $approx 4 + 1.547 = 5.547$. \ At $t = 3$ the particle is at $(1, 5.547)$. #pts[1~pt: uses the starting point; 1~pt: $x(3)$; 1~pt: $y(3)$]
+ Distance $= integral_0^3 sqrt((t^2 - 2t)^2 + (2 sin(t^2))^2) dif t$ \ $approx 4.589$ #box[meters]. #pts[1~pt: integral of speed; 1~pt: answer]

#block(sticky: true, above: 10pt, below: 4pt)[*Question 2*]
+ $display((dif x)/(dif t)) = 2t - 2$, $display((dif y)/(dif t)) = 3t^2 - 6t$. \ $display((dif y)/(dif x)) = display((3t^2 - 6t)/(2t - 2))$, for $t != 1$. #pts[1~pt: answer]
+ At $t = 3$: $x = 9 - 6 = 3$, $y = 27 - 27 = 0$. \ Slope $= display((27 - 18)/(6 - 2)) = display(9/4)$. \ $y = display(9/4) (x - 3)$. #pts[1~pt: point; 1~pt: tangent line]
+ *Horizontal:* $3t^2 - 6t = 3t(t - 2) = 0$, $t = 0$ or $t = 2$. There $display((dif x)/(dif t)) = -2$ and $2$, not $0$. \ $t = 0$: $(0, 0)$. $t = 2$: $(0, -4)$. \ *Vertical:* $2t - 2 = 0$, $t = 1$. There $display((dif y)/(dif t)) = -3 != 0$. \ $t = 1$: $(-1, -2)$.
  #fig("p13_frq2ans", width: 80%, caption: [The curve, its horizontal (red) and vertical (green) tangents, and the tangent line at $t = 3$.])
  #pts[1~pt: $t = 0$ and $t = 2$; 1~pt: the two points; 1~pt: vertical tangent point]
+ $display(dif/(dif t)) (display((dif y)/(dif x))) = display(((6t - 6)(2t - 2) - 2(3t^2 - 6t))/(2t - 2)^2)$ \ $= display((6t^2 - 12t + 12)/(2t - 2)^2)$. \ Divide by $display((dif x)/(dif t)) = 2t - 2$: \ $display((dif^2 y)/(dif x^2)) = display((6t^2 - 12t + 12)/(2t - 2)^3) = display((3(t^2 - 2t + 2))/(4(t - 1)^3))$. \ At $t = 3$: $display((3 dot 5)/(4 dot 8)) = display(15/32) > 0$, so the curve is *concave up* there. \ $t^2 - 2t + 2 = (t - 1)^2 + 1 > 0$, so the sign is the sign of $(t - 1)^3$: concave up for $t > 1$ (concave down for $t < 1$). #pts[1~pt: derivative of $display((dif y)/(dif x))$; 1~pt: $display((dif^2 y)/(dif x^2))$; 1~pt: concavity]

#block(sticky: true, above: 10pt, below: 4pt)[*Question 3*]
+ $2 + 2 cos theta = 3$, so $cos theta = display(1/2)$: \ $theta = display(pi/3)$ and $theta = display((5 pi)/3)$. \ Points: $(display(3/2), display((3 sqrt(3))/2))$ and $(display(3/2), -display((3 sqrt(3))/2))$. \ The circle $r = 3$ never reaches the pole, so there are no other meeting points. #pts[1~pt: $theta$-values; 1~pt: points]
+ The region runs from $theta = -display(pi/3)$ to $theta = display(pi/3)$ (the angle $display((5 pi)/3)$ is the same ray as $-display(pi/3)$). \ $A = display(1/2) integral_(-pi/3)^(pi/3) ((2 + 2 cos theta)^2 - 3^2) dif theta$ \ $approx 4.653$ #box[square units]. \ (Exactly $display((9 sqrt(3) - 2 pi)/2)$.) #pts[1~pt: limits; 1~pt: integrand; 1~pt: answer]
+ $display((dif r)/(dif theta)) = -2 sin theta = -2$ at $theta = display(pi/2)$. \ The distance from the origin is $r(display(pi/2)) = 2 + 0 = 2$. \ Since $r > 0$ and $display((dif r)/(dif theta)) < 0$, $r$ is decreasing, so the point is moving *closer to* the origin. #pts[1~pt: $display((dif r)/(dif theta))$ and distance; 1~pt: closer, with reason]
+ $x = r cos theta$, $y = r sin theta$. At $theta = display(pi/2)$, $r = 2$ and $r' = -2$: \ $display((dif x)/(dif theta)) = r' cos theta - r sin theta = 0 - 2 = -2$, \ $display((dif y)/(dif theta)) = r' sin theta + r cos theta = -2 + 0 = -2$. \ Slope $= display((-2)/(-2)) = 1$. The point is $(0, 2)$. \ Tangent line: $y = x + 2$. #pts[1~pt: slope; 1~pt: tangent line]

#block(sticky: true, above: 10pt, below: 4pt)[*Question 4*]
+ $x'(2) = -3$, $y'(2) = 12 - 8 = 4$. \ Speed $= sqrt((-3)^2 + 4^2) = 5$. \ $x''(2) approx display((x'(3) - x'(1))/(3 - 1)) = display((-2 - 1)/2) = -display(3/2)$. \ $y''(t) = 6 - 4t$, $y''(2) = -2$. \ $bold(a)(2) approx vt(-display(3/2), -2)$. #pts[1~pt: speed; 1~pt: acceleration estimate]
+ $x' x'' + y' y'' approx (-3)(-display(3/2)) + (4)(-2)$ \ $= display(9/2) - 8 = -display(7/2) < 0$. \ The speed is *decreasing* at $t = 2$. #pts[1~pt: $x' x'' + y' y''$; 1~pt: decreasing with reason]
+ Trapezoidal sum with $Delta t = 1$: \ $integral_0^4 x'(t) dif t approx display(1/2) [(4 + 1) + (1 - 3)$ \ $+ (-3 - 2) + (-2 + 1)]$ \ $= display(1/2) (5 - 2 - 5 - 1) = -display(3/2)$. \ $x(4) approx 2 - display(3/2) = display(1/2)$. \ $y(4) = 1 + integral_0^4 (6t - 2t^2) dif t$ \ $= 1 + [3t^2 - display(2/3) t^3]_0^4 = 1 + 48 - display(128/3) = display(19/3)$. #pts[1~pt: trapezoidal sum; 1~pt: $x(4)$; 1~pt: $y(4)$]
+ $x'$ is differentiable, so it is continuous. $x'(1) = 1 > 0$ and $x'(2) = -3 < 0$, so by the Intermediate Value Theorem $x'(c) = 0$ for some $c$ with $1 < c < 2$. \ $y'(c) = 2c(3 - c) > 0$ for $1 < c < 2$. \ At $t = c$ the velocity is $vt(0, y'(c))$ with $y'(c) > 0$: the particle moves straight up. #pts[1~pt: IVT for $x'$; 1~pt: $y'(c) > 0$]
