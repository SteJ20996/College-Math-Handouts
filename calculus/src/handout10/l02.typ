#import "tpl.typ": *

#lesson(2, [Derivatives of Parametric Equations], [Goal: find the slope $(dif y)/(dif x)$ of a parametric curve, write tangent lines, and find the points where the tangent line is horizontal or vertical.], newpage: false)

== The slope of a parametric curve

The slope of a curve is still $display((dif y)/(dif x))$: how fast $y$ changes compared with $x$. For a parametric curve, both $x$ and $y$ change with $t$. Near most points, the curve is also the graph of some function of $x$, and the chain rule from the Toolkit connects the three rates:
$ (dif y)/(dif t) = (dif y)/(dif x) dot (dif x)/(dif t). $
If $display((dif x)/(dif t)) != 0$, divide both sides by $display((dif x)/(dif t))$. This gives the slope with no need to eliminate $t$.

#defbox(title: "Slope of a parametric curve")[
  #set par(justify: false)
  If $x = x(t)$ and $y = y(t)$ are differentiable and $display((dif x)/(dif t)) != 0$, then
  $ (dif y)/(dif x) = (display((dif y)/(dif t)))/(display((dif x)/(dif t))). $
  The answer is usually a function of $t$. To get the slope at one point, put in the value of $t$ for that point.
]

In words: the slope is (rate of change of $y$) divided by (rate of change of $x$). If $y$ grows $3$ times as fast as $x$, the slope is $3$.

#example("2.1", [First slopes])[
  Find $display((dif y)/(dif x))$. #h(1em) (a) $x = 2t - 1$, $y = t^2 + 3$ #h(1em) (b) $x = t^2 + 1$, $y = t^3 - 2t$ #h(1em) (c) $x = e^t$, $y = t e^t$

  #sol[ (a) $display((dif x)/(dif t)) = 2$ and $display((dif y)/(dif t)) = 2t$, so $display((dif y)/(dif x) = (2t)/2) = t$.
  \
  *Check by eliminating $t$.* $t = display((x + 1)/2)$, so $y = display((x + 1)^2/4) + 3$ and $display((dif y)/(dif x) = (2(x + 1))/4 = (x + 1)/2)$, which is $t$ again. #sym.checkmark
  \
  (b) $display((dif x)/(dif t)) = 2t$ and $display((dif y)/(dif t)) = 3t^2 - 2$, so
  $ (dif y)/(dif x) = (3t^2 - 2)/(2t), quad t != 0. $
  At $t = 1$ the slope is $display((3 - 2)/2 = 1/2)$. At $t = -2$ it is $display((12 - 2)/(-4) = -5/2)$.
  \
  (c) $display((dif x)/(dif t)) = e^t$. By the product rule, $display((dif y)/(dif t)) = e^t + t e^t$. So
  $ (dif y)/(dif x) = (e^t + t e^t)/e^t = 1 + t. $]
]

#check("2.1")[
  Find $display((dif y)/(dif x))$ in terms of $t$.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $x = 3t$, $y = t^2 - 5$
    + $x = t^2$, $y = 4t + 1$
  ],
  [
    #set enum(start: 3)
    + $x = ln t$, $y = t^2$ #h(0.5em) ($t > 0$)
  ])
  #set enum(start: 4)
  + $x = t^3 + t$, $y = t^2 - t$. Also find the slope at $t = 1$.
]

== Tangent lines, and the slope at a point

To write the tangent line at a value $t = t_0$, you need a point and a slope:
+ the point $(x(t_0), y(t_0))$, in $x y$-coordinates;
+ the slope $m = display((dif y)/(dif x))$ at $t = t_0$.
Then the tangent line is $y - y(t_0) = m (x - x(t_0))$, the point-slope form from Handout 2. The line is written with $x$ and $y$, not with $t$.

#example("2.2", [Tangent lines at a given $t$])[
  (a) Find the tangent line to $x = t^2 + 1$, $y = t^3 - 2t$ at $t = 1$.

  #sol[ (a) The point: $x(1) = 2$ and $y(1) = 1 - 2 = -1$, so $(2, -1)$. The slope, from Example 2.1(b), is $display(1/2)$. The tangent line is
  $ y + 1 = 1/2 (x - 2). $]

  (b) Find the tangent line to the circle $x = 2 cos t$, $y = 2 sin t$ at $t = display(pi/3)$.

  #sol[ (b) The point: $(2 cos display(pi/3), 2 sin display(pi/3)) = (1, sqrt(3))$. The derivatives are $display((dif x)/(dif t)) = -2 sin t$ and $display((dif y)/(dif t)) = 2 cos t$, so
  $ (dif y)/(dif x) = (2 cos t)/(-2 sin t) = -(cos t)/(sin t) = -cot t. $
  At $t = display(pi/3)$: $m = -cot display(pi/3) = -display(1/sqrt(3)) = -display(sqrt(3)/3)$. The tangent line is
  $ y - sqrt(3) = -sqrt(3)/3 (x - 1). $
  *Check.* The radius from $(0, 0)$ to $(1, sqrt(3))$ has slope $sqrt(3)$. A tangent line to a circle is perpendicular to the radius, and $sqrt(3) dot (-display(sqrt(3)/3)) = -1$. #sym.checkmark]
]

Sometimes the question gives a *point* $(a, b)$ instead of a value of $t$. Then find $t$ first: solve $x(t) = a$ and $y(t) = b$ and keep the values of $t$ that satisfy *both*. One equation alone may give extra values.

#example("2.3", [The slope at a point, and a curve that crosses itself])[
  The curve is $x = t^2 - 1$, $y = t^3 - t$ (all $t$). Here $display((dif x)/(dif t)) = 2t$, $display((dif y)/(dif t)) = 3t^2 - 1$, and
  $ (dif y)/(dif x) = (3t^2 - 1)/(2t). $
  (a) Find the slope at the point $(3, 6)$.

  #sol[ (a) $x = 3$ gives $t^2 = 4$, so $t = 2$ or $t = -2$. Now test $y$: $y(2) = 8 - 2 = 6$, but $y(-2) = -8 + 2 = -6$. Only $t = 2$ works. The slope is $display((12 - 1)/4 = 11/4)$.]

  #grid(columns: (1fr, 34%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  (b) Show that the curve passes through the origin twice, and find the tangent line each time.

  #sol[ (b) $x = 0$ gives $t^2 = 1$, so $t = plus.minus 1$. Both work: $y(1) = 0$ and $y(-1) = 0$. So the curve passes through $(0, 0)$ at $t = -1$ and again at $t = 1$.]], fig("p02_cross", width: 100%, caption: [Two slopes at the origin.]))
  At $t = 1$ the slope is $display((3 - 1)/2) = 1$. At $t = -1$ it is $display((3 - 1)/(-2)) = -1$. The two tangent lines at the origin are $y = x$ and $y = -x$. The curve has two different tangent lines at the same point. That cannot happen for the graph of a function.
]

#check("2.2")[
  + Find the tangent line to $x = t^2$, $y = t^3$ at $t = 1$.
  + Find the tangent line to $x = 3 cos t$, $y = 3 sin t$ at $t = display(pi/6)$.
  + Find the slope of $x = t^3$, $y = t^2$ at the point $(8, 4)$.
  + The curve $x = t^2 - 4$, $y = t^3 - 4t$ passes through the origin at two values of $t$. Find them, and find the slope of the curve at the origin for each one.
]

== Horizontal and vertical tangents

A tangent line is *horizontal* when its slope is $0$. A fraction is $0$ when its top is $0$ and its bottom is not. A tangent line is *vertical* when the slope "blows up": the bottom of the fraction is $0$ and the top is not.

#keybox(title: "Horizontal and vertical tangent lines")[
  #set par(justify: false)
  - *Horizontal tangent:* $display((dif y)/(dif t)) = 0$ and $display((dif x)/(dif t)) != 0$. (The point moves only left or right.)
  - *Vertical tangent:* $display((dif x)/(dif t)) = 0$ and $display((dif y)/(dif t)) != 0$. (The point moves only up or down.)
  - *Both are $0$:* the formula gives $display(0/0)$ and tells you nothing. Look at the curve more closely.
  Solve for $t$, check the *other* derivative, then give the *points* $(x(t), y(t))$.
]

#example("2.4", [Finding horizontal and vertical tangents])[
  #grid(columns: (1fr, 38%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  Find all points on $x = t^2$, $y = t^3 - 3t$ where the tangent line is horizontal or vertical.

  #sol[ $display((dif x)/(dif t)) = 2t$ and $display((dif y)/(dif t)) = 3t^2 - 3 = 3(t - 1)(t + 1)$.
  \
  *Horizontal:* $3t^2 - 3 = 0$ gives $t = plus.minus 1$. There $display((dif x)/(dif t)) = plus.minus 2 != 0$. At $t = 1$: $(1, -2)$. At $t = -1$: $(1, 2)$.
  \
  *Vertical:* $2t = 0$ gives $t = 0$. There $display((dif y)/(dif t)) = -3 != 0$. At $t = 0$: $(0, 0)$.]
  ], fig("p02_tangents", width: 100%, caption: [Horizontal (red) and vertical (green).]))
]

#example("2.5", [The circle and the ellipse])[
  #grid(columns: (1fr, 38%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  For the ellipse $x = 3 cos t$, $y = 2 sin t$, $0 <= t < 2 pi$, find $display((dif y)/(dif x))$ and all points with a horizontal or vertical tangent line.

  #sol[ $display((dif x)/(dif t)) = -3 sin t$ and $display((dif y)/(dif t)) = 2 cos t$, so $display((dif y)/(dif x) = -(2 cos t)/(3 sin t))$.]
  ], fig("p02_ellipse", width: 100%, caption: [The four tangent points.]))
  *Horizontal:* $cos t = 0$ at $t = display(pi/2)$ and $display((3 pi)/2)$, where $sin t = plus.minus 1 != 0$. The points are $(0, 2)$ and $(0, -2)$, the top and bottom.
  \
  *Vertical:* $sin t = 0$ at $t = 0$ and $pi$, where $cos t = plus.minus 1 != 0$. The points are $(3, 0)$ and $(-3, 0)$, the right and left ends.
  \
  In general, the ellipse $x = a cos t$, $y = b sin t$ has $display((dif y)/(dif x) = -(b cos t)/(a sin t))$, and the circle $x = r cos t$, $y = r sin t$ (where $a = b = r$) has $display((dif y)/(dif x)) = -cot t$, as in Example 2.2(b).
]

When *both* derivatives are $0$ at the same $t$, anything can happen. For example, $x = t^2$, $y = t^3$ has $display((dif x)/(dif t)) = 2t$ and $display((dif y)/(dif t)) = 3t^2$, which are both $0$ at $t = 0$. Here the curve has a sharp point at the origin, called a *cusp*. Away from $t = 0$, the slope is $display((3t^2)/(2t) = (3t)/2)$. You will not need to analyze such points in this handout. Just do not call them horizontal or vertical.

#check("2.3")[
  + Find all points with a horizontal or vertical tangent line on $x = t^2 - 2t$, $y = t^2 + 4t$.
  + Do the same for $x = t^3 - 3t$, $y = t^2$.
  + Do the same for $x = 4 cos t$, $y = sin t$, $0 <= t < 2 pi$.
  + Is the tangent line horizontal, vertical, or neither? Or does the formula fail? \
    (a) $x = t^2 + 1$, $y = t^3 - 3t$ at $t = 1$ #h(1em) (b) $x = cos t$, $y = sin 2t$ at $t = display(pi/4)$ \
    (c) $x = cos t$, $y = sin 2t$ at $t = display(pi/2)$ #h(1em) (d) $x = e^t - t$, $y = t^2 - 2t$ at $t = 0$ \
    (e) $x = t^2$, $y = t^3$ at $t = 0$
]

== Slopes from a table of values

On the AP exam, a parametric curve is sometimes given only through a *table* of values of $x(t)$, $y(t)$, $x'(t)$, and $y'(t)$ at a few times. (Here $x'(t)$ means $display((dif x)/(dif t))$ and $y'(t)$ means $display((dif y)/(dif t))$.) The slope formula still works at each listed time: $display((dif y)/(dif x) = (y'(t))/(x'(t)))$.

#example("2.6", [A curve given by a table])[
  A curve is given by differentiable functions $x(t)$ and $y(t)$. Some values are in the table.
  #vtable(([$t$], [$0$], [$1$], [$2$], [$3$]), ([$x(t)$], [$1$], [$2$], [$4$], [$7$]), ([$y(t)$], [$3$], [$5$], [$3$], [$-3$]), ([$x'(t)$], [$0.5$], [$1.5$], [$2.5$], [$3.5$]), ([$y'(t)$], [$4$], [$0$], [$-4$], [$-8$]))
  (a) Find the slope of the curve at $t = 2$. #h(1em) (b) Write the tangent line at $t = 2$. #h(1em) (c) At which listed time is the tangent line horizontal?

  #sol[ (a) $display((dif y)/(dif x) = (y'(2))/(x'(2)) = (-4)/2.5) = -1.6$.
  \
  (b) The point is $(x(2), y(2)) = (4, 3)$, so the tangent line is $y - 3 = -1.6 (x - 4)$.
  \
  (c) At $t = 1$: $y'(1) = 0$ and $x'(1) = 1.5 != 0$. The point is $(2, 5)$. No listed time has a vertical tangent line, since $x'(t)$ is never $0$ in the table.
  \
  The table gives the slope only at the listed times. You cannot find the exact slope at $t = 1.5$ from it.]
]

#check("2.4")[
  Use the table for differentiable functions $x(t)$ and $y(t)$.
  #vtable(([$t$], [$0$], [$1$], [$2$], [$3$]), ([$x(t)$], [$5$], [$2$], [$1$], [$2$]), ([$y(t)$], [$0$], [$2$], [$6$], [$12$]), ([$x'(t)$], [$-4$], [$-2$], [$0$], [$2$]), ([$y'(t)$], [$1$], [$3$], [$5$], [$7$]))
  + Find the slope of the curve at $t = 1$.
  + Write the tangent line at $t = 3$.
  + At which listed time is the tangent line vertical? Give the point.
  + Is the tangent line horizontal at any listed time? Explain.
]

#warnbox[
  - *Dividing the wrong way.* $display((dif y)/(dif x))$ is $display((dif y)/(dif t))$ *over* $display((dif x)/(dif t))$. The $y$-rate goes on top, just as $dif y$ does.
  - *Writing the tangent line with $t$ in it.* Put the number $t_0$ into $x(t)$, $y(t)$, and the slope first. The tangent line uses only $x$ and $y$.
  - *Mixing up horizontal and vertical.* Horizontal: set $display((dif y)/(dif t)) = 0$. Vertical: set $display((dif x)/(dif t)) = 0$. Then check that the other derivative is *not* $0$.
  - *Finding $t$ from one coordinate only.* For the point $(3, 6)$ on $x = t^2 - 1$, $y = t^3 - t$, the equation $x = 3$ gives $t = plus.minus 2$, but only $t = 2$ gives $y = 6$.
  - *Answering with $t$-values when points are asked for.* "Find the points" means give $(x, y)$.
]

#practice(2)[
  #block(breakable: false)[Find $display((dif y)/(dif x))$ in terms of $t$ in Problems 1 to 4.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt,
  [
  #set enum(start: 1)
  + $x = 4t + 1$, $y = 2t^2 - t$
  + $x = sqrt(t)$, $y = 3t - 1$ #h(0.5em) ($t > 0$)
  ],
  [
  #set enum(start: 3)
  + $x = sin t$, $y = cos^2 t$
  + $x = e^(2t)$, $y = e^(-t)$
  ])]
  #set enum(start: 5)
  + Find the slope of $x = t^2 - t$, $y = t^3 + 1$ at $t = 2$.
  + Find the tangent line to $x = ln t$, $y = t^2 + 1$ at $t = 1$.
  + Find the tangent line to the ellipse $x = 4 cos t$, $y = 3 sin t$ at $t = display(pi/4)$.
  + Find the slope of $x = t^2$, $y = t^3 - 6t$ at the point $(4, 4)$.
  + Find the tangent line to $x = t^2 + 2t$, $y = t^3$ at $t = -1$. (Be careful.)
  + Find all points with a horizontal or vertical tangent line on $x = t^3 - 12t$, $y = t^2 + 1$.
  + Find all points with a horizontal or vertical tangent line on $x = 2 + cos t$, $y = 1 + 3 sin t$, $0 <= t < 2 pi$.
  + #block(breakable: false)[*AP style.* A curve is given by $x = 2t^3$, $y = t^2 - 4t$. At what values of $t$ is the tangent line to the curve horizontal?
    #choices([$t = 0$ only], [$t = 2$ only], [$t = 0$ and $t = 2$], [$t = -2$ and $t = 2$])]
  + #block(breakable: false)[*AP style.* A curve is given by differentiable functions $x(t)$ and $y(t)$. Some values are in the table.
    #vtable(([$t$], [$0$], [$1$], [$2$], [$3$]), ([$x(t)$], [$2$], [$3$], [$6$], [$11$]), ([$y(t)$], [$0$], [$5$], [$8$], [$9$]), ([$x'(t)$], [$0$], [$2$], [$4$], [$6$]), ([$y'(t)$], [$6$], [$4$], [$2$], [$0$]))
    (a) Find $display((dif y)/(dif x))$ at $t = 2$. (b) Write the tangent line at $t = 2$. (c) At which listed times is the tangent line horizontal, and at which is it vertical? Explain. (d) Use the tangent line from (b) to estimate the value of $y$ on the curve near $t = 2$ where $x = 6.4$.]
]
