#import "tpl.typ": *

#lesson(11, [Area of a Polar Region], [Goal: find the area of a region bounded by a polar curve $r = f(theta)$ and two rays from the pole with the integral $A = display(1/2) integral_alpha^beta r^2 dif theta$, choose the limits of integration, and avoid counting a region twice.], newpage: false)

== The area of a slice of a circle

In Handout 8 we found areas by cutting a region into thin *rectangles*. A polar curve is drawn by a ray that turns around the pole, so a better shape here is a thin *slice of a circle*, like a slice of pizza. Such a slice is called a *sector*. A sector is the part of a circle between two radii (two segments from the center to the circle). It has a radius $r$ and a central angle $theta$, measured in radians.

A whole circle has area $pi r^2$ and a full turn of angle $2 pi$. A sector with angle $Delta theta$ is the fraction $display((Delta theta)/(2 pi))$ of the whole circle, so its area is
$ (Delta theta)/(2 pi) dot pi r^2 = 1/2 r^2 Delta theta. $

#keybox(title: "Area of a sector")[
  #set par(justify: false)
  A sector of a circle with radius $r$ and central angle $theta$ (in radians) has area $display(1/2) r^2 theta$.
]

#example("11.1", [Areas of sectors])[
  (a) Find the area of a sector with radius $4$ and central angle $display(pi/3)$.
  \
  (b) Check the rule on a whole circle of radius $5$.
  \
  (c) A sector has radius $2$ and area $pi$. Find its central angle.

  #sol[ (a) $display(1/2) r^2 theta = display(1/2) dot 16 dot display(pi/3) = display((8 pi)/3) approx 8.378$.
  \
  (b) A whole circle is a sector with angle $2 pi$: $display(1/2) dot 25 dot 2 pi = 25 pi$, which is $pi r^2$. The rule works.
  \
  (c) $display(1/2) dot 4 dot theta = pi$, so $2 theta = pi$ and $theta = display(pi/2)$. The sector is a quarter of the circle.]
]

#check("11.1")[
  + Find the area of a sector with radius $3$ and central angle $display(pi/2)$.
  + Find the area of a sector with radius $10$ and central angle $display(pi/6)$.
  + A sector has radius $2$ and area $3$. Find its central angle.
  + A sector has central angle $1$ radian and area $8$. Find its radius.
]

== The polar area formula

#grid(columns: (1fr, 40%), column-gutter: 14pt, align: horizon, [
#set par(justify: false)
Now take a polar curve $r = f(theta)$ and two rays $theta = alpha$ and $theta = beta$ from the pole, with $alpha < beta$. They bound a region: the points swept over by the ray from the pole to the curve as $theta$ turns from $alpha$ to $beta$. Cut the angle from $alpha$ to $beta$ into $n$ small angles $Delta theta$. Each thin piece of the region is almost a sector with radius $f(theta_k)$, where $theta_k$ is an angle inside that piece. Its area is about $display(1/2) (f(theta_k))^2 Delta theta$.
], fig("p11_slices", width: 100%, caption: [The region is cut into thin slices. Each one is almost a sector.]))

Adding the slices gives a Riemann sum (Handout 6):
$ sum_(k = 1)^n 1/2 (f(theta_k))^2 Delta theta. $
As $n -> oo$, the slices get thinner, the sum gets closer to the true area, and it becomes a definite integral.

#defbox(title: "Area of a polar region")[
  #set par(justify: false)
  Let $f$ be continuous for $alpha <= theta <= beta$, with $beta - alpha <= 2 pi$. The area of the region bounded by the curve $r = f(theta)$ and the rays $theta = alpha$ and $theta = beta$ is
  $ A = 1/2 integral_alpha^beta r^2 dif theta = 1/2 integral_alpha^beta (f(theta))^2 dif theta. $
  We use the letter $A$ for area. The integral is in $theta$, so the limits $alpha$ and $beta$ are *angles*.
]

Two things are worth noticing. First, the formula squares $r$, so a negative $r$ still gives a positive area. Second, the factor $display(1/2)$ comes from the sector rule, so never drop it.

*A quick test.* The circle $r = 3$ is traced once for $0 <= theta <= 2 pi$:
$ A = 1/2 integral_0^(2 pi) 3^2 dif theta = 1/2 dot 9 dot 2 pi = 9 pi, $
which is $pi r^2$ for radius $3$. The formula works.

#example("11.2", [The spiral $r = theta$])[
  Find the area of the region bounded by the spiral $r = theta$ and the rays $theta = 0$ and $theta = pi$.

  #sol[ Here $f(theta) = theta$, $alpha = 0$, and $beta = pi$. No identity is needed, only the power rule:
  $ A = 1/2 integral_0^pi theta^2 dif theta = 1/2 [theta^3/3]_0^pi = pi^3/6 approx 5.168. $
  The spiral starts at the pole when $theta = 0$ and ends at the polar point $(pi, pi)$, which is $(-pi, 0)$ in #box[$x y$-coordinates].]
]

Most polar curves have $sin theta$ or $cos theta$ in them, and then $r^2$ has $sin^2 theta$ or $cos^2 theta$. To integrate these, use the power-reducing identities from the Toolkit:
$ sin^2 theta = (1 - cos 2 theta)/2, quad cos^2 theta = (1 + cos 2 theta)/2. $

#example("11.3", [The circle $r = 2 sin theta$])[
  (a) Find the area inside the circle $r = 2 sin theta$.
  \
  (b) A student computes $display(1/2) integral_0^(2 pi) (2 sin theta)^2 dif theta$ and gets $2 pi$. Explain the mistake.

  #sol[ (a) In Lesson 9 we saw that $r = 2 sin theta$ is the circle $x^2 + (y - 1)^2 = 1$, and that it is traced once for $0 <= theta <= pi$. So
  $ A = 1/2 integral_0^pi 4 sin^2 theta dif theta = 2 integral_0^pi (1 - cos 2 theta)/2 dif theta = [theta - (sin 2 theta)/2]_0^pi = pi. $
  This matches the area of a circle of radius $1$: $pi dot 1^2 = pi$.
  \
  (b) For $pi < theta < 2 pi$, $sin theta < 0$, so $r < 0$, and the points land on the *same* circle again. The curve is traced twice, so the integral from $0$ to $2 pi$ counts the area twice: $2 pi = 2 dot pi$.]
]

#keybox(title: "Traced once")[
  #set par(justify: false)
  The formula counts every slice it passes over. If the curve goes over the same points twice for $alpha <= theta <= beta$, the integral counts the area twice. Before you integrate, find a $theta$-interval on which the region is traced exactly once.
]

#check("11.2")[
  + Use the formula to find the area inside the circle $r = 5$. Check with $pi r^2$.
  + Find the area of the region bounded by $r = 2$ and the rays $theta = 0$ and $theta = display(pi/3)$. Explain why it is a sector.
  + Find the area of the region bounded by the spiral $r = 2 theta$ and the rays $theta = 0$ and $theta = display(pi/2)$.
  + Find the area inside the circle $r = 4 cos theta$, which is traced once for $-display(pi/2) <= theta <= display(pi/2)$. Check with the radius of the circle.
]

== Finding the limits: cardioids and petals

The hardest part of a polar area question is often the limits $alpha$ and $beta$. Here is a plan.

#keybox(title: "Choosing the limits")[
  #set par(justify: false)
  + *Sketch the curve* (Lesson 9) and shade the region.
  + *Find where $r = 0$.* At those angles the curve passes through the pole. A petal or a loop starts and ends at the pole, so its limits are two angles where $r = 0$ next to each other.
  + *Trace the region once.* Pick $alpha$ and $beta$ so the ray sweeps the region exactly one time.
  + *Use symmetry* when it makes the integral easier: find the area of one half and double it.
]

#example("11.4", [The cardioid $r = 1 + cos theta$])[
  #grid(columns: (1fr, 30%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  Find the area inside the cardioid $r = 1 + cos theta$.

  #sol[ The cardioid (Lesson 9) is traced once for $0 <= theta <= 2 pi$. It is symmetric about the polar axis, because $cos(-theta) = cos theta$. The top half is traced for $0 <= theta <= pi$ (dark in the figure), so the area is twice the area of the top half.]
  ], fig("p11_cardioid", width: 100%, caption: [The top half (dark) is traced for $0 <= theta <= pi$.]))
  First expand and use the identity for $cos^2 theta$:
  $ (1 + cos theta)^2 = 1 + 2 cos theta + cos^2 theta = 3/2 + 2 cos theta + (cos 2 theta)/2. $
  Then
  $ A = 2 dot 1/2 integral_0^pi (1 + cos theta)^2 dif theta = [(3 theta)/2 + 2 sin theta + (sin 2 theta)/4]_0^pi = (3 pi)/2 approx 4.712. $
  Without symmetry, $display(1/2) integral_0^(2 pi) (1 + cos theta)^2 dif theta = display(1/2) dot 3 pi = display((3 pi)/2)$, the same answer.
]

#example("11.5", [One petal of the rose $r = cos 2 theta$])[
  #grid(columns: (1fr, 27%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  (a) Find the area of one petal of the rose $r = cos 2 theta$. #h(0.5em) (b) Find the area inside all four petals.

  #sol[ (a) A petal starts and ends at the pole. Solve $r = 0$: $cos 2 theta = 0$ when $2 theta = plus.minus display(pi/2)$, so $theta = plus.minus display(pi/4)$. Between these angles, $r > 0$ and the ray sweeps the petal on the right (shaded) once.]
  ], fig("p11_petal", width: 100%, caption: [One petal lies between $theta = -display(pi/4)$ and $theta = display(pi/4)$.]))
  $ A = 1/2 integral_(-pi/4)^(pi/4) cos^2 2 theta dif theta = 1/2 integral_(-pi/4)^(pi/4) (1 + cos 4 theta)/2 dif theta = 1/4 [theta + (sin 4 theta)/4]_(-pi/4)^(pi/4) = 1/4 dot pi/2 = pi/8. $
  Here the identity is used with $2 theta$ in place of $theta$: $cos^2 2 theta = display((1 + cos 4 theta)/2)$.
  \
  (b) The four petals have the same size, so the total area is $4 dot display(pi/8) = display(pi/2) approx 1.571$. Note that $r = cos 2 theta$ needs the whole interval $0 <= theta <= 2 pi$ to draw all four petals (Lesson 9), so here $display(1/2) integral_0^(2 pi) cos^2 2 theta dif theta = display(pi/2)$ is also correct.
]

#check("11.3")[
  + Find the area inside the cardioid $r = 1 - cos theta$.
  + Find the area inside the cardioid $r = 2 + 2 cos theta$.
  + For the rose $r = sin 3 theta$, find two angles next to each other where $r = 0$, and find the area of one petal.
  + Find the total area inside the three petals of $r = sin 3 theta$. (Remember from Lesson 9 that this rose is traced once for $0 <= theta <= pi$.)
  + Find the area of one petal of $r = 2 cos 2 theta$.
]

== Calculator questions and the inner loop

On the AP exam, polar area is often a calculator part. Write the integral with its limits, then let the calculator find its value. Use radian mode and give three decimal places.

#example("11.6", [Two calculator areas])[
  #calc (a) Find the area of the region bounded by $r = 4 + theta cos theta$ and the rays $theta = 0$ and $theta = pi$.
  \
  (b) Find the area inside the curve $r = 4 - 2 sin theta$.

  #sol[ (a) $A = display(1/2) integral_0^pi (4 + theta cos theta)^2 dif theta approx 20.109$.
  \
  (b) Here $r >= 4 - 2 = 2 > 0$ for every $theta$, so the curve never reaches the pole, and it is traced once for $0 <= theta <= 2 pi$:
  $ A = 1/2 integral_0^(2 pi) (4 - 2 sin theta)^2 dif theta approx 56.549. $
  *Check by hand.* $(4 - 2 sin theta)^2 = 16 - 16 sin theta + 4 sin^2 theta$. Over a full turn, $integral sin theta dif theta = 0$ and $integral sin^2 theta dif theta = pi$, so $A = display(1/2) (32 pi + 4 pi) = 18 pi approx 56.549$.]
]

#example("11.7", [Going further: the inner loop of $r = 1 + 2 cos theta$])[
  #grid(columns: (1fr, 33%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  Find the area inside the inner loop of the limaçon $r = 1 + 2 cos theta$.

  #sol[ In Lesson 9 we saw that $r < 0$ for $display((2 pi)/3) < theta < display((4 pi)/3)$, and this part of the curve is the inner loop. At both ends $r = 1 + 2 cos theta = 0$, because $cos theta = -display(1/2)$. So the loop is traced once from $alpha = display((2 pi)/3)$ to $beta = display((4 pi)/3)$.]
  ], fig("p11_loop", width: 100%, caption: [The inner loop is drawn while $r < 0$.]))
  First, $(1 + 2 cos theta)^2 = 1 + 4 cos theta + 4 cos^2 theta = 3 + 4 cos theta + 2 cos 2 theta$. Then
  $ A = 1/2 [3 theta + 4 sin theta + sin 2 theta]_((2 pi)/3)^((4 pi)/3). $
  At $display((4 pi)/3)$ the bracket is $4 pi - 2 sqrt(3) + display(sqrt(3)/2)$. At $display((2 pi)/3)$ it is $2 pi + 2 sqrt(3) - display(sqrt(3)/2)$. The difference is $2 pi - 3 sqrt(3)$, so
  $ A = 1/2 (2 pi - 3 sqrt(3)) = pi - (3 sqrt(3))/2 approx 0.544. $
]

#check("11.4")[
  + A student finds the area inside the circle $r = 2 cos theta$ as $display(1/2) integral_0^(2 pi) 4 cos^2 theta dif theta = 2 pi$. What is the true area, and what went wrong?
  + #calc Find the area of the region bounded by $r = sqrt(theta) + 1$ and the rays $theta = 0$ and $theta = display(pi/2)$.
  + #calc Find the area inside the curve $r = 3 + cos 2 theta$.
  + Write, but do not evaluate, an integral for the area inside the inner loop of $r = 1 - 2 sin theta$. (Hint: $r < 0$ when $sin theta > display(1/2)$.)
]

#warnbox[
  - *Dropping the $display(1/2)$.* The area is $display(1/2) integral r^2 dif theta$, not $integral r^2 dif theta$. The $display(1/2)$ comes from the sector rule $display(1/2) r^2 Delta theta$.
  - *Forgetting to square.* $display(1/2) integral_0^pi (1 + cos theta) dif theta$ is not an area. The integrand is $r^2$, and $(1 + cos theta)^2$ has a middle term: $1 + 2 cos theta + cos^2 theta$.
  - *Integrating $cos^2 theta$ as $display((cos^3 theta)/3)$.* The power rule does not work on $cos^2 theta$, because the inside is not $theta$. Use the identity $cos^2 theta = display((1 + cos 2 theta)/2)$ first.
  - *Counting a region twice.* $r = 2 sin theta$ and $r = 2 cos theta$ are traced once for an interval of length $pi$. An integral from $0$ to $2 pi$ doubles the area.
  - *Using $x$-values as limits.* The limits are angles. For one petal of $r = cos 2 theta$ they are $-display(pi/4)$ and $display(pi/4)$, the angles where $r = 0$.
]

#practice(11)[
  + Find the area of a sector with radius $5$ and central angle $display((2 pi)/5)$.
  + Find the area of the region bounded by $r = 4$ and the rays $theta = display(pi/6)$ and $theta = display(pi/2)$.
  + Find the area of the region bounded by the spiral $r = 3 theta$ and the rays $theta = 0$ and $theta = display(pi/3)$.
  + Find the area of the region bounded by $r = e^theta$ and the rays $theta = 0$ and $theta = display(pi/2)$.
  + Use the polar area formula to find the area inside the circle $r = 8 sin theta$. Check your answer with $pi R^2$, where $R$ is the radius of the circle.
  + Find the area inside the cardioid $r = 2 - 2 cos theta$.
  + Find the area of one petal of the rose $r = 3 sin 2 theta$.
  + The rose $r = cos 3 theta$ has three petals. (a) Find the total area inside the three petals. (b) Explain why $display(1/2) integral_0^(2 pi) cos^2 3 theta dif theta$ gives the wrong answer.
  + Find the area of the part of the cardioid $r = 1 + cos theta$ that lies in the first quadrant, that is, for $0 <= theta <= display(pi/2)$.
  + The curve $r^2 = 4 cos 2 theta$ is called a *lemniscate*. It has two loops, and the right loop is drawn for $-display(pi/4) <= theta <= display(pi/4)$. Find the area inside the right loop. (Hint: $r^2$ is already given.)
  + Write, but do not evaluate, an integral for the area of one petal of $r = 4 cos 5 theta$.
  + #calc Find the area of the region bounded by $r = theta + cos theta$ and the rays $theta = 0$ and $theta = display(pi/2)$.
  + Find the area inside the inner loop of the limaçon $r = 2 + 4 cos theta$.
  + #block(breakable: false)[*AP style.* Which integral gives the area of the region enclosed by the curve $r = 3 + 2 cos theta$?
    #choices2([$display(1/2) integral_0^pi (3 + 2 cos theta)^2 dif theta$], [$display(1/2) integral_0^(2 pi) (3 + 2 cos theta) dif theta$], [$display(1/2) integral_0^(2 pi) (3 + 2 cos theta)^2 dif theta$], [$integral_0^(2 pi) (3 + 2 cos theta)^2 dif theta$])]
]
