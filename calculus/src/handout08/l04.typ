#import "tpl.typ": *

#lesson(4, [Finding the Area Between Curves Expressed as Functions of $x$], [Goal: find the area of a region between two curves by integrating (top $-$ bottom) with respect to $x$.], newpage: false)

== From area under a curve to area between two curves

In Handout 6, if $f(x) >= 0$ on $[a, b]$, then $integral_a^b f(x) dif x$ is the area of the region under the graph of $f$ and above the $x$-axis. Now suppose a region lies between two curves: $y = f(x)$ on top and $y = g(x)$ on the bottom. Its area is the area under the top curve minus the area under the bottom curve:
$ integral_a^b f(x) dif x - integral_a^b g(x) dif x = integral_a^b (f(x) - g(x)) dif x. $

#grid(columns: (1fr, 34.5%), column-gutter: 14pt, align: horizon, [
#set par(justify: false)
Here is a better way to see this formula. Cut the region into thin vertical strips. Each strip is almost a rectangle. A typical one, at a point $x$, is called the *representative rectangle*. Its width is a tiny change in $x$, written $dif x$, and its height is the distance from the bottom curve up to the top curve, $f(x) - g(x)$. So its area is $(f(x) - g(x)) dif x$. The integral adds the areas of all these rectangles from $x = a$ to $x = b$.
], fig("p04_strip", width: 100%, caption: [A representative rectangle: height $f(x) - g(x)$, width $dif x$.]))

#defbox(title: "Area between two curves (vertical rectangles)")[
  If $f$ and $g$ are continuous and $f(x) >= g(x)$ for all $x$ in $[a, b]$, then the area of the region between $y = f(x)$ and $y = g(x)$ from $x = a$ to $x = b$ is
  $ A = integral_a^b ("top" - "bottom") dif x = integral_a^b (f(x) - g(x)) dif x. $
  The height $f(x) - g(x)$ is never negative when $f$ is on top, so the area is never negative.
]

#keybox(title: "Steps for the area between two curves")[
  + *Sketch* the curves and shade the region. Draw one representative rectangle.
  + *Find the intersection points* by solving $f(x) = g(x)$. These are often the limits $a$ and $b$.
  + *Decide which curve is on top* by testing one $x$-value between the limits.
  + *Set up* $integral_a^b ("top" - "bottom") dif x$.
  + *Evaluate* the integral. Give the answer in square units.
]

#example("4.1", [The line $y = x$ and the parabola $y = x^2$])[
  Find the area of the region between $y = x$ and $y = x^2$.
  #v(-6pt)
  #grid(columns: (1fr, 24.5%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  #sol[ *Intersections:* $x = x^2$ gives $x^2 - x = 0$, so $x(x - 1) = 0$ and $x = 0$ or $x = 1$. The points are $(0, 0)$ and $(1, 1)$.
  \
  *Top:* test $x = display(1/2)$: $y = x$ gives $display(1/2)$ and $y = x^2$ gives $display(1/4)$. So $y = x$ is on top.]
  ], fig("p04_ex1", width: 100%, caption: [The region in Example 4.1.]))
  *Area:*
  $ A = integral_0^1 (x - x^2) dif x = [x^2/2 - x^3/3]_0^1 = 1/2 - 1/3 = 1/6. $
  The area is $display(1/6)$~#box[square units].
]

#example("4.2", [A parabola and a line])[
  #grid(columns: (1fr, 35%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  Find the area of the region between $y = 4 - x^2$ and $y = x + 2$.

  #sol[ *Intersections:* $4 - x^2 = x + 2$ gives $x^2 + x - 2 = 0$, so $(x + 2)(x - 1) = 0$ and $x = -2$ or $x = 1$.
  \
  *Top:* test $x = 0$: $4 - 0 = 4$ and $0 + 2 = 2$. The parabola is on top.
  \
  *Area:* top $-$ bottom $= (4 - x^2) - (x + 2) = 2 - x - x^2$.]
  ], fig("p04_ex2", width: 100%, caption: [The region between $y = 4 - x^2$ and $y = x + 2$.]))
  $ A = integral_(-2)^1 (2 - x - x^2) dif x = [2x - x^2/2 - x^3/3]_(-2)^1 = (2 - 1/2 - 1/3) - (-4 - 2 + 8/3) = 7/6 + 10/3 = 9/2. $
  The area is $display(9/2)$~#box[square units]. Be careful with the brackets: subtract the *whole* bottom function, $-(x + 2) = -x - 2$.
]

#check("4.1")[
  Sketch the region, find the intersection points, and find the area.
  + The region between $y = 2x$ and $y = x^2$.
  + The region between $y = x^2 + 2$ and $y = x$ from $x = 0$ to $x = 2$.
  + The region between $y = 6 - x^2$ and $y = 2$.
  + The region in the first quadrant between $y = x$ and $y = x^3$.
]

== Regions below the $x$-axis, and square root curves

What if part of the region lies below the $x$-axis? Nothing changes. The height of a rectangle is still top $-$ bottom, and that difference is positive even when both $y$-values are negative. For example, if the top is at $y = -1$ and the bottom at $y = -4$, the height is $-1 - (-4) = 3$. So you do *not* need to split the region at the $x$-axis.

#example("4.3", [A region that dips below the $x$-axis])[
  #grid(columns: (1fr, 34%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  Find the area of the region between $y = 2x - 1$ and $y = x^2 - 4$.

  #sol[ *Intersections:* $2x - 1 = x^2 - 4$ gives $x^2 - 2x - 3 = 0$, so $(x - 3)(x + 1) = 0$ and $x = -1$ or $x = 3$. The points are $(-1, -3)$ and $(3, 5)$.
  \
  *Top:* test $x = 0$: the line gives $-1$ and the parabola gives $-4$. The line is on top (both are negative there, but $-1 > -4$).]
  ], fig("p04_ex3", width: 100%, caption: [Part of this region is below the $x$-axis.]))
  $ A = integral_(-1)^3 ((2x - 1) - (x^2 - 4)) dif x = integral_(-1)^3 (-x^2 + 2x + 3) dif x $
  $ = [-x^3/3 + x^2 + 3x]_(-1)^3 = 9 - (-5/3) = 32/3. $
  The area is $display(32/3)$~#box[square units]. One integral does it all.
]

A special case: the region between a curve below the $x$-axis and the $x$-axis itself. Then the top is the $x$-axis, $y = 0$, and the height is $0 - f(x) = -f(x)$.

When one curve is a square root, you usually square both sides to solve $f(x) = g(x)$. Squaring can add false solutions, so check each solution in the original equation.

#example("4.4", [A square root and a line])[
  #grid(columns: (1fr, 37%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  Find the area of the region between $y = sqrt(x)$ and $y = display(x/2)$.

  #sol[ *Intersections:* $sqrt(x) = display(x/2)$. Square both sides: $x = display(x^2/4)$, so $x^2 - 4x = 0$ and $x = 0$ or $x = 4$. Both work in the original equation. The points are $(0, 0)$ and $(4, 2)$.
  \
  *Top:* test $x = 1$: $sqrt(1) = 1$ and $display(1/2)$. The root is on top.]
  ], fig("p04_ex4", width: 100%, caption: [The region between $y = sqrt(x)$ and $y = display(x/2)$.]))
  #block(breakable: false)[Write $sqrt(x) = x^(1/2)$:
  $ A = integral_0^4 (x^(1/2) - x/2) dif x = [2/3 x^(3/2) - x^2/4]_0^4 = 2/3 dot 8 - 4 = 4/3. $]
  The area is $display(4/3)$~#box[square units].
]

#check("4.2")[
  Find the area of each region.
  + The region between $y = x^2 - 1$ and the $x$-axis.
  + The region between $y = x^2 - 4$ and $y = 4 - x^2$.
  + The region between $y = sqrt(x)$ and $y = x$.
  + The region between $y = x^2 - 2x$ and $y = x - 2$. (Where does this region lie?)
]

== Trigonometric and exponential curves, and given intervals

Sometimes the problem gives the left or right side of the region as a vertical line, such as $x = 2$, or gives an interval. Then one or both limits come from the problem, not from solving $f(x) = g(x)$. Still check which curve is on top on the *whole* interval.

#example("4.5", [Trig curves and an exponential])[
  (a) Find the area of the region between $y = sin x$ and $y = cos x$ from $x = 0$ to $x = display(pi/4)$.
  \
  (b) Find the area of the region bounded by $y = e^x$, $y = 1$, and $x = 2$.
  #fig("p04_ex5", width: 67%, caption: [(a) The region between $y = cos x$ (top) and $y = sin x$. (b) The region bounded by $y = e^x$, $y = 1$, and $x = 2$.])

  #sol[ (a) The curves meet where $sin x = cos x$, that is, at $x = display(pi/4)$, the right end of the interval. At $x = 0$, $cos 0 = 1 > sin 0 = 0$, so $cos x$ is on top on $[0, display(pi/4)]$.
  $ A = integral_0^(pi/4) (cos x - sin x) dif x = [sin x + cos x]_0^(pi/4) = (sqrt(2)/2 + sqrt(2)/2) - (0 + 1) = sqrt(2) - 1 approx 0.414. $
  (b) The curve $y = e^x$ meets $y = 1$ where $e^x = 1$, so $x = 0$. The right side is the line $x = 2$. For $0 <= x <= 2$, $e^x >= 1$, so $e^x$ is on top.
  $ A = integral_0^2 (e^x - 1) dif x = [e^x - x]_0^2 = (e^2 - 2) - (1 - 0) = e^2 - 3 approx 4.389. $
  The areas are $sqrt(2) - 1$ and $e^2 - 3$~#box[square units].]
]

#check("4.3")[
  Find the area of each region. Give the exact value.
  + The region between $y = sin x$ and the $x$-axis from $x = 0$ to $x = pi$.
  + The region between $y = e^x$ and $y = x$ from $x = 0$ to $x = 1$.
  + The region between $y = sin x$ and $y = cos x$ from $x = display(pi/4)$ to $x = display(pi/2)$.
  + The region bounded by $y = display(1/x)$, $y = x$, and $x = 3$.
]

== Setting up, and using the calculator

On the AP exam you may be asked to "write, but do not evaluate, an integral expression" for an area. Then the answer is the integral with the correct integrand and the correct limits; no antiderivative is needed.

When the intersection points cannot be found by algebra, use the calculator to solve $f(x) = g(x)$. *Store* each answer in the calculator with all its digits (for example, as $A$ and $B$) and use the stored values as the limits. Rounding the limits early can change the third decimal place of the answer.

#example("4.6", [#calc Curves that meet at messy points])[
  #grid(columns: (1fr, 33.5%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  Let $R$ be the region between $y = cos x$ and $y = x^2$.
  (a) Find the intersection points. #h(0.4em)
  (b) Write, but do not evaluate, an integral expression for the area of $R$. #h(0.4em)
  (c) Find the area of $R$.

  #sol[ (a) Solve $cos x = x^2$ with the calculator: $x = A approx -0.824$ and $x = B approx 0.824$. Store both.
  \
  (b) At $x = 0$, $cos 0 = 1 > 0$, so $cos x$ is on top.]
  ], fig("p04_ex6", width: 100%, caption: [The region between $y = cos x$ (top) and $y = x^2$.]))
  $ "Area" = integral_A^B (cos x - x^2) dif x. $
  (c) With the stored limits, the calculator gives $integral_A^B (cos x - x^2) dif x approx 1.095$~#box[square units].
]

#check("4.4")[
  + Write, but do not evaluate, an integral expression for the area of the region between $y = x^2$ and $y = 2x + 3$.
  + The curves $y = sin x$ and $y = display((2x)/pi)$ meet at $x = 0$ and $x = display(pi/2)$. Write an integral expression for the area of the region between them. Then evaluate it.
  + #calc Find the area of the region between $y = e^(-x^2)$ and $y = x^2$.
  + #calc Find the area of the region between $y = ln x$ and $y = x - 2$.
]

#warnbox[
  - *Bottom minus top.* If your area comes out negative, you subtracted in the wrong order. Test a point to find the top curve.
  - *Wrong limits.* The limits are the $x$-values where the region starts and ends, usually the intersection points. Solve $f(x) = g(x)$; do not guess $0$.
  - *Splitting at the $x$-axis when there is no need.* Top $-$ bottom already works below the axis.
  - *Dropping brackets.* $(4 - x^2) - (x + 2)$ is $2 - x - x^2$, not $6 - x - x^2$.
  - *Rounding the limits too early* on the calculator. Store the intersection values and use them.
  - *Curves that cross inside the interval.* Then the top and the bottom switch, and one integral of top $-$ bottom is not enough. Lesson 6 shows what to do.
]

#practice(4)[
  #block(breakable: false)[In Problems 1 to 10, sketch the region and find its area. Give exact answers.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
  + $y = x^2$ and $y = 4$
  + $y = x^2$ and $y = x^3$, for $0 <= x <= 1$
  + $y = x + 1$ and $y = x^2 - 1$
  + $y = x^2 - 3$ and the $x$-axis
  + $y = sqrt(x)$ and $y = x^2$
  ],
  [
  #set enum(start: 6)
  + $y = 8 - x^2$ and $y = x^2$
  + $y = e^x$, $y = e^(-x)$, and $x = 1$
  + $y = sec^2 x$ and $y = 2$, for $display(-pi/4) <= x <= display(pi/4)$
  + $y = display(1/x)$ and $y = display(5/2) - x$
  + $y = x e^(-x^2)$ and the $x$-axis, for $0 <= x <= 2$
  ])]
  #set enum(start: 11)
  + Let $R$ be the region between $y = 6x - x^2$ and $y = x^2 - 2x$. (a) Write, but do not evaluate, an integral expression for the area of $R$. (b) Now evaluate it.
  + #calc Find the area of the region between $y = 4 - x^2$ and $y = e^x$.
  + *AP style.* #calc Let $R$ be the region between the graphs of $f(x) = display(6/(1 + x^2))$ and $g(x) = x^2 + 1$. (a) Find the $x$-values where the graphs meet. (b) Write an integral expression for the area of $R$. (c) Find the area of $R$.
]
