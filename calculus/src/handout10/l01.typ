#import "tpl.typ": *

#lesson(1, [Parametric Equations and Their Graphs], [Goal: describe a curve by giving $x$ and $y$ as functions of a third variable $t$, draw the curve from a table with its direction, and turn it into an equation in $x$ and $y$ when that helps.])

== A point that moves

So far, every curve in these handouts has been the graph of a function $y = f(x)$, where each $x$ gives exactly one $y$. Many curves are not like that. A circle fails the vertical line test. So does the path of a bug that crawls around in a loop. To describe such curves, we let *both* $x$ and $y$ depend on a third variable.

Picture a bug walking on a sheet of graph paper. At each time $t$ the bug is at some point $(x, y)$. Its #box[$x$-coordinate] is a function of time, $x = x(t)$, and its #box[$y$-coordinate] is another function of time, $y = y(t)$. As $t$ runs, the point $(x(t), y(t))$ moves and draws a curve.

#defbox(title: "Parametric equations")[
  #set par(justify: false)
  A pair of equations $x = x(t)$, $y = y(t)$ is called a set of *parametric equations*. The third variable $t$ is called the *parameter*. For each value of $t$, the point $(x(t), y(t))$ is one point of the curve. The curve that these points make is called a *parametric curve*. The parameter is often time, but it can be any variable.
]

The name $x(t)$ uses the letter $x$ twice: once for the coordinate and once for the function. This is normal, and the meaning is always clear from the context.

== Drawing a parametric curve from a table

To draw a parametric curve by hand, choose some values of $t$, find $x$ and $y$ for each one, and plot the points. Then join the points *in order of increasing $t$*, not from left to right. Draw small arrows on the curve to show which way the point moves as $t$ increases. This direction is called the *orientation* of the curve.

When $t$ runs over an interval $a <= t <= b$, the curve has a start and an end. The point $(x(a), y(a))$ is the *initial point*, and the point $(x(b), y(b))$ is the *terminal point*.

#example("1.1", [A curve from a table])[
  Sketch the curve $x = t^2 - 2t$, $y = t + 1$ for $-1 <= t <= 3$. Show the orientation, and give the initial and terminal points.

  #sol[ Find $x$ and $y$ at $t = -1, 0, 1, 2, 3$. For example, at $t = -1$: $x = (-1)^2 - 2(-1) = 3$ and $y = -1 + 1 = 0$.]
  #grid(columns: (1fr, 38%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  #vtable(([$t$], [$-1$], [$0$], [$1$], [$2$], [$3$]), ([$x$], [$3$], [$0$], [$-1$], [$0$], [$3$]), ([$y$], [$0$], [$1$], [$2$], [$3$], [$4$]))
  Plot the five points and join them in the order $t = -1, 0, 1, 2, 3$, as in the figure.

  The initial point is $(3, 0)$ and the terminal point is $(3, 4)$. The point first moves to the left, turns at $(-1, 2)$, and then moves to the right. All the time it moves up, because $y = t + 1$ grows as $t$ grows.

  This curve is not the graph of a function of $x$: the value $x = 0$ comes with two values of $y$, namely $1$ and $3$. Parametric equations have no trouble with that.
  ], fig("p01_table", width: 100%, caption: [The points joined in order of $t$, with arrows.]))
]

#check("1.1")[
  + For $x = 2t$, $y = t^2 - 1$, make a table of $x$ and $y$ for $t = -2, -1, 0, 1, 2$.
  + Sketch the curve in Problem 1 for $-2 <= t <= 2$. Give its initial and terminal points and describe its orientation.
  + For $x = 3 - t$, $y = 2t$ with $0 <= t <= 2$, find the points at $t = 0, 1, 2$. As $t$ increases, does the point move left or right? Up or down?
  + The curve $x = t^2 + 1$, $y = t + 1$ is given for all $t$. Which of the points $(5, 3)$ and $(5, 0)$ lie on the curve? For the one that does, give its value of $t$.
]

== Eliminating the parameter

Sometimes we want an ordinary equation in $x$ and $y$ for a parametric curve, so we can recognize its shape. Getting rid of $t$ is called *eliminating the parameter*. The usual way: solve one of the two equations for $t$, then substitute into the other one.

#example("1.2", [Eliminating $t$ by substitution])[
  Eliminate the parameter and name the curve. #h(1em) (a) $x = 2t + 1$, $y = t - 3$ #h(1em) (b) $x = t^2 - 2t$, $y = t + 1$ (the curve of Example 1.1)

  #sol[ (a) Solve the first equation for $t$: $t = display((x - 1)/2)$. Substitute into the second equation:
  $ y = (x - 1)/2 - 3 = 1/2 x - 7/2. $
  The curve is a line with slope $display(1/2)$.
  \
  (b) Here it is easier to solve the *second* equation: $t = y - 1$. Substitute into the first equation:
  $ x = (y - 1)^2 - 2(y - 1) = y^2 - 2y + 1 - 2y + 2 = y^2 - 4y + 3. $
  This is a parabola that opens to the right. Check with the table: at $(3, 0)$, $0 - 0 + 3 = 3$. #sym.checkmark Because $-1 <= t <= 3$, only the part with $0 <= y <= 4$ is traced.]
]

The equation in $x$ and $y$ shows the *shape* of the curve, but it does not tell the whole story. Example 1.2(b) already shows one thing it loses: the end points. The next example shows another.

#keybox(title: [What the $x y$-equation loses])[
  #set par(justify: false)
  After you eliminate the parameter, the equation in $x$ and $y$ no longer shows
  - the *orientation* (which way the point moves),
  - the *initial and terminal points* (where it starts and stops), and
  - the *range* of $x$ and $y$: the parametric curve may be only *part* of the graph of the $x y$-equation.
  So after you eliminate $t$, always ask: which values can $x$ and $y$ really take?
]

#example("1.3", [Only half of a parabola])[
  #grid(columns: (1fr, 35%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  (a) Eliminate the parameter from $x = t^2$, $y = t^4$, where $t$ can be any real number. Which part of the graph of the $x y$-equation is traced?

  #sol[ (a) Since $y = t^4 = (t^2)^2$ and $x = t^2$, we get $y = x^2$. But $x = t^2$ is never negative, so the curve is only the *right half* of the parabola $y = x^2$, the part with $x >= 0$. For $t > 0$ the point moves up and away from the origin. For $t < 0$ it comes down this same half toward the origin.]
  ], fig("p01_halfpar", width: 100%, caption: [$x = t^2$, $y = t^4$ for $t >= 0$. The left half of $y = x^2$ is never reached.]))
  (b) Eliminate the parameter from $x = e^t$, $y = e^(-t)$.

  #sol[ (b) $y = e^(-t) = display(1/e^t) = display(1/x)$. Since $e^t > 0$ for every $t$, only the part with $x > 0$ is traced: one branch of the curve $y = display(1/x)$.]
]

#check("1.2")[
  Eliminate the parameter. If the curve is only part of the graph of your equation, say which part.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $x = t + 2$, $y = 3t - 1$
    + $x = 2t$, $y = t^2 + 1$
  ],
  [
    #set enum(start: 3)
    + $x = sqrt(t)$, $y = t + 1$
    + $x = e^t$, $y = e^(2t)$
  ])
]

== Circles, ellipses, and line segments

For a circle, solving for $t$ does not work well. Use the identity $sin^2 t + cos^2 t = 1$ from the Toolkit instead. If $x = r cos t$ and $y = r sin t$ with $r > 0$, then
$ x^2 + y^2 = r^2 cos^2 t + r^2 sin^2 t = r^2 (cos^2 t + sin^2 t) = r^2. $
So the point stays on the circle of radius $r$ centered at the origin. At $t = 0$ it is at $(r, 0)$. At $t = display(pi/2)$ it is at $(0, r)$. It goes around *counterclockwise* (the opposite way to the hands of a clock) once as $t$ goes from $0$ to $2 pi$.

#keybox(title: "Standard parametric paths")[
  #set par(justify: false)
  - *Line segment* from $(x_0, y_0)$ to $(x_1, y_1)$: $x = x_0 + (x_1 - x_0) t$, $y = y_0 + (y_1 - y_0) t$, $0 <= t <= 1$. At $t = 0$ you are at the start, and at $t = 1$ at the end.
  - *Circle*, radius $r$, center $(0, 0)$: $x = r cos t$, $y = r sin t$, $0 <= t <= 2 pi$. Starts at $(r, 0)$, once around counterclockwise.
  - *Clockwise circle:* $x = r cos t$, $y = -r sin t$, $0 <= t <= 2 pi$.
  - *Circle with center $(h, k)$:* $x = h + r cos t$, $y = k + r sin t$. Its equation is $(x - h)^2 + (y - k)^2 = r^2$.
  - *Ellipse:* $x = a cos t$, $y = b sin t$. Since $display(x/a) = cos t$ and $display(y/b) = sin t$, its equation is $display(x^2/a^2 + y^2/b^2 = 1)$.
  - *Graph of a function* $y = f(x)$: $x = t$, $y = f(t)$. The point moves from left to right.
]

#example("1.4", [Writing and reading standard paths])[
  (a) Write parametric equations for the line segment from $(1, 2)$ to $(5, -4)$.

  #sol[ (a) Here $x_1 - x_0 = 5 - 1 = 4$ and $y_1 - y_0 = -4 - 2 = -6$, so
  $ x = 1 + 4t, quad y = 2 - 6t, quad 0 <= t <= 1. $
  Check: at $t = 1$, $(1 + 4, 2 - 6) = (5, -4)$. #sym.checkmark At $t = display(1/2)$ we get $(3, -1)$, the midpoint.]

  (b) Write parametric equations for the circle with center $(2, -1)$ and radius $3$, traced once counterclockwise, starting at $(5, -1)$.

  #sol[ (b) $x = 2 + 3 cos t$, $y = -1 + 3 sin t$, $0 <= t <= 2 pi$. At $t = 0$: $(2 + 3, -1 + 0) = (5, -1)$. #sym.checkmark]

  #grid(columns: (1fr, 39%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  (c) Eliminate the parameter from $x = 4 cos t$, $y = 2 sin t$, $0 <= t <= 2 pi$. Describe the curve and its orientation.

  #sol[ (c) $display(x/4) = cos t$ and $display(y/2) = sin t$, so $display(x^2/16 + y^2/4 = 1)$. This is an ellipse, $8$ units wide and $4$ units tall. At $t = 0$ the point is at $(4, 0)$, and at $t = display(pi/2)$ it is at $(0, 2)$. So it goes around once, counterclockwise.]
  ], fig("p01_ellipse", width: 100%, caption: [The ellipse $x = 4 cos t$, $y = 2 sin t$.]))
]

The same curve can be traced in many different ways. The next example uses four pairs of equations that all give the unit circle $x^2 + y^2 = 1$.

#example("1.5", [One circle, four ways to trace it])[
  #grid(columns: (1fr, 56%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  For each pair, $0 <= t <= 2 pi$. Find the point at $t = 0$, $display(pi/2)$, and $pi$, and describe the motion.
  #set enum(numbering: "(a)")
  + $x = cos t$, $y = sin t$
  + $x = cos t$, $y = -sin t$
  + $x = cos 2t$, $y = sin 2t$
  + $x = sin t$, $y = cos t$
  ], fig("p01_circles", width: 100%, caption: [Pairs (a) and (b) trace the same circle in opposite directions.]))

  #sol[ In every case $x^2 + y^2 = 1$, so the point stays on the unit circle.
  #align(center, table(
    columns: 5, align: center + horizon, inset: (x: 7pt, y: 5pt), stroke: 0.5pt + rgb("#9aa7b4"),
    fill: (x, y) => if x == 0 or y == 0 { accent-light } else { none },
    [], [$t = 0$], [$t = display(pi/2)$], [$t = pi$], [Motion],
    [(a)], [$(1, 0)$], [$(0, 1)$], [$(-1, 0)$], [once, counterclockwise],
    [(b)], [$(1, 0)$], [$(0, -1)$], [$(-1, 0)$], [once, clockwise],
    [(c)], [$(1, 0)$], [$(-1, 0)$], [$(1, 0)$], [twice, counterclockwise],
    [(d)], [$(0, 1)$], [$(1, 0)$], [$(0, -1)$], [once, clockwise],
  ))
  In (c) the angle is $2t$, so the point moves twice as fast. It is back at $(1, 0)$ when $t = pi$, and it goes around a second time for $pi <= t <= 2 pi$. In (d) the point starts at the top of the circle.]
]

The equation $x^2 + y^2 = 1$ cannot tell these four motions apart. That matters later: in Lessons 4 and 8, going around a circle twice doubles the distance traveled.

#check("1.3")[
  + Write parametric equations for the line segment from $(0, 0)$ to $(3, 6)$.
  + Write parametric equations for the line segment from $(-2, 1)$ to $(4, -1)$.
  + Write parametric equations for the circle of radius $5$ centered at the origin, traced once *clockwise* starting at $(5, 0)$.
  + Eliminate the parameter from $x = 1 + 2 cos t$, $y = -3 + 2 sin t$. Give the center and radius of the circle.
  + How many times does $x = cos 3t$, $y = sin 3t$, $0 <= t <= 2 pi$, go around the unit circle, and in which direction?
]

== Crossing the axes, and a moving particle

A parametric curve crosses the #box[$y$-axis] where $x = 0$, and it crosses the #box[$x$-axis] where $y = 0$. So to find these points, solve $x(t) = 0$ or $y(t) = 0$ for $t$, keep only the values of $t$ in the given interval, and then find the points.

In physics and on the AP exam, the parameter is often time. "A particle moves in the plane so that its position at time $t$ is $(x(t), y(t))$" means exactly a parametric curve. (A *particle* is an object small enough to be treated as a point.) Lessons 7 and 8 study such motion with derivatives and integrals.

#example("1.6", [Axis crossings and a particle])[
  (a) Where does the curve of Example 1.1, $x = t^2 - 2t$, $y = t + 1$, $-1 <= t <= 3$, cross the axes?

  #sol[ (a) *#box[$y$-axis]:* $t^2 - 2t = 0$, so $t(t - 2) = 0$ and $t = 0$ or $t = 2$. The points are $(0, 1)$ and $(0, 3)$.
  \
  *#box[$x$-axis]:* $t + 1 = 0$, so $t = -1$. The point is $(3, 0)$, the initial point. These match the table in Example 1.1.]

  (b) A particle moves in the plane so that its position at time $t$ seconds is $x(t) = 4 - t^2$, $y(t) = 2t$, for $0 <= t <= 3$. Distances are in meters. Where is the particle at $t = 1$? When and where does it cross the #box[$y$-axis]? Eliminate $t$ to describe its path.

  #sol[ (b) At $t = 1$: $(4 - 1, 2) = (3, 2)$. It crosses the #box[$y$-axis] when $4 - t^2 = 0$, so $t = 2$ (the value $t = -2$ is not in $0 <= t <= 3$). At $t = 2$ seconds it is at $(0, 4)$.
  \
  From $y = 2t$ we get $t = display(y/2)$, so $x = 4 - display(y^2/4)$: a parabola that opens to the left. The particle starts at $(4, 0)$ and ends at $(-5, 6)$. As $t$ increases, $x$ gets smaller and $y$ gets larger, so it moves left and up the whole time.]
]

#check("1.4")[
  + Where does the curve $x = t^2 - 1$, $y = t + 2$ (all $t$) cross the #box[$y$-axis]? Where does it cross the #box[$x$-axis]?
  + For $x = 2 cos t$, $y = 2 sin t$, $0 <= t <= 2 pi$, at what value of $t$ does the curve cross the negative #box[$x$-axis]? At which point?
  + A particle has position $x(t) = t^2 - 4t$, $y(t) = 3t$ at time $t$ seconds, $0 <= t <= 5$ (distances in feet). Where is it at $t = 2$? At what times is it on the #box[$y$-axis], and where?
]

#warnbox[
  - *Joining the points from left to right.* Join them in order of increasing $t$. In Example 1.1, $x = 0$ comes up at $t = 0$ and again at $t = 2$.
  - *Leaving out the arrows and the end points.* A parametric curve has a direction, and a $t$-interval gives a start and an end. Show both on your sketch.
  - *Forgetting the range after you eliminate $t$.* From $x = t^2$, $y = t^4$ you get $y = x^2$, but only for $x >= 0$.
  - *Thinking the $x y$-equation tells the whole motion.* $x = cos 2t$, $y = sin 2t$ for $0 <= t <= 2 pi$ goes around the circle *twice*, but its equation is still $x^2 + y^2 = 1$.
  - *Mixing up the axes.* The curve crosses the #box[$x$-axis] where $y(t) = 0$, and the #box[$y$-axis] where $x(t) = 0$.
]

#practice(1)[
  + For $x = t + 1$, $y = t^2$, $-2 <= t <= 2$, make a table of $x$ and $y$ at $t = -2, -1, 0, 1, 2$. Give the initial and terminal points.
  #block(breakable: false)[Eliminate the parameter in Problems 2 to 6. Name the curve.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt,
  [
  #set enum(start: 2)
  + $x = 3t - 2$, $y = 6t + 1$
  + $x = t - 1$, $y = t^2 + 2t$
  + $x = 3 cos t$, $y = 3 sin t$
  ],
  [
  #set enum(start: 5)
  + $x = 5 cos t$, $y = 2 sin t$
  + $x = -1 + 4 cos t$, $y = 2 + 4 sin t$
  ])]
  #set enum(start: 7)
  + Write parametric equations for the line segment from $(2, -3)$ to $(-1, 5)$.
  + Write parametric equations for the graph of $y = x^2 - 3x$ from $x = 0$ to $x = 4$.
  + Eliminate the parameter from $x = t^2 + 1$, $y = t^2 - 1$ (all $t$). Explain why the curve is only part of a line, and say which part.
  + Find all points where the curve $x = t^2 - 9$, $y = t^2 - 2t$ (all $t$) crosses the #box[$y$-axis] and the #box[$x$-axis].
  + Describe the part of the unit circle traced by $x = cos t$, $y = sin t$ (a) for $0 <= t <= pi$ and (b) for $display(pi/2) <= t <= display((3 pi)/2)$. Give the initial and terminal points of each.
  + #block(breakable: false)[*AP style.* Which pair of equations traces the circle $x^2 + y^2 = 4$ exactly once *clockwise* for $0 <= t <= 2 pi$?
    #choices2([$x = 2 cos t$, $y = 2 sin t$], [$x = 2 cos t$, $y = -2 sin t$], [$x = 2 cos 2t$, $y = 2 sin 2t$], [$x = 4 cos t$, $y = -4 sin t$])]
  + *AP style.* A particle moves in the plane so that its position at time $t$ seconds is $x(t) = t^2 - 4t + 3$, $y(t) = 2t - 1$, for $0 <= t <= 4$. Distances are in meters. (a) Find the position of the particle at $t = 0$ and at $t = 4$. (b) At what times is the particle on the #box[$y$-axis]? Give its position at those times. (c) Eliminate the parameter to write $x$ in terms of $y$. (d) Write $x(t)$ as $(t - 2)^2 - 1$ and use it to find the time when the particle is farthest to the left, and its position then.
]
