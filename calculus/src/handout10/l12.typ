#import "tpl.typ": *

#lesson(12, [Area Between Two Polar Curves and AP Questions], [Goal: find the area inside one polar curve and outside another, find where two polar curves meet (the pole included), find the area inside both curves, and answer AP questions that mix polar area with the slopes and rates of Lesson 10.], newpage: false)

== Inside one curve and outside another

In Handout 8 the area between two graphs was "top minus bottom". For polar curves the idea is "outer minus inner". Suppose that for $alpha <= theta <= beta$ the curve $r = R(theta)$ is farther from the pole than the curve $r = r(theta)$, with $R(theta) >= r(theta) >= 0$. We use the capital letter $R$ for the *outer* curve, the one with the bigger radius. The region between them is everything inside the outer curve and outside the inner curve.

The area inside the outer curve is $display(1/2) integral_alpha^beta (R(theta))^2 dif theta$. The area inside the inner curve is $display(1/2) integral_alpha^beta (r(theta))^2 dif theta$. Subtract.

#keybox(title: "Area between two polar curves")[
  #set par(justify: false)
  If $R(theta) >= r(theta) >= 0$ for $alpha <= theta <= beta$, the area of the region inside $r = R(theta)$ and outside $r = r(theta)$ is
  $ A = 1/2 integral_alpha^beta ((R(theta))^2 - (r(theta))^2) dif theta. $
  Square each radius first, then subtract. The integrand is *not* $(R(theta) - r(theta))^2$.
]

Each thin slice of the region is a big sector with a small sector cut out of it, so its area is $display(1/2) R^2 Delta theta - display(1/2) r^2 Delta theta$. That is why the squares are subtracted.

#example("12.1", [A ring, and the wrong formula])[
  Find the area inside the circle $r = 2$ and outside the circle $r = 1$. Then compare with $display(1/2) integral_0^(2 pi) (2 - 1)^2 dif theta$.

  #sol[ The outer curve is $R = 2$ and the inner curve is $r = 1$ for every $theta$, so we go once around, $0 <= theta <= 2 pi$:
  $ A = 1/2 integral_0^(2 pi) (2^2 - 1^2) dif theta = 1/2 dot 3 dot 2 pi = 3 pi. $
  Check: the big disk has area $4 pi$ and the small one has area $pi$, and $4 pi - pi = 3 pi$.
  \
  The wrong integrand gives $display(1/2) integral_0^(2 pi) 1 dif theta = pi$, which is far too small. The slices of a ring are not sectors of radius $R - r$.]
]

When the curves cross, first find the angles where they meet. These are the limits of integration.

#example("12.2", [Inside a circle and outside a cardioid])[
  #grid(columns: (1fr, 37%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  Find the area of the region inside the circle $r = 3 cos theta$ and outside the cardioid $r = 1 + cos theta$.

  #sol[ *Where they meet.* Set the radii equal: $3 cos theta = 1 + cos theta$, so $2 cos theta = 1$ and $cos theta = display(1/2)$. In $-display(pi/2) <= theta <= display(pi/2)$, where the circle is traced once, this gives $theta = plus.minus display(pi/3)$. Both curves have $r = display(3/2)$ there.

  *Which is outer.* At $theta = 0$, the circle has $r = 3$ and the cardioid has $r = 2$, so the circle is outer between the two angles.]
  ], fig("p12_cardcirc", width: 100%, caption: [The shaded region lies between $theta = -display(pi/3)$ and $theta = display(pi/3)$.]))
  $ A = 1/2 integral_(-pi/3)^(pi/3) (9 cos^2 theta - (1 + cos theta)^2) dif theta = 1/2 integral_(-pi/3)^(pi/3) (8 cos^2 theta - 2 cos theta - 1) dif theta. $
  With $8 cos^2 theta = 4 + 4 cos 2 theta$, the integrand is $3 + 4 cos 2 theta - 2 cos theta$, and
  $ A = 1/2 [3 theta + 2 sin 2 theta - 2 sin theta]_(-pi/3)^(pi/3) = 1/2 dot 2 (pi + sqrt(3) - sqrt(3)) = pi approx 3.142. $
]

#check("12.1")[
  + Find the area inside $r = 3$ and outside $r = 2$.
  + A student writes the area inside $r = 4$ and outside $r = 2$ as $display(1/2) integral_0^(2 pi) (4 - 2)^2 dif theta$. Find the student's value and the true area.
  + Find the angles in $0 <= theta <= pi$ where the circle $r = 3 sin theta$ and the cardioid $r = 1 + sin theta$ meet.
  + Find the area inside $r = 3 sin theta$ and outside $r = 1 + sin theta$.
  + Find the area inside the circle $r = 2$ and outside the cardioid $r = 2 - 2 cos theta$. (They meet where $cos theta = 0$.)
]

== Where two polar curves meet, and the pole

Setting $f(theta) = g(theta)$ finds the points where both curves reach the same point *at the same angle*. But a point has many polar names (Lesson 9). Two curves can pass through the same point at *different* angles, and then the equation misses it. This happens most often at the pole: $r = 0$ is the pole for every $theta$.

#keybox(title: "Finding all the intersection points")[
  #set par(justify: false)
  + Solve $f(theta) = g(theta)$ for $theta$ and find the points.
  + Check the pole separately: does $f(theta) = 0$ for some $theta$, and $g(theta) = 0$ for some (maybe different) $theta$? If both, the pole is an intersection point.
  + Sketch both curves to see whether any other point is shared.
]

#example("12.3", [Two circles: where they meet, and the area inside both])[
  #grid(columns: (1fr, 34%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  The circles $r = sin theta$ and $r = cos theta$ are each traced once for an interval of length $pi$.
  \
  (a) Find all the points where they meet. #h(0.4em) (b) Find the area of the region inside both circles.

  #sol[ (a) Set $sin theta = cos theta$. Then $tan theta = 1$, and for $0 <= theta <= display(pi/2)$, $theta = display(pi/4)$, with $r = display(sqrt(2)/2)$. This is the polar point $(display(sqrt(2)/2), display(pi/4))$, which is $(display(1/2), display(1/2))$ in #box[$x y$-coordinates].]
  ], fig("p12_twocircles", width: 100%, caption: [Inside both circles: below the ray $theta = display(pi/4)$ the edge is $r = sin theta$, above it $r = cos theta$.]))
  *The pole.* $r = sin theta$ is at the pole when $theta = 0$, and $r = cos theta$ is at the pole when $theta = display(pi/2)$. So both circles pass through the pole, at different angles. The equation $sin theta = cos theta$ cannot find this point. The circles meet at the pole and at $(display(sqrt(2)/2), display(pi/4))$.
  \
  (b) Follow a ray from the pole at angle $theta$ until it leaves the region. For $0 <= theta <= display(pi/4)$, it first hits $r = sin theta$ (the smaller radius), and for $display(pi/4) <= theta <= display(pi/2)$, it first hits $r = cos theta$. So split the integral at $display(pi/4)$:
  $ A = 1/2 integral_0^(pi/4) sin^2 theta dif theta + 1/2 integral_(pi/4)^(pi/2) cos^2 theta dif theta. $
  The two parts are mirror images across the line $theta = display(pi/4)$, so they are equal, and
  $ A = integral_0^(pi/4) sin^2 theta dif theta = 1/2 [theta - (sin 2 theta)/2]_0^(pi/4) = 1/2 (pi/4 - 1/2) = (pi - 2)/8 approx 0.143. $
]

#keybox(title: "The region inside both curves")[
  #set par(justify: false)
  Inside both curves, the edge of the region is the curve *closer to the pole* on each piece. Split the integral at each angle where the two curves meet, and on each piece use $display(1/2) integral r^2 dif theta$ with the *smaller* radius.
]

#example("12.4", [Inside both a cardioid and a circle])[
  #grid(columns: (1fr, 34%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  Find the area of the region inside both the cardioid $r = 1 - cos theta$ and the circle $r = 1$.

  #sol[ *Where they meet.* $1 - cos theta = 1$ gives $cos theta = 0$, so $theta = display(pi/2)$ and $theta = display((3 pi)/2)$: the polar points $(1, display(pi/2))$ and $(1, display((3 pi)/2))$, which are $(0, 1)$ and $(0, -1)$. The circle never reaches the pole, so the pole is not shared.

  *Which is smaller.* For $-display(pi/2) < theta < display(pi/2)$, $cos theta > 0$, so the cardioid is closer to the pole. For $display(pi/2) < theta < display((3 pi)/2)$, the circle is closer.]
  ], fig("p12_cardunit", width: 100%, caption: [Right of the $y$-axis the edge is the cardioid (dark); left of it, the circle.]))
  The left piece is half of the disk of radius $1$, with area $display(pi/2)$. For the right piece, use $(1 - cos theta)^2 = display(3/2) - 2 cos theta + display((cos 2 theta)/2)$:
  $ 1/2 integral_(-pi/2)^(pi/2) (1 - cos theta)^2 dif theta = 1/2 [(3 theta)/2 - 2 sin theta + (sin 2 theta)/4]_(-pi/2)^(pi/2) = 1/2 ((3 pi)/2 - 4) = (3 pi)/4 - 2. $
  So the area is $display(pi/2) + display((3 pi)/4) - 2 = display((5 pi)/4) - 2 approx 1.927$.
]

#check("12.2")[
  + Find all the points where the circle $r = 1$ and the circle $r = 2 cos theta$ meet. Give them as polar points.
  + Find all the points where $r = 2 sin theta$ and $r = 2 cos theta$ meet.
  + Find all the points where the cardioids $r = 1 + cos theta$ and $r = 1 - cos theta$ meet. Do not forget the pole.
  + Find the area of the region inside both circles $r = 2 sin theta$ and $r = 2 cos theta$.
  + Find the area of the region inside both the circle $r = 3 cos theta$ and the cardioid $r = 1 + cos theta$. (Hint: Example 12.2 gives part of the circle.)
]

== AP questions on polar curves

An AP free-response question on polar curves usually has four or five parts. One part asks for an area (often with a calculator). Other parts use Lesson 10: the meaning of $display((dif r)/(dif theta))$, the slope $display((dif y)/(dif x))$, or a tangent line. A last part may ask how far a point is from the origin. Since $r$ is a signed distance along the ray, the distance from the origin to the point $(r, theta)$ is $abs(r)$.

#example("12.5", [An AP-style free-response question])[
  #grid(columns: (1fr, 36%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  #calc The curves $r = 3 + 2 sin theta$ and $r = 4$ are shown. Let $S$ be the region inside $r = 3 + 2 sin theta$ and outside $r = 4$.
  \
  (a) Find the angles in $0 <= theta <= 2 pi$ where the curves meet.
  \
  (b) Find the area of $S$.
  \
  (c) Find $display((dif r)/(dif theta))$ at $theta = display((2 pi)/3)$. Is the point on $r = 3 + 2 sin theta$ moving closer to or farther from the origin there? Explain.
  ], fig("p12_ap", width: 100%, caption: [The region $S$ (dark) lies outside the circle $r = 4$.]))
  (d) Find the slope of the curve $r = 3 + 2 sin theta$ at $theta = 0$, and write the tangent line there.
  \
  (e) Find the distance from the origin to the point on $r = 3 + 2 sin theta$ at $theta = display((4 pi)/3)$, and find its #box[$x y$-coordinates].

  #sol[ (a) $3 + 2 sin theta = 4$ gives $sin theta = display(1/2)$, so $theta = display(pi/6)$ and $theta = display((5 pi)/6)$.
  \
  (b) Between these angles, $sin theta > display(1/2)$, so $3 + 2 sin theta > 4$: the limaçon is outer.
  $ A = 1/2 integral_(pi/6)^((5 pi)/6) ((3 + 2 sin theta)^2 - 4^2) dif theta approx 6.022. $
  (The exact value is $display((13 sqrt(3))/2) - display((5 pi)/3)$.)
  \
  (c) $display((dif r)/(dif theta)) = 2 cos theta$, which is $2 cos display((2 pi)/3) = -1$. Here $r = 3 + sqrt(3) > 0$ and $r$ is decreasing, so the point is moving *closer to* the origin.
  \
  (d) With $x = r cos theta$ and $y = r sin theta$ (Lesson 10), $display((dif x)/(dif theta)) = r' cos theta - r sin theta$ and $display((dif y)/(dif theta)) = r' sin theta + r cos theta$. At $theta = 0$: $r = 3$ and $r' = 2$, so $display((dif x)/(dif theta)) = 2$ and $display((dif y)/(dif theta)) = 3$. The slope is $display((dif y)/(dif x)) = display(3/2)$. The point is $(3, 0)$, so the tangent line is $y = display(3/2) (x - 3)$.
  \
  (e) $r = 3 + 2 sin display((4 pi)/3) = 3 - sqrt(3) approx 1.268$, and $r > 0$, so the distance is $3 - sqrt(3) approx 1.268$. The point is $x = r cos display((4 pi)/3) approx -0.634$, $y = r sin display((4 pi)/3) approx -1.098$.]
]

#check("12.3")[
  The curves $r = 3 - 2 cos theta$ and $r = 2$ are used in all four problems.
  + Find the angles in $0 <= theta <= 2 pi$ where the curves meet.
  + #calc Find the area of the region inside $r = 3 - 2 cos theta$ and outside $r = 2$.
  + Find $display((dif r)/(dif theta))$ at $theta = display(pi/2)$ for $r = 3 - 2 cos theta$. Is the point moving closer to or farther from the origin there? Explain.
  + Find the slope of $r = 3 - 2 cos theta$ at $theta = display(pi/2)$, and write the tangent line there.
]

#let bigkey(t, body) = colorbox(t, body, green-c, green-light, breakable: true)
#bigkey("Which formula? The whole handout in one table")[
  #set par(justify: false)
  #vtable(
    ([*To find*], [*Use*]),
    ([Slope of $x = x(t)$, $y = y(t)$ (Lesson 2)], [$display((dif y)/(dif x)) = display(display((dif y)/(dif t))/display((dif x)/(dif t)))$, with $display((dif x)/(dif t)) != 0$]),
    ([Second derivative (Lesson 3)], [$display((dif^2 y)/(dif x^2)) = display(display((dif)/(dif t) ((dif y)/(dif x)))/display((dif x)/(dif t)))$]),
    ([Arc length, traced once (Lesson 4)], [$s = integral_a^b sqrt(((dif x)/(dif t))^2 + ((dif y)/(dif t))^2) dif t$]),
    ([Speed (Lesson 7)], [$norm(bold(v)(t)) = sqrt((x'(t))^2 + (y'(t))^2)$]),
    ([Displacement from $t = a$ to $t = b$ (Lesson 8)], [$vt(integral_a^b x'(t) dif t, integral_a^b y'(t) dif t)$]),
    ([Position at time $b$ (Lesson 8)], [$x(b) = x(a) + integral_a^b x'(t) dif t$, and the same for $y$]),
    ([Total distance traveled (Lesson 8)], [$integral_a^b sqrt((x'(t))^2 + (y'(t))^2) dif t$]),
    ([Slope of a polar curve $r = f(theta)$ (Lesson 10)], [$display((dif y)/(dif x)) = display(display((dif y)/(dif theta))/display((dif x)/(dif theta)))$, with $x = r cos theta$, $y = r sin theta$]),
    ([Area of a polar region (Lesson 11)], [$A = display(1/2) integral_alpha^beta r^2 dif theta$]),
    ([Area between polar curves (Lesson 12)], [$A = display(1/2) integral_alpha^beta ((R(theta))^2 - (r(theta))^2) dif theta$]),
  )
]

#warnbox[
  - *Squaring the difference.* The area between curves is $display(1/2) integral (R^2 - r^2) dif theta$, not $display(1/2) integral (R - r)^2 dif theta$. In Example 12.1 the wrong form gives $pi$ instead of $3 pi$.
  - *Missing the pole.* Solving $f(theta) = g(theta)$ does not find the pole when the curves reach it at different angles. Check $f(theta) = 0$ and $g(theta) = 0$ on their own.
  - *Outer and inner swapped.* Test one angle between the limits to see which radius is bigger. A negative answer means they were swapped.
  - *Inside both, one integral.* For the region inside both curves, the edge changes at each meeting angle. Split the integral there and use the smaller radius on each piece.
  - *Distance from the origin.* The distance from the origin to the point $(r, theta)$ is $abs(r)$, not $r$, and not the $x$- or $y$-coordinate.
]

#practice(12)[
  + Find the area inside $r = 5$ and outside $r = 3$.
  + A student finds the area in Problem 1 as $display(1/2) integral_0^(2 pi) (5 - 3)^2 dif theta$. Find the student's value and explain the mistake.
  + Find the points where the circles $r = 2$ and $r = 4 sin theta$ meet.
  + Find the area inside $r = 4 sin theta$ and outside $r = 2$.
  + Find the area of the region inside both circles $r = 2$ and $r = 4 sin theta$. (Hint: use Problem 4 and the area inside $r = 4 sin theta$.)
  + Find all the points where the circle $r = 2 cos theta$ and the cardioid $r = 2 - 2 cos theta$ meet.
  + Find the area inside $r = 2 cos theta$ and outside $r = 2 - 2 cos theta$.
  + Find the area of the region inside both circles $r = 3 sin theta$ and $r = 3 cos theta$.
  + Find the area of the region inside both the circle $r = 2$ and the cardioid $r = 2 + 2 cos theta$.
  + Find the area of the region inside the petal of $r = 2 sin 2 theta$ in the first quadrant and outside the circle $r = 1$.
  + For the limaçon $r = 1 + 2 cos theta$, find $r$ and $display((dif r)/(dif theta))$ at $theta = display((5 pi)/4)$. Is the point moving closer to or farther from the origin there? Explain. (Hint: look at $abs(r)$.)
  + #block(breakable: false)[*AP style.* Which integral gives the area of the region inside $r = 2 sqrt(3) cos theta$ and outside $r = 3$?
    #choices2([$display(1/2) integral_(-pi/6)^(pi/6) (2 sqrt(3) cos theta - 3)^2 dif theta$], [$display(1/2) integral_(-pi/6)^(pi/6) (12 cos^2 theta - 9) dif theta$], [$display(1/2) integral_(-pi/2)^(pi/2) (12 cos^2 theta - 9) dif theta$], [$integral_(-pi/6)^(pi/6) (12 cos^2 theta - 9) dif theta$])]
  + *AP style.* The cardioid $r = 2 + 2 sin theta$ and the circle $r = 2$ are drawn on the same polar grid. (a) Find the angles in $0 <= theta < 2 pi$ where they meet. (b) Find the area of the region inside the cardioid and outside the circle. (c) Find $display((dif r)/(dif theta))$ for the cardioid at $theta = display((5 pi)/6)$, and say what it means. (d) Find the tangent line to the cardioid at $theta = 0$. (e) Find the #box[$x y$-coordinates] of the points on the cardioid that are $3$ units from the origin.
]
