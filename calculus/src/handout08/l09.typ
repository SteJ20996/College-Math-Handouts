#import "tpl.typ": *

#lesson(9, [Volume with Disc Method: Revolving Around the $x$- or $y$-Axis], [Goal: find the volume of a solid made by spinning a flat region around the #box[$x$-axis] or the #box[$y$-axis], by cutting it into thin discs and adding them with an integral.], newpage: false)

== Solids of revolution

Take a flat region and spin it all the way around a line, like a door turning on its hinge. The region sweeps out a solid. Spin a rectangle around one of its sides and you get a cylinder. Spin a right triangle around one of its legs and you get a cone. Spin a half disc around its straight edge and you get a ball.

#defbox(title: "Solid of revolution")[
  #set par(justify: false)
  A *solid of revolution* is the solid made by turning a flat region one full turn around a line. The line is the *axis of revolution*. In our pictures the axis is drawn as a red dashed line.
]

In Lessons 7 and 8 you cut a solid into thin slabs, found the volume of one slab, and added the slabs with an integral. We do the same here. The only new thing is the shape of a slab. Cut a solid of revolution straight across the axis, and every slice is a circle. A thin slice is a *disc*: a very short cylinder, like a coin.

#grid(columns: (1fr, 1fr), column-gutter: 12pt, align: horizon,
  fig("p09_region1", width: 92%, caption: [The region under $y = sqrt(x)$ on $[0, 4]$ with one thin strip. Its height is the radius $R$.]),
  fig("p09_solid1", width: 90%, caption: [Spin the region about the #box[$x$-axis]. The strip sweeps out one disc (orange).]),
)

== The disc method about the #box[$x$-axis]

Let $f(x) >= 0$ on $[a, b]$. Spin the region under $y = f(x)$, above the #box[$x$-axis], from $x = a$ to $x = b$, around the #box[$x$-axis]. Look at one thin vertical strip of the region at $x$, of width $Delta x$ (figure above).

- When the strip turns around the #box[$x$-axis], it sweeps out a disc.
- The *radius* $R$ of the disc is the distance from the axis to the far end of the strip. The strip goes from the axis up to the curve, so $R(x) = f(x)$.
- The disc is a cylinder of radius $R(x)$ and thickness $Delta x$. A cylinder has volume (area of the circle) $times$ (thickness), so one disc has volume $pi R(x)^2 Delta x$.

Add the discs: $sum pi R(x_i)^2 Delta x$. This is a Riemann sum (Handout 6). As the discs get thinner, the sum becomes an integral.

#keybox(title: [Disc method, axis = #box[$x$-axis]])[
  #set par(justify: false)
  $ V = pi integral_a^b R(x)^2 dif x, quad "where" R(x) = f(x) "is the distance from the axis to the curve." $
  *Steps.* (1) Sketch the region, the axis, and one strip that stands across the axis. (2) Find $R$, the length of the strip. (3) Find the limits $a$ and $b$. (4) Square $R$, integrate, and keep the $pi$.
]

#example("9.1", [Spinning $y = sqrt(x)$])[
  The region bounded by $y = sqrt(x)$, the #box[$x$-axis], and $x = 4$ is revolved about the #box[$x$-axis]. Find the volume of the solid.

  #sol[ The strip at $x$ goes from the axis up to the curve, so $R(x) = sqrt(x)$. The region runs from $x = 0$ to $x = 4$.
  $ V = pi integral_0^4 (sqrt(x))^2 dif x = pi integral_0^4 x dif x = pi [x^2/2]_0^4 = pi dot 8 = 8 pi approx 25.133 "cubic units". $
  This is the solid in the figure above.]
]

#example("9.2", [Square the whole radius])[
  The region bounded by $y = x^2$, the #box[$x$-axis], and $x = 2$ is revolved about the #box[$x$-axis]. Find the volume.

  #sol[ $R(x) = x^2$, so $R(x)^2 = (x^2)^2 = x^4$. The region runs from $x = 0$ to $x = 2$.
  $ V = pi integral_0^2 x^4 dif x = pi [x^5/5]_0^2 = (32 pi)/5 approx 20.106 "cubic units". $]
]

#check("9.1")[
  #block(sticky: true, below: 1.05em)[Each region is revolved about the #box[$x$-axis]. Find the volume.]
  + The region bounded by $y = 2x$, the #box[$x$-axis], and $x = 3$.
  + The region bounded by $y = x^3$, the #box[$x$-axis], and $x = 1$.
  + The region under $y = 1/x$ from $x = 1$ to $x = 3$, above the #box[$x$-axis].
  + The region under $y = x^2 + 1$ from $x = 0$ to $x = 1$, above the #box[$x$-axis]. (Expand $(x^2 + 1)^2$ first.)
]

== Checking the formula with solids you know

#grid(columns: (1fr, 38%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  The disc method should give the volume formulas you learned in geometry. Let us test it on a cone and on a ball.

  *A cone.* The line $y = display(r/h) x$ goes from $(0, 0)$ to $(h, r)$. The region under it, above the #box[$x$-axis], from $x = 0$ to $x = h$, is a right triangle. Spin it about the #box[$x$-axis]. The leg on the #box[$x$-axis] is the axis of the cone, and the far edge at $x = h$ sweeps out a circle of radius $r$. So we get a cone of radius $r$ and height $h$ (figure).

  *A ball.* The curve $y = sqrt(r^2 - x^2)$ is the top half of the circle $x^2 + y^2 = r^2$. Spin the half disc under it about the #box[$x$-axis] and you get a ball (a *sphere* and its inside) of radius $r$.
], fig("p09_cone", width: 100%, caption: [The triangle under $y = display(r/h) x$ sweeps out a cone.]))

#example("9.3", [The cone and the ball])[
  Use the disc method to find (a) the volume of a cone of radius $r$ and height $h$, (b) the volume of a ball of radius $r$.

  #sol[ (a) $R(x) = display(r/h) x$ for $0 <= x <= h$. The numbers $r$ and $h$ are constants.
  $ V = pi integral_0^h (r^2/h^2) x^2 dif x = (pi r^2)/h^2 [x^3/3]_0^h = (pi r^2)/h^2 dot h^3/3 = 1/3 pi r^2 h. $
  This is the cone formula from geometry.
  \
  (b) $R(x) = sqrt(r^2 - x^2)$ for $-r <= x <= r$, so $R(x)^2 = r^2 - x^2$ (the square root goes away).
  $ V = pi integral_(-r)^r (r^2 - x^2) dif x = pi [r^2 x - x^3/3]_(-r)^r = pi (2 r^3 - (2 r^3)/3) = 4/3 pi r^3. $
  This is the ball formula from geometry.]
]

#check("9.2")[
  + Spin the region under $y = r$ (a constant) from $x = 0$ to $x = h$ about the #box[$x$-axis]. What solid is it? Show that the disc method gives $pi r^2 h$.
  + Spin the region under $y = display(3/4) x$ from $x = 0$ to $x = 4$ about the #box[$x$-axis]. Find the volume with an integral, and check it with the cone formula.
  + Spin the region under $y = sqrt(4 - x^2)$ from $x = 0$ to $x = 2$ about the #box[$x$-axis]. Find the volume. What part of a ball is it?
  + Spin the region under $y = x + 1$ from $x = 0$ to $x = 2$ about the #box[$x$-axis]. Find the volume.
]

== Curves from other families

Any function you can integrate after squaring works the same way. Be careful with the square: $(e^x)^2 = e^(2x)$, not $e^(x^2)$, and $(sec x)^2 = sec^2 x$.

#example("9.4", [Exponential and secant])[
  Each region is revolved about the #box[$x$-axis]. Find the volume.
  (a) The region under $y = e^x$ from $x = 0$ to $x = 1$. #h(1em) (b) The region under $y = sec x$ from $x = 0$ to $x = display(pi/4)$.

  #sol[ (a) $R(x)^2 = (e^x)^2 = e^(2x)$, and $integral e^(2x) dif x = display(1/2) e^(2x) + C$.
  $ V = pi integral_0^1 e^(2x) dif x = pi [1/2 e^(2x)]_0^1 = (pi (e^2 - 1))/2 approx 10.036 "cubic units". $
  (b) $R(x)^2 = sec^2 x$, and $tan x$ is an antiderivative of $sec^2 x$ (Handout 6).
  $ V = pi integral_0^(pi/4) sec^2 x dif x = pi [tan x]_0^(pi/4) = pi (1 - 0) = pi approx 3.142 "cubic units". $]
]

#check("9.3")[
  Each region is revolved about the #box[$x$-axis]. Find the volume.
  + The region under $y = sqrt(sin x)$ from $x = 0$ to $x = pi$.
  + The region under $y = e^(x/2)$ from $x = 0$ to $x = 2$.
  + The region under $y = display(1/sqrt(1 + x^2))$ from $x = 0$ to $x = 1$.
  + The region under $y = sqrt(x) e^(x^2)$ from $x = 0$ to $x = 1$. (Use #box[$u$-substitution].)
]

== Revolving about the #box[$y$-axis]

Now spin a region around the #box[$y$-axis]. Cut the solid straight across the #box[$y$-axis]: the slices are horizontal discs, stacked up the #box[$y$-axis] like coins. So the strips are *horizontal*, with thickness $Delta y$, and everything is written in $y$.

- The radius of the disc at height $y$ is the distance from the #box[$y$-axis] to the curve. That distance is the #box[$x$-value] of the curve. So write the curve as $x = g(y)$; then $R(y) = g(y)$.
- The limits are #box[$y$-values]: the lowest and highest $y$ of the region.

#keybox(title: [Disc method, axis = #box[$y$-axis]])[
  #set par(justify: false)
  $ V = pi integral_c^d R(y)^2 dif y, quad "where" R(y) = g(y) "is the distance from the" y"-axis to the curve" x = g(y). $
]

#grid(columns: (1fr, 1fr), column-gutter: 12pt, align: horizon,
  fig("p09_yregion", width: 66%, caption: [Horizontal strip at height $y$: it goes from the #box[$y$-axis] to $x = sqrt(y)$.]),
  fig("p09_ysolid", width: 85%, caption: [Spin about the #box[$y$-axis]. Each strip sweeps out a flat disc.]),
)

#example("9.5", [A bowl])[
  The region bounded by $y = x^2$, the #box[$y$-axis], and $y = 4$ (in the first quadrant) is revolved about the #box[$y$-axis]. Find the volume.

  #sol[ *Rewrite the curve in $y$.* For $x >= 0$, $y = x^2$ means $x = sqrt(y)$. So $R(y) = sqrt(y)$.
  \
  *Limits in $y$.* The region goes from $y = 0$ (the point $(0, 0)$) up to $y = 4$.
  $ V = pi integral_0^4 (sqrt(y))^2 dif y = pi integral_0^4 y dif y = pi [y^2/2]_0^4 = 8 pi approx 25.133 "cubic units". $
  This is the same number as in Example 9.1. That is no accident: this region is the region of Example 9.1 reflected in the line $y = x$, and the axis is reflected too.]
]

#example("9.6", [A fractional exponent])[
  The region bounded by $y = x^3$, the #box[$y$-axis], and $y = 8$ is revolved about the #box[$y$-axis]. Find the volume.

  #sol[ $y = x^3$ means $x = root(3, y) = y^(1/3)$. So $R(y) = y^(1/3)$ and $R(y)^2 = y^(2/3)$. The region goes from $y = 0$ to $y = 8$.
  $ V = pi integral_0^8 y^(2/3) dif y = pi [3/5 y^(5/3)]_0^8 = pi dot 3/5 dot 32 = (96 pi)/5 approx 60.319 "cubic units". $
  Here $8^(5/3) = (root(3, 8))^5 = 2^5 = 32$.]
]

#check("9.4")[
  Each region is revolved about the #box[$y$-axis]. Find the volume.
  + The region bounded by $y = 2x$, the #box[$y$-axis], and $y = 6$. Check your answer with the cone formula.
  + The region bounded by $x = y^2$, the #box[$y$-axis], and $y = 3$.
  + The region bounded by $y = ln x$, the #box[$y$-axis], $y = 0$, and $y = 1$. (Write $x$ in terms of $y$.)
  + The region bounded by $x = 2y - y^2$ and the #box[$y$-axis]. (First find where the curve meets the #box[$y$-axis].)
]

#warnbox[
  - *Forgetting $pi$.* The integral $integral_a^b R(x)^2 dif x$ alone is not the volume. Each disc is $pi R^2 Delta x$.
  - *Squaring part of the radius.* $(x^2 + 1)^2 = x^4 + 2x^2 + 1$, not $x^4 + 1$. And $(e^x)^2 = e^(2x)$, not $e^(x^2)$.
  - *Squaring after integrating.* $pi (integral_a^b R(x) dif x)^2$ is wrong. Square $R$ first, then integrate.
  - *Mixing $x$ and $y$.* About the #box[$y$-axis] the discs are horizontal: write $R$ in terms of $y$ and use #box[$y$-limits]. Using $R = x^2$ with $dif y$, or #box[$x$-limits] with $dif y$, gives a wrong answer.
  - *Using the diameter.* $R$ goes from the axis to the edge of the region, not across the whole solid.
]

#practice(9)[
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
  Revolve about the #box[$x$-axis] and find the volume.
  + Under $y = sqrt(x)$, from $x = 0$ to $x = 9$.
  + Under $y = x^2$, from $x = 0$ to $x = 1$.
  + Under $y = display(1/sqrt(x))$, from $x = 1$ to $x = 4$.
  ],
  [
  #set enum(start: 4)
  #v(1.25em)
  + Under $y = 3x - x^2$, above the #box[$x$-axis].
  + Under $y = e^(-x)$, from $x = 0$ to $x = 2$.
  + Under $y = sqrt(cos x)$, from $x = 0$ to $x = display(pi/2)$.
  ])
  #set enum(start: 7)
  + The region bounded by $y = x^4$, the #box[$y$-axis], and $y = 16$ is revolved about the #box[$y$-axis]. Find the volume.
  + The region bounded by $x = 4 - y^2$ and the #box[$y$-axis] is revolved about the #box[$y$-axis]. Find the volume.
  + The region bounded by $y = 1/x$, the #box[$y$-axis], $y = 1$, and $y = 3$ is revolved about the #box[$y$-axis]. Find the volume.
  + Use the disc method to show that a ball of radius $5$ has volume $display((500 pi)/3)$. Start from $y = sqrt(25 - x^2)$.
  + #calc The region under $y = e^(-x^2)$ from $x = 0$ to $x = 1$ is revolved about the #box[$x$-axis]. Write the integral and find the volume.
  + A student spins the region under $y = x$ from $x = 0$ to $x = 2$ about the #box[$x$-axis] and writes $V = pi (integral_0^2 x dif x)^2 = 4 pi$. Explain the mistake and find the correct volume.
  + #block(breakable: false)[*AP style.* The region bounded by the graph of $y = sqrt(x - 1)$, the #box[$x$-axis], and the line $x = 5$ is revolved about the #box[$x$-axis]. What is the volume of the solid?
    #choices([$4 pi$], [$8 pi$], [$16 pi$], [$display((64 pi)/3)$])]
  + *AP style.* Let $R$ be the region bounded by the graph of $f(x) = 2 + sin x$, the #box[$x$-axis], and the lines $x = 0$ and $x = pi$. \
    (a) Find the area of $R$. \
    (b) Write an integral expression for the volume of the solid made when $R$ is revolved about the #box[$x$-axis]. \
    (c) #calc Find the volume in part (b).
]
