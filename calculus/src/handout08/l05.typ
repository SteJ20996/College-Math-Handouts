#import "tpl.typ": *

#lesson(5, [Finding the Area Between Curves Expressed as Functions of $y$], [Goal: find the area of a region by cutting it into horizontal rectangles and integrating (right $-$ left) with respect to $y$.], newpage: false)

== Horizontal rectangles

In Lesson 4 every rectangle stood up: its width was $dif x$ and its height was top $-$ bottom. Some regions are easier to cut the other way, into thin rectangles that lie on their side. This happens when the region is bounded on the left and on the right by curves of the form $x = g(y)$, such as the sideways parabola $x = 4 - y^2$.

#v(-8pt)
#grid(columns: (1fr, 31%), column-gutter: 14pt, align: horizon, [
#set par(justify: false)
Take a thin *horizontal rectangle* at height $y$. Its *thickness* is a tiny change in $y$, written $dif y$. Its *length* is the distance from the left curve to the right curve:
$ "length" = "right" - "left" = x_"right" - x_"left". $
So its area is (right $-$ left)$dif y$. Adding the areas of all these rectangles from the lowest $y$-value $c$ to the highest $y$-value $d$ gives an integral with respect to $y$.

Everything from Lesson 4 carries over. Only the roles change: "top" becomes "right", "bottom" becomes "left", and the limits are now *$y$-values*.
], fig("p05_sideways", width: 100%, caption: [A horizontal rectangle in the region between $x = 4 - y^2$ and the $y$-axis.]))

#defbox(title: "Area between two curves (horizontal rectangles)")[
  If $f$ and $g$ are continuous and $f(y) >= g(y)$ for all $y$ in $[c, d]$, then the area of the region between $x = f(y)$ (on the right) and $x = g(y)$ (on the left) from $y = c$ to $y = d$ is
  $ A = integral_c^d ("right" - "left") dif y = integral_c^d (f(y) - g(y)) dif y. $
]

#keybox(title: [Steps for an area with respect to $y$])[
  + *Sketch* the region and draw one horizontal rectangle.
  + *Write each curve as* $x = $ (an expression in $y$).
  + *Find the intersection points* by solving $f(y) = g(y)$. Their $y$-values are the limits $c$ and $d$.
  + *Decide which curve is on the right* by testing one $y$-value between the limits. The right curve has the larger $x$-value.
  + *Set up and evaluate* $integral_c^d ("right" - "left") dif y$. Give the answer in square units.
]

#example("5.1", [A sideways parabola and the $y$-axis])[
  Find the area of the region between $x = 4 - y^2$ and the $y$-axis. (See the figure above.)

  #sol[ The $y$-axis is the line $x = 0$. *Intersections:* $4 - y^2 = 0$ gives $y = -2$ or $y = 2$. The points are $(0, -2)$ and $(0, 2)$.
  \
  *Right curve:* test $y = 0$: $x = 4 - 0 = 4$ on the parabola and $x = 0$ on the axis. The parabola is on the right.
  $ A = integral_(-2)^2 ((4 - y^2) - 0) dif y = [4y - y^3/3]_(-2)^2 = (8 - 8/3) - (-8 + 8/3) = 32/3. $
  The area is $display(32/3) approx 10.667$~#box[square units].]
]

#example("5.2", [The parabola $x = y^2$ and the line $x = y + 2$, two ways])[
  #grid(columns: (1fr, 35%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  Find the area of the region between $x = y^2$ and $x = y + 2$.

  #sol[ *With $dif y$.* *Intersections:* $y^2 = y + 2$ gives $y^2 - y - 2 = 0$, so $(y - 2)(y + 1) = 0$ and $y = -1$ or $y = 2$. The points are $(1, -1)$ and $(4, 2)$.
  \
  *Right curve:* test $y = 0$: the line gives $x = 2$ and the parabola gives $x = 0$. The line is on the right.]
  ], fig("p05_parline", width: 100%, caption: [With $dif y$: every rectangle runs from $x = y^2$ to $x = y + 2$.]))
  $ A = integral_(-1)^2 ((y + 2) - y^2) dif y = [y^2/2 + 2y - y^3/3]_(-1)^2 = (2 + 4 - 8/3) - (1/2 - 2 + 1/3) = 10/3 + 7/6 = 9/2. $
  The area is $display(9/2)$~#box[square units], with *one* integral.
  #grid(columns: (1fr, 35%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  *With $dif x$.* Now write each curve as $y = $ (an expression in $x$). The parabola $x = y^2$ has two halves: $y = sqrt(x)$ on top and $y = -sqrt(x)$ below. The line is $y = x - 2$. A vertical rectangle has its *bottom* on $y = -sqrt(x)$ when $0 <= x <= 1$, but on the line $y = x - 2$ when $1 <= x <= 4$. The bottom changes formula at $x = 1$, so we need two integrals.
  ], fig("p05_parline_dx", width: 100%, caption: [With $dif x$: the bottom changes at $x = 1$, so there are two pieces.]))
  $ A = integral_0^1 (sqrt(x) - (-sqrt(x))) dif x + integral_1^4 (sqrt(x) - (x - 2)) dif x. $
  The first integral is $integral_0^1 2x^(1/2) dif x = [display(4/3) x^(3/2)]_0^1 = display(4/3)$. The second is
  $ [2/3 x^(3/2) - x^2/2 + 2x]_1^4 = (16/3 - 8 + 8) - (2/3 - 1/2 + 2) = 16/3 - 13/6 = 19/6. $
  Total: $display(4/3 + 19/6 = 27/6 = 9/2)$. Same answer, but more work. For this region, $dif y$ is the better choice.
]

#check("5.1")[
  Sketch the region, find the intersection points, and find the area using horizontal rectangles.
  + The region between $x = 9 - y^2$ and the $y$-axis.
  + The region between $x = y^2$ and the line $x = 4$.
  + The region between $x = y^2$ and $x = y$.
  + The region between $x = y^2$ and $x = 6 - y$.
]

== Writing curves as $x = g(y)$

To use $dif y$, each boundary must be written as $x = $ (an expression in $y$). Solve the equation for $x$:

#grid(columns: (auto, 1fr), column-gutter: 18pt, align: horizon,
  table(
    columns: 3, align: center + horizon, inset: (x: 9pt, y: 6pt), stroke: 0.5pt + rgb("#9aa7b4"),
    fill: (x, y) => if y == 0 { accent-light } else { none },
    [Curve as given], [Solve for $x$], [Note],
    [$y = sqrt(x)$], [$x = y^2$], [only $y >= 0$],
    [$y = x - 2$], [$x = y + 2$], [],
    [$y = 2x$], [$x = display(y/2)$], [],
    [$y = x^3$], [$x = root(3, y)$], [],
    [$y = ln x$], [$x = e^y$], [],
  ),
  [#set par(justify: false)
  A horizontal line such as $y = 2$ is not a left or right boundary. It tells you where the region starts or stops, so it gives a *limit* of the integral. A vertical line such as $x = 0$ (the $y$-axis) can be a left or right boundary.],
)

#example("5.3", [The curve $y = ln x$])[
  #grid(columns: (1fr, 36%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  Find the area of the region bounded by $y = ln x$, the $x$-axis, the $y$-axis, and the line $y = 2$.

  #sol[ Write $y = ln x$ as $x = e^y$. The region runs from $y = 0$ (the $x$-axis) up to $y = 2$. Each horizontal rectangle starts at the $y$-axis ($x = 0$) and ends at the curve $x = e^y$.
  \
  *Right curve:* $e^y > 0$, so $x = e^y$ is on the right.]
  ], fig("p05_ln", width: 100%, caption: [Horizontal rectangles from $x = 0$ to $x = e^y$, for $0 <= y <= 2$.]))
  $ A = integral_0^2 (e^y - 0) dif y = [e^y]_0^2 = e^2 - 1 approx 6.389. $
  The area is $e^2 - 1$~#box[square units]. With $dif x$ you would need two pieces, and the second would ask for an antiderivative of $ln x$, which this course does not teach. Horizontal rectangles avoid it.
]

#example("5.4", [A region to the left of the $y$-axis])[
  #grid(columns: (1fr, 33%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  Find the area of the region between $x = y^2 - 2y$ and the $y$-axis.

  #sol[ *Intersections:* $y^2 - 2y = 0$ gives $y(y - 2) = 0$, so $y = 0$ or $y = 2$.
  \
  *Right curve:* test $y = 1$: the curve gives $x = 1 - 2 = -1$ and the axis gives $x = 0$. Since $0 > -1$, the $y$-axis is on the right. The region lies to the *left* of the $y$-axis.]
  ], fig("p05_leftaxis", width: 100%, caption: [The right side is $x = 0$; the left side is $x = y^2 - 2y$.]))
  $ A = integral_0^2 (0 - (y^2 - 2y)) dif y = integral_0^2 (2y - y^2) dif y = [y^2 - y^3/3]_0^2 = 4 - 8/3 = 4/3. $
  The area is $display(4/3)$~#box[square units]. Right $-$ left is positive even though every $x$-value in the region is negative.
]

#check("5.2")[
  + Write each curve as $x = $ (an expression in $y$): (a) $y = 3x - 6$ #h(0.6em) (b) $y = sqrt(x - 1)$ #h(0.6em) (c) $y = e^x$ #h(0.6em) (d) $y = x^3$
  + Use horizontal rectangles to find the area of the region bounded by $y = sqrt(x)$, the $y$-axis, and the line $y = 2$.
  + Find the area of the region between $x = y^2 - 4y$ and the $y$-axis.
  + Find the area of the region bounded by $y = ln x$, the $y$-axis, the $x$-axis, and the line $y = 1$.
  + Find the area of the region in the first quadrant between $x = y^3$ and $x = 4y$.
]

== Choosing $dif x$ or $dif y$

Both methods give the same area. Choose the one that is less work:

#keybox(title: [How to choose])[
  - Look at the *top and bottom* of the region. If each is one formula, $dif x$ needs one integral.
  - Look at the *left and right* sides. If each is one formula, $dif y$ needs one integral.
  - Choose the variable that gives *fewer pieces* and *easier functions* to integrate. If the curves are given as $x = g(y)$, $dif y$ is usually best.
]

#example("5.5", [The same region both ways])[
  Find the area of the region bounded by $y = x^3$, the line $y = 8$, and the $y$-axis. Use $dif x$, then check with $dif y$.

  #sol[ The curve meets $y = 8$ where $x^3 = 8$, so at $(2, 8)$.]
  \
  *With $dif x$:* $x$ runs from $0$ to $2$. The top is $y = 8$ and the bottom is $y = x^3$:
  $ A = integral_0^2 (8 - x^3) dif x = [8x - x^4/4]_0^2 = 16 - 4 = 12. $
  *With $dif y$:* write $y = x^3$ as $x = root(3, y) = y^(1/3)$. Now $y$ runs from $0$ to $8$. The right side is the curve and the left side is the $y$-axis:
  $ A = integral_0^8 (y^(1/3) - 0) dif y = [3/4 y^(4/3)]_0^8 = 3/4 dot 16 = 12. $
  #grid(columns: (1fr, 1fr), column-gutter: 14pt, align: horizon,
    fig("p05_cubex", width: 56%, caption: [Vertical rectangles.]),
    fig("p05_cubey", width: 56%, caption: [Horizontal rectangles.]))
  Both ways give $12$~#box[square units]. Here each method needs one integral, so either is fine.
]

#check("5.3")[
  + Find the area of the region bounded by $y = sqrt(x)$, the $x$-axis, and the line $y = x - 2$. Use $dif y$. How many integrals would $dif x$ need?
  + Find the area of the region between $y = x^2$ and $y = 2x$ with $dif x$. Then check your answer with $dif y$.
  + Find the area of the region bounded by $y = display(1/x)$, the $y$-axis, and the lines $y = 1$ and $y = 3$.
  + Decide whether $dif x$ or $dif y$ gives one integral, and write that integral. Then evaluate it. \
    (a) The region between $y = x^2$ and $y = x + 2$. #h(0.8em) (b) The region between $x = y^2$ and $x = 3 - 2y$.
]

#warnbox[
  - *Using $x$-values as the limits.* With $dif y$, the limits are $y$-values. In Example 5.2 the limits are $-1$ and $2$, not $1$ and $4$.
  - *Left minus right.* The length of a horizontal rectangle is right $-$ left, the larger $x$ minus the smaller $x$. Test a $y$-value to see which curve is on the right.
  - *Forgetting to rewrite the curves.* With $dif y$, every boundary must be $x = g(y)$. The integrand $sqrt(x) - (x - 2)$ cannot be integrated with respect to $y$.
  - *Missing the bottom half.* $x = y^2$ is a whole sideways parabola. As functions of $x$ it is two curves, $y = sqrt(x)$ and $y = -sqrt(x)$.
]

#practice(5)[
  + Write each curve as $x = $ (an expression in $y$): (a) $y = 4x + 8$ #h(0.5em) (b) $y = x^2$, $x >= 0$ #h(0.5em) (c) $y = e^(2x)$ #h(0.5em) (d) $y = sqrt(x + 3)$
  #block(breakable: false)[In Problems 2 to 8, sketch the region and find its area with respect to $y$. Give exact answers.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
  #set enum(start: 2)
  + $x = 1 - y^2$ and the $y$-axis
  + $x = 2y^2$ and $x = 8$
  + $x = y^2$ and $x = 2y$
  + $x = y^2 - 4$ and $x = y - 2$
  ],
  [
  #set enum(start: 6)
  + $x = e^y$, $x = 0$, $y = 0$, and $y = ln 3$
  + $x = y^3$ and $x = y$, in the first quadrant
  + $x = cos y$ and the $y$-axis, for $display(-pi/2) <= y <= display(pi/2)$
  ])]
  #set enum(start: 9)
  + Find the area of the region between $y = x^2$ and $y = 4$ in two ways: with $dif x$ and with $dif y$.
  + Find the area of the region between $x = 3 - y^2$ and $x = y^2 + 1$.
  + Let $R$ be the region bounded by $y = ln x$, the $x$-axis, and the line $x = e$. (a) Write an integral with $dif x$ for its area. (b) Write an integral with $dif y$ for its area. (c) Evaluate the one you can.
  + The region between $x = y^2$ and the line $x = b$ has area $36$. Find $b$.
  + *Find the error.* A student writes the area of the region between $x = y^2$ and $x = y + 2$ as $integral_1^4 ((y + 2) - y^2) dif y$. What is wrong? Give the correct integral and its value.
  + *AP style.* #calc Let $R$ be the region between the curves $x = 4 - y^2$ and $x = e^y$. (a) Find the $y$-values where the curves meet. (b) Write an integral expression for the area of $R$. (c) Find the area of $R$.
]
