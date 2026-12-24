#import "tpl.typ": *

#lesson(6, [Finding the Area Between Curves That Intersect at More Than Two Points], [Goal: find the area of a region whose top and bottom curves switch places, by splitting it into pieces at the intersection points.], newpage: false)

== When the top and bottom switch

In Lessons 4 and 5 one curve stayed on top (or on the right) over the whole interval. But two curves can cross *inside* the interval. At each crossing point the curves change places: the curve that was on top goes to the bottom. Then no single formula "top $-$ bottom" works for the whole region.

The fix is to cut the region at every intersection point. On each piece one curve stays on top, so you can use Lesson 4 on that piece. Then add the areas of the pieces. In one formula, the height of a rectangle is always the *distance* between the curves, $abs(f(x) - g(x))$, so
$ A = integral_a^b abs(f(x) - g(x)) dif x = "sum of" integral ("top" - "bottom") dif x "over the pieces". $

#keybox(title: "Steps when the curves cross")[
  + *Find all intersection points* in the interval by solving $f(x) = g(x)$. They cut $[a, b]$ into pieces.
  + *On each piece, test one $x$-value* to see which curve is on top.
  + *Integrate (top $-$ bottom) on each piece.* Every piece gives a positive number.
  + *Add* the pieces to get the total area.
]

#example("6.1", [The curves $y = x^3$ and $y = x$])[
  Find the area of the region between $y = x^3$ and $y = x$.

  #sol[ *Intersections:* $x^3 = x$ gives $x^3 - x = 0$, so $x(x - 1)(x + 1) = 0$ and $x = -1$, $0$, or $1$. There are three points: $(-1, -1)$, $(0, 0)$, and $(1, 1)$. They make two pieces.]
  #grid(columns: (1fr, 34%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  #[*On $[-1, 0]$:* test $x = display(-1/2)$: $x^3 = display(-1/8)$ and $x = display(-1/2)$. Since $display(-1/8 > -1/2)$, the cubic is on top.
  \
  *On $[0, 1]$:* test $x = display(1/2)$: $x^3 = display(1/8)$ and $x = display(1/2)$. The line is on top.]
  ], fig("p06_cubicline", width: 100%, caption: [The curves cross at $x = 0$, so the top changes there.]))
  $ A = integral_(-1)^0 (x^3 - x) dif x + integral_0^1 (x - x^3) dif x = [x^4/4 - x^2/2]_(-1)^0 + [x^2/2 - x^4/4]_0^1 = 1/4 + 1/4 = 1/2. $
  The area is $display(1/2)$~#box[square units]. *Warning:* one integral over the whole interval gives $integral_(-1)^1 (x - x^3) dif x = 0$. The two pieces cancel. That $0$ is a *net* (signed) area, not the area of the region.
]

#example("6.2", [A cubic and the $x$-axis])[
  #grid(columns: (1fr, 34%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  Find the area of the region between $y = x^3 - x^2 - 2x$ and the $x$-axis.

  #sol[ *Intersections:* $x^3 - x^2 - 2x = x(x^2 - x - 2) = x(x - 2)(x + 1) = 0$, so $x = -1$, $0$, or $2$.
  \
  *On $[-1, 0]$:* at $x = display(-1/2)$ the curve is $display(-1/8 - 1/4 + 1 = 5/8) > 0$. The curve is on top.
  \
  *On $[0, 2]$:* at $x = 1$ the curve is $1 - 1 - 2 = -2 < 0$. The $x$-axis ($y = 0$) is on top.]
  ], fig("p06_cubicaxis", width: 100%, caption: [One piece above the $x$-axis and one below it.]))
  Let $F(x) = display(x^4/4 - x^3/3 - x^2)$ be an antiderivative of the cubic. Then
  $ A_1 = integral_(-1)^0 (x^3 - x^2 - 2x) dif x = F(0) - F(-1) = 0 - (1/4 + 1/3 - 1) = 5/12, $
  $ A_2 = integral_0^2 (0 - (x^3 - x^2 - 2x)) dif x = -(F(2) - F(0)) = -(4 - 8/3 - 4) = 8/3. $
  $ A = A_1 + A_2 = 5/12 + 8/3 = 5/12 + 32/12 = 37/12. $
  The total area is $display(37/12)$~#box[square units]. Compare: one integral over $[-1, 2]$ gives $display(5/12 - 8/3 = -9/4)$, a net area, which is not the answer.
]

#example("6.3", [The curves $y = sin x$ and $y = cos x$ on $[0, pi]$])[
  #grid(columns: (1fr, 36%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  Find the area of the region between $y = sin x$ and $y = cos x$ from $x = 0$ to $x = pi$.

  #sol[ *Intersections:* $sin x = cos x$ means $tan x = 1$. In $[0, pi]$ this happens only at $x = display(pi/4)$.
  \
  *On $[0, display(pi/4)]$:* at $x = 0$, $cos 0 = 1 > sin 0 = 0$. Cosine is on top.
  \
  *On $[display(pi/4), pi]$:* at $x = display(pi/2)$, $sin = 1 > cos = 0$. Sine is on top.]
  ], fig("p06_sincos", width: 100%, caption: [Cosine is on top until $x = display(pi/4)$; then sine is on top.]))
  $ A_1 = integral_0^(pi/4) (cos x - sin x) dif x = [sin x + cos x]_0^(pi/4) = sqrt(2)/2 + sqrt(2)/2 - 1 = sqrt(2) - 1, $
  $ A_2 = integral_(pi/4)^pi (sin x - cos x) dif x = [-cos x - sin x]_(pi/4)^pi = (1 - 0) - (-sqrt(2)/2 - sqrt(2)/2) = 1 + sqrt(2). $
  The total area is $(sqrt(2) - 1) + (1 + sqrt(2)) = 2 sqrt(2) approx 2.828$~#box[square units].
]

#check("6.1")[
  Find all intersection points, then find the area of the region. Give exact answers.
  + The region between $y = x^3$ and $y = 4x$.
  + The region between $y = x^2 - 1$ and the $x$-axis from $x = 0$ to $x = 2$.
  + The region between $y = x^3 - 3x^2 + 2x$ and the $x$-axis.
  + The region between $y = x^2$ and $y = x$ from $x = 0$ to $x = 2$.
  + The region between $y = sin x$ and $y = cos x$ from $x = 0$ to $x = 2 pi$.
]

== Regions bounded by three curves

Sometimes a region has three boundary curves. Then the top (or the bottom) can be one curve on part of the region and another curve on the rest. Cut the region where the boundary changes formula. Or cut it the other way: horizontal rectangles (Lesson 5) may need only one piece.

#example("6.4", [The curves $y = sqrt(x)$, $y = 2 - x$, and $y = 0$])[
  Find the area of the region bounded by $y = sqrt(x)$, $y = 2 - x$, and the $x$-axis.

  #sol[ *Corners of the region.* $y = sqrt(x)$ meets the $x$-axis at $(0, 0)$, and $y = 2 - x$ meets it at $(2, 0)$. The two curves meet where $sqrt(x) = 2 - x$. Square both sides: $x = 4 - 4x + x^2$, so $x^2 - 5x + 4 = 0$ and $x = 1$ or $x = 4$. Check in the original equation: $x = 1$ gives $1 = 1$, but $x = 4$ gives $2 = -2$, which is false. Squaring added a false root, so the only point is $(1, 1)$.
  #fig("p06_three", width: 66%, caption: [(a) The top changes from $y = sqrt(x)$ to $y = 2 - x$ at $x = 1$. (b) Every horizontal rectangle runs from $x = y^2$ to $x = 2 - y$.])
  *With $dif x$ (two pieces).* The bottom is always $y = 0$. The top is $y = sqrt(x)$ for $0 <= x <= 1$ and $y = 2 - x$ for $1 <= x <= 2$:
  $ A = integral_0^1 sqrt(x) dif x + integral_1^2 (2 - x) dif x = [2/3 x^(3/2)]_0^1 + [2x - x^2/2]_1^2 = 2/3 + 1/2 = 7/6. $
  *With $dif y$ (one piece).* Write the curves as $x = y^2$ (left) and $x = 2 - y$ (right). The region runs from $y = 0$ to $y = 1$:
  $ A = integral_0^1 ((2 - y) - y^2) dif y = [2y - y^2/2 - y^3/3]_0^1 = 2 - 1/2 - 1/3 = 7/6. $
  Both ways the area is $display(7/6)$~#box[square units].]
]

#check("6.2")[
  Sketch each region and find its area. Use whichever variable needs fewer integrals.
  + The region in the first quadrant bounded by $y = x^2$, $y = 2 - x$, and the $x$-axis.
  + The region in the first quadrant bounded by $y = x$, $y = display(x/4)$, and $y = display(1/x)$.
  + The region bounded by $y = 3x$, $y = 4 - x^2$, and the $x$-axis, in the first quadrant.
  + The region bounded by $y = sqrt(x)$, $y = 6 - x$, and the $x$-axis.
]

== Net area versus total area, and the calculator

Remember from Handout 6: $integral_a^b (f(x) - g(x)) dif x$ is a *net* area. Pieces where $f$ is below $g$ count as negative, so pieces can cancel. The area of a region is never negative and never cancels. That is why we split, or integrate the absolute value.

With a calculator you do not have to split by hand. Find the intersection points, store them with all their digits, and integrate the absolute value: the calculator computes $integral_a^b abs(f(x) - g(x)) dif x$ directly. On the AP exam, writing the integral of the absolute value (or the sum of the pieces) earns the set-up point.

#example("6.5", [#calc Area with an absolute value])[
  Find the total area of the regions between $y = x^3 - 3x$ and $y = 2 sin x$.

  #sol[ *Intersections:* solve $x^3 - 3x = 2 sin x$ with the calculator. The solutions are $x = 0$ and $x = plus.minus A$, where $A approx 1.981$. Store $A$.]
  #grid(columns: (1fr, 36%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  #[*Area:* the curves switch at $x = 0$, so use the absolute value:
  $ "Area" = integral_(-A)^A abs((x^3 - 3x) - 2 sin x) dif x approx 9.668. $
  The total area is about $9.668$~#box[square units].]
  ], fig("p06_calc", width: 100%, caption: [Two regions; the curves switch at $x = 0$.]))
  *A trap.* Without the absolute value, $integral_(-A)^A ((x^3 - 3x) - 2 sin x) dif x = 0$. The two regions have the same area, and one counts as negative, so they cancel.
]

#example("6.6", [#calc AP style: two regions $R$ and $S$])[
  The graphs of $y = 2^x$ and $y = x^2$ meet at three points. Let $R$ be the region between them on the left, and $S$ the region between them on the right (see the figure).
  (a) Find the three intersection points.
  (b) Find the area of $R$.
  (c) Find the area of $S$, and the total area of $R$ and $S$.
  #grid(columns: (1fr, 32%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  #sol[ (a) Check: $2^2 = 4 = 2^2$ and $2^4 = 16 = 4^2$. So the curves meet at $x = 2$ and $x = 4$. The calculator gives the third point: $x = a approx -0.767$. Store $a$. The points are about $(-0.767, 0.588)$, $(2, 4)$, and $(4, 16)$.
  \
  (b) On $[a, 2]$ test $x = 0$: $2^0 = 1 > 0^2 = 0$, so $y = 2^x$ is on top.]
  ], fig("p06_RS", width: 100%, caption: [$R$: $2^x$ on top for $a <= x <= 2$. $S$: $x^2$ on top for $2 <= x <= 4$.]))
  $ "Area of" R = integral_a^2 (2^x - x^2) dif x approx 2.106. $
  (c) On $[2, 4]$ test $x = 3$: $3^2 = 9 > 2^3 = 8$, so $y = x^2$ is on top.
  $ "Area of" S = integral_2^4 (x^2 - 2^x) dif x approx 1.354. $
  The total area is about $2.106 + 1.354 = 3.460$~#box[square units]. (Each region needs its own top $-$ bottom.)
]

#check("6.3")[
  + Find $integral_0^(2 pi) sin x dif x$. Then find the area of the region between $y = sin x$ and the $x$-axis from $x = 0$ to $x = 2 pi$. Why are the two answers different?
  + A student says the area of the region between $y = x^2$ and $y = x$ from $x = 0$ to $x = 2$ is $integral_0^2 (x^2 - x) dif x = display(2/3)$. What went wrong? (Compare Check 6.1, Problem 4.)
  + #calc Find the total area of the regions between $y = x^3 - x$ and $y = sin x$.
  + #calc Find the total area of the regions between $y = 3 sin x$ and $y = x^2 - x$ from $x = 0$ to $x = pi$.
]

#warnbox[
  - *One integral of $f - g$ over the whole interval.* If the curves cross inside the interval, the pieces cancel and you get a net area, which can even be $0$. Split at every crossing.
  - *Taking the absolute value too late.* $abs(integral_a^b (f - g) dif x)$ is not the area. The absolute value goes *inside*: $integral_a^b abs(f - g) dif x$.
  - *Missing a crossing point.* Solve $f(x) = g(x)$ completely. A cubic can give three points.
  - *Assuming the curves always switch.* Two curves can meet at a point where they only touch and do not cross. Then the same curve stays on top. Test each piece.
  - *Keeping a false root.* Squaring both sides (as in Example 6.4) can add a root that does not solve the original equation. Check each one.
]

#practice(6)[
  #block(breakable: false)[In Problems 1 to 8, find the intersection points and the area of the region. Give exact answers.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
  + $y = x^3$ and $y = 9x$
  + $y = x^2 - 4$ and the $x$-axis, for $0 <= x <= 3$
  + $y = x^3 - 6x^2 + 8x$ and the $x$-axis
  + $y = x^2$ and $y = x^4$
  ],
  [
  #set enum(start: 5)
  + $y = sin x$ and $y = cos x$, for $0 <= x <= display(pi/2)$
  + $y = sin x$ and the $x$-axis, for $display(-pi/2) <= x <= pi$
  + $y = e^x - 1$ and the $x$-axis, for $-1 <= x <= 1$
  + $y = x^3 - 2x^2$ and $y = 3x$
  ])]
  #set enum(start: 9)
  + Find the area of the region bounded by $y = sqrt(x)$, $y = 3 - 2x$, and the $x$-axis in two ways: with $dif x$ (two integrals) and with $dif y$ (one integral).
  + Find the area of the region in the first quadrant bounded by $y = 4x$, $y = display(x/4)$, and $y = display(1/x)$.
  + Find $integral_0^3 (x^2 - 2x) dif x$ and the area of the region between $y = x^2 - 2x$ and the $x$-axis from $x = 0$ to $x = 3$. Explain the difference.
  + For $k > 0$, the region between $y = x^3$ and $y = k^2 x$ has area $8$. Find $k$.
  + #calc Find the total area of the regions between $y = x^3 - 3x + 1$ and $y = x^2 - 1$.
  + *AP style.* #calc Let $f(x) = x^3 - 3x$ and $g(x) = cos x - 1$. The graphs meet at three points. Let $R$ be the region between them on the left and $S$ the region between them on the right. (a) Find the three $x$-values where the graphs meet. (b) Find the area of $R$ and the area of $S$. (c) Does the integral of $f(x) - g(x)$ from the leftmost to the rightmost point give the total area? Explain.
]
