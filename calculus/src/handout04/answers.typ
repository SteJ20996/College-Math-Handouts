#import "tpl.typ": *

#part([Answers and Solutions], about: [Answers to every Check and Practice set, with short steps. The Mixed Review has full solutions at the end. Try each problem before you look.])

#set text(size: 10pt)
#set par(justify: false)
#show math.equation.where(block: false): it => box(it)
#columns(2, gutter: 18pt)[
#include "ans_l01.typ"
#include "ans_l02.typ"
#include "ans_l03.typ"
#include "ans_l04.typ"
#include "ans_l05.typ"
#include "ans_l06.typ"
#include "ans_l07.typ"
#include "ans_l08.typ"
#include "ans_l09.typ"
#include "ans_l10.typ"

#anshead[Mixed Review, Section I: Answer Key]

#align(center, table(
  columns: 9, inset: (x: 5pt, y: 5pt), align: center + horizon, stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if y == 0 or y == 2 { accent-light } else { none },
  [1], [2], [3], [4], [5], [6], [7], [8], [9],
  [B], [A], [B], [B], [A], [C], [C], [B], [B],
  [10], [11], [12], [13], [14], [15], [16], [17], [],
  [C], [A], [A], [D], [D], [D], [D], [C], [],
))

#block[
#ans("1.")[*(B)* #h(3pt) $V'(4)$ is a rate: cubic centimeters per second, at the instant $t = 4$.]
#ans("2.")[*(A)* #h(3pt) $v(t) = 3t^2 - 12t + 9$, so $v(2) = 12 - 24 + 9 = -3$.]
#ans("3.")[*(B)* #h(3pt) $v(t) = 2t - 8 < 0$ when $t < 4$.]
#ans("4.")[*(B)* #h(3pt) $v(2.5) = -0.75 < 0$ and $a(t) = 2t - 4$, so $a(2.5) = 1 > 0$. Opposite signs: slowing down.]
#ans("5.")[*(A)* #h(3pt) $display((W(5) - W(2))/(5 - 2) = 18/3 = 6)$ gallons per hour.]
#ans("6.")[*(C)* #h(3pt) The average rate on $[5, 9]$ is $display((142 - 130)/4 = 3)$, and $W$ is differentiable, so $W'(c) = 3$ for some $c$.]
#ans("7.")[*(C)* #h(3pt) Form $display(0/0)$. L'Hôpital: $display(lim_(x -> 0) (3e^(3x))/1 = 3)$.]
#ans("8.")[*(B)* #h(3pt) Three steps of L'Hôpital: $display((1 - cos x)/(3x^2) -> (sin x)/(6x) -> (cos x)/6 -> 1/6)$.]
#ans("9.")[*(B)* #h(3pt) $display((d V)/(d t) = 4 pi r^2 (d r)/(d t))$ \ $= 4 pi (25)(2) = 200 pi$ #box[cm#super[3]/s].]
#ans("10.")[*(C)* #h(3pt) $y = sqrt(100 - 36) = 8$. From $x^2 + y^2 = 100$: $2x x' + 2y y' = 0$, so \ $2(6)(3) + 2(8) y' = 0$ and $display(y' = -9/4)$ #box[ft/s]. \ The top slides down.]
#ans("11.")[*(A)* #h(3pt) $display(L(x) = 3 + 1/6 (x - 9))$, so $L(9.6) = 3.1$. $sqrt(x)$ bends down, so the tangent line is above: overestimate.]
#ans("12.")[*(A)* #h(3pt) $C'(x) = 0.02x + 5$, so $C'(100) = 7$ dollars per item. (The exact cost $C(101) - C(100)$ is $\$7.01$.)]
#ans("13.")[*(D)* #h(3pt) $v(t) = cos t$ changes sign at $display(pi/2)$ and $display((3pi)/2)$.]
#ans("14.")[*(D)* #h(3pt) $A'(6) = R(6) - D(6) = 44 - 36 = 8 > 0$.]
#ans("15.")[*(D)* #h(3pt) Form $display(0/0)$. $display((f'(1))/(g'(1)) = 4/(-2) = -2)$.]
#ans("16.")[*(D)* #h(3pt) $display(V = 1/3 pi (h/2)^2 h = (pi h^3)/12)$, so $display((d V)/(d t) = (pi h^2)/4 (d h)/(d t))$. \ $display(5 = 4 pi (d h)/(d t))$, so $display((d h)/(d t) = 5/(4 pi) approx 0.398)$ #box[ft/min].]
#ans("17.")[*(C)* #h(3pt) $h'(t) = -32t + 64 = 0$ at $t = 2$, and $h(2) = -64 + 128 + 80 = 144$ feet.]
]
]

#v(4pt)
#anshead[Mixed Review, Section II: Solutions]

#set enum(numbering: "(a)", spacing: 0.9em)
#block(sticky: true, above: 10pt, below: 4pt)[*Question 1*]
+ $v(t) = 3t^2 - 12t + 9$ meters per second and $a(t) = 6t - 12$ meters per second per second.
+ $v(t) = 3(t - 1)(t - 3) = 0$ at $t = 1$ and $t = 3$ seconds. On $1 < t < 3$, $v(t) < 0$, so the particle moves to the left on $(1, 3)$.
+ $v(2.5) = -2.25 < 0$ and $a(2.5) = 3 > 0$. The signs are opposite, so the particle is slowing down.
+ $x(0) = 1$, $x(1) = 5$, $x(3) = 1$, $x(5) = 21$. Distance $= |5 - 1| + |1 - 5| + |21 - 1| = 4 + 4 + 20 = 28$ meters.

#block(sticky: true, above: 10pt, below: 4pt)[*Question 2*]
+ $display(W'(4) approx (W(5) - W(3))/(5 - 3) = (175 - 168)/2 = 3.5)$ gallons per hour. At $t = 4$ hours, the amount of water in the tank is increasing at about $3.5$ gallons per hour.
+ Yes. $W$ is differentiable, so it is continuous, and the average rate on $[5, 8]$ is $display((171 - 175)/(8 - 5) = -4/3)$ gallons per hour. So there is a time $t$ in $(5, 8)$ with $display(W'(t) = -4/3)$.
+ $W(9) approx W(8) + W'(8)(9 - 8) = 171 - 3 = 168$ gallons.
+ $W'' > 0$, so the graph of $W$ bends up and lies above its tangent line. The estimate $168$ gallons is too small.

#block(sticky: true, above: 10pt, below: 4pt)[*Question 3*]
+ The water forms a smaller cone similar to the tank, so $display(r/h = 6/12)$ and $display(r = h/2)$. Then $display(V = 1/3 pi (h/2)^2 h = (pi h^3)/12)$.
+ $display((d V)/(d t) = (pi h^2)/4 (d h)/(d t))$. With $display((d V)/(d t) = -2)$ and $h = 4$: $display(-2 = 4 pi (d h)/(d t))$, so $display((d h)/(d t) = -1/(2 pi) approx -0.159)$ feet per minute. The depth is decreasing.
+ $display((d r)/(d t) = 1/2 (d h)/(d t) = -1/(4 pi) approx -0.080)$ feet per minute.
+ $A = pi r^2$ and $r = 2$, so $display((d A)/(d t) = 2 pi r (d r)/(d t) = 2 pi (2)(-1/(4 pi)) = -1)$. The area is decreasing at $1$ square foot per minute.

#block(sticky: true, above: 10pt, below: 4pt)[*Question 4*]
+ $y = 5(x - 2)$. Then $f(2.2) approx 5(0.2) = 1$. Since $f'' < 0$, the graph bends down and lies below the tangent line, so $1$ is too large.
+ Top and bottom both go to $0$ as $x -> 2$. L'Hôpital: $display(lim_(x -> 2) (f'(x))/(2x) = 5/4)$.
+ Form $display(0/0)$. L'Hôpital: $display(lim_(x -> 2) (f'(x) - 5)/(2(x - 2)))$, still $display(0/0)$. Again: $display(lim_(x -> 2) (f''(x))/2 = -6/2 = -3)$.
+ $h(2) = ln 1 = 0$ and $display(h'(x) = (f'(x))/(1 + f(x)))$, so $h'(2) = 5$. Then $h(2.1) approx 0 + 5(0.1) = 0.5$.
