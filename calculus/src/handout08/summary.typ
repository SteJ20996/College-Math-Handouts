#import "tpl.typ": *

#part([Quick Reference: Applications of Integration], about: [Everything from Lessons 1 to 12 on two pages.])

#let qr(title, body) = block(width: 100%, stroke: 0.7pt + rgb("#b8c4d0"), radius: 3pt, inset: (x: 9pt, y: 7pt), breakable: false, below: 8pt)[#text(weight: "bold", fill: accent)[#title] #v(2pt) #body]

#set text(size: 9.7pt)
#set par(justify: false, leading: 0.62em)
#set list(spacing: 0.6em)
#show math.equation.where(block: false): it => box(it)
#show math.equation.where(block: true): set block(above: 7pt, below: 7pt)

#grid(columns: (1fr, 1fr), column-gutter: 12pt,
[
#qr([Average value (Lesson 1)])[
  $ f_"avg" = 1/(b - a) integral_a^b f(x) dif x $
  - The rectangle of height $f_"avg"$ on $[a, b]$ has the same (signed) area as the region under $f$.
  - From a graph: geometry areas. From a table: a trapezoidal sum. Units: the units of $f$.
  - *Mean Value Theorem for Integrals:* if $f$ is continuous on $[a, b]$, then $f(c) = f_"avg"$ for some $c$ in $[a, b]$. Solve $f(c) = f_"avg"$; keep each $c$ in $[a, b]$.
  - Average *value*: an integral. Average *rate of change*: $display((f(b) - f(a))/(b - a))$. The average value of a rate $F'$ equals the average rate of change of $F$.
]
#qr([Motion with integrals (Lesson 2)])[
  $ s(b) = s(a) + integral_a^b v(t) dif t, quad v(b) = v(a) + integral_a^b a(t) dif t $
  - *Displacement* (net change in position): $inline(integral_a^b v(t) dif t)$. It can be negative.
  - *Total distance traveled:* $inline(integral_a^b abs(v(t)) dif t)$. Split where $v$ changes sign and add the sizes of the pieces.
  - Velocity graph: area above the axis counts $+$; area below counts $-$ for displacement but $+$ for distance.
  - *Average velocity:* $display(1/(b - a)) inline(integral_a^b v(t) dif t) = display((s(b) - s(a))/(b - a))$.
  - Farthest left or right: Candidates Test on $s$ at the endpoints and where $v$ changes sign.
]
],
[
#qr([Area between curves (Lessons 4 to 6)])[
  $ A = integral_a^b ("top" - "bottom") dif x, quad A = integral_c^d ("right" - "left") dif y $
  - *Steps:* sketch, find where the curves meet, test a point for top (or right), set up, evaluate.
  - $dif x$: limits are $x$-values. $dif y$: write each curve as $x = g(y)$; limits are $y$-values.
  - Top $-$ bottom works even below the $x$-axis.
  - Use $dif y$ when the top or bottom boundary changes formula but the left and right do not.
  - *Curves that cross inside the interval:* \ $A = inline(integral_a^b abs(f(x) - g(x)) dif x)$. Split at each crossing and use (top $-$ bottom) on each piece. $inline(integral_a^b (f - g) dif x)$ alone is the net area; it can even be $0$.
]
#qr([Volumes with known cross sections (Lessons 7 and 8)])[
  $ V = integral_a^b A(x) dif x quad "or" quad V = integral_c^d A(y) dif y $
  The base lies flat. Sections $perp$ to the $x$-axis: $s = "top" - "bottom"$. Sections $perp$ to the $y$-axis: $s = "right" - "left"$.
  #align(center, table(
    columns: (auto, auto),
    align: (left + horizon, center + horizon),
    inset: (x: 6pt, y: 2.6pt),
    stroke: 0.5pt + rgb("#9aa7b4"),
    fill: (x, y) => if y == 0 { accent-light } else { none },
    [*Section (side $s$ in the base)*], [*Area*],
    [square], [$s^2$],
    [rectangle of height $h$], [$s h$],
    [equilateral triangle], [$inline(sqrt(3)/4) s^2$],
    [isosceles right triangle, leg $s$], [$inline(1/2) s^2$],
    [isosceles right, hypotenuse $s$], [$inline(1/4) s^2$],
    [semicircle, diameter $s$], [$inline(pi/8) s^2$],
  ))
  Semicircle: the radius is $display(s/2)$, so $A = display(1/2) pi (display(s/2))^2 = display(pi/8) s^2$. Never use $s$ as the radius.
]
])
#pagebreak()
#grid(columns: (1fr, 1fr), column-gutter: 12pt,
[
#qr([Net change and rates in context (Lesson 3)])[
  $ integral_a^b R'(t) dif t = R(b) - R(a) $
  - Amount at the end = amount at the start + net change.
  - Rate in $I$, rate out $O$: $A'(t) = I(t) - O(t)$ and \ $A(t) = A(0) + inline(integral_0^t (I(s) - O(s)) dif s)$.
  - *Increasing* at $t$ when $I(t) > O(t)$, *decreasing* when $I(t) < O(t)$.
  - *Greatest or least amount:* solve $I(t) = O(t)$, then compare $A$ there and at both endpoints (Candidates Test).
  - *Units* of $inline(integral_a^b f(t) dif t)$: (units of $f$) $times$ (units of $t$).
  - *Meaning sentence:* quantity with units, action, time interval with units: "the total number of gallons of water that flowed into the tank from $t = 0$ to $t = 3$ hours."
  - Tables: left, right, midpoint, or trapezoidal sums (Handout 6). Widths may differ.
]
#qr([Disc method (Lessons 9 and 10)])[
  The region touches the axis along its whole length. Each slice is a disc.
  $ V = pi integral_a^b R(x)^2 dif x quad "or" quad V = pi integral_c^d R(y)^2 dif y $
  - $R$ is the *distance* from the axis to the curve.
  - About the $x$-axis: $R = f(x)$. About the $y$-axis: write $x = g(y)$, so $R = g(y)$, and integrate $dif y$.
  - About $y = k$: $R = abs(f(x) - k)$, integrate $dif x$. \ About $x = h$: $R = abs(g(y) - h)$, integrate $dif y$.
  - Checks: cone $display(1/3) pi r^2 h$, sphere $display(4/3) pi r^3$, cylinder $pi r^2 h$.
]
],
[
#qr([Washer method (Lessons 11 and 12)])[
  There is a gap between the region and the axis. Each slice is a washer (a disc with a hole).
  $ V = pi integral_a^b (R(x)^2 - r(x)^2) dif x $
  $R$ = outer radius (far curve), $r$ = inner radius (near curve). Both are distances from the axis. Never $pi (R - r)^2$.
  #align(center, table(
    columns: (auto, auto, auto),
    align: (left + horizon, center + horizon, center + horizon),
    inset: (x: 6pt, y: 3.5pt),
    stroke: 0.5pt + rgb("#9aa7b4"),
    fill: (x, y) => if y == 0 { accent-light } else { none },
    [*Axis*], [$R$], [$r$],
    [$y = k$ above], [$k - "lower"$], [$k - "upper"$],
    [$y = k$ below], [$"upper" - k$], [$"lower" - k$],
    [$x = h$ to the right], [$h - "left"$], [$h - "right"$],
    [$x = h$ to the left], [$"right" - h$], [$"left" - h$],
  ))
  A horizontal axis: integrate $dif x$. A vertical axis: write the curves as $x = g(y)$ and integrate $dif y$.
]
#qr([Which method?])[
  #align(center, table(
    columns: (auto, auto),
    align: (left + horizon, left + horizon),
    inset: (x: 6pt, y: 4pt),
    stroke: 0.5pt + rgb("#9aa7b4"),
    fill: (x, y) => if y == 0 { accent-light } else { none },
    [*The question asks for*], [*Use*],
    [area; top and bottom curves], [$inline(integral ("top" - "bottom") dif x)$],
    [area; left and right curves], [$inline(integral ("right" - "left") dif y)$],
    [volume; sections of a shape], [$inline(integral A(x) dif x)$],
    [volume; spin; no gap], [disc: $inline(pi integral R^2)$],
    [volume; spin; a gap], [washer: $inline(pi integral (R^2 - r^2))$],
  ))
]
#qr([Top mistakes])[
  - Forgetting $display(1/(b - a))$ in an average value.
  - Giving displacement when the question asks for total distance.
  - Integrating $f - g$ over an interval where the curves cross.
  - Using $s$ as the radius of a semicircle section.
  - Writing $pi (R - r)^2$, or measuring $R$ from the $x$-axis when the axis is $y = k$.
  - Leaving out $pi$, the units, or the three decimals on a calculator answer.
]
])
