#import "tpl.typ": *

#part([Toolkit: What You Need Before You Start], about: [The rules from Handouts 1 to 9 that this handout uses again and again. Come back to these pages whenever a step looks unfamiliar.])

== Derivative rules

Every lesson in this handout takes derivatives with respect to a new variable, $t$ or $theta$. The rules do not change.

#align(center, table(
  columns: (auto, auto),
  align: (left + horizon, left + horizon),
  inset: (x: 9pt, y: 5pt),
  stroke: 0.5pt + rgb("#9aa7b4"),
  [Product rule: $display(dif/(dif t)) [u v] = u v' + v u'$], [Chain rule: $display(dif/(dif t)) [f(g(t))] = f'(g(t)) g'(t)$],
  [Quotient rule: $display(dif/(dif t)) [u/v] = display((v u' - u v')/v^2)$], [$display(dif/(dif t)) [t^n] = n t^(n - 1)$],
  [$display(dif/(dif theta)) [sin theta] = cos theta$], [$display(dif/(dif theta)) [cos theta] = -sin theta$],
  [$display(dif/(dif t)) [e^(k t)] = k e^(k t)$], [$display(dif/(dif t)) [ln t] = display(1/t)$],
))

The chain rule is the reason the slope formula of Lesson 2 works. If $y$ depends on $x$ and $x$ depends on $t$, then
$ (dif y)/(dif t) = (dif y)/(dif x) dot (dif x)/(dif t). $

== Trigonometry you will need

Polar coordinates (Lessons 9 to 12) use angles in *radians* all the time. Know these values without a calculator.

#align(center, table(
  columns: 8,
  align: center + horizon,
  inset: (x: 7pt, y: 5pt),
  stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if x == 0 { accent-light } else { none },
  [$theta$], [$0$], [$pi/6$], [$pi/4$], [$pi/3$], [$pi/2$], [$pi$], [$(3 pi)/2$],
  [$sin theta$], [$0$], [$1/2$], [$sqrt(2)/2$], [$sqrt(3)/2$], [$1$], [$0$], [$-1$],
  [$cos theta$], [$1$], [$sqrt(3)/2$], [$sqrt(2)/2$], [$1/2$], [$0$], [$-1$], [$0$],
))

- *Unit circle:* the point at angle $theta$ on the circle of radius $1$ is $(cos theta, sin theta)$. Angles go counterclockwise from the positive $x$-axis.
- *Pythagorean identity:* $sin^2 theta + cos^2 theta = 1$. Lesson 1 uses it to turn $x = cos t$, $y = sin t$ into $x^2 + y^2 = 1$.
- *Double angle:* $sin 2 theta = 2 sin theta cos theta$ and $cos 2 theta = cos^2 theta - sin^2 theta$.
- *Power-reducing identities* (needed for polar area in Lessons 11 and 12):
$ cos^2 theta = (1 + cos 2 theta)/2, quad sin^2 theta = (1 - cos 2 theta)/2. $

== Integrals from Handouts 6 and 9

Every indefinite integral ends with $+ C$. For a definite integral the $C$ cancels.

#align(center, table(
  columns: (auto, auto),
  align: (left + horizon, left + horizon),
  inset: (x: 9pt, y: 5pt),
  stroke: 0.5pt + rgb("#9aa7b4"),
  [$integral t^n dif t = display(t^(n + 1)/(n + 1)) + C quad (n != -1)$], [$integral display(1/t) dif t = ln abs(t) + C$],
  [$integral e^(k t) dif t = display(1/k) e^(k t) + C quad (k != 0)$], [$integral cos(k theta) dif theta = display(1/k) sin(k theta) + C$],
  [$integral sin(k theta) dif theta = -display(1/k) cos(k theta) + C$], [$integral display(1/(1 + t^2)) dif t = arctan t + C$],
))

*$u$-substitution* (Handout 6) and *integration by parts* (Handout 9, Lessons 1 and 2) work inside each part of a vector, so Lesson 6 uses them again. For example,
$ integral_0^1 t sqrt(1 + t^2) dif t, quad u = 1 + t^2, quad dif u = 2 t dif t: quad 1/2 integral_1^2 sqrt(u) dif u = 1/3 (2 sqrt(2) - 1). $

== Arc length and motion from Handouts 4, 8, and 9

- *Distance formula:* the distance between $(x_1, y_1)$ and $(x_2, y_2)$ is $sqrt((x_2 - x_1)^2 + (y_2 - y_1)^2)$.
- *Arc length of a graph* (Handout 9, Lessons 11 and 12): the length of $y = f(x)$ from $x = a$ to $x = b$ is
$ s = integral_a^b sqrt(1 + (f'(x))^2) dif x. $
  Lesson 4 gives the same idea for a curve $x = x(t)$, $y = y(t)$.
- *Motion on a line* (Handouts 4 and 8): if $x(t)$ is position, then $v(t) = x'(t)$ is velocity and $a(t) = v'(t)$ is acceleration. Speed is $abs(v(t))$. The *displacement* from $t = a$ to $t = b$ is $integral_a^b v(t) dif t$, and the *total distance traveled* is $integral_a^b abs(v(t)) dif t$. Lessons 7 and 8 do the same things for motion in the plane.
- *Position from velocity* (Handout 8): $x(b) = x(a) + integral_a^b v(t) dif t$.

== Area from Handout 8

The area between $y = f(x)$ on top and $y = g(x)$ below, from $x = a$ to $x = b$, is $integral_a^b [f(x) - g(x)] dif x$. You cut the region into thin rectangles and add them up. Lesson 11 cuts a polar region into thin *wedges* (slices of a circle) instead of rectangles.

== Calculator use

On #calc questions, write the integral you evaluate, then give the answer to three decimal places. Keep the calculator in *radian mode*, especially for polar questions.
