#import "tpl.typ": *

#lesson(9, [Local Linearity and Linear Approximation], [Goal: use the tangent line to approximate values of a function, and decide whether the estimate is too big or too small.])

== Zoom in and the curve looks straight

Take the graph of $y = display(1/2) x^2$ and zoom in on the point $(1, display(1/2))$. Each time you zoom in, the curve looks less bent. After enough zooming, the curve and its tangent line are almost the same line.

#fig("k09_zoom", width: 90%, caption: [The same curve and tangent line in smaller and smaller windows around $(1, display(1/2))$.])

This is called *local linearity*. Near a point where $f$ is differentiable, the graph of $f$ looks like its tangent line. So near that point, we can use the tangent line in place of the curve. A line is easy to work with, and the curve often is not.

#defbox(title: "The linearization")[
  The tangent line to $y = f(x)$ at $x = a$ is
  $ L(x) = f(a) + f'(a)(x - a). $
  $L$ is called the *linearization* of $f$ at $a$. For $x$ close to $a$,
  $ f(x) approx L(x) = f(a) + f'(a)(x - a). $
  This is the *tangent line approximation*, or *linear approximation*.
]

In words: start at the known value $f(a)$, and move along the tangent line. The change in $x$ is $x - a$, and the slope is $f'(a)$, so the change in height is about $f'(a)(x - a)$.

== Estimating values with the tangent line

To estimate a hard value $f(x)$, pick a nearby point $a$ where $f(a)$ and $f'(a)$ are easy to find. Then build $L$ at $a$ and put in $x$.

#example("9.1", [A square root by hand])[
  Use a tangent line to estimate $sqrt(4.1)$.

  #sol[ Let $f(x) = sqrt(x)$. The number $4.1$ is close to $4$, and $sqrt(4) = 2$ is easy. So take $a = 4$.
  \
  $f(4) = 2$ and $display(f'(x) = 1/(2 sqrt(x)))$, so $display(f'(4) = 1/4)$. The linearization is
  $ L(x) = 2 + 1/4 (x - 4). $
  Then $sqrt(4.1) approx L(4.1) = 2 + display(1/4) (0.1) = 2.025$. A calculator gives $sqrt(4.1) = 2.02485 dots$, so the estimate is very good.]
]

#example("9.2", [Estimates near $0$])[
  Use a tangent line to estimate (a) $sin(0.1)$ #h(1em) (b) $e^(0.05)$ #h(1em) (c) $ln(1.02)$. Use $a = 0$ in parts (a) and (b), and $a = 1$ in part (c).

  #sol[ (a) $f(x) = sin x$: $f(0) = 0$ and $f'(0) = cos 0 = 1$, so $L(x) = x$. Then $sin(0.1) approx 0.1$.
  \
  (b) $f(x) = e^x$: $f(0) = 1$ and $f'(0) = 1$, so $L(x) = 1 + x$. Then $e^(0.05) approx 1.05$.
  \
  (c) $f(x) = ln x$ at $a = 1$: $f(1) = 0$ and $f'(1) = 1$, so $L(x) = x - 1$. Then $ln(1.02) approx 0.02$.
  \
  These three lines, $sin x approx x$, $e^x approx 1 + x$, and $ln x approx x - 1$, are worth remembering. They only work for $x$ close to the point $a$. Remember to use radians.]
]

#check("9.1")[
  + Find the linearization of $f(x) = x^3$ at $a = 2$, and use it to estimate $(2.1)^3$.
  + Use a tangent line to estimate $sqrt(26)$.
  + Use a tangent line to estimate $root(3, 8.3)$.
  + Use the linearization of $f(x) = x^(10)$ at $a = 1$ to estimate $(1.01)^(10)$.
  + Use the tangent line at $a = 0$ to estimate $cos(0.2)$. Why is this tangent line flat?
]

== Estimates from given values and tables

You do not need a formula for $f$. The approximation only uses two numbers: the value $f(a)$ and the slope $f'(a)$. AP questions often give these in words or in a table.

#example("9.3", [From given values])[
  A differentiable function $f$ has $f(3) = 5$ and $f'(3) = -2$. Estimate $f(3.2)$ and $f(2.9)$.

  #sol[ The tangent line at $x = 3$ is $L(x) = 5 - 2(x - 3)$.
  \
  $f(3.2) approx L(3.2) = 5 - 2(0.2) = 4.6$.
  \
  $f(2.9) approx L(2.9) = 5 - 2(-0.1) = 5.2$. Moving left of $3$ makes $x - 3$ negative, and the negative slope then raises the estimate.]
]

#example("9.4", [In context, with a table])[
  Water flows into a tank. The amount of water is $W(t)$ liters, where $t$ is in minutes. $W$ is differentiable, and some values are below.
  #vtable(([$t$ (minutes)], [$0$], [$2$], [$4$], [$6$], [$8$]), ([$W(t)$ (liters)], [$120$], [$131$], [$139$], [$144$], [$146$]), ([$W'(t)$ (liters per minute)], [$6.0$], [$4.8$], [$3.2$], [$1.8$], [$0.6$]))
  Use the tangent line to the graph of $W$ at $t = 6$ to estimate the amount of water in the tank at $t = 6.5$ minutes.

  #sol[ The tangent line at $t = 6$ is $L(t) = W(6) + W'(6)(t - 6) = 144 + 1.8(t - 6)$. So
  $ W(6.5) approx 144 + 1.8(0.5) = 144.9 "liters". $
  Check the units: $W'(6)$ is in liters per minute, and $0.5$ is in minutes, so $1.8(0.5)$ is in liters. The estimate has the units of $W$.]
]

#check("9.2")[
  + A differentiable function has $f(2) = 7$ and $f'(2) = 3$. Estimate $f(2.1)$.
  + A differentiable function has $g(-1) = 4$ and $g'(-1) = -5$. Estimate $g(-0.8)$.
  + The line $y = 2x - 3$ is tangent to the graph of $h$ at $x = 5$. Find $h(5)$ and $h'(5)$, and estimate $h(5.3)$.
  + The population of a town is $P(t)$ thousand people, $t$ years after 2010. $P(10) = 42$ and $P'(10) = 1.5$. Estimate the population at $t = 10.5$. Include units.
]

== Too big or too small?

A tangent line estimate is not exact. Which way is it off? The answer depends on how the curve bends near $a$. If the graph bends up, the curve lies above its tangent line. If it bends down, the curve lies below its tangent line.

#fig("k09_overunder", width: 90%, caption: [Left: the curve bends up, so the tangent line is below it. Right: the curve bends down, so the tangent line is above it.])

#keybox(title: "Over or under?")[
  Look at the sign of $f''$ between $a$ and $x$.
  - $f'' > 0$ (bends up, concave up): tangent line *below* the curve, so $L(x)$ is an *underestimate*.
  - $f'' < 0$ (bends down, concave down): tangent line *above* the curve, so $L(x)$ is an *overestimate*.
]

#example("9.5", [Deciding over or under])[
  In Examples 9.1 and 9.2, is $sqrt(4.1) approx 2.025$ an overestimate or an underestimate? What about $e^(0.05) approx 1.05$?

  #sol[ For $f(x) = sqrt(x) = x^(1/2)$: $f''(x) = -display(1/4) x^(-3/2) < 0$ for $x > 0$. The graph bends down, so the tangent line lies above it. The estimate $2.025$ is an *overestimate*. (Indeed $sqrt(4.1) = 2.02485 dots < 2.025$.)
  \
  For $f(x) = e^x$: $f''(x) = e^x > 0$. The graph bends up, so $1.05$ is an *underestimate*. (Indeed $e^(0.05) = 1.05127 dots > 1.05$.)]
]

#check("9.3")[
  + In Example 9.2, $ln(1.02) approx 0.02$. Is this an overestimate or an underestimate? Explain with $f''$.
  + Is your estimate of $(1.01)^(10)$ from Check 9.1 an overestimate or an underestimate?
  + A function has $f(3) = 5$, $f'(3) = -2$, and $f''(x) > 0$ for all $x$. Estimate $f(3.2)$ and say whether the estimate is too big or too small.
  + In Example 9.4, $W'$ decreases on $0 <= t <= 8$. Is $144.9$ liters an overestimate or an underestimate? Explain.
]

== A note on differentials

The same idea is often written with *differentials*. Let $y = f(x)$. A small change $d x$ in $x$ gives a change $d y$ along the tangent line:
$ d y = f'(x) thin d x. $
The real change $Delta y$ in $y$ is close to $d y$ when $d x$ is small. For example, with $y = sqrt(x)$, $x = 4$, and $d x = 0.1$, we get $d y = display(1/4) (0.1) = 0.025$. This is the same step as in Example 9.1: $sqrt(4.1) approx 2 + 0.025$.

#check("9.4")[
  + Let $y = x^2$. Find $d y$ when $x = 3$ and $d x = 0.1$. Compare with the real change $Delta y = (3.1)^2 - 3^2$.
  + Let $y = sqrt(x)$. Find $d y$ when $x = 9$ and $d x = -0.3$.
  + The radius of a circle grows from $10$ cm to $10.1$ cm. Use $d A = 2 pi r thin d r$ to estimate the change in its area. Include units.
]

#warnbox[
  - *Forgetting $(x - a)$.* $L(4.1) = 2 + display(1/4) (4.1 - 4)$, not $2 + display(1/4) (4.1)$. Multiply the slope by the *change* in $x$.
  - *Using a far-away point.* Pick $a$ close to $x$, with $f(a)$ and $f'(a)$ easy to find. The farther $x$ is from $a$, the worse the estimate.
  - *Mixing up over and under.* Bends up (concave up) means the tangent line is below the curve, so the estimate is too *small*. Draw a quick sketch if you are not sure.
  - *Degrees instead of radians.* $sin(0.1) approx 0.1$ only works in radians.
  - *Wrong units.* The estimate has the units of $f$ (liters), not the units of $f'$ (liters per minute).
]

#practice(9)[
  #block(breakable: false)[Find the linearization of each function at the given point in Problems 1 to 4. Use a tangent line to estimate each number in Problems 5 to 8.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
  + $f(x) = sqrt(x)$ at $a = 9$
  + $f(x) = display(1/x)$ at $a = 2$
  + $f(x) = tan x$ at $a = 0$
  + $f(x) = ln x$ at $a = 1$
  ],
  [
  #set enum(start: 5)
  + $sqrt(9.2)$
  + $display(1/2.1)$
  + $root(3, 27.6)$
  + $e^(-0.03)$
  ])]
  #set enum(start: 9)
  + Use the linearization of $f(x) = x^5$ at $a = 1$ to estimate $(0.98)^5$. Is the estimate too big or too small?
  + Estimate $sqrt(15.8)$ with a tangent line. Is it an overestimate or an underestimate?
  + A function has $f(1) = 4$, $f'(1) = -3$, and $f''(x) < 0$ for $0 < x < 2$. Estimate $f(1.2)$, and say whether the estimate is too big or too small.
  + The line $y = 4x - 1$ is tangent to the graph of $g$ at $x = 2$. Find $g(2)$ and $g'(2)$, and estimate $g(1.9)$.
  + The edge of a cube is $5$ cm. Use $d V = 3s^2 thin d s$ to estimate how much the volume $V = s^3$ grows when the edge grows to $5.02$ cm. Include units.
  + *AP style.* A cup of tea cools. Its temperature is $T(t)$ degrees Celsius, $t$ minutes after it is poured. $T$ is twice differentiable, and $T''(t) > 0$ for all $t$.
    #vtable(([$t$ (minutes)], [$0$], [$4$], [$8$], [$12$]), ([$T(t)$ ($degree$C)], [$90$], [$74$], [$62$], [$54$]), ([$T'(t)$ ($degree$C per minute)], [$-4.4$], [$-3.4$], [$-2.6$], [$-1.6$]))
    (a) Use the tangent line at $t = 8$ to estimate $T(9)$. \
    (b) Is your estimate an overestimate or an underestimate? Explain. \
    (c) Explain the meaning of $T'(8) = -2.6$ in context.
  + *AP style.* Let $f$ be a function with $f(2) = 3$ and $f'(x) = sqrt(x^2 + 5)$. \
    (a) Write the tangent line to the graph of $f$ at $x = 2$, and use it to estimate $f(2.1)$. \
    (b) Find $f''(x)$. Is the estimate in part (a) too big or too small? Explain.
]
