#import "tpl.typ": *

#lesson(4, [Arc Length of Parametric Curves], [Goal: find the length of a parametric curve with an integral in $t$, by hand when the square root simplifies and with a calculator when it does not, and make sure the $t$-interval traces the curve exactly once.], newpage: false)

== From short straight pieces to an integral

In Lessons 11 and 12 of Handout 9 we measured the length of a curve $y = f(x)$ by cutting it into short pieces and treating each piece as a straight segment. A parametric curve $x = x(t)$, $y = y(t)$ can be measured the same way. The only change is that we cut the $t$-interval, not the $x$-interval.

#grid(columns: (1fr, 33%), column-gutter: 14pt, align: horizon, [
#set par(justify: false)
Cut $[a, b]$ into short pieces of length $Delta t$. While $t$ grows by $Delta t$, the point moves by $Delta x$ across and $Delta y$ up. By the distance formula, the short segment has length
$ sqrt((Delta x)^2 + (Delta y)^2) = sqrt(((Delta x)/(Delta t))^2 + ((Delta y)/(Delta t))^2) dot Delta t. $
(To get the second form, divide inside the root by $(Delta t)^2$ and multiply outside by $Delta t$.)
], fig("p04_pieces", width: 100%, caption: [One short piece of a parametric curve. Its length is about $sqrt((Delta x)^2 + (Delta y)^2)$.]))

As $Delta t -> 0$, the fractions $display((Delta x)/(Delta t))$ and $display((Delta y)/(Delta t))$ become $(dif x)/(dif t)$ and $(dif y)/(dif t)$. Adding all the pieces gives a Riemann sum (Handout 6), and in the limit it becomes an integral.

#defbox(title: "Arc length of a parametric curve")[
  #set par(justify: false)
  Suppose $(dif x)/(dif t)$ and $(dif y)/(dif t)$ are continuous on $[a, b]$, and the curve $x = x(t)$, $y = y(t)$ is *traced exactly once* as $t$ goes from $a$ to $b$. Then the *arc length* (the length) of the curve is
  $ s = integral_a^b sqrt(((dif x)/(dif t))^2 + ((dif y)/(dif t))^2) dif t. $
  The limits $a$ and $b$ are *$t$-values*, not $x$-values.
]

*The old formula is a special case.* The graph $y = f(x)$ for $a <= x <= b$ is the parametric curve $x = t$, $y = f(t)$ (Lesson 1). Then $(dif x)/(dif t) = 1$ and $(dif y)/(dif t) = f'(t)$, and the new formula becomes $integral_a^b sqrt(1 + (f'(t))^2) dif t$. This is the formula of Lesson 11 of Handout 9, with the letter $t$ in place of $x$.

#example("4.1", [Testing the formula on a segment and a circle])[
  (a) Find the length of the segment $x = 1 + 3t$, $y = 2 + 4t$, $0 <= t <= 1$. Check with the distance formula.

  (b) Find the length of the circle $x = r cos t$, $y = r sin t$, $0 <= t <= 2 pi$, where $r > 0$ is a constant.

  #sol[ (a) $(dif x)/(dif t) = 3$ and $(dif y)/(dif t) = 4$, so the integrand is $sqrt(9 + 16) = 5$ and
  $ s = integral_0^1 5 dif t = 5. $
  The segment runs from $(1, 2)$ at $t = 0$ to $(4, 6)$ at $t = 1$. The distance formula gives $sqrt(3^2 + 4^2) = 5$. The answers agree.

  (b) $(dif x)/(dif t) = -r sin t$ and $(dif y)/(dif t) = r cos t$. Then
  $ ((dif x)/(dif t))^2 + ((dif y)/(dif t))^2 = r^2 sin^2 t + r^2 cos^2 t = r^2 (sin^2 t + cos^2 t) = r^2. $
  The square root is $sqrt(r^2) = r$, since $r > 0$. As $t$ goes from $0$ to $2 pi$, the circle is traced once (Lesson 1), so
  $ s = integral_0^(2 pi) r dif t = 2 pi r. $
  This is the circumference of a circle of radius $r$, as it should be.]
]

#check("4.1")[
  + Find the length of the segment $x = 2 + 6t$, $y = -1 + 8t$, $0 <= t <= 1$. Check with the distance formula.
  + Find the length of the quarter circle $x = 5 cos t$, $y = 5 sin t$, $0 <= t <= display(pi/2)$. Check with the circumference.
  + Write, but do not evaluate, an integral for the length of $x = t^2$, $y = sin t$, $0 <= t <= 1$.
  + Write the curve $y = x^2$, $0 <= x <= 1$, as $x = t$, $y = t^2$. Set up its length with the parametric formula, and compare with the formula of Handout 9.
]

== Arc lengths you can find exactly

Most arc length integrals cannot be done by hand. An exact answer is possible only when the sum $((dif x)/(dif t))^2 + ((dif y)/(dif t))^2$ simplifies so that its square root is easy to integrate. Always do the same three things: *square each derivative, add, and look for a common factor or a perfect square* before you take the root.

*Way 1: a common factor $t^2$ comes out of the root.* Then $sqrt(t^2 (dots)) = t sqrt(dots)$ when $t >= 0$, and a $u$-substitution finishes the job.

#example("4.2", [A factor $t^2$ comes out])[
  Find the length of (a) $x = t^2$, $y = display(2/3) t^3$, $0 <= t <= sqrt(3)$, #h(0.4em) (b) $x = 3t^2$, $y = 2t^3$, $0 <= t <= 1$.

  #sol[ (a) $(dif x)/(dif t) = 2t$ and $(dif y)/(dif t) = 2t^2$. Square and add, then factor:
  $ (2t)^2 + (2t^2)^2 = 4t^2 + 4t^4 = 4t^2 (1 + t^2). $
  For $t >= 0$, $sqrt(4t^2 (1 + t^2)) = 2t sqrt(1 + t^2)$. Let $u = 1 + t^2$, so $dif u = 2t dif t$. When $t = 0$, $u = 1$, and when $t = sqrt(3)$, $u = 4$.
  $ s = integral_0^(sqrt(3)) 2t sqrt(1 + t^2) dif t = integral_1^4 u^(1/2) dif u = [2/3 u^(3/2)]_1^4 = 2/3 (8 - 1) = 14/3. $
  (b) $(dif x)/(dif t) = 6t$ and $(dif y)/(dif t) = 6t^2$, so the sum is $36t^2 + 36t^4 = 36t^2 (1 + t^2)$ and the root is $6t sqrt(1 + t^2)$. With $u = 1 + t^2$, $dif u = 2t dif t$, so $6t dif t = 3 dif u$, and $u$ goes from $1$ to $2$:
  $ s = integral_1^2 3 u^(1/2) dif u = [2 u^(3/2)]_1^2 = 2(2^(3/2) - 1) = 2(2 sqrt(2) - 1) approx 3.657. $]
]

*Way 2: the sum is a perfect square.* Then the square root simply removes the square, as with the perfect square trick of Lesson 11 of Handout 9.

#example("4.3", [The square root disappears])[
  Find the length of (a) $x = display(1/2) t^2$, $y = display(1/3) (2t + 1)^(3/2)$, $0 <= t <= 4$, #h(0.4em) (b) $x = e^t cos t$, $y = e^t sin t$, $0 <= t <= 1$.

  #sol[ (a) $(dif x)/(dif t) = t$. By the chain rule, $(dif y)/(dif t) = display(1/3 dot 3/2) (2t + 1)^(1/2) dot 2 = (2t + 1)^(1/2)$. Then
  $ ((dif x)/(dif t))^2 + ((dif y)/(dif t))^2 = t^2 + (2t + 1) = t^2 + 2t + 1 = (t + 1)^2. $
  Since $t + 1 > 0$ on $[0, 4]$, the root is $t + 1$, and
  $ s = integral_0^4 (t + 1) dif t = [t^2/2 + t]_0^4 = 8 + 4 = 12. $
  (b) By the product rule, $(dif x)/(dif t) = e^t (cos t - sin t)$ and $(dif y)/(dif t) = e^t (sin t + cos t)$. Square and add:
  $ e^(2t) [(cos t - sin t)^2 + (sin t + cos t)^2] = e^(2t) [2 cos^2 t + 2 sin^2 t] = 2e^(2t). $
  (The middle terms $-2 sin t cos t$ and $+2 sin t cos t$ cancel.) The root is $sqrt(2) e^t$, so
  $ s = integral_0^1 sqrt(2) e^t dif t = sqrt(2) (e - 1) approx 2.430. $]
]

*Way 3: trigonometry.* With sines and cosines, use $sin^2 t + cos^2 t = 1$ to simplify the sum.

#example("4.4", [The astroid])[
  #grid(columns: (1fr, 30%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  The curve $x = cos^3 t$, $y = sin^3 t$ is called an *astroid* (a star shape). Find the length of the part in the first quadrant, $0 <= t <= display(pi/2)$, and then the length of the whole astroid.

  #sol[ By the chain rule, $(dif x)/(dif t) = -3 cos^2 t sin t$ and $(dif y)/(dif t) = 3 sin^2 t cos t$.]
  ], fig("p04_astroid", width: 100%, caption: [The astroid. The first-quadrant arc, $0 <= t <= display(pi/2)$, is dark.]))
  Square, add, and take out the common factor $9 sin^2 t cos^2 t$:
  $ 9 cos^4 t sin^2 t + 9 sin^4 t cos^2 t = 9 sin^2 t cos^2 t (cos^2 t + sin^2 t) = 9 sin^2 t cos^2 t. $
  On $[0, display(pi/2)]$ both $sin t$ and $cos t$ are $>= 0$, so the root is $3 sin t cos t$. Let $u = sin t$, $dif u = cos t dif t$:
  $ s = integral_0^(pi/2) 3 sin t cos t dif t = [3/2 sin^2 t]_0^(pi/2) = 3/2. $
  The astroid has four equal arcs, one in each quadrant, so its whole length is $4 dot display(3/2) = 6$. Do not integrate $3 sin t cos t$ from $0$ to $2 pi$: the root is really $3 abs(sin t cos t)$, and that integral would give $0$.
]

#check("4.2")[
  Find the exact length of each curve.
  + $x = t^3$, $y = display(3/2) t^2$, $0 <= t <= sqrt(3)$
  + $x = 4 cos^3 t$, $y = 4 sin^3 t$, $0 <= t <= display(pi/2)$
  + $x = e^t + e^(-t)$, $y = 2t$, $0 <= t <= ln 2$
  + $x = e^t sin t$, $y = e^t cos t$, $0 <= t <= ln 2$
]

== When you need a calculator

Usually the square root does not simplify. Then the AP exam gives the question in the calculator section. Find the two derivatives by hand, set up the integral, and let the calculator find its value. Round to three decimal places.

#example("4.5", [Two calculator lengths])[
  #calc Find the length of (a) $x = t^2$, $y = t^3$, $0 <= t <= 2$, #h(0.4em) (b) $x = 2t$, $y = sin t$, $0 <= t <= pi$.

  #sol[ (a) $(dif x)/(dif t) = 2t$ and $(dif y)/(dif t) = 3t^2$, so
  $ s = integral_0^2 sqrt(4t^2 + 9t^4) dif t approx 9.073. $
  For $t >= 0$ this curve is $y = x^(3/2)$ with $0 <= x <= 4$. Example 11.3(b) of Handout 9 found the same length by hand, $display((80 sqrt(10) - 8)/27) approx 9.073$. (Here, too, $t^2$ comes out of the root and $u = 4 + 9t^2$ works.)

  (b) $(dif x)/(dif t) = 2$ and $(dif y)/(dif t) = cos t$, so
  $ s = integral_0^pi sqrt(4 + cos^2 t) dif t approx 6.659. $
  *A quick check.* The curve runs from $(0, 0)$ to $(2 pi, 0)$, so its length must be at least $2 pi approx 6.283$. It is.]
]

#tipbox(title: [Write, but do not evaluate])[
  #set par(justify: false)
  A free-response part may say "Write, but do not evaluate, an integral expression for the length of the curve." Then the answer is the integral itself: the integrand with both derivatives written out in terms of $t$, the $t$-limits, and $dif t$. If the question gives the end points as points $(x, y)$, first find the $t$-values that give those points.
]

#check("4.3")[
  + #calc Find the length of $x = t^2$, $y = 2t$, $0 <= t <= 2$.
  + #calc Find the length of the ellipse $x = cos t$, $y = 2 sin t$, $0 <= t <= 2 pi$.
  + #calc Find the length of $x = sin(2t)$, $y = cos t$, $0 <= t <= display(pi/2)$.
  + Write, but do not evaluate, an integral for the length of $x = e^t$, $y = t^2$, $1 <= t <= 3$.
]

== Traced exactly once

The formula adds up how far the point moves while $t$ goes from $a$ to $b$. If the point goes over some part of the curve twice, that part is counted twice. Then the integral is the *distance the point travels*, not the length of the curve. Lesson 8 uses this idea for motion.

#example("4.6", [A circle traced twice])[
  Evaluate $integral_0^(2 pi) sqrt(((dif x)/(dif t))^2 + ((dif y)/(dif t))^2) dif t$ for $x = cos(2t)$, $y = sin(2t)$. Is the answer the length of the curve?

  #sol[ $(dif x)/(dif t) = -2 sin(2t)$ and $(dif y)/(dif t) = 2 cos(2t)$. The sum of squares is $4 sin^2(2t) + 4 cos^2(2t) = 4$, so the integrand is $2$ and
  $ integral_0^(2 pi) 2 dif t = 4 pi. $
  But the curve is the unit circle, whose length is $2 pi$. The point goes around the circle *twice* for $0 <= t <= 2 pi$ (Lesson 1): the angle $2t$ runs from $0$ to $4 pi$. So $4 pi$ is the distance the point travels, not the length of the curve. To get the length, use $0 <= t <= pi$, which goes around once: $integral_0^pi 2 dif t = 2 pi$.]
]

#tipbox(title: "Going further: one arch of the cycloid")[
  #grid(columns: (1fr, 36%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  A point on the rim of a rolling wheel of radius $1$ traces the *cycloid* $x = t - sin t$, $y = 1 - cos t$. One arch is $0 <= t <= 2 pi$. Here $(dif x)/(dif t) = 1 - cos t$ and $(dif y)/(dif t) = sin t$, so the sum of squares is
  ], fig("p04_cycloid", width: 100%, caption: [One arch of the cycloid. Its length is $8$.]))
  $ (1 - cos t)^2 + sin^2 t = 1 - 2 cos t + cos^2 t + sin^2 t = 2 - 2 cos t. $
  The half-angle identity $1 - cos t = 2 sin^2 (display(t/2))$ (the Toolkit's $sin^2 theta = display((1 - cos 2 theta)/2)$ with $theta = display(t/2)$) turns this into $4 sin^2 (display(t/2))$. On $[0, 2 pi]$, $sin(display(t/2)) >= 0$, so the root is $2 sin(display(t/2))$ and
  $ s = integral_0^(2 pi) 2 sin(t/2) dif t = [-4 cos(t/2)]_0^(2 pi) = 4 + 4 = 8. $
  The arch is $8$ units long, a bit more than the distance $2 pi approx 6.283$ the wheel rolls.
]

#check("4.4")[
  + For $x = cos(3t)$, $y = sin(3t)$, evaluate the arc length integral from $t = 0$ to $t = 2 pi$. How many times does the point go around the circle? What is the length of the circle?
  + The curve $x = t^2$, $y = t^2$, $-1 <= t <= 1$, lies on the line $y = x$. Describe how the point moves. Evaluate the arc length integral, and compare it with the length of the segment the point covers.
  + Which interval traces the circle $x = 2 cos t$, $y = 2 sin t$ exactly once: $[0, pi]$, $[0, 2 pi]$, or $[0, 4 pi]$? What does the arc length integral give on each?
  + Write, but do not evaluate, an integral for the length of the curve $x = t^2 + 1$, $y = t^3 - t$ from the point $(1, 0)$ to the point $(5, 6)$.
]

#warnbox[
  - *Using $x$-values as limits.* The limits are $t$-values. If you are given points, find the $t$-values first.
  - *Forgetting to square.* The integrand is $sqrt(((dif x)/(dif t))^2 + ((dif y)/(dif t))^2)$, not $sqrt((dif x)/(dif t) + (dif y)/(dif t))$.
  - *Splitting the root.* $sqrt(4t^2 + 9t^4)$ is not $2t + 3t^2$. Factor first: $sqrt(t^2 (4 + 9t^2)) = t sqrt(4 + 9t^2)$ for $t >= 0$.
  - *A $t$-interval that traces the curve more than once.* Then the integral counts some of the curve twice. Check how many times the point goes over the curve.
  - *Dropping an absolute value.* $sqrt(u^2) = abs(u)$. For the astroid the root is $3 abs(sin t cos t)$. Work on an interval where the expression is $>= 0$, and use symmetry for the rest.
]

#practice(4)[
  + Find the length of the segment $x = 4 - 3t$, $y = 1 + 4t$, $0 <= t <= 2$. Check with the distance formula.
  + Find the length of the half circle $x = 3 + 2 cos t$, $y = -1 + 2 sin t$, $0 <= t <= pi$.
  + Write, but do not evaluate, an integral for the length of $x = sin t$, $y = t^2$, $0 <= t <= pi$.
  + Find the length of $x = t^2$, $y = display(1/3) t^3$, $0 <= t <= sqrt(5)$.
  + Find the length of $x = 2t^3$, $y = 3t^2$, $0 <= t <= sqrt(3)$.
  + Find the length of $x = e^t - t$, $y = 4 e^(t/2)$, $0 <= t <= 2$. Give the exact answer and a decimal.
  + Find the length of $x = sin^2 t$, $y = cos^2 t$, $0 <= t <= display(pi/2)$. Then explain your answer with the equation $x + y = 1$.
  + Find the length of $x = e^(-t) cos t$, $y = e^(-t) sin t$, $0 <= t <= pi$.
  + #calc Find the length of $x = e^t$, $y = t^2$, $0 <= t <= 1$.
  + #calc Find the length of the ellipse $x = 3 cos t$, $y = sin t$, $0 <= t <= 2 pi$.
  + Evaluate the arc length integral for $x = 2 cos(2t)$, $y = 2 sin(2t)$, $0 <= t <= 2 pi$. Explain why the answer is not the length of the circle, and give the length of the circle.
  + Find the length of $x = cos t + t sin t$, $y = sin t - t cos t$, $0 <= t <= pi$.
  + #block(breakable: false)[*AP style.* Which integral gives the length of the curve $x = sin(2t)$, $y = t^3$ for $0 <= t <= 1$?
    #choices2([$integral_0^1 sqrt(cos^2 (2t) + 9t^4) dif t$], [$integral_0^1 sqrt(4 cos^2 (2t) + 9t^4) dif t$], [$integral_0^1 (2 cos(2t) + 3t^2) dif t$], [$integral_0^1 sqrt(sin^2 (2t) + t^6) dif t$])]
  + #calc *AP style.* A thin wire is bent into the shape of the curve $x = t^2$, $y = t^3 - 3t$ for $-sqrt(3) <= t <= sqrt(3)$, where $x$ and $y$ are in centimeters. (a) Show that the wire starts and ends at the same point. (b) Write an integral expression for the length of the wire. (c) Find the length of the wire.
]
