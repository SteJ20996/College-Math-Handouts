#import "tpl.typ": *

#let pts(t) = text(size: 8.5pt, fill: gray-c)[\[#t\]]

#anshead[Mixed Review, Section I: Answer Key]

#block(breakable: false, align(center, table(
  columns: 9, inset: (x: 5pt, y: 5pt), align: center + horizon, stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if y == 0 or y == 2 { accent-light } else { none },
  [1], [2], [3], [4], [5], [6], [7], [8], [9],
  [B], [A], [D], [B], [C], [B], [A], [C], [D],
  [10], [11], [12], [13], [14], [15], [16], [17], [],
  [A], [C], [C], [D], [A], [B], [B], [D], [],
)))

#block[
#ans("1.")[*(B)* #h(3pt) $integral_1^3 (3x^2 - 2x) dif x = [x^3 - x^2]_1^3$ \ $= 18 - 0 = 18$. Average: $display(18/(3 - 1)) = 9$. (D forgets to divide by $b - a$. C is the average rate of change $display((21 - 1)/2)$. A is $f(2)$, the value at the midpoint.)]
#ans("2.")[*(A)* #h(3pt) $f_"avg" = display(1/3) integral_0^3 x^2 dif x = display(1/3) dot 9 = 3$. \ Solve $c^2 = 3$: $c = sqrt(3)$, which is in $[0, 3]$. (D gives the average value itself, not $c$. C is the midpoint of the interval.)]
#ans("3.")[*(D)* #h(3pt) $v = t(t - 2) < 0$ on $(0, 2)$, $> 0$ on $(2, 3)$. \ $integral_0^2 v dif t = display(4/3) - 4 = -display(4/3)$, \ $integral_2^3 v dif t = 0 - (-display(4/3)) = display(4/3)$. \ Distance $= display(4/3) + display(4/3) = display(8/3)$. (A is the displacement: the two pieces cancel. C is the velocity at $t = 3$.)]
#ans("4.")[*(B)* #h(3pt) $v(t) = -3 + integral_0^t 6s dif s = 3t^2 - 3$. \ $x(2) = 1 + integral_0^2 (3t^2 - 3) dif t$ \ $= 1 + (8 - 6) = 3$. (A forgets the starting position. C forgets $v(0) = -3$. D adds $v(2) = 9$ instead of integrating.)]
#ans("5.")[*(C)* #h(3pt) $100 + integral_0^2 (6t + 5 - 3) dif t$ \ $= 100 + [3t^2 + 2t]_0^2 = 100 + 16 = 116$. (D ignores the drain. B adds the net rate at $t = 2$, $17 - 3$, instead of integrating. A is only the change.)]
#ans("6.")[*(B)* #h(3pt) $x^2 = 2x + 3$ gives $x = -1$, $3$. The line is on top (at $x = 0$: $3 > 0$). \ $integral_(-1)^3 (2x + 3 - x^2) dif x = [x^2 + 3x - display(x^3/3)]_(-1)^3$ \ $= 9 - (-display(5/3)) = display(32/3)$. (A integrates from $0$ to $3$. C is the area under the line alone. D adds the two areas instead of subtracting.)]
#ans("7.")[*(A)* #h(3pt) With horizontal strips, the right curve is $x = y + 2$ and the left curve is $x = y^2$, for $0 <= y <= 2$. One integral: $integral_0^2 (y + 2 - y^2) dif y = display(10/3)$. (B uses the line as the bottom from $x = 0$ to $x = 2$, where the bottom is really the $x$-axis: it adds a triangle of area $2$. C is left $-$ right, which is negative. D leaves out the part of the region from $x = 0$ to $x = 2$.)]
#ans("8.")[*(C)* #h(3pt) $x^3 = 4x$ gives $x = -2$, $0$, $2$. On $[0, 2]$ the line is on top: $integral_0^2 (4x - x^3) dif x = 8 - 4 = 4$. By symmetry the piece on $[-2, 0]$ also has area $4$. Total $8$. (A is $integral_(-2)^2 (4x - x^3) dif x$, the net area. B counts one region only. D adds $x^3$ instead of subtracting.)]
#ans("9.")[*(D)* #h(3pt) $s = 4 - x^2$, $A(x) = (4 - x^2)^2$. \ $V = integral_(-2)^2 (16 - 8x^2 + x^4) dif x$ \ $= 2 (32 - display(64/3) + display(32/5)) = display(512/15)$. (A is the area of the base: the side was not squared. B uses only $0 <= x <= 2$. C puts in $pi$, as for a disc.)]
#ans("10.")[*(A)* #h(3pt) $s = x - x^2$, radius $display(s/2)$, so \ $A(x) = display(pi/8) (x - x^2)^2$. \ $integral_0^1 (x^2 - 2x^3 + x^4) dif x = display(1/3) - display(1/2) + display(1/5) = display(1/30)$. \ $V = display(pi/8) dot display(1/30) = display(pi/240)$. (C uses $s$ as the radius: $display(pi/2) s^2$. B uses a full circle of diameter $s$. D uses a full circle with $s$ as the radius: $pi s^2$.)]
#ans("11.")[*(C)* #h(3pt) Washers with $R = 2x$, $r = x^2$ on $[0, 2]$: \ $V = pi integral_0^2 (4x^2 - x^4) dif x$ \ $= pi (display(32/3) - display(32/5)) = display((64 pi)/15)$. (A is $pi integral_0^2 (2x - x^2)^2 dif x$, the mistake $pi (R - r)^2$. D forgets the hole. B is $pi$ times the area.)]
#ans("12.")[*(C)* #h(3pt) $display(1/2) integral_0^2 sqrt(1 + x^3) dif x approx display(3.2413/2) approx 1.621$. (D forgets $display(1/(b - a))$. A is the average rate of change $display((3 - 1)/2)$. B is $f(1)$.)]
#ans("13.")[*(D)* #h(3pt) $integral_0^3 abs(cos(display(t^2/2))) dif t approx 2.188$. (B is the displacement $integral_0^3 v(t) dif t$. C stops at the first time $v = 0$. A is the speed at $t = 3$.)]
#ans("14.")[*(A)* #h(3pt) $120 + integral_0^4 (P(t) - D(t)) dif t$ \ $approx 120 + 13.657 = 133.657$. (B leaves out the $120$ gallons at the start. D ignores the drain. C adds $P(4) - D(4)$, a rate, instead of integrating.)]
#ans("15.")[*(B)* #h(3pt) $cos x = x^2$ at $x = plus.minus A$, $A approx 0.824132$ (stored). \ $integral_(-A)^A (cos x - x^2) dif x approx 1.095$. (A integrates only from $0$ to $A$. C is the area under $y = cos x$ alone. D doubles the whole region.)]
#ans("16.")[*(B)* #h(3pt) The region touches the axis $y = 3$, so discs with $R = 3 - e^x$, $0 <= x <= ln 3$: \ $V = pi integral_0^(ln 3) (3 - e^x)^2 dif x approx 5.930$. (D revolves about the $x$-axis: $pi integral_0^(ln 3) (9 - e^(2x)) dif x$. C uses $R = e^x$, measured from the $x$-axis. A leaves out $pi$.)]
#ans("17.")[*(D)* #h(3pt) $e^x = x + 2$ at $x = A approx -1.841406$ and $x = B approx 1.146193$ (stored). The line is on top. Distances from $y = -1$: $R = x + 3$, $r = e^x + 1$. \ $V = pi integral_A^B ((x + 3)^2 - (e^x + 1)^2) dif x$ \ $approx 29.346$. (A is $pi integral_A^B (R - r)^2 dif x$. C uses the $x$-axis as the axis. B leaves out $pi$.)]
]

#anshead[Mixed Review, Section II: Free Response]

#set enum(numbering: "(a)", spacing: 0.9em)
#block(sticky: true, above: 10pt, below: 4pt)[*Question 1*]
+ $3 cos(display(x/2)) = x$ at $x = A approx 1.829713$ (stored). \ Area of $R$ $= integral_0^A (3 cos(display(x/2)) - x) dif x$ \ $approx 3.081$ #box[square units]. \ Area of $S$ $= integral_A^pi (x - 3 cos(display(x/2))) dif x$ \ $approx 2.016$ #box[square units]. #pts[1~pt: limits; 1~pt: area of $R$; 1~pt: area of $S$]
+ The axis $y = 4$ is above $R$. Distances: \ outer radius $R(x) = 4 - x$ (far curve $y = x$), \ inner radius $r(x) = 4 - 3 cos(display(x/2))$. \ $V = pi integral_0^A ((4 - x)^2 - (4 - 3 cos(display(x/2)))^2) dif x$ \ $approx 44.314$ #box[cubic units].
  #fig("p13_frq1ans", width: 85%, caption: [Outer radius $R$ and inner radius $r$, measured down from $y = 4$.])
  #pts[1~pt: constant $pi$ and limits; 1~pt: integrand; 1~pt: answer]
+ $s = x - 3 cos(display(x/2))$, the diameter. Radius $display(s/2)$, so $A(x) = display(pi/8) s^2$. \ $V = display(pi/8) integral_A^pi (x - 3 cos(display(x/2)))^2 dif x$ \ $approx 1.644$ #box[cubic units]. #pts[1~pt: area of a cross section; 1~pt: integral; 1~pt: answer]

#block(sticky: true, above: 10pt, below: 4pt)[*Question 2*]
+ $v(t) < 0$ when $t^2 - 3t + 3 < 1$, that is, $t^2 - 3t + 2 < 0$, or $(t - 1)(t - 2) < 0$. The particle moves left for $1 < t < 2$, because $v(t) < 0$ there. #pts[1~pt: interval; 1~pt: reason]
+ Displacement $= integral_0^4 v(t) dif t approx 2.470$ #box[meters]. \ Distance $= integral_0^4 abs(v(t)) dif t approx 2.842$ #box[meters]. #pts[1~pt: displacement; 1~pt: distance integral; 1~pt: answer]
+ $x(4) = 1 + integral_0^4 v(t) dif t$ \ $approx 1 + 2.470 = 3.470$ #box[meters]. #pts[1~pt: uses $x(0) = 1$ with the integral; 1~pt: answer]
+ Average velocity $= display(1/4) integral_0^4 v(t) dif t approx 0.617$ \ #box[meters per second]. \ $v(1.8) = ln 0.84 approx -0.174 < 0$ and \ $a(t) = v'(t) = display((2t - 3)/(t^2 - 3t + 3))$, so \ $a(1.8) = display(0.6/0.84) approx 0.714 > 0$. \ Velocity and acceleration have opposite signs, so the speed is decreasing. #pts[1~pt: average velocity; 1~pt: speed decreasing with reason]

#block(sticky: true, above: 10pt, below: 4pt)[*Question 3*]
+ $integral_0^8 E(t) dif t approx display(2 dot (30.0 + 38.4)/2) + display(1 dot (38.4 + 40.0)/2)$ \ $+ display(2 dot (40.0 + 36.0)/2) + display(3 dot (36.0 + 22.4)/2)$ \ $= 68.4 + 39.2 + 76.0 + 87.6 = 271.2$ #box[gallons]. \ $integral_0^8 E(t) dif t$ is the total number of gallons of water that flowed into the tank from $t = 0$ to $t = 8$ hours. #pts[1~pt: trapezoidal sum; 1~pt: meaning with units]
+ $E(6) - L(6) = 30 + 10 sin 3 - 36$ \ $approx 31.411 - 36 = -4.589 < 0$. \ Water drains out faster than it flows in, so the amount is decreasing at $t = 6$. #pts[1~pt: compares $E(6)$ and $L(6)$; 1~pt: decreasing with reason]
+ $A(t) = 200 + integral_0^t (E(s) - L(s)) dif s$. #pts[1~pt: integrand; 1~pt: $200$ and limits]
+ $A'(t) = E(t) - L(t) = 0$ at $t = c approx 5.479$ (stored). \ #vtable(([$t$], [$A(t)$]), ([$0$], [$200$]), ([$c approx 5.479$], [$approx 276.988$]), ([$8$], [$approx 249.073$])) \ By the Candidates Test, the amount is greatest at $t approx 5.479$ hours, and the greatest amount is about $276.988$ #box[gallons]. #pts[1~pt: sets $A'(t) = 0$; 1~pt: candidates; 1~pt: answer with justification]

#block(sticky: true, above: 10pt, below: 4pt)[*Question 4*]
+ $g(2) = integral_(-2)^2 f(t) dif t$. The semicircle of radius $2$ is below the axis: $g(2) = -display(1/2) pi (2)^2 = -2 pi$. \ The triangle on $[2, 6]$ has area $display(1/2) dot 4 dot 4 = 8$, so $g(6) = -2 pi + 8 = 8 - 2 pi$. #pts[1~pt: $g(2)$; 1~pt: $g(6)$]
+ $f_"avg" = display(1/(6 - (-2))) integral_(-2)^6 f(t) dif t$ \ $= display((8 - 2 pi)/8) = 1 - display(pi/4) approx 0.215$. #pts[1~pt: uses $display(1/8)$ and $g(6)$; 1~pt: answer]
+ On $[-2, 2]$, $f(x) <= 0 < 1 - display(pi/4)$, so no $c$ there. \ On $[2, 4]$: $f(x) = 2x - 4 = 1 - display(pi/4)$ gives $c = display(5/2) - display(pi/8) approx 2.107$. \ On $[4, 6]$: $f(x) = 12 - 2x = 1 - display(pi/4)$ gives $c = display(11/2) + display(pi/8) approx 5.893$. #pts[1~pt: one value; 1~pt: both values and no others]
+ Discs with $R = f(x)$: \ $V = pi integral_2^4 (2x - 4)^2 dif x + pi integral_4^6 (12 - 2x)^2 dif x$. \ $integral_2^4 (2x - 4)^2 dif x = [display((2x - 4)^3/6)]_2^4 = display(64/6) = display(32/3)$, and the second integral is also $display(32/3)$ by symmetry. \ $V = display((64 pi)/3)$ #box[cubic units]. (Check: two cones of radius $4$ and height $2$: $2 dot display(1/3) pi (16)(2) = display((64 pi)/3)$.) #pts[1~pt: integral; 1~pt: antiderivative; 1~pt: answer]
