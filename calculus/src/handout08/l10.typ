#import "tpl.typ": *

#lesson(10, [Volume with Disc Method: Revolving Around Other Axes], [Goal: use the disc method when the axis of revolution is a horizontal line $y = k$ or a vertical line $x = h$, by measuring the radius as a distance from that line.], newpage: false)

== The radius is a distance

In Lesson 9 the axis was the #box[$x$-axis] or the #box[$y$-axis], and the radius was simply $f(x)$ or $g(y)$. Those values are distances from the axes. When the axis is some other line, such as $y = 4$ or $x = 1$, we must measure the distance from *that* line.

The distance between two points on the same vertical line is (higher $y$) $-$ (lower $y$). So for a horizontal axis $y = k$ and a curve $y = f(x)$:

#keybox(title: [Disc method about a horizontal line $y = k$])[
  #set par(justify: false)
  $ V = pi integral_a^b R(x)^2 dif x, quad R(x) = abs(f(x) - k). $
  - Axis *above* the curve: $R(x) = k - f(x)$. #h(1.5em) Axis *below* the curve: $R(x) = f(x) - k$.
  - The disc method needs the region to *touch the axis along its whole length*: each strip runs from the axis to the curve. If there is a gap between the region and the axis, the slices have holes. Those are washers (Lessons 11 and 12).
]

A good habit: write $R$ as (far end of the strip) $-$ (near end), with the bigger number first, so that $R$ is never negative. (After squaring, the sign would not change the answer, but a radius is a length, so we keep it positive.)

#v(-8pt)
#grid(columns: (1fr, 1fr), column-gutter: 12pt, align: horizon,
  fig("p10_region1", width: 80%, caption: [The region between $y = x^2$ and $y = 4$. The axis $y = 4$ is the top edge, so $R = 4 - x^2$.]),
  fig("p10_solid1", width: 79.5%, caption: [Spinning about $y = 4$. The strip at $x = 1.2$ sweeps out one disc.]),
)

#example("10.1", [Axis above the region])[
  The region bounded by $y = x^2$ and $y = 4$ is revolved about the line $y = 4$. Find the volume.

  #sol[ *Sketch.* The curves meet where $x^2 = 4$, so $x = -2$ and $x = 2$. The top edge of the region is the line $y = 4$, which is the axis. So the region touches the axis along its whole length: discs.
  \
  *Radius.* A vertical strip at $x$ runs from the curve $y = x^2$ up to the axis $y = 4$. The axis is above, so $R(x) = 4 - x^2$.
  $ V = pi integral_(-2)^2 (4 - x^2)^2 dif x = pi integral_(-2)^2 (16 - 8x^2 + x^4) dif x = pi [16x - (8x^3)/3 + x^5/5]_(-2)^2. $
  At $x = 2$ the bracket is $32 - display(64/3) + display(32/5) = display(256/15)$; at $x = -2$ it is $display(-256/15)$. So
  $ V = pi (256/15 + 256/15) = (512 pi)/15 approx 107.233 "cubic units". $]
]

#example("10.2", [Axis below the region])[
  The region bounded by $y = x^2 - 1$, the line $y = -1$, and the line $x = 2$ is revolved about the line $y = -1$. Find the volume.

  #sol[ The curve meets $y = -1$ where $x^2 - 1 = -1$, so at $x = 0$. The region runs from $x = 0$ to $x = 2$, and its bottom edge is the axis $y = -1$ (figure below, left).
  \
  *Radius.* The axis is below the curve: $R(x) = (x^2 - 1) - (-1) = x^2$.
  $ V = pi integral_0^2 (x^2)^2 dif x = pi [x^5/5]_0^2 = (32 pi)/5 approx 20.106 "cubic units". $
  This is the answer of Example 9.2. The region and the axis are both those of Example 9.2 moved down $1$ unit, so the solid is the same.]
]

#fig("p10_two", width: 84%, caption: [Left: Example 10.2, axis $y = -1$ below the region. Right: Example 10.3, axis $y = 2$ above the region.])

#example("10.3", [A square root and a line above it])[
  The region bounded by $y = sqrt(x)$, the line $y = 2$, and the #box[$y$-axis] is revolved about the line $y = 2$. Find the volume.

  #sol[ $sqrt(x) = 2$ at $x = 4$, so the region runs from $x = 0$ to $x = 4$. Its top edge is the axis $y = 2$ (figure above, right).
  \
  *Radius.* The axis is above the curve, so $R(x) = 2 - sqrt(x)$. Square it carefully, with the middle term:
  $ V = pi integral_0^4 (2 - sqrt(x))^2 dif x = pi integral_0^4 (4 - 4 x^(1/2) + x) dif x = pi [4x - 8/3 x^(3/2) + x^2/2]_0^4. $
  So $V = pi (16 - display(64/3) + 8) = display((8 pi)/3) approx 8.378$ #box[cubic units].
  Here $4^(3/2) = 8$.]
]

#check("10.1")[
  Each region is revolved about the given horizontal line. Find the volume.
  + The region bounded by $y = x^2$ and $y = 1$, about the line $y = 1$.
  + The region bounded by $y = x$, $y = 3$, and the #box[$y$-axis], about the line $y = 3$. Check your answer with the cone formula.
  + The region bounded by $y = x^2 + 2$, $y = 2$, and $x = 1$, about the line $y = 2$.
  + The region bounded by $y = e^x$, $y = 1$, and $x = 1$, about the line $y = 1$.
]

== Revolving about a vertical line $x = h$

For a vertical axis, the strips are horizontal (as in Lesson 9 for the #box[$y$-axis]), and everything is written in $y$. The distance between two points on the same horizontal line is (right $x$) $-$ (left $x$).

#keybox(title: [Disc method about a vertical line $x = h$])[
  #set par(justify: false)
  Write the curve as $x = g(y)$. Then
  $ V = pi integral_c^d R(y)^2 dif y, quad R(y) = abs(g(y) - h). $
  Axis to the *right* of the curve: $R(y) = h - g(y)$. #h(1em) Axis to the *left*: $R(y) = g(y) - h$. The limits $c$ and $d$ are #box[$y$-values].
]

#example("10.4", [A cone on its side])[
  The region bounded by $y = x$, the line $x = 2$, and the #box[$x$-axis] is revolved about the line $x = 2$. Find the volume.

  #sol[ The region is the triangle with corners $(0, 0)$, $(2, 0)$, and $(2, 2)$. Its right edge lies on the axis $x = 2$.
  \
  *Horizontal strip at height $y$.* It runs from the line $y = x$ (that is, $x = y$) on the left to the axis $x = 2$ on the right. So $R(y) = 2 - y$, and $y$ goes from $0$ to $2$.
  $ V = pi integral_0^2 (2 - y)^2 dif y = pi [-(2 - y)^3/3]_0^2 = pi (0 + 8/3) = (8 pi)/3 approx 8.378 "cubic units". $
  *Check.* The solid is a cone. Its tip is at $(2, 2)$, its base is the circle swept by the point $(0, 0)$, of radius $2$, and its height is $2$. Cone formula: $display(1/3) pi (2^2)(2) = display((8 pi)/3)$. #sym.checkmark]
]

#grid(columns: (1fr, 1fr), column-gutter: 12pt, align: horizon,
  fig("p10_region5", width: 84%, caption: [The region under $y = x^2$ on $[0, 1]$. The axis $x = 1$ is its right edge, so $R = 1 - sqrt(y)$.]),
  fig("p10_solid5", width: 92%, caption: [Spinning about $x = 1$. The strip at height $y$ sweeps out a flat disc.]),
)

#example("10.5", [Under a parabola, about $x = 1$])[
  The region bounded by $y = x^2$, the #box[$x$-axis], and the line $x = 1$ is revolved about the line $x = 1$. Find the volume.

  #sol[ *Rewrite the curve in $y$.* For $x >= 0$, $y = x^2$ means $x = sqrt(y)$.
  \
  *Horizontal strip at height $y$.* It runs from $x = sqrt(y)$ on the left to the axis $x = 1$ on the right. So $R(y) = 1 - sqrt(y)$. The region goes from $y = 0$ up to $y = 1$ (the point $(1, 1)$).
  $ V = pi integral_0^1 (1 - sqrt(y))^2 dif y = pi integral_0^1 (1 - 2 y^(1/2) + y) dif y = pi [y - 4/3 y^(3/2) + y^2/2]_0^1 = pi (1 - 4/3 + 1/2) = pi/6. $
  So $V = display(pi/6) approx 0.524$ #box[cubic units]. Note the #box[$y$-limits] $0$ and $1$: the #box[$x$-limits] are $0$ and $1$ too, but here they come from the #box[$y$-values] of the region.]
]

#check("10.2")[
  Each region is revolved about the given vertical line. Find the volume.
  + The region bounded by $y = x$, the #box[$x$-axis], and $x = 3$, about the line $x = 3$.
  + The region bounded by $x = y^2$ and $x = 4$, about the line $x = 4$.
  + The region bounded by $y = x^3$, the #box[$x$-axis], and $x = 1$, about the line $x = 1$.
  + The region bounded by $x = y^2 - 1$, the line $x = -1$, and $y = 2$ (with $y >= 0$), about the line $x = -1$.
]

== Disc or not? One region, different axes

The same region gives different solids about different axes. Before you set up an integral, ask: *does the region touch the axis along its whole length?* If yes, use discs. If there is a gap, the slices are washers, which you learn in Lessons 11 and 12.

#fig("p10_touch", width: 86%, caption: [The region under $y = sqrt(x)$ on $[0, 4]$. Its right edge lies on $x = 4$ (discs), but it touches $y = 2$ only at the point $(4, 2)$ (a gap, so washers).])

#example("10.6", [The same region, three axes])[
  Let $S$ be the region bounded by $y = sqrt(x)$, the #box[$x$-axis], and the line $x = 4$. Decide whether the disc method works, and if it does, find the volume, when $S$ is revolved about (a) the #box[$x$-axis], (b) the line $x = 4$, (c) the line $y = 2$.

  #sol[ (a) The bottom edge of $S$ lies on the #box[$x$-axis], so discs work. This is Example 9.1, with $V = 8 pi approx 25.133$ #box[cubic units].
  \
  (b) The right edge of $S$ is on $x = 4$: discs, with horizontal strips. The curve is $x = y^2$, so $R(y) = 4 - y^2$, and $y$ goes from $0$ to $2$.
  $ V = pi integral_0^2 (4 - y^2)^2 dif y = pi [16y - (8y^3)/3 + y^5/5]_0^2 = pi (32 - 64/3 + 32/5) = (256 pi)/15 approx 53.617 "cubic units". $
  (c) $S$ touches $y = 2$ only at the point $(4, 2)$. A vertical strip at $x = 1.5$ stops at $y = sqrt(1.5) approx 1.22$, below the axis, so there is a gap (figure, right). The slices are washers, not discs. Lesson 12 finishes this one.]
]

#check("10.3")[
  + Let $T$ be the region bounded by $y = x^2$, the #box[$x$-axis], and $x = 2$. For each axis, say whether the slices are discs or washers: (a) the #box[$x$-axis], (b) the line $x = 2$, (c) the line $y = 4$, (d) the #box[$y$-axis].
  + Find the volume when the region $T$ of item 1 is revolved about the line $x = 2$.
  + Write, but do not evaluate, an integral for the volume when the region bounded by $y = tan x$, $y = 1$, and the #box[$y$-axis] is revolved about the line $y = 1$.
  + Write, but do not evaluate, an integral for the volume when the region bounded by $y = ln x$, the #box[$x$-axis], and $x = e$ is revolved about the line $x = e$.
  + The region bounded by $y = x^2$ and $y = 9$ is revolved about the line $y = 9$. A student writes $V = pi integral_(-3)^3 (x^2)^2 dif x$. Explain the mistake and find the correct volume.
]

#warnbox[
  - *Using the height instead of the distance.* About $y = 4$, the radius is not $f(x) = x^2$. The value $x^2$ is the distance from the #box[$x$-axis]. The radius is the distance from the axis you spin about: $4 - x^2$.
  - *Wrong order in $R$.* For an axis above the curve, $R = k - f(x)$, not $f(x) - k$. Write (far end) $-$ (near end) so that $R >= 0$.
  - *Mixing $x$ and $y$ for a vertical axis.* About $x = h$ the strips are horizontal: $R$ must be written in $y$, with #box[$y$-limits] and $dif y$.
  - *Using discs when there is a gap.* If the region does not touch the axis along its whole length, each slice has a hole. Use washers (Lessons 11 and 12).
  - *Squaring only part of $R$.* $(2 - sqrt(x))^2 = 4 - 4 sqrt(x) + x$, not $4 - x$.
]

#practice(10)[
  Find the volume of the solid.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt,
    [#set par(justify: false)
    #set enum(start: 1)
    + Region bounded by $y = 2x$, $y = 4$, and the #box[$y$-axis], about $y = 4$.],
    [#set par(justify: false)
    #set enum(start: 4)
    + Region bounded by $y = x$, the #box[$x$-axis], and $x = 4$, about $x = 4$.])
  #grid(columns: (1fr, 1fr), column-gutter: 16pt,
    [#set par(justify: false)
    #set enum(start: 2)
    + Region bounded by $y = x^2 + 1$, $y = 1$, and $x = 2$, about $y = 1$.],
    [#set par(justify: false)
    #set enum(start: 5)
    + Region bounded by $x = y^2$ and $x = 1$, about $x = 1$.])
  #grid(columns: (1fr, 1fr), column-gutter: 16pt,
    [#set par(justify: false)
    #set enum(start: 3)
    + Region bounded by $y = sqrt(x) + 1$, $y = 1$, and $x = 4$, about $y = 1$.],
    [#set par(justify: false)
    #set enum(start: 6)
    + Region bounded by $y = sqrt(x)$, $y = 1$, and the #box[$y$-axis], about $y = 1$.])
  #set enum(start: 7)
  + The region bounded by $y = e^x$, $y = e$, and the #box[$y$-axis] is revolved about the line $y = e$. Find the volume.
  + The region bounded by $y = display(1/x)$, $y = 1$, and $x = 3$ is revolved about the line $y = 1$. Find the volume.
  + The region bounded by $y = x^3$, the #box[$x$-axis], and $x = 2$ is revolved about the line $x = 2$. Write the integral in $y$ and find the volume.
  + Let $W$ be the region bounded by $y = x^2$, the #box[$y$-axis], and $y = 1$. \
    (a) Find the volume when $W$ is revolved about the #box[$y$-axis]. \
    (b) Find the volume when $W$ is revolved about the line $y = 1$. \
    (c) Explain why the disc method does not work when $W$ is revolved about the #box[$x$-axis].
  + #calc The region bounded by $y = 1$, $y = cos x$, and $x = display(pi/2)$ is revolved about the line $y = 1$. Write the integral and find the volume.
  + The region bounded by $y = x^2$, the #box[$x$-axis], and $x = 1$ is revolved about the line $x = 1$. A student writes $V = pi integral_0^1 (1 - x^2)^2 dif x$. Explain the mistake and give the correct volume.
  + #block(breakable: false)[*AP style.* The region bounded by $y = e^x$, $y = 1$, and $x = 2$ is revolved about the line $y = 1$. Which integral gives the volume of the solid?
    #choices2([$pi integral_0^2 (e^(2x) - 1) dif x$], [$pi integral_0^2 (e^x - 1)^2 dif x$], [$pi integral_0^2 e^(2x) dif x$], [$pi integral_0^2 (e^x - 1) dif x$])]
  + *AP style.* Let $S$ be the region in the first quadrant bounded by the graph of $y = x^3$, the line $y = 8$, and the #box[$y$-axis]. \
    (a) Find the area of $S$. \
    (b) Write an integral expression for the volume of the solid made when $S$ is revolved about the line $y = 8$. Find the volume. \
    (c) Can the volume of the solid made when $S$ is revolved about the line $x = 2$ be found with discs? Explain.
]
