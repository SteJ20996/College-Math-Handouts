#import "tpl.typ": *

#lesson(12, [Volume with Washer Method: Revolving Around Other Axes, and Putting It All Together], [Goal: find washer volumes about any horizontal or vertical line by measuring each radius as a distance from that line, and choose the right method for each kind of question.], newpage: false)

== Washers about a horizontal line $y = k$

In Lesson 10 you learned that a radius is a *distance from the axis*, not a $y$-value. The same rule holds for washers. For a vertical strip at $x$ and a horizontal axis $y = k$:

#grid(columns: (1fr, 33%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  - If the axis is *below* the region, the far end of the strip is its *top*. So $R = "top" - k$ and $r = "bottom" - k$.
  - If the axis is *above* the region, the far end is the *bottom*. So $R = k - "bottom"$ and $r = k - "top"$.
  In both cases you subtract the smaller number from the larger one, so each radius is positive. Draw the picture first, and the far curve is easy to see. In the figure, the axis $y = -1$ is below the region, so the top curve $y = x$ is far.
], fig("p12_below", width: 100%, caption: [Axis $y = -1$: $R = x + 1$, $r = x^2 + 1$.]))

#example("12.1", [Axis below the region])[
  #grid(columns: (1fr, 40%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  The region bounded by $y = x$ and $y = x^2$ is revolved about the line $y = -1$. Find the volume.

  #sol[ The curves meet at $x = 0$ and $x = 1$ (Example 11.1), and $y = x$ is on top. The axis $y = -1$ is below the region, so the top curve is far (figure above):
  $ R(x) = x - (-1) = x + 1, $
  $ r(x) = x^2 - (-1) = x^2 + 1. $]
  ], fig("p12_solid_below", width: 100%, caption: [The solid about $y = -1$, with one washer.]))
  Expand: $(x + 1)^2 - (x^2 + 1)^2 = (x^2 + 2x + 1) - (x^4 + 2x^2 + 1) = 2x - x^2 - x^4$.
  $ V &= pi integral_0^1 (2x - x^2 - x^4) dif x = pi [x^2 - x^3/3 - x^5/5]_0^1 \
  &= pi (1 - 1/3 - 1/5) = (7 pi)/15 approx 1.466 "cubic units". $
]

#example("12.2", [Axis above the region])[
  The same region is revolved about the line $y = 2$. Find the volume.

  #grid(columns: (1fr, 30%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  #sol[ Now the axis is *above* the region, so the *bottom* curve $y = x^2$ is far from it (figure):
  $ R(x) = 2 - x^2, quad r(x) = 2 - x. $
  Check at $x = display(1/2)$: $R = display(7/4)$ is larger than $r = display(3/2)$. Good.]
  ], fig("p12_above", width: 100%, caption: [Axis $y = 2$ above the region.]))
  #[
  Expand: $(2 - x^2)^2 - (2 - x)^2 = (4 - 4x^2 + x^4) - (4 - 4x + x^2) = 4x - 5x^2 + x^4$.
  $ V &= pi integral_0^1 (4x - 5x^2 + x^4) dif x = pi [2x^2 - (5x^3)/3 + x^5/5]_0^1 \
  &= pi (2 - 5/3 + 1/5) = (8 pi)/15 approx 1.676 "cubic units". $
  Compare the three volumes for this region: $display((2 pi)/15)$ about the $x$-axis, $display((7 pi)/15)$ about $y = -1$, and $display((8 pi)/15)$ about $y = 2$. The farther the region is from the axis, the bigger the solid.]
]

#check("12.1")[
  Find $R$, $r$, and the volume.
  + The region between $y = x$ and $y = x^2$, about the line $y = -2$.
  + The region between $y = x$ and $y = x^2$, about the line $y = 1$.
  + The region bounded by $y = sqrt(x)$, the $x$-axis, and $x = 4$, about the line $y = -1$.
  + The region bounded by $y = sqrt(x)$, the $x$-axis, and $x = 4$, about the line $y = 3$.
]

== Washers about a vertical line $x = h$

For a vertical axis the strips are horizontal, so write each curve as $x = $ (something in $y$) and integrate in $y$. For a horizontal strip at height $y$ and the axis $x = h$:

- If the axis is to the *left* of the region, the *right* curve is far: $R = "right" - h$ and $r = "left" - h$.
- If the axis is to the *right* of the region, the *left* curve is far: $R = h - "left"$ and $r = h - "right"$.

#example("12.3", [Axis to the right])[
  The region bounded by $y = 2x$ and $y = x^2$ is revolved about the line $x = 3$. Find the volume.

  #grid(columns: (1fr, 30.6%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  #sol[ *Rewrite in $y$.* $y = 2x$ is $x = display(y/2)$, and $y = x^2$ (with $x >= 0$) is $x = sqrt(y)$. They meet at $(0, 0)$ and $(2, 4)$, so $0 <= y <= 4$. At $y = 1$: $display(1/2) < 1$, so $x = display(y/2)$ is the left curve and $x = sqrt(y)$ is the right curve.
  \
  *Radii.* The axis $x = 3$ is to the right, so the left curve is far:
  $ R(y) = 3 - y/2, quad r(y) = 3 - sqrt(y). $]
  ], fig("p12_right", width: 100%, caption: [Axis $x = 3$ on the right: the left curve is far.]))
  #[
  Expand: $(3 - display(y/2))^2 - (3 - sqrt(y))^2 = (9 - 3y + display(y^2/4)) - (9 - 6 sqrt(y) + y) = 6 sqrt(y) - 4y + display(y^2/4)$.
  $ V &= pi integral_0^4 (6 y^(1/2) - 4y + y^2/4) dif y = pi [4 y^(3/2) - 2y^2 + y^3/12]_0^4 \
  &= pi (32 - 32 + 16/3) = (16 pi)/3 approx 16.755 "cubic units". $]
]

#example("12.4", [Axis to the left])[
  The region bounded by $y = x$ and $y = x^2$ is revolved about the line $x = -1$. Find the volume.
  #v(-16pt)
  #grid(columns: (1fr, 27%), column-gutter: 12pt, align: horizon, [
  #set par(justify: false)
  #sol[ In $y$: $x = y$ (left) and $x = sqrt(y)$ (right), for $0 <= y <= 1$. The axis $x = -1$ is to the left, so the right curve is far:
  $ R(y) = sqrt(y) - (-1) = sqrt(y) + 1, $
  $ r(y) = y - (-1) = y + 1. $]
  ], fig("p12_left", width: 100%, caption: [Axis $x = -1$ on the left: the right curve is far.]))
  #[
  Expand:
  $ (sqrt(y) + 1)^2 - (y + 1)^2 &= (y + 2 sqrt(y) + 1) - (y^2 + 2y + 1) \
  &= 2 sqrt(y) - y - y^2. $
  $ V &= pi integral_0^1 (2 y^(1/2) - y - y^2) dif y = pi [4/3 y^(3/2) - y^2/2 - y^3/3]_0^1 \
  &= pi (4/3 - 1/2 - 1/3) = pi/2 approx 1.571 "cubic units". $]
]

#let fourcases = [
  In every case $V = pi integral (R^2 - r^2)$. If the strip touches the axis, $r = 0$ and the slice is a disc.
  #align(center, table(
    columns: 4,
    align: center + horizon,
    inset: (x: 7pt, y: 4.5pt),
    stroke: 0.5pt + rgb("#9aa7b4"),
    fill: (x, y) => if y == 0 { white } else { none },
    [*Axis*], [*Where it is*], [*Outer radius $R$*], [*Inner radius $r$*],
    [$y = k$, use $dif x$], [below the region], [$"top" - k$], [$"bottom" - k$],
    [$y = k$, use $dif x$], [above the region], [$k - "bottom"$], [$k - "top"$],
    [$x = h$, use $dif y$], [left of the region], [$"right" - h$], [$"left" - h$],
    [$x = h$, use $dif y$], [right of the region], [$h - "left"$], [$h - "right"$],
  ))
]
#colorbox("Washer radii: the four cases", fourcases, green-c, green-light)

#check("12.2")[
  Find the volume. Say first whether the slices are discs or washers.
  + The region between $y = x$ and $y = x^2$, about the line $x = 3$.
  + The region bounded by $y = sqrt(x)$, the $x$-axis, and $x = 4$, about the line $x = 4$.
  + The same region as in item 2, about the line $x = 5$.
  + The same region as in item 2, about the line $x = -1$.
]

== Which method?

By now you have many tools. The question tells you which one to use. The keys are the words "area", "cross sections", and "revolved about", and the direction of the strip.

#let whichm = [
  #set par(justify: false)
  #align(center, table(
    columns: (27%, 33%, 40%),
    align: left + horizon,
    inset: (x: 6pt, y: 5pt),
    stroke: 0.5pt + rgb("#9aa7b4"),
    fill: (x, y) => if y == 0 { white } else { none },
    [*The question asks for*], [*Strip*], [*Integral*],
    [Area], [vertical ($dif x$) or horizontal ($dif y$): choose the one with fewer pieces], [$integral ("top" - "bottom") dif x$ \ or $integral ("right" - "left") dif y$],
    [Volume with known cross sections], [across the stated axis; side $s$ = strip length], [$integral A dif x$ or $integral A dif y$, with $A = s^2$ (square), $display(pi/8) s^2$ (semicircle), ...],
    [Volume of revolution, strip touches the axis], [across the axis of revolution], [disc: $pi integral R^2$],
    [Volume of revolution, gap at the axis], [across the axis of revolution], [washer: $pi integral (R^2 - r^2)$],
  ))
  For a solid of revolution the strip always stands *across* the axis: vertical strips ($dif x$) for a horizontal axis, horizontal strips ($dif y$) for a vertical axis.
]
#colorbox("Which method?", whichm, green-c, green-light, breakable: true)

#example("12.5", [One region, three questions])[
  Use the region bounded by $y = x$ and $y = x^2$. Name the method and find each value.
  (a) The area of the region, using horizontal strips. (b) The volume of the solid whose base is the region and whose cross sections perpendicular to the $y$-axis are semicircles. (c) The volume when the region is revolved about the line $x = 1$.

  #sol[ In $y$: left curve $x = y$, right curve $x = sqrt(y)$, $0 <= y <= 1$. Every part uses horizontal strips of length $sqrt(y) - y$.
  \
  (a) Area with $dif y$: $integral_0^1 (sqrt(y) - y) dif y = [2/3 y^(3/2) - y^2/2]_0^1 = 2/3 - 1/2 = 1/6$ square units.
  \
  (b) Cross sections perpendicular to the $y$-axis: semicircles with diameter $s = sqrt(y) - y$, so $A = display(pi/8) s^2$.
  $ V &= pi/8 integral_0^1 (sqrt(y) - y)^2 dif y = pi/8 integral_0^1 (y - 2 y^(3/2) + y^2) dif y \
  &= pi/8 (1/2 - 4/5 + 1/3) = pi/8 dot 1/30 = pi/240 approx 0.013 "cubic units". $
  (c) Revolved about $x = 1$, a vertical axis to the *right* of the region: washers with $R = 1 - y$ (the left curve is far) and $r = 1 - sqrt(y)$.
  $ V &= pi integral_0^1 ((1 - y)^2 - (1 - sqrt(y))^2) dif y = pi integral_0^1 (2 sqrt(y) - 3y + y^2) dif y \
  &= pi (4/3 - 3/2 + 1/3) = pi/6 approx 0.524 "cubic units". $]
]

#check("12.3")[
  Let $T$ be the region bounded by $y = 2x - x^2$ and the $x$-axis. For each question, name the method, write the integral, and evaluate it.
  + The area of $T$.
  + The volume of the solid with base $T$ whose cross sections perpendicular to the $x$-axis are squares.
  + The volume when $T$ is revolved about the $x$-axis.
  + The volume when $T$ is revolved about the line $y = 2$.
]

== A complete free-response question

On the AP exam, a question about one region usually asks for an area and two volumes, and a calculator is allowed. Points are given for the *integral expression* (the integrand and the limits) and for the *answer*. Here is a full model answer.

#let pts = [
  #set par(justify: false)
  - *Write the integral* with its limits and integrand before you press any calculator key. A correct number with no integral may earn no points.
  - *Store the intersection values* in the calculator and use them as the limits. Give answers correct to three decimal places. Rounding the limits early can change the third decimal.
  - *Show the radii.* In a volume about $y = 5$, an integrand like $(5 - e^x)^2 - (1 + x^2)^2$ shows the reader that you measured from $y = 5$.
  - *Keep the $pi$* in a volume of revolution, and do not put $pi$ in a square cross section.
  - In a "write, but do not evaluate" part, the integral expression itself is the answer.
]
#colorbox("What earns the points", pts, amber-c, amber-light, breakable: true)

#example("12.6", [AP free-response walk-through])[
  #grid(columns: (1fr, 38%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  #calc Let $f(x) = 4 - x^2$ and $g(x) = e^x$. Let $R$ be the region bounded by the graphs of $f$ and $g$ (figure).
  \
  (a) Find the area of $R$.
  \
  (b) Find the volume of the solid made when $R$ is revolved about the horizontal line $y = 5$.
  \
  (c) The region $R$ is the base of a solid. Each cross section perpendicular to the $x$-axis is a square. Find the volume of the solid.
  \
  (d) Write, but do not evaluate, an integral for the volume of the solid made when $R$ is revolved about the line $y = -1$.
  ], fig("p12_frq", width: 100%, caption: [$R$ lies between $y = 4 - x^2$ (top) and $y = e^x$ (bottom), from $x = A$ to $x = B$.]))

  #sol[ *Intersections.* Solve $4 - x^2 = e^x$ with the calculator (graph both and use "intersect"). Store the results as $A$ and $B$, with all their digits:
  $ A approx -1.965, quad B approx 1.058. $
  Do not round $A$ and $B$ before you use them. On $[A, B]$, $f$ is on top (at $x = 0$: $f(0) = 4 > 1 = g(0)$).
  \
  (a) The area is
  $ integral_A^B (4 - x^2 - e^x) dif x approx 6.428 "square units". $
  (b) The line $y = 5$ is above the region ($f$ is at most $4$). So the bottom curve $g$ is far: the outer radius is $5 - e^x$ and the inner radius is $5 - (4 - x^2) = 1 + x^2$.
  $ V = pi integral_A^B ((5 - e^x)^2 - (1 + x^2)^2) dif x approx 117.227 "cubic units". $
  (c) The side of the square is the length of the vertical strip, $s = f(x) - g(x)$, and each square has area $s^2$:
  $ V = integral_A^B (4 - x^2 - e^x)^2 dif x approx 16.353 "cubic units". $
  (d) The line $y = -1$ is below the region, so the top curve is far: the outer radius is $(4 - x^2) - (-1) = 5 - x^2$ and the inner radius is $e^x - (-1) = e^x + 1$.
  $ V = pi integral_A^B ((5 - x^2)^2 - (e^x + 1)^2) dif x. $]
]

#check("12.4")[
  #calc Let $S$ be the region bounded by $y = 2 - x^2$ and $y = cos x$.
  + Find the $x$-values where the two curves meet. Which curve is on top?
  + Find the area of $S$.
  + Find the volume when $S$ is revolved about the line $y = -1$.
  + Find the volume when $S$ is revolved about the line $y = 3$.
  + $S$ is the base of a solid whose cross sections perpendicular to the $x$-axis are semicircles. Find the volume.
]

#tipbox(title: "BC note (not on the AB exam)")[
  #set par(justify: false)
  In Calculus BC you also find the *length* of a curve: the length of $y = f(x)$ from $x = a$ to $x = b$ is $L = integral_a^b sqrt(1 + (f'(x))^2) dif x$. It comes from adding up many tiny straight pieces, each of length $sqrt((Delta x)^2 + (Delta y)^2)$.
]

#colorbox("Common Mistakes", [
  - *Using $y$-values as radii.* About $y = 2$, the radius to the line $y = x$ is $2 - x$, not $x$. Always measure from the axis.
  - *Picking the far curve by habit.* When the axis is *above* the region, the far curve is the *bottom* one. When the axis is to the *right*, the far curve is the *left* one.
  - *Getting a negative volume.* That means $R$ and $r$ are swapped. Check at one point: $R$ must be the larger distance.
  - *Wrong strip direction.* For a vertical axis $x = h$ the strips are horizontal: write the curves in $y$ and use $y$-limits.
  - *Rounding too early.* Store the intersection values in the calculator. Rounding them to $-1.96$ and $1.06$ can change the third decimal.
], red-c, red-light)

#practice(12)[
  The region bounded by $y = x^2$ and $y = 1$ is revolved about the given line. Find the volume.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
  + The line $y = -1$.
  + The line $y = 2$.
  ],
  [
  #set enum(start: 3)
  + The line $y = 1$. (Disc or washer?)
  + The line $y = -3$.
  ])
  #set enum(start: 5)
  + The region in the first quadrant bounded by $y = x^2$, $y = 4$, and the $y$-axis is revolved about the line $x = -2$. Find the volume.
  + The same region as in Problem 5 is revolved about the line $x = 2$. Find the volume.
  + The region bounded by $y = 2x$ and $y = x^2$ is revolved about the line $y = 4$. Find the volume.
  + The region bounded by $y = 2x$ and $y = x^2$ is revolved about the line $x = -2$. Find the volume.
  + The region in the first quadrant bounded by $y = x$ and $y = x^3$ is revolved about the line $y = 1$. Find the volume.
  + Let $Q$ be the region bounded by $y = e^x$, $y = 1$, and $x = 2$. Write, but do not evaluate, an integral for the volume when $Q$ is revolved about (a) the line $y = -1$, (b) the line $y = 8$, (c) the line $x = 3$.
  + *Find the error.* For the region between $y = x$ and $y = x^2$ about the line $y = 2$, a student writes $V = pi integral_0^1 ((2 - x)^2 - (2 - x^2)^2) dif x$ and gets a negative number. Explain the mistake and find the correct volume.
  + #calc The region bounded by $y = x$ and $y = 2 sin x$, for $x >= 0$, is revolved about (a) the line $y = -1$, (b) the line $y = 3$. Find both volumes.
  + #block(breakable: false)[*AP style.* The region bounded by $y = sqrt(x)$, $y = 1$, and $x = 4$ is revolved about the line $y = 3$. Which integral gives the volume?
    #choices2([$pi integral_1^4 (4 - (3 - sqrt(x))^2) dif x$], [$pi integral_1^4 ((3 - sqrt(x))^2 - 4) dif x$], [$pi integral_1^4 (sqrt(x) - 1)^2 dif x$], [$pi integral_1^4 (x - 1) dif x$])]
  + *AP style.* #calc Let $R$ be the region bounded by $y = 3 cos x$ and $y = x^2$. \
    (a) Find the area of $R$. \
    (b) Find the volume of the solid made when $R$ is revolved about the line $y = -1$. \
    (c) $R$ is the base of a solid whose cross sections perpendicular to the $x$-axis are squares. Find the volume. \
    (d) Write, but do not evaluate, an integral for the volume of the solid made when $R$ is revolved about the line $y = 4$.
]
