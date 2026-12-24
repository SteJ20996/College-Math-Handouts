#import "tpl.typ": *

#lesson(11, [Volume with Washer Method: Revolving Around the $x$- or $y$-Axis], [Goal: find the volume of a solid with a hole in it, made by spinning a region that does not touch the axis, by cutting it into thin washers.], newpage: false)

== When the region does not touch the axis

In Lessons 9 and 10, every strip of the region started *on* the axis. So each strip swept out a solid disc. Now look at a region that has a *gap* between it and the axis. A strip of this region starts at some distance from the axis. When it turns, it sweeps out a disc with a round hole in the middle. This shape is called a *washer*, like the flat metal ring that sits under a bolt.

#grid(columns: (1fr, 30%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  #defbox(title: "Washer")[
    A *washer* is a thin disc with a round hole in its center. It has two radii:
    - the *outer radius* $R$: from the axis to the outer edge;
    - the *inner radius* $r$: from the axis to the edge of the hole.
  ]
  The face of a washer is a big circle minus a small circle, so its area is $pi R^2 - pi r^2 = pi (R^2 - r^2)$. A thin washer of thickness $Delta x$ has volume $pi (R^2 - r^2) Delta x$.
], fig("p11_annulus", width: 92%, caption: [The face of a washer.]))

== The washer method about the $x$-axis

#grid(columns: (1fr, 37%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  Take the region between two curves, $y = f(x)$ on top and $y = g(x)$ below, with $f(x) >= g(x) >= 0$ on $[a, b]$. Spin it about the $x$-axis. A thin vertical strip at $x$ goes from $y = g(x)$ up to $y = f(x)$ (figure).
  - The top of the strip is *far* from the axis. It traces the outer edge, so the outer radius is $R(x) = f(x)$.
  - The bottom of the strip is *near* the axis. It traces the hole, so the inner radius is $r(x) = g(x)$.
], fig("p11_region1", width: 100%, caption: [Between $y = x$ and $y = x^2$: the strip at $x$ has $R = x$ and $r = x^2$, both measured from the axis.]))

#grid(columns: (1fr, 42%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  The figure on the right shows the solid. The strip sweeps out one washer (orange). The inside surface is the hole.

  Add the washers: $sum pi (R(x_i)^2 - r(x_i)^2) Delta x$. This is a Riemann sum. As the washers get thinner, it becomes an integral.
], fig("p11_solid1", width: 100%, caption: [The region of the left figure spun about the $x$-axis.]))

#keybox(title: [Washer method, axis = $x$-axis])[
  #set par(justify: false)
  $ V = pi integral_a^b (R(x)^2 - r(x)^2) dif x $
  $R(x)$ = distance from the axis to the *far* curve (outer radius); $r(x)$ = distance from the axis to the *near* curve (inner radius). \
  *Steps.* (1) Sketch the region, the axis, and one strip that stands across the axis. (2) Find the limits (often the intersection points). (3) Find $R$ and $r$. (4) Square *each* radius, subtract, integrate, and keep the $pi$.
]

You can also think of it as "big solid minus hole": $pi integral_a^b R^2 dif x$ is the volume with the hole filled in, and $pi integral_a^b r^2 dif x$ is the volume of the hole. The washer method subtracts the two.

#example("11.1", [The region between $y = x$ and $y = x^2$])[
  The region bounded by $y = x$ and $y = x^2$ is revolved about the $x$-axis. Find the volume of the solid (the figures above).

  #sol[ *Limits.* $x = x^2$ gives $x^2 - x = 0$, so $x(x - 1) = 0$ and $x = 0$ or $x = 1$.
  \
  *Which curve is far?* At $x = display(1/2)$: $y = x$ gives $display(1/2)$ and $y = x^2$ gives $display(1/4)$. So $y = x$ is on top, farther from the $x$-axis. Then $R(x) = x$ and $r(x) = x^2$.
  $ V &= pi integral_0^1 (x^2 - (x^2)^2) dif x = pi integral_0^1 (x^2 - x^4) dif x \
  &= pi [x^3/3 - x^5/5]_0^1 = pi (1/3 - 1/5) = (2 pi)/15 approx 0.419 "cubic units". $]
]

#example("11.2", [A square root and a line])[
  The region bounded by $y = sqrt(x)$ and $y = display(x/2)$ is revolved about the $x$-axis. Find the volume.
  #sol[ *Limits.* $sqrt(x) = display(x/2)$. Square both sides: $x = display(x^2/4)$, so $x^2 - 4x = 0$ and $x = 0$ or $x = 4$. Both check in the first equation.]
  #grid(columns: (1fr, 33.5%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  #[*Far and near.* At $x = 1$: $sqrt(1) = 1$ and $display(1/2)$. So $R(x) = sqrt(x)$ and $r(x) = display(x/2)$.]
  ], fig("p11_ex2", width: 100%, caption: [$R = sqrt(x)$ and $r = display(x/2)$.]))
  $ V &= pi integral_0^4 ((sqrt(x))^2 - (x/2)^2) dif x = pi integral_0^4 (x - x^2/4) dif x \
  &= pi [x^2/2 - x^3/12]_0^4 = pi (8 - 16/3) = (8 pi)/3 approx 8.378 "cubic units". $
]

#check("11.1")[
  Each region is revolved about the $x$-axis. Find $R$, $r$, and the volume.
  + The region between $y = 2$ and $y = 1$, from $x = 0$ to $x = 3$. (What shape is this solid?)
  + The region between $y = x + 1$ and $y = 1$, from $x = 0$ to $x = 2$.
  + The region bounded by $y = sqrt(x)$ and $y = x$.
  + The region bounded by $y = 2x$ and $y = x^2$.
]

== A constant radius, and other curves

One of the two radii is often a constant, when one boundary is a horizontal line. A region can also give a large volume even when it is small, if it is far from the axis.

#example("11.3", [A cap far from the axis])[
  #grid(columns: (1fr, 32.5%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  The region bounded by $y = 4 - x^2$ and the line $y = 3$ is revolved about the $x$-axis. Find the volume.

  #sol[ *Limits.* $4 - x^2 = 3$ gives $x^2 = 1$, so $x = -1$ and $x = 1$.
  \
  *Far and near.* Between $-1$ and $1$ the parabola is above the line ($4 - 0 = 4 > 3$). The line $y = 3$ is near the axis but does *not* touch it: every strip starts $3$ units above the axis. So
  $ R(x) = 4 - x^2, quad r(x) = 3. $]
  ], fig("p11_ex4", width: 100%, caption: [Every strip starts $3$ units above the axis, so $r = 3$.]))
  #grid(columns: (1fr, 27%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  Expand $R^2$: $(4 - x^2)^2 = 16 - 8x^2 + x^4$. Then
  $ R^2 - r^2 = 16 - 8x^2 + x^4 - 9 = 7 - 8x^2 + x^4. $
  $ V &= pi integral_(-1)^1 (7 - 8x^2 + x^4) dif x = pi [7x - (8x^3)/3 + x^5/5]_(-1)^1 \
  &= 2 pi (7 - 8/3 + 1/5) = (136 pi)/15 approx 28.484 "cubic units". $
  The region has area only $display(4/3)$, but the solid is a thick ring (right) with radii from $3$ to $4$, so its volume is large. The hole has radius $3$ the whole way along.
  ], fig("p11_solid4", width: 100%, caption: [The ring of Example 11.3.]))
]

#example("11.4", [An exponential])[
  #grid(columns: (1fr, 30%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  The region bounded by $y = e^x$, $y = 1$, and $x = 1$ is revolved about the $x$-axis. Find the volume.

  #sol[ *Limits.* The curve $y = e^x$ meets $y = 1$ at $x = 0$ (since $e^0 = 1$). The region goes from $x = 0$ to $x = 1$.
  \
  *Far and near.* For $0 < x <= 1$, $e^x > 1$. So $R(x) = e^x$ and $r(x) = 1$. Square each one: $(e^x)^2 = e^(2x)$ and $1^2 = 1$.]
  ], fig("p11_exp", width: 100%, caption: [$R = e^x$, $r = 1$.]))
  $ V = pi integral_0^1 (e^(2x) - 1) dif x = pi [1/2 e^(2x) - x]_0^1 = pi ((e^2/2 - 1) - 1/2) = (pi (e^2 - 3))/2 approx 6.894 "cubic units". $
]

#check("11.2")[
  Each region is revolved about the $x$-axis. Find the volume.
  + The region bounded by $y = x^2$ and $y = 4$.
  + The region bounded by $y = 4 - x$, $y = 1$, and $x = 0$.
  + The region bounded by $y = sec x$ and $y = 1$, from $x = 0$ to $x = display(pi/4)$. (Recall $integral sec^2 x dif x = tan x + C$.)
  + The region bounded by $y = e^x$, $y = e$, and $x = 0$. (Which curve is far from the axis?)
]

== Revolving about the $y$-axis

About the $y$-axis the washers lie flat, stacked up the $y$-axis. So the strips are *horizontal*, of thickness $Delta y$, and everything is written in $y$, as in Lesson 9.

- Write each curve as $x = $ (something in $y$).
- The outer radius $R(y)$ is the distance from the $y$-axis to the far curve (the curve on the *right* when the region is right of the axis). The inner radius $r(y)$ is the distance to the near curve (the one on the *left*).
- The limits are the lowest and highest $y$-values of the region.

#keybox(title: [Washer method, axis = $y$-axis])[
  $ V = pi integral_c^d (R(y)^2 - r(y)^2) dif y $
]

#grid(columns: (1fr, 1fr), column-gutter: 12pt, align: horizon,
  fig("p11_yregion", width: 88%, caption: [A horizontal strip at height $y$ runs from $x = y$ to $x = sqrt(y)$.]),
  fig("p11_ysolid", width: 94%, caption: [Spin about the $y$-axis. The strip sweeps out a flat washer.]),
)

#example("11.5", [The same region, a different axis])[
  The region bounded by $y = x$ and $y = x^2$ is revolved about the $y$-axis. Find the volume.

  #sol[ *Rewrite in $y$.* $y = x$ is $x = y$. For $x >= 0$, $y = x^2$ is $x = sqrt(y)$. The region goes from $y = 0$ to $y = 1$.
  \
  *Far and near.* At $y = display(1/4)$: $sqrt(1/4) = display(1/2)$ and $y = display(1/4)$. So $x = sqrt(y)$ is on the right (far) and $x = y$ is on the left (near): $R(y) = sqrt(y)$ and $r(y) = y$.
  $ V = pi integral_0^1 ((sqrt(y))^2 - y^2) dif y = pi integral_0^1 (y - y^2) dif y = pi [y^2/2 - y^3/3]_0^1 = pi/6 approx 0.524 "cubic units". $
  This is not the answer of Example 11.1 ($display((2 pi)/15)$). The same region spun about a different axis gives a different solid.]
]

#check("11.3")[
  Each region is revolved about the $y$-axis. Find the volume.
  + The rectangle between $x = 1$ and $x = 2$, from $y = 0$ to $y = 3$. (What shape is this solid?)
  + The region in the first quadrant bounded by $y = x$ and $y = x^3$. (Write $y = x^3$ as $x = y^(1/3)$.)
  + The region bounded by $y = x^2$, the $x$-axis, and $x = 1$.
  + The region bounded by $y = 2x$ and $y = x^2$.
]

== Disc or washer?

You do not need to memorize which problems are discs and which are washers. Draw one strip that stands *across* the axis (vertical for a horizontal axis, horizontal for a vertical axis) and look at its two ends.

#keybox(title: "Disc or washer?")[
  #set par(justify: false)
  - One end of the strip lies *on* the axis: the slice is a *disc*. Use $pi integral R^2$.
  - Both ends are *away* from the axis (there is a gap): the slice is a *washer*. Use $pi integral (R^2 - r^2)$.
  A disc is just a washer with $r = 0$. So if you always use $pi integral (R^2 - r^2)$ and set $r = 0$ when the strip touches the axis, you cannot go wrong.
]

#example("11.6", [Touching the axis at one point is not enough])[
  The region bounded by $y = x^2$, the $x$-axis, and $x = 2$ is revolved (a) about the $x$-axis, (b) about the $y$-axis. Decide disc or washer and find each volume.

  #sol[ (a) A vertical strip at $x$ goes from the $x$-axis up to $y = x^2$. One end is on the axis: a *disc*, with $R(x) = x^2$.
  $ V = pi integral_0^2 x^4 dif x = (32 pi)/5 approx 20.106 "cubic units". $]
  #grid(columns: (1fr, 33%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  (b) The region touches the $y$-axis only at the origin. A horizontal strip at height $y$ goes from the curve $x = sqrt(y)$ to the line $x = 2$. Neither end is on the $y$-axis, so it is a *washer*, with $R(y) = 2$ and $r(y) = sqrt(y)$, for $0 <= y <= 4$.
  ], fig("p11_ex6", width: 100%, caption: [About the $y$-axis: the strip runs from $x = sqrt(y)$ to $x = 2$.]))
  $ V = pi integral_0^4 (2^2 - (sqrt(y))^2) dif y = pi integral_0^4 (4 - y) dif y = pi [4y - y^2/2]_0^4 = 8 pi approx 25.133 "cubic units". $
]

#check("11.4")[
  Say whether the slices are discs or washers, give $R$ (and $r$), and find the volume.
  + The region under $y = sqrt(x)$ from $x = 0$ to $x = 4$, about the $x$-axis.
  + The same region as in item 1, about the $y$-axis.
  + The region bounded by $y = x^3$, the $x$-axis, and $x = 2$, about the $y$-axis.
  + The region bounded by $y = 8$, $y = x^2 - 1$, and $x = 0$ (with $x >= 0$), about the $y$-axis. (Careful: look at a horizontal strip.)
]

#warnbox[
  - *Squaring the difference.* $pi (R - r)^2$ is wrong. The face of a washer is $pi R^2 - pi r^2$. For Example 11.1, $pi integral_0^1 (x - x^2)^2 dif x = display(pi/30)$, not $display((2 pi)/15)$.
  - *Swapping $R$ and $r$.* $R$ goes to the far curve. If you get a negative volume, you subtracted the wrong way.
  - *Squaring only part of a radius.* $(4 - x^2)^2 = 16 - 8x^2 + x^4$, not $16 - x^4$.
  - *Using a disc when there is a gap.* A region that touches the axis at only one point still needs washers (Example 11.6(b)). Look at a typical strip, not one end of the region.
  - *Mixing $x$ and $y$.* About the $y$-axis, write both radii in $y$ and use $y$-limits.
]

#practice(11)[
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
  Revolve about the $x$-axis; find the volume.
  + Between $y = 3$ and $y = 1$, from $x = 0$ to $x = 2$.
  + Between $y = x$ and $y = x^3$, for $0 <= x <= 1$.
  + Between $y = sqrt(x)$ and $y = x^2$.
  ],
  [
  #set enum(start: 4)
  #v(1.25em)
  + Between $y = x + 2$ and $y = x^2$.
  + Between $y = 5 - x^2$ and $y = 1$.
  + Between $y = display(2/x)$ and $y = 3 - x$.
  ])
  #set enum(start: 7)
  + The region bounded by $y = x^2$ and $y = 4x$ is revolved about the $y$-axis. Find the volume.
  + The region bounded by $y = display(1/x)$, $y = 2$, and $x = 2$ is revolved about the $y$-axis. Find the volume. (Write the curve as $x = display(1/y)$.)
  + The region bounded by $y = x$ and $y = sqrt(x)$ is revolved about the $y$-axis. Find the volume, and explain why it equals the answer of Example 11.1.
  + The region bounded by $y = 2 sqrt(x)$, the $x$-axis, and $x = 4$ is revolved (a) about the $x$-axis, (b) about the $y$-axis. Say disc or washer for each, and find both volumes.
  + *Find the error.* For the region between $y = x$ and $y = x^2$ about the $x$-axis, a student writes $V = pi integral_0^1 (x - x^2)^2 dif x$. Explain the mistake, and give the student's value and the correct value.
  + #calc The region between $y = 2 + sin x$ and $y = 1$, from $x = 0$ to $x = pi$, is revolved about the $x$-axis. Write the integral and find the volume.
  + #block(breakable: false)[*AP style.* The region bounded by $y = sqrt(x)$ and $y = display(x/2)$ is revolved about the $y$-axis. Which integral gives the volume?
    #choices2([$pi integral_0^2 (4y^2 - y^4) dif y$], [$pi integral_0^2 (y^4 - 4y^2) dif y$], [$pi integral_0^4 (x - display(x^2/4)) dif x$], [$pi integral_0^2 (2y - y^2)^2 dif y$])]
  + *AP style.* Let $S$ be the region bounded by $y = sqrt(x)$ and $y = x^3$. \
    (a) Find the area of $S$. \
    (b) Find the volume of the solid made when $S$ is revolved about the $x$-axis. \
    (c) Find the volume of the solid made when $S$ is revolved about the $y$-axis.
]
