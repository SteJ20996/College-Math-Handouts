#import "tpl.typ": *

#part([Quick Reference: Parametric, Polar, and Vectors], about: [Everything from Lessons 1 to 12 on two pages.])

#let qr(title, body) = block(width: 100%, stroke: 0.7pt + rgb("#b8c4d0"), radius: 3pt, inset: (x: 9pt, y: 7pt), breakable: false, below: 8pt)[#text(weight: "bold", fill: accent)[#title] #v(2pt) #body]

#set text(size: 9.5pt)
#set par(justify: false, leading: 0.6em)
#set list(spacing: 0.55em)
#set enum(spacing: 0.55em)
#show math.equation.where(block: false): it => box(it)
#show math.equation.where(block: true): set block(above: 6pt, below: 6pt)

#grid(columns: (1fr, 1fr), column-gutter: 12pt,
[
#qr([Parametric equations (Lesson 1)])[
  A curve $x = x(t)$, $y = y(t)$; $t$ is the *parameter*. The *orientation* is the direction of increasing $t$: plot points in order of $t$ and draw arrows.
  - *Eliminate the parameter:* solve for $t$ and substitute, or use $sin^2 t + cos^2 t = 1$. This loses the direction, the start and end, and the range: $x = t^2$, $y = t^4$ is only the half $x >= 0$ of $y = x^2$.
  - *Segment* from $(x_0, y_0)$ to $(x_1, y_1)$: \ $x = x_0 + (x_1 - x_0) t$, $y = y_0 + (y_1 - y_0) t$, $0 <= t <= 1$.
  - *Circle:* $x = r cos t$, $y = r sin t$, counterclockwise from $(r, 0)$; clockwise: $y = -r sin t$. Center $(h, k)$: $x = h + r cos t$, $y = k + r sin t$.
  - *Ellipse:* $x = a cos t$, $y = b sin t$. *Graph* of $y = f(x)$: $x = t$, $y = f(t)$.
  - $x = cos 2t$, $y = sin 2t$, $0 <= t <= 2 pi$: around *twice*.
]
#qr([Slopes of parametric curves (Lesson 2)])[
  $ (dif y)/(dif x) = display((dif y)/(dif t)) slash display((dif x)/(dif t)), quad (dif x)/(dif t) != 0 $
  - The slope is a function of $t$ (chain rule). *Tangent line at* $t_0$: point $(x(t_0), y(t_0))$, slope $m$ at $t_0$, then $y - y_0 = m(x - x_0)$. At a given point, find $t$ first; a self-crossing curve can have two slopes there.
  - *Horizontal:* $display((dif y)/(dif t)) = 0$, $display((dif x)/(dif t)) != 0$. *Vertical:* $display((dif x)/(dif t)) = 0$, $display((dif y)/(dif t)) != 0$. Both $0$: look closer ($x = t^2$, $y = t^3$: a cusp at $t = 0$).
]
#qr([Second derivative (Lesson 3)])[
  $ (dif^2 y)/(dif x^2) = display(dif/(dif t)) (display((dif y)/(dif x))) slash display((dif x)/(dif t)) $
  Write the slope as a function of $t$, differentiate it with respect to $t$, then *divide by* $x'(t)$.
  - *Not* $display((dif^2 y)/(dif t^2)) slash display((dif^2 x)/(dif t^2))$, and not $display(dif/(dif t)) (display((dif y)/(dif x)))$ alone.
  - Concave up where $display((dif^2 y)/(dif x^2)) > 0$, down where $< 0$.
]
],
[
#qr([Arc length of a parametric curve (Lesson 4)])[
  $ s = integral_a^b sqrt(((dif x)/(dif t))^2 + ((dif y)/(dif t))^2) dif t $
  - The curve must be traced *exactly once* for $a <= t <= b$. Traced twice, the integral is a distance traveled ($x = cos 2t$, $y = sin 2t$ on $[0, 2 pi]$ gives $4 pi$).
  - $x = t$, $y = f(t)$ gives the formula of Handout 9. A circle of radius $r$ gives $2 pi r$. Length $>=$ the straight-line distance.
]
#qr([Vectors and vector-valued functions (Lessons 5 and 6)])[
  A *vector* $vt(a, b)$ has *components* $a$ and $b$ and *magnitude* (length) $norm(vt(a, b)) = sqrt(a^2 + b^2)$.
  - *Position vector* $bold(r)(t) = vt(x(t), y(t))$; its tip traces the curve.
  - $bold(r)'(t) = vt(x'(t), y'(t))$, $bold(r)''(t) = vt(x''(t), y''(t))$: differentiate each component. $bold(r)'(t)$ is tangent to the path, in the direction of motion. Slope $= display((y'(t))/(x'(t)))$.
  - Integrate each component; the constant is a *vector* $bold(C) = vt(C_1, C_2)$:
  $ integral vt(f(t), g(t)) dif t = vt(F(t), G(t)) + bold(C) $
  - A definite integral gives a vector: \ $bold(r)(b) = bold(r)(a) + integral_a^b bold(r)'(t) dif t$. Given $bold(r)'(t)$ and $bold(r)(0)$, find $C_1$ and $C_2$ one at a time.
]
#qr([Top mistakes])[
  - $display((dif x)/(dif t)) slash display((dif y)/(dif t))$ for the slope; not dividing by $display((dif x)/(dif t))$ in $display((dif^2 y)/(dif x^2))$.
  - Leaving out the starting position, or $+ bold(C)$.
  - Speed as a vector, or acceleration as a number.
  - Reading $display((dif r)/(dif theta))$ as the slope of a polar curve.
]
])
#pagebreak()
#grid(columns: (1fr, 1fr), column-gutter: 12pt,
[
#qr([Motion in the plane (Lessons 7 and 8)])[
  A *particle* at $(x(t), y(t))$ has position vector $bold(r)(t) = vt(x(t), y(t))$,
  $ bold(v)(t) = vt(x'(t), y'(t)), quad bold(a)(t) = vt(x''(t), y''(t)), $
  $ "speed" = norm(bold(v)(t)) = sqrt((x'(t))^2 + (y'(t))^2). $
  - Speed is a number, never negative; $bold(v)$ and $bold(a)$ are vectors.
  - Right if $x' > 0$, left if $x' < 0$; up if $y' > 0$, down if $y' < 0$. At rest only when $x' = y' = 0$. Straight up or down: $x' = 0$, $y' != 0$.
  - *Speed increasing* when $x' x'' + y' y'' > 0$, decreasing when $< 0$, because $display(dif/(dif t)) ("speed") = display((x' x'' + y' y'')/"speed")$.
  - *Position:* $inline(x(b) = x(a) + integral_a^b x'(t) dif t)$; the same for $y$. *Displacement:* $inline(vt(integral_a^b x'(t) dif t, integral_a^b y'(t) dif t))$.
  - *Total distance* $= inline(integral_a^b sqrt((x'(t))^2 + (y'(t))^2) dif t)$: the arc length if the path is traced once, and at least the length of the displacement.
  - Distance from the origin: $sqrt((x(t))^2 + (y(t))^2)$.
]
#qr([Polar coordinates (Lesson 9)])[
  The polar point $(r, theta)$: from the *pole* (origin), turn $theta$ from the *polar axis* (positive $x$-axis) and go out $r$. Negative $r$: go the opposite way.
  $ x = r cos theta, quad y = r sin theta, quad r^2 = x^2 + y^2, quad tan theta = y/x $
  - Pick $theta$ in the right quadrant. $(r, theta + 2 pi)$ and $(-r, theta + pi)$ name the same point.
  - $r = 3$: $x^2 + y^2 = 9$. $theta = display(pi/4)$: $y = x$. $r cos theta = 3$: $x = 3$. $r = 2 sin theta$: multiply by $r$: $x^2 + (y - 1)^2 = 1$.
]
#qr([Standard polar curves (Lesson 9)])[
  - *Circles:* $r = a$; $r = 2a cos theta$ and $r = 2a sin theta$ (through the pole, traced once on $0 <= theta <= pi$).
  - *Cardioid:* $r = 1 + cos theta$, $r = 2 - 2 sin theta$. *Limaçon* with an inner loop: $r = 1 + 2 cos theta$ ($r < 0$ on the loop).
  - *Rose* $r = a cos(n theta)$ or $a sin(n theta)$: $n$ odd, $n$ petals ($0 <= theta <= pi$); $n$ even, $2n$ petals ($0 <= theta <= 2 pi$). *Spiral* $r = theta$.
]
],
[
#qr([Slopes of polar curves (Lesson 10)])[
  $r = f(theta)$ is the parametric curve $x = f(theta) cos theta$, $y = f(theta) sin theta$. By the product rule:
  $ (dif x)/(dif theta) = f'(theta) cos theta - f(theta) sin theta $
  $ (dif y)/(dif theta) = f'(theta) sin theta + f(theta) cos theta $
  $ (dif y)/(dif x) = display((dif y)/(dif theta)) slash display((dif x)/(dif theta)) $
  - Tangent line: change the point to $x$ and $y$ first.
  - Horizontal: $display((dif y)/(dif theta)) = 0$, $display((dif x)/(dif theta)) != 0$. \ Vertical: $display((dif x)/(dif theta)) = 0$, $display((dif y)/(dif theta)) != 0$.
  - At the pole: if $f(alpha) = 0$ and $f'(alpha) != 0$, the curve leaves the pole along the line $theta = alpha$.
  - $display((dif r)/(dif theta))$ is *not* the slope. If $r > 0$, $display((dif r)/(dif theta)) > 0$ means moving away from the pole and $< 0$ toward it. If $r < 0$ the meaning flips (distance $abs(r)$).
  - $display((dif y)/(dif theta)) > 0$: the point moves up; $display((dif x)/(dif theta)) > 0$: it moves right.
]
#qr([Polar area (Lessons 11 and 12)])[
  A slice with radius $r$ and angle $Delta theta$ has area $display(1/2) r^2 Delta theta$, so the region between the rays $theta = alpha$ and $theta = beta$ has area
  $ A = 1/2 integral_alpha^beta r^2 dif theta. $
  Inside $r = R(theta)$ and outside $r = r(theta)$:
  $ A = 1/2 integral_alpha^beta ((R(theta))^2 - (r(theta))^2) dif theta, $
  *not* $display(1/2) integral (R - r)^2 dif theta$.
  - *Limits:* where $r = 0$ (a petal or a loop), or where the curves meet (set the two $r$'s equal). *Check the pole too:* both curves can pass through it at different $theta$.
  - Use $cos^2 theta = display((1 + cos 2 theta)/2)$, $sin^2 theta = display((1 - cos 2 theta)/2)$, and symmetry.
  - Traced twice: $r = 2 cos theta$ on $[0, 2 pi]$ gives $2 pi$, twice the true area $pi$.
]
])
