#import "tpl.typ": *

#lesson(7, [Volumes with Cross Sections: Squares and Rectangles], [Goal: find the volume of a solid by cutting it into thin slices, finding the area of one slice, and adding the slices with an integral.], newpage: false)

== Slicing a solid

Think of a loaf of bread. Cut it into many thin slices. Each slice is almost flat: it has a face with some area $A$ and a small thickness $Delta x$. So one slice has volume about $A dot Delta x$, and the whole loaf has volume about the sum of all the $A dot Delta x$. Thinner slices give a better estimate. This is the whole idea of the next two lessons.

#defbox(title: "Base and cross section")[
  #set par(justify: false)
  In these problems a solid is built on a flat region called the *base*. The base lies flat in the #box[$x y$-plane], like a floor.
  \
  A *cross section* is the flat shape you get when you cut the solid with a plane. "Cross sections *perpendicular to the #box[$x$-axis]*" means the cuts are made straight across the #box[$x$-axis], at one value of $x$ at a time. Each cut meets the base in a segment, and the cross section stands up on that segment.
]

Let $A(x)$ be the area of the cross section at $x$. Cut the solid into thin slabs of thickness $Delta x$. The slab at $x_i$ has volume about $A(x_i) Delta x$, so
$ V approx sum A(x_i) Delta x. $
This is a Riemann sum (Handout 6). As the slabs get thinner, the sum becomes an integral.

#keybox(title: "Volume by cross sections")[
  #set par(justify: false)
  If the cross section at $x$ has area $A(x)$ for $a <= x <= b$, then
  $ V = integral_a^b A(x) dif x. $
  *Steps.* (1) Sketch the base. Draw one segment across it, perpendicular to the given axis. (2) Find the length $s$ of that segment. (3) Write the area of the cross section in terms of $s$; for a *square*, $A = s^2$. (4) Find the limits. (5) Integrate.
]

The segment across the base is the *side* $s$ of the cross section. It is like the representative rectangle of Lesson 4: for cuts perpendicular to the #box[$x$-axis], the segment is vertical and $s = "top" - "bottom"$.

#grid(columns: (1fr, 1fr), column-gutter: 12pt, align: horizon,
  fig("p07_sqrt_base", width: 88%, caption: [The base, seen from above. The segment at $x$ has length $s = sqrt(x)$.]),
  fig("p07_sqrt_solid", width: 100%, caption: [The solid. Each cross section is a square that stands on a segment.]),
)

#example("7.1", [Squares on the region under $y = sqrt(x)$])[
  The base of a solid is the region bounded by $y = sqrt(x)$, the #box[$x$-axis], and $x = 4$. Cross sections perpendicular to the #box[$x$-axis] are squares. Find the volume of the solid.

  #sol[ *Side.* At $x$, the segment goes from the #box[$x$-axis] ($y = 0$) up to the curve ($y = sqrt(x)$). So $s = sqrt(x) - 0 = sqrt(x)$.
  \
  *Area.* $A(x) = s^2 = (sqrt(x))^2 = x$.
  \
  *Limits.* The base runs from $x = 0$ to $x = 4$.
  $ V = integral_0^4 x dif x = [x^2/2]_0^4 = 8 "cubic units". $]
]

A good way to trust a new formula is to test it on a solid whose volume you already know.

#example("7.2", [A check with a pyramid])[
  #grid(columns: (1fr, 40%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  The base of a solid is the triangle bounded by $y = display(x/2)$, $y = -display(x/2)$, and $x = 6$. Cross sections perpendicular to the #box[$x$-axis] are squares. Find the volume, and compare it with the pyramid formula $V = display(1/3) ("base area")("height")$.

  #sol[ *Side.* $s = display(x/2) - (-display(x/2)) = x$, so $A(x) = x^2$.
  \
  *Volume.* $display(V = integral_0^6 x^2 dif x = [x^3/3]_0^6 = 72)$ cubic units.]
  ], fig("p07_pyramid", width: 100%, caption: [A square pyramid lying on its side.]))
  *Check.* The solid is a pyramid lying on its side. Its square face at $x = 6$ has side $6$, so area $36$, and its tip is at the origin, $6$ units away. The formula gives $display(1/3) dot 36 dot 6 = 72$. The two answers agree.
]

#check("7.1")[
  In each problem the cross sections perpendicular to the #box[$x$-axis] are squares. Find the volume.
  + The base is the region bounded by $y = x$, the #box[$x$-axis], and $x = 3$.
  + The base is the region bounded by $y = 1/x$, the #box[$x$-axis], $x = 1$, and $x = 4$.
  + The base is the region bounded by $y = e^x$, the #box[$x$-axis], $x = 0$, and $x = 1$.
  + The base is the region bounded by $y = 4 - x^2$ and the #box[$x$-axis]. (Expand $(4 - x^2)^2$ first.)
]

== Bases between two curves

When the base lies between two curves, the segment at $x$ goes from the lower curve to the upper curve. Its length is
$ s(x) = "top" - "bottom", $
exactly the height of the representative rectangle in Lesson 4. Find the intersection points for the limits, test a point to see which curve is on top, and square the whole difference.

#example("7.3", [Squares on a disc], breakable: false)[
  The base of a solid is the disc $x^2 + y^2 <= 9$. Cross sections perpendicular to the #box[$x$-axis] are squares. Find the volume.

  #sol[ *Top and bottom.* Solve $x^2 + y^2 = 9$ for $y$: the upper half is $y = sqrt(9 - x^2)$ and the lower half is $y = -sqrt(9 - x^2)$.
  \
  *Side.* $s = sqrt(9 - x^2) - (-sqrt(9 - x^2)) = 2 sqrt(9 - x^2)$. This is the full width of the disc at $x$, not the distance from the axis.
  \
  *Area.* $A(x) = s^2 = 4 (9 - x^2) = 36 - 4 x^2$.
  \
  *Limits.* The disc goes from $x = -3$ to $x = 3$.
  $ V = integral_(-3)^3 (36 - 4 x^2) dif x = [36 x - (4 x^3)/3]_(-3)^3 = (108 - 36) - (-108 + 36) = 144 "cubic units". $]
]

#grid(columns: (1fr, 1fr), column-gutter: 12pt, align: horizon,
  fig("p07_disc_base", width: 76%, caption: [The disc $x^2 + y^2 <= 9$. The segment at $x$ goes from the lower half to the upper half.]),
  fig("p07_disc_solid", width: 74%, caption: [Square cross sections on the disc. The #box[$x$-axis] points to the front right.]),
)

#check("7.2")[
  Cross sections perpendicular to the #box[$x$-axis] are squares. Find the volume.
  + The base is the triangle bounded by the #box[$x$-axis], the #box[$y$-axis], and the line $y = 2 - display(x/2)$.
  + The base is the disc $x^2 + y^2 <= 4$.
  + The base is the region between $y = x^2 - 4$ and the #box[$x$-axis]. (The base lies below the #box[$x$-axis]. Is $s$ still positive?)
  + The base is the region between $y = 2x$ and $y = x^2$.
]

== Cross sections perpendicular to the #box[$y$-axis]

Now the cuts are made straight across the #box[$y$-axis], at one value of $y$ at a time. The segment across the base is *horizontal*, so
$ s(y) = "right" - "left", $
and everything is written in $y$: write each curve as $x = g(y)$, use #box[$y$-values] as limits, and integrate with $dif y$.

#grid(columns: (1fr, 32%), column-gutter: 14pt, align: horizon,
  keybox(title: [Cross sections perpendicular to the #box[$y$-axis]])[
    #set par(justify: false)
    $ V = integral_c^d A(y) dif y, $
    where $A(y)$ is the area of the cross section at $y$. For squares, $A(y) = s(y)^2$ with $s(y) = "right curve" - "left curve"$.
  ],
  fig("p07_para_base", width: 100%, caption: [The base of Example 7.4 and the segment at $y$.]),
)

#example("7.4", [Squares on a parabolic region, perpendicular to the #box[$y$-axis]])[
  #grid(columns: (1fr, 36%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  The base of a solid is the region bounded by $y = x^2$ and $y = 4$. Cross sections perpendicular to the #box[$y$-axis] are squares. Find the volume.

  #sol[ *Rewrite in $y$.* $y = x^2$ gives $x = -sqrt(y)$ (left half) and $x = sqrt(y)$ (right half).
  \
  *Side.* $s(y) = sqrt(y) - (-sqrt(y)) = 2 sqrt(y)$, so $A(y) = (2 sqrt(y))^2 = 4 y$.
  \
  *Limits.* The region goes from $y = 0$ (the bottom point) up to $y = 4$.]
  ], fig("p07_para_solid", width: 100%, caption: [Square cross sections perpendicular to the #box[$y$-axis].]))
  $ V = integral_0^4 4 y dif y = [2 y^2]_0^4 = 32 "cubic units". $
]

#tipbox(title: "The direction matters")[
  #set par(justify: false)
  Use the same base, but cut perpendicular to the #box[$x$-axis]. Then $s(x) = 4 - x^2$ and
  $display(V = integral_(-2)^2 (4 - x^2)^2 dif x = 512/15 approx 34.133)$. This is a different solid, so the volume is different. Always read which axis the cross sections are perpendicular to.
]

#check("7.3")[
  Cross sections perpendicular to the #box[$y$-axis] are squares. Find the volume.
  + The base is the region bounded by $x = y^2$ and $x = 1$.
  + The base is the triangle bounded by the #box[$x$-axis], the #box[$y$-axis], and the line $y = 4 - 2x$. (Write the line as $x = g(y)$.)
  + The base is the region bounded by $y = sqrt(x)$, the #box[$x$-axis], and $x = 4$ (the base of Example 7.1).
  + The base is the region bounded by $x = y^2$ and $x = y + 2$ (Example 5.2). The two curves meet at $y = -1$ and $y = 2$.
]

== Rectangles and other heights

A rectangle needs two numbers. Its bottom edge is the segment $s$ on the base, and its *height* $h$ is given in the problem. Then
$ A = s dot h. $
The height can be a multiple of the base ("height twice the base": $h = 2 s$), a fixed number ("height $3$": $h = 3$), or a formula ("height equal to $x$": $h = x$).

#example("7.5", [Rectangles on the region under $y = sqrt(x)$])[
  #grid(columns: (1fr, 38%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  The base is the region of Example 7.1: under $y = sqrt(x)$, above the #box[$x$-axis], from $x = 0$ to $x = 4$. Cross sections perpendicular to the #box[$x$-axis] are rectangles. Find the volume if the height of each rectangle is
  (a) twice its base, #h(0.4em) (b) $5$ units, #h(0.4em) (c) equal to $x$.

  #sol[ In every part $s = sqrt(x)$ and the limits are $0$ and $4$.]
  ], fig("p07_rect_solid", width: 100%, caption: [Rectangles of height $2 s$.]))
  (a) $h = 2 s$, so $A = s dot 2 s = 2 s^2 = 2 x$. Then $display(V = integral_0^4 2 x dif x = [x^2]_0^4 = 16)$ cubic units.
  \
  (b) $h = 5$, so $A = 5 sqrt(x) = 5 x^(1/2)$. Then $display(V = integral_0^4 5 x^(1/2) dif x = [10/3 x^(3/2)]_0^4 = 10/3 dot 8 = 80/3)$ cubic units.
  \
  (c) $h = x$, so $A = x sqrt(x) = x^(3/2)$. Then $display(V = integral_0^4 x^(3/2) dif x = [2/5 x^(5/2)]_0^4 = 2/5 dot 32 = 64/5)$ cubic units.
]

When the intersection points need a calculator, store them with all their digits, as in Lesson 4.

#example("7.6", [#calc Squares on a region between two curves])[
  #grid(columns: (1fr, 38%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  The base of a solid is the region $R$ between $y = cos x$ and $y = x^2$ (Example 4.6). Cross sections perpendicular to the #box[$x$-axis] are squares.
  (a) Write an integral for the volume. #h(0.4em) (b) Find the volume. #h(0.4em) (c) Find the volume if the cross sections are rectangles of height $3$ instead.

  #sol[ The curves meet at $x = -a$ and $x = a$, where $a approx 0.824132$ (store it). At $x = 0$, $cos 0 = 1 > 0 = 0^2$, so $cos x$ is on top.]
  ], fig("p07_calc_base", width: 100%, caption: [The base $R$ and the side $s$.]))
  (a) $s = cos x - x^2$, so
  $ V = integral_(-a)^a (cos x - x^2)^2 dif x. $
  (b) The calculator gives $V approx 0.874$ cubic units.
  \
  (c) $A = 3 s = 3 (cos x - x^2)$, so $display(V = 3 integral_(-a)^a (cos x - x^2) dif x approx 3.284)$ cubic units. (This is $3$ times the area of $R$.)
]

#check("7.4")[
  Cross sections perpendicular to the #box[$x$-axis] are rectangles. Find the volume.
  + The base is the region under $y = x^2$, above the #box[$x$-axis], from $x = 0$ to $x = 2$. The height of each rectangle is $3$.
  + The base is the triangle bounded by the #box[$x$-axis], the #box[$y$-axis], and $y = 2 - x$. The height of each rectangle is twice its base.
  + The base is the disc $x^2 + y^2 <= 1$. The height of each rectangle is half its base.
  + #calc The base is the region between $y = e^(-x^2)$ and $y = x^2$. The cross sections are squares (rectangles with height equal to the base).
]

#warnbox[
  - *Forgetting to square.* For squares, $A = s^2$. The integral of $s$ alone is the area of the base, not a volume.
  - *Using only half the segment.* On the disc $x^2 + y^2 <= 9$, the side is $2 sqrt(9 - x^2)$, from the lower half to the upper half, not $sqrt(9 - x^2)$.
  - *Mixing $x$ and $y$.* For cross sections perpendicular to the #box[$y$-axis], write $s$ in terms of $y$, use #box[$y$-limits], and integrate with $dif y$.
  - *Squaring only part of the side.* With $s = cos x - x^2$, the area is $(cos x - x^2)^2$, not $cos^2 x - x^4$.
  - *Adding $pi$.* Squares and rectangles have no $pi$ in their area. A $pi$ appears only with circles (Lesson 8 and the disc method).
]

#practice(7)[
  + The base of a solid is the rectangle under $y = 3$, above the #box[$x$-axis], from $x = 0$ to $x = 2$. Cross sections perpendicular to the #box[$x$-axis] are squares. Find the volume with an integral, and check it with length $times$ width $times$ height.
  + The base is the region under $y = x^2$, above the #box[$x$-axis], from $x = 0$ to $x = 1$. Cross sections perpendicular to the #box[$x$-axis] are squares. Find the volume.
  + The base is the triangle with vertices $(0, 0)$, $(3, 0)$, and $(0, 3)$. Cross sections perpendicular to the #box[$x$-axis] are squares. Find the volume, and explain why it agrees with $V = display(1/3) ("base area")("height")$.
  + The base is the disc $x^2 + y^2 <= 16$. Cross sections perpendicular to the #box[$x$-axis] are squares. Find the volume.
  + The base is the region under $y = display(1/sqrt(x))$, above the #box[$x$-axis], from $x = 1$ to $x = 4$. Cross sections perpendicular to the #box[$x$-axis] are squares. Find the volume exactly.
  + The base is the region between $y = x$ and $y = x^3$ for $0 <= x <= 1$. Cross sections perpendicular to the #box[$x$-axis] are squares. Find the volume.
  + The base is the region bounded by $x = y^2$ and $x = 4$. Cross sections perpendicular to the #box[$y$-axis] are squares. Find the volume.
  + The base is the region under $y = x^2$, above the #box[$x$-axis], from $x = 0$ to $x = 2$. Cross sections perpendicular to the #box[$x$-axis] are rectangles whose height is half the base. Find the volume.
  + The base is the half disc $x^2 + y^2 <= 4$, $y >= 0$. Cross sections are squares. Find the volume (a) if they are perpendicular to the #box[$x$-axis], (b) if they are perpendicular to the #box[$y$-axis].
  + The base is the triangle bounded by the #box[$x$-axis], the #box[$y$-axis], and $y = 4 - x$. Cross sections perpendicular to the #box[$x$-axis] are rectangles whose height is equal to $x$. Find the volume.
  + The base is the region bounded by $y = e^x$, $y = 1$, and $x = 2$ (Lesson 4). Cross sections perpendicular to the #box[$x$-axis] are squares. Write an integral for the volume, then evaluate it exactly.
  + #block(breakable: false)[*AP style.* The base of a solid is the region between $y = x$ and $y = x^2$. Cross sections perpendicular to the #box[$y$-axis] are squares. Which integral gives the volume?
    #choices2([$display(integral_0^1 (sqrt(y) - y) dif y)$], [$display(integral_0^1 (sqrt(y) - y)^2 dif y)$], [$display(integral_0^1 (sqrt(y) - y^2)^2 dif y)$], [$display(pi integral_0^1 (sqrt(y) - y)^2 dif y)$])]
  + #calc *AP style.* Let $R$ be the region between $y = 2 cos x$ and $y = x^2$. \
    (a) Find the area of $R$. \
    (b) $R$ is the base of a solid whose cross sections perpendicular to the #box[$x$-axis] are squares. Find its volume. \
    (c) $R$ is the base of another solid whose cross sections perpendicular to the #box[$x$-axis] are rectangles of height $4$. Find its volume.
  + The base of a solid is the region under $y = k sqrt(x)$, above the #box[$x$-axis], from $x = 0$ to $x = 4$, where $k > 0$. Cross sections perpendicular to the #box[$x$-axis] are squares. The volume is $32$. Find $k$.
]
