#import "tpl.typ": *

#lesson(5, [Vector-Valued Functions and Their Derivatives], [Goal: write a curve as a position vector $bold(r)(t) = vt(x(t), y(t))$, find its derivative component by component, and use $bold(r)'(t)$ to get the direction, the slope, and the length of the tangent vector.], newpage: false)

== Vectors: arrows with two components

Many quantities have both a size and a direction. "Walk $5$ blocks" is not enough to find your way; "walk $3$ blocks east and $4$ blocks north" is. A *vector* is a quantity with a size and a direction. We draw it as an arrow.

#grid(columns: (1fr, 36%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  In the plane we write a vector with angle brackets, $vt(a, b)$. The two numbers $a$ and $b$ are its *components*. The arrow for $vt(a, b)$ goes $a$ units to the right (left if $a < 0$) and $b$ units up (down if $b < 0$). Only the size and the direction matter, not where the arrow starts. The two arrows in the figure are the same vector $vt(3, 4)$.
], fig("p05_vectors", width: 100%, caption: [The vector $vt(3, 4)$ drawn from $(0, 0)$ and from $(4, -1)$.]))

The vector that goes from the point $P(x_1, y_1)$ to the point $Q(x_2, y_2)$ is $vt(x_2 - x_1, y_2 - y_1)$: end minus start, in each component.

The length of a vector is called its *magnitude*. The arrow for $vt(a, b)$ is the long side of a right triangle with legs $abs(a)$ and $abs(b)$, so by the Pythagorean theorem
$ norm(vt(a, b)) = sqrt(a^2 + b^2). $
The double bars $norm(dots)$ mean "the length of". For example, $norm(vt(3, 4)) = sqrt(9 + 16) = 5$. A magnitude is a number, never negative.

#defbox(title: "Adding vectors and multiplying by a number")[
  #set par(justify: false)
  Work one component at a time:
  $ vt(a, b) + vt(c, d) = vt(a + c, b + d), #h(2em) k vt(a, b) = vt(k a, k b). $
  Multiplying by a number $k > 0$ stretches the arrow by the factor $k$ and keeps its direction. Multiplying by $-1$ turns it around. The *zero vector* is $vt(0, 0)$. It has length $0$ and no direction.
]

#example("5.1", [Working with components])[
  #set par(justify: false)
  Let $bold(u) = vt(3, -4)$ and $bold(w) = vt(-1, 2)$. Find (a) $norm(bold(u))$, #h(0.3em) (b) $bold(u) + bold(w)$, #h(0.3em) (c) $3 bold(w)$, #h(0.3em) (d) $2 bold(u) - bold(w)$ and its length, #h(0.3em) (e) the vector from $P(1, 2)$ to $Q(4, 6)$.

  #sol[ (a) $norm(bold(u)) = sqrt(3^2 + (-4)^2) = sqrt(25) = 5$.
  \
  (b) $bold(u) + bold(w) = vt(3 + (-1), -4 + 2) = vt(2, -2)$.
  \
  (c) $3 bold(w) = vt(3 dot (-1), 3 dot 2) = vt(-3, 6)$.
  \
  (d) $2 bold(u) = vt(6, -8)$, so $2 bold(u) - bold(w) = vt(6 - (-1), -8 - 2) = vt(7, -10)$. Its length is $sqrt(49 + 100) = sqrt(149) approx 12.207$.
  \
  (e) End minus start: $vt(4 - 1, 6 - 2) = vt(3, 4)$. Its length $5$ is the distance from $P$ to $Q$.]
]

#check("5.1")[
  + Find $norm(vt(6, 8))$ and $norm(vt(-5, 12))$.
  + Let $bold(u) = vt(2, 5)$ and $bold(w) = vt(-3, 1)$. Find $bold(u) + bold(w)$.
  + With the same $bold(u)$ and $bold(w)$, find $4 bold(u) - 2 bold(w)$.
  + Find the vector from $P(-1, 3)$ to $Q(3, 0)$ and its length.
]

== Position vectors and vector-valued functions

In Lesson 1 a curve was given by two equations, $x = x(t)$ and $y = y(t)$. We can put the two equations together into one object. A *vector-valued function* gives a vector for each value of $t$:
$ bold(r)(t) = vt(x(t), y(t)). $
The functions $x(t)$ and $y(t)$ are its *component functions*. Some books write the same thing as $x(t) bold(i) + y(t) bold(j)$, where $bold(i) = vt(1, 0)$ and $bold(j) = vt(0, 1)$. In this handout we always use angle brackets.

We draw $bold(r)(t)$ as an arrow that starts at the origin. Its tip is the point $(x(t), y(t))$. An arrow from the origin to a point is called the *position vector* of that point. As $t$ changes, the tip moves, and it traces exactly the parametric curve $x = x(t)$, $y = y(t)$ of Lesson 1. A vector-valued function is a new way to write a parametric curve, not a new kind of curve.

The *domain* of $bold(r)$ is the set of $t$-values where both components are defined.

#example("5.2", [Finding the domain])[
  #set par(justify: false)
  Find the domain of $bold(r)(t) = vt(ln t, sqrt(4 - t))$, and find $bold(r)(1)$.

  #sol[ $ln t$ needs $t > 0$, and $sqrt(4 - t)$ needs $4 - t >= 0$, so $t <= 4$. Both must hold: the domain is $0 < t <= 4$. Then $bold(r)(1) = vt(ln 1, sqrt(3)) = vt(0, sqrt(3))$.]
]

#example("5.3", [A position vector and its curve])[
  #set par(justify: false)
  #grid(columns: (1fr, 38%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  Let $bold(r)(t) = vt(2t - 1, t^2)$. (a) Make a table for $t = -1$, $0$, $1$, $2$ and sketch the curve. (b) Find $norm(bold(r)(2))$. (c) Eliminate the parameter.

  #sol[ (a) Put each $t$ into both components.]
  #vtable(([$t$], [$-1$], [$0$], [$1$], [$2$]), ([$x = 2t - 1$], [$-3$], [$-1$], [$1$], [$3$]), ([$y = t^2$], [$1$], [$0$], [$1$], [$4$]))
  ], fig("p05_position", width: 100%, caption: [The tips of the position vectors trace the curve.]))
  For example, $bold(r)(2) = vt(3, 4)$, and its tip is the point $(3, 4)$. Joining the points in order of increasing $t$ gives a parabola traced from left to right.
  \
  (b) $norm(bold(r)(2)) = norm(vt(3, 4)) = 5$. This is the distance from the origin to the point $(3, 4)$.
  \
  (c) From $x = 2t - 1$, $t = display((x + 1)/2)$. Then $y = t^2 = display((x + 1)^2/4)$.
]

#check("5.2")[
  + Let $bold(r)(t) = vt(t^2 + 1, 3t)$. Find $bold(r)(2)$ and the point at its tip.
  + Let $bold(r)(t) = vt(3 cos t, 3 sin t)$. Find $bold(r)(display(pi/2))$. Then show that $norm(bold(r)(t)) = 3$ for every $t$. What curve does the tip trace?
  + Eliminate the parameter for $bold(r)(t) = vt(t - 2, t^2)$.
  + Find the domain of $bold(r)(t) = vt(sqrt(t), display(1/(t - 3)))$.
]

== The derivative of a vector-valued function

The derivative is defined the same way as in Handout 2, with a difference quotient. The difference of two vectors is a vector, and dividing by $h$ divides each component by $h$:
$ (bold(r)(t + h) - bold(r)(t))/h = vt((x(t + h) - x(t))/h, (y(t + h) - y(t))/h). $
As $h -> 0$, each component becomes a derivative. So we differentiate a vector-valued function *one component at a time*.

#defbox(title: [The derivative of $bold(r)(t)$])[
  #set par(justify: false)
  If $bold(r)(t) = vt(x(t), y(t))$ and both components are differentiable, then
  $ bold(r)'(t) = vt(x'(t), y'(t)). $
  Differentiate again to get the *second derivative* $bold(r)''(t) = vt(x''(t), y''(t))$. The derivative of a vector-valued function is again a vector-valued function.
]

Every rule from Handouts 2 and 3 works inside a component. Two rules for whole vectors follow at once: the derivative of a sum is the sum of the derivatives, $(bold(r) + bold(q))' = bold(r)' + bold(q)'$, and a constant number comes out, $(k bold(r))' = k bold(r)'$. A constant vector has derivative $vt(0, 0)$.

#example("5.4", [Differentiating component by component])[
  #set par(justify: false)
  Find $bold(r)'(t)$. #h(0.4em) (a) $bold(r)(t) = vt(t^3 - 2t, 5t^2 + 1)$, then $bold(r)'(1)$. #h(0.4em) (b) $bold(r)(t) = vt(cos t, e^(3t))$. #h(0.4em) (c) $bold(r)(t) = vt(ln t, sqrt(t))$.

  #sol[ (a) $bold(r)'(t) = vt(3t^2 - 2, 10t)$, so $bold(r)'(1) = vt(3 - 2, 10) = vt(1, 10)$.
  \
  (b) $bold(r)'(t) = vt(-sin t, 3 e^(3t))$. The second component uses the chain rule.
  \
  (c) Write $sqrt(t) = t^(1/2)$. Then $bold(r)'(t) = vt(display(1/t), display(1/2) t^(-1/2)) = vt(1/t, 1/(2 sqrt(t)))$ for $t > 0$.]
]

#example("5.5", [The product rule and the chain rule in a component])[
  #set par(justify: false)
  Find $bold(r)'(t)$. #h(0.4em) (a) $bold(r)(t) = vt(t e^t, sin(t^2))$, then $bold(r)'(0)$. #h(0.4em) (b) $bold(r)(t) = vt(t^2 ln t, cos(3t))$.

  #sol[ (a) The first component is a product, so use the product rule. The second needs the chain rule, with inside $t^2$:
  $ dif/(dif t) [t e^t] = 1 dot e^t + t e^t = e^t + t e^t, #h(2em) dif/(dif t) [sin(t^2)] = cos(t^2) dot 2t. $
  So
  $ bold(r)'(t) = vt(e^t + t e^t, 2t cos(t^2)), #h(2em) bold(r)'(0) = vt(1 + 0, 0) = vt(1, 0). $
  (b) Product rule: $display(dif/(dif t)) [t^2 ln t] = 2t ln t + t^2 dot display(1/t) = 2t ln t + t$. Chain rule: $display(dif/(dif t)) [cos(3t)] = -3 sin(3t)$.
  $ bold(r)'(t) = vt(2t ln t + t, -3 sin(3t)) quad (t > 0). $]
]

#check("5.3")[
  Find $bold(r)'(t)$.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $bold(r)(t) = vt(4t^2 - t, 7 - t^3)$
    + $bold(r)(t) = vt(sin t, cos(2t))$
  ],
  [
    #set enum(start: 3)
    + $bold(r)(t) = vt(e^(-t), ln(t^2 + 1))$
    + $bold(r)(t) = vt(t sin t, sqrt(2t + 1))$
  ])
]

== What $bold(r)'(t)$ tells you

Draw $bold(r)'(t)$ as an arrow that starts at the point $bold(r)(t)$ on the curve, not at the origin. Here is why it is useful. For a small $h > 0$, the vector $bold(r)(t + h) - bold(r)(t)$ goes from the point at time $t$ to a point a little later on the curve. Dividing by $h > 0$ makes it longer but keeps its direction. As $h -> 0$, the later point slides back toward the first one, and the arrow turns into the tangent direction.

#keybox(title: [The tangent vector $bold(r)'(t)$])[
  #set par(justify: false)
  If $bold(r)'(t) != vt(0, 0)$, then, drawn from the point $bold(r)(t)$:
  - $bold(r)'(t)$ is *tangent* to the curve, and it points in the direction the curve is traced as $t$ increases. It is called a *tangent vector*.
  - The slope of the curve is $display((dif y)/(dif x) = (y'(t))/(x'(t)))$ when $x'(t) != 0$ (Lesson 2). If $x'(t) = 0$ and $y'(t) != 0$, the tangent vector points straight up or down, and the tangent line is vertical.
  - Its length is $norm(bold(r)'(t)) = sqrt((x'(t))^2 + (y'(t))^2)$. This is the square root in the arc length formula of Lesson 4. In Lesson 7 it will be the *speed*.
]

#example("5.6", [The tangent vector on an ellipse])[
  #set par(justify: false)
  #grid(columns: (1fr, 42%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  Let $bold(r)(t) = vt(2 cos t, sin t)$ for $0 <= t <= 2 pi$. It traces the ellipse $display(x^2/4) + y^2 = 1$ counterclockwise (Lesson 1). At $t = display(pi/4)$, find (a) the point and $bold(r)'(display(pi/4))$, (b) the slope and the tangent line, (c) $norm(bold(r)'(display(pi/4)))$.
  ], fig("p05_tangent", width: 100%, caption: [$bold(r)(display(pi/4))$ from the origin; $bold(r)'(display(pi/4))$ from the point, along the tangent line.]))

  #sol[ (a) The point is $(2 cos display(pi/4), sin display(pi/4)) = (sqrt(2), display(sqrt(2)/2))$. Next, $bold(r)'(t) = vt(-2 sin t, cos t)$, so
  $ bold(r)'(pi/4) = vt(-2 dot sqrt(2)/2, sqrt(2)/2) = vt(-sqrt(2), sqrt(2)/2). $
  The first component is negative and the second is positive. As $t$ increases, the point goes to the left and up, as the figure shows.
  \
  (b) The slope is $display((y'(t))/(x'(t)) = (sqrt(2)/2)/(-sqrt(2)) = -1/2)$. The tangent line is
  $ y - sqrt(2)/2 = -1/2 (x - sqrt(2)). $
  (c) $norm(bold(r)'(display(pi/4))) = sqrt(2 + display(1/2)) = sqrt(display(5/2)) = display(sqrt(10)/2) approx 1.581$.]
]

#example("5.7", [Second derivatives and vertical tangents])[
  #set par(justify: false)
  Let $bold(r)(t) = vt(t^2 - 4t, t^3 - 3t)$. (a) Find $bold(r)'(t)$ and $bold(r)''(t)$. (b) Find the $t$-values where the tangent line is horizontal, and where it is vertical. (c) Find $norm(bold(r)'(2))$.

  #sol[ (a) $bold(r)'(t) = vt(2t - 4, 3t^2 - 3)$ and $bold(r)''(t) = vt(2, 6t)$.
  \
  (b) *Horizontal:* $y'(t) = 3t^2 - 3 = 0$ gives $t = 1$ or $t = -1$. There $x'(1) = -2 != 0$ and $x'(-1) = -6 != 0$, so both are horizontal tangents. The points are $bold(r)(1) = vt(-3, -2)$ and $bold(r)(-1) = vt(5, 2)$.
  \
  *Vertical:* $x'(t) = 2t - 4 = 0$ gives $t = 2$. There $y'(2) = 9 != 0$, so the tangent line is vertical at the point $bold(r)(2) = vt(-4, 2)$.
  \
  (c) $bold(r)'(2) = vt(0, 9)$, so $norm(bold(r)'(2)) = 9$. The tangent vector points straight up.]
]

#check("5.4")[
  + Let $bold(r)(t) = vt(t^2, t^3)$. Find $bold(r)'(2)$, the slope of the curve at $t = 2$, and $norm(bold(r)'(2))$.
  + Let $bold(r)(t) = vt(3 cos t, 3 sin t)$. Find $bold(r)'(display(pi/2))$. In which direction does the tangent vector point at the top of the circle?
  + Let $bold(r)(t) = vt(e^t, e^(-t))$. Find $bold(r)''(t)$ and $bold(r)''(0)$.
  + Let $bold(r)(t) = vt(t + ln t, t^2)$ for $t > 0$. Find the tangent line at $t = 1$.
  + Let $bold(r)(t) = vt(t^3 - 3t, t^2 - 2t)$. Find every $t$ where the tangent line is vertical. (Careful at $t = 1$.)
]

#warnbox[
  - *Calling $bold(r)'(t)$ a number.* $bold(r)'(t)$ is a vector with two components. Its length $norm(bold(r)'(t))$ is a number. Keep the angle brackets on vectors.
  - *Adding the components for the length.* $norm(vt(3, -4))$ is not $3 + (-4)$ and not $sqrt(3 - 4)$. Square each component first: $sqrt(9 + 16) = 5$.
  - *Drawing $bold(r)'(t)$ from the origin.* The position vector $bold(r)(t)$ starts at the origin. The tangent vector $bold(r)'(t)$ starts at the point $bold(r)(t)$ on the curve.
  - *The slope upside down.* The slope is $display((y'(t))/(x'(t)))$, rise over run, not $display((x'(t))/(y'(t)))$.
  - *Skipping the product rule or the chain rule in a component.* $display(dif/(dif t)) [t e^t]$ is $e^t + t e^t$, not $e^t$, and $display(dif/(dif t)) [sin(t^2)]$ is $2t cos(t^2)$, not $cos(t^2)$.
]

#practice(5)[
  + Let $bold(u) = vt(-2, 5)$ and $bold(w) = vt(4, 1)$. Find $bold(u) - 3 bold(w)$ and its length.
  + Let $bold(r)(t) = vt(t^2 - 3, 2t + 1)$. Find $bold(r)(-1)$ and $norm(bold(r)(-1))$.
  + Find the domain of $bold(r)(t) = vt(ln(t + 2), sqrt(5 - t))$.
  + Eliminate the parameter for $bold(r)(t) = vt(3 + t, 1 - 2t)$. What kind of curve is it?
  + Find $bold(r)'(t)$ for $bold(r)(t) = vt(6 sqrt(t), display(2/t^2))$.
  + Find $bold(r)'(t)$ for $bold(r)(t) = vt(tan t, sec t)$.
  + Let $bold(r)(t) = vt(e^t cos t, e^t sin t)$. Find $bold(r)'(t)$, and show that $norm(bold(r)'(t)) = sqrt(2) e^t$.
  + Find $bold(r)'(t)$ for $bold(r)(t) = vt(arctan(2t), ln(cos t))$, where $-display(pi/2) < t < display(pi/2)$.
  + Find $bold(r)''(t)$ for $bold(r)(t) = vt(t^3 + 2t, cos(t^2))$.
  + Let $bold(r)(t) = vt(t^2 + 1, t^3 - 4t)$. Find the tangent line to the curve at $t = 1$.
  + Let $bold(r)(t) = vt(2 sin t, 3 cos t)$. Find $bold(r)'(display(pi/3))$ and its length. As $t$ increases through $display(pi/3)$, does the point go left or right? Up or down?
  + Let $bold(r)(t) = vt(t^2 - 2t, t^3 - 12t)$. Find the points where the tangent line is horizontal and where it is vertical.
  + #block(breakable: false)[*AP style.* For $bold(r)(t) = vt(e^(2t), t^2 + 3t)$, what is $norm(bold(r)'(0))$?
    #choices([$sqrt(5)$], [$sqrt(13)$], [$5$], [$13$])]
  + *AP style.* A curve is given by $bold(r)(t) = vt(sin(2t), 2 cos t)$ for $0 <= t <= pi$. (a) Find $bold(r)'(t)$ and $bold(r)''(t)$. (b) Find the slope of the curve at $t = display(pi/6)$ and the length of $bold(r)'(display(pi/6))$. (c) Find each $t$ in $(0, pi)$ where the tangent line is vertical.
]
