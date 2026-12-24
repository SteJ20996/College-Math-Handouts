#import "tpl.typ": *

#lesson(12, [More Arc Length: Curves $x = g(y)$, Arc Length Functions, and AP Questions], [Goal: find arc length with respect to $y$, use the arc length function and its derivative, find a length from $f'$ alone, check answers against the straight-line distance, and answer AP questions that mix arc length with area and volume.], newpage: false)

== Curves written as $x = g(y)$

Look at the curve $y = x^(2/3)$ from $(0, 0)$ to $(8, 4)$. Its derivative is $f'(x) = display(2/3) x^(-1/3) = display(2/(3 x^(1/3)))$, which does not exist at $x = 0$. The curve has a *vertical tangent* at the origin, so $f$ is not smooth on $[0, 8]$. The integrand $sqrt(1 + (f'(x))^2)$ blows up at $x = 0$.

#grid(columns: (1fr, 34%), column-gutter: 14pt, align: horizon, [
#set par(justify: false)
The fix is to switch the roles of $x$ and $y$. For $x >= 0$ and $y >= 0$, the equation $y = x^(2/3)$ is the same as $x = y^(3/2)$. Written this way, $x$ is a function of $y$, and $display((dif x)/(dif y)) = display(3/2) y^(1/2)$ is continuous.
], fig("p12_vert", width: 100%, caption: [$y = x^(2/3)$, or $x = y^(3/2)$. The tangent line at the origin is vertical.]))

Now cut the curve into pieces of *height* $Delta y$. A piece has length
$ sqrt((Delta x)^2 + (Delta y)^2) = sqrt(1 + ((Delta x)/(Delta y))^2) dot Delta y, $
and the same Riemann sum argument as in Lesson 11 gives an integral in $y$.

#keybox(title: [Arc length of $x = g(y)$])[
  #set par(justify: false)
  If $g'$ is continuous on $[c, d]$, the length of the curve $x = g(y)$ from $y = c$ to $y = d$ is
  $ s = integral_c^d sqrt(1 + (g'(y))^2) dif y. $
  The limits $c$ and $d$ are *$y$-values*. Use this form when $y = f(x)$ has a vertical tangent, or when the curve is easier to write as $x$ in terms of $y$.
]

#example("12.1", [Integrating with respect to $y$])[
  (a) Find the length of $y = x^(2/3)$ from $(0, 0)$ to $(8, 4)$.

  #sol[ (a) The curve is not smooth in $x$ at the origin, so solve for $x$: $x = g(y) = y^(3/2)$. The points $(0, 0)$ and $(8, 4)$ have $y = 0$ and $y = 4$. Then $g'(y) = display(3/2) y^(1/2)$ and $1 + (g'(y))^2 = 1 + display(9/4) y$.]
  $ s = integral_0^4 sqrt(1 + 9/4 y) dif y = (80 sqrt(10) - 8)/27 approx 9.073. $
  This is the same integral as in Example 11.3(b), with $y$ in place of $x$, so the steps are the same. That is no accident: the curve $x = y^(3/2)$ is the mirror image of $y = x^(3/2)$ across the line $y = x$, and a mirror image has the same length.

  (b) Find the length of the curve $x = display(y^3/3 + 1/(4y))$ from $y = 1$ to $y = 2$.

  #sol[ (b) $g'(y) = display(y^2 - 1/(4y^2))$. The two terms have product $display(y^2 dot 1/(4y^2) = 1/4)$, so by the perfect square trick of Lesson 11, $sqrt(1 + (g'(y))^2) = display(y^2 + 1/(4y^2))$.
  $ s = integral_1^2 (y^2 + 1/(4y^2)) dif y = [y^3/3 - 1/(4y)]_1^2 = (8/3 - 1/8) - (1/3 - 1/4) = 7/3 + 1/8 = 59/24. $]
]

#check("12.1")[
  + Write, but do not evaluate, an integral for the length of $x = y^4$ from $y = 0$ to $y = 1$.
  + Find the length of $x = display(2/3) (y - 1)^(3/2)$ from $y = 1$ to $y = 4$.
  + Find the length of $x = display((e^y + e^(-y))/2)$ from $y = 0$ to $y = ln 2$.
  + Explain why it is better to integrate with respect to $y$ for the curve $y = x^(2/3)$ from $(0, 0)$ to $(1, 1)$. Then find its exact length and a decimal.
]

== The arc length function

Start at $x = a$ and measure along the curve up to a point with a *moving* $x$. The length depends on where you stop, so it is a function of $x$. As with the accumulation functions of Handout 6, use $t$ for the variable inside the integral.

#grid(columns: (1fr, 27%), column-gutter: 14pt, align: horizon, [
#keybox(title: "The arc length function")[
  #set par(justify: false)
  If $f$ is smooth, the length of $y = f(x)$ from $a$ to $x$ is
  $ s(x) = integral_a^x sqrt(1 + (f'(t))^2) dif t. $
  By the Fundamental Theorem of Calculus (Handout 6),
  $ (dif s)/(dif x) = sqrt(1 + (f'(x))^2). $
  In differential form, $(dif s)^2 = (dif x)^2 + (dif y)^2$: a tiny piece of the curve is the long side of a tiny right triangle.
]
], fig("p12_ds", width: 100%, caption: [A tiny piece of the curve: $(dif s)^2 = (dif x)^2 + (dif y)^2$.]))

Since $1 + (f'(x))^2 >= 1$, we always have $display((dif s)/(dif x)) >= 1$: the length grows at least as fast as $x$. It grows faster where the curve is steep.

#example("12.2", [An arc length function])[
  Let $f(x) = display(2/3) x^(3/2)$ for $x >= 0$.
  \
  (a) Find the arc length function $s(x)$ that measures the length from $x = 0$. #h(1em) (b) Find $s(8)$.
  \
  (c) Find $display((dif s)/(dif x))$ at $x = 3$ and say what it means. #h(1em) (d) For what $x$ is the length from $0$ to $x$ equal to $display(14/3)$?

  #sol[ (a) From Example 11.3(a), $sqrt(1 + (f'(t))^2) = sqrt(1 + t)$. So
  $ s(x) = integral_0^x (1 + t)^(1/2) dif t = [2/3 (1 + t)^(3/2)]_0^x = 2/3 ((1 + x)^(3/2) - 1). $
  (b) $s(8) = display(2/3) (9^(3/2) - 1) = display(2/3) (27 - 1) = display(52/3)$.
  \
  (c) $display((dif s)/(dif x)) = sqrt(1 + x)$, which is $sqrt(4) = 2$ at $x = 3$. Near $x = 3$, the length along the curve grows by about $2$ units for each unit that $x$ increases.
  \
  (d) Solve $display(2/3) ((1 + x)^(3/2) - 1) = display(14/3)$: $(1 + x)^(3/2) - 1 = 7$, so $(1 + x)^(3/2) = 8$, $1 + x = 8^(2/3) = 4$, and $x = 3$. This matches Example 11.3(a).]
]

#example("12.3", [Working backward from an arc length function])[
  For $x >= 0$, the arc length function of the curve $y = f(x)$, measured from $x = 0$, is
  $ s(x) = integral_0^x sqrt(1 + 4t^2) dif t. $
  The curve passes through $(0, 1)$, and $f$ is increasing for $x >= 0$. Find $f(x)$.

  #sol[ By the Fundamental Theorem, $display((dif s)/(dif x)) = sqrt(1 + 4x^2)$. It also equals $sqrt(1 + (f'(x))^2)$. So $(f'(x))^2 = 4x^2$, and $f'(x) = 2x$ or $f'(x) = -2x$. Since $f$ is increasing and $x >= 0$, $f'(x) = 2x$. Then $f(x) = x^2 + C$, and $f(0) = 1$ gives $C = 1$. So $f(x) = x^2 + 1$.]
]

#check("12.2")[
  + For $f(x) = x^2$, find $display((dif s)/(dif x))$ at $x = 2$, where $s$ is the arc length function.
  + Find the arc length function of $y = 2x + 3$, measured from $x = 0$.
  + Let $f(x) = display(1/3) (x^2 + 2)^(3/2)$. Find the arc length function $s(x)$ measured from $x = 0$, and find the $x$ for which $s(x) = 12$.
  + For $x >= 1$, the arc length function of $y = f(x)$, measured from $x = 1$, is $s(x) = integral_1^x sqrt(1 + 1/t^2) dif t$. The curve passes through $(1, 0)$, and $f$ is increasing. Find $f(x)$.
]

== Length from $f'$ alone, and a quick check

The arc length formula uses only $f'$, never $f$ itself. So when a question gives you $f'(x)$, put it straight into the formula. These questions are often built so that $1 + (f'(x))^2$ is a perfect square.

#example("12.4", [Only the derivative is given])[
  (a) For $x >= 1$, a curve $y = f(x)$ has $f'(x) = sqrt(x^4 - 1)$. Find its length from $x = 1$ to $x = 3$.
  \
  (b) For $x >= 0$, a curve $y = h(x)$ has $h'(x) = sqrt(e^(2x) - 1)$. Find its length from $x = 0$ to $x = ln 3$.

  #sol[ (a) $(f'(x))^2 = x^4 - 1$, so $1 + (f'(x))^2 = x^4$, and $sqrt(x^4) = x^2$.
  $ s = integral_1^3 x^2 dif x = [x^3/3]_1^3 = 9 - 1/3 = 26/3. $
  (b) $1 + (h'(x))^2 = 1 + e^(2x) - 1 = e^(2x)$, and $sqrt(e^(2x)) = e^x$.
  $ s = integral_0^(ln 3) e^x dif x = [e^x]_0^(ln 3) = 3 - 1 = 2. $]
]

A straight segment is the shortest path between two points. Every other path between them is longer. This gives a free check on any arc length answer.

#keybox(title: "Length versus straight-line distance")[
  #set par(justify: false)
  The length of a curve is at least the straight-line distance between its two end points. It is equal only when the curve is a straight segment. If your arc length is *smaller* than that distance, it is wrong.
]

To find the length of a path made of several pieces, such as the boundary of a region, find the length of each piece and add. Use the distance formula for the straight pieces.

#example("12.5", [A check, and a curve plus segments])[
  Let $R$ be the region bounded by $y = display(2/3) x^(3/2)$, the $x$-axis, and the line $x = 3$.
  \
  (a) Check the length $display(14/3)$ from Example 11.3(a) against the straight-line distance. #h(1em) (b) Find the perimeter of $R$.

  #sol[ (a) The curve runs from $(0, 0)$ to $(3, f(3))$, where $f(3) = display(2/3) dot 3^(3/2) = display(2/3) dot 3 sqrt(3) = 2 sqrt(3)$. The distance is $sqrt(3^2 + (2 sqrt(3))^2) = sqrt(21) approx 4.583$. The arc length $display(14/3) approx 4.667$ is a little larger, as it must be. (They are close because this curve bends only a little.)
  \
  (b) The boundary of $R$ has three pieces: the curve (length $display(14/3)$), the bottom side from $(0, 0)$ to $(3, 0)$ (length $3$), and the right side from $(3, 0)$ up to $(3, 2 sqrt(3))$ (length $2 sqrt(3)$).
  $ "Perimeter" = 14/3 + 3 + 2 sqrt(3) = 23/3 + 2 sqrt(3) approx 11.131. $]
]

#check("12.3")[
  + For $x >= 0$, a curve $y = f(x)$ has $f'(x) = sqrt(x^2 + 2x)$. Find its length from $x = 0$ to $x = 2$.
  + For $x >= 1$, a curve $y = f(x)$ has $f'(x) = sqrt(9x^4 - 1)$. Find its length from $x = 1$ to $x = 2$.
  + A student says that the length of $y = x^2$ from $(0, 0)$ to $(2, 4)$ is $4.2$. Explain, without finding the length, why this cannot be right.
  + Find the perimeter of the region bounded by $y = display(x^3/6 + 1/(2x))$, the $x$-axis, and the lines $x = 1$ and $x = 2$. (Use Example 11.5(a).)
]

== AP questions: arc length with area and volume

On the AP exam, arc length usually appears as one part of a free-response question about a region. The other parts ask for the area of the region and the volume of a solid made from it (Handout 8). Each part uses its own formula, so read each part carefully. Arc length is almost always a calculator part.

#example("12.6", [One region, three questions])[
  #grid(columns: (1fr, 38%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  #calc Let $R$ be the region bounded by $y = sqrt(x)$ and $y = display(x/2)$.
  \
  (a) Find the area of $R$.
  \
  (b) Find the volume of the solid made when $R$ is revolved about the $x$-axis.
  \
  (c) Find the perimeter of $R$.
  ], fig("p12_region", width: 100%, caption: [The region $R$ between $y = sqrt(x)$ and $y = display(x/2)$.]))

  #sol[ The curves meet where $sqrt(x) = display(x/2)$: $x = 0$ and $x = 4$, at the points $(0, 0)$ and $(4, 2)$. On $(0, 4)$, $sqrt(x)$ is on top (at $x = 1$: $1 > display(1/2)$).
  \
  (a) $"Area" = integral_0^4 (sqrt(x) - x/2) dif x = [2/3 x^(3/2) - x^2/4]_0^4 = 16/3 - 4 = 4/3 approx 1.333$~#box[square units].
  \
  (b) Washers with outer radius $sqrt(x)$ and inner radius $display(x/2)$:
  $ V = pi integral_0^4 (x - x^2/4) dif x = pi (8 - 16/3) = (8 pi)/3 approx 8.378 "cubic units". $
  (c) The boundary is the curve $y = sqrt(x)$ from $(0, 0)$ to $(4, 2)$ plus the segment between the same points. The segment has length $sqrt(4^2 + 2^2) = sqrt(20) approx 4.472$. For the curve, $f'(x) = display(1/(2 sqrt(x)))$ does not exist at $x = 0$ (vertical tangent), so write the curve as $x = y^2$ for $0 <= y <= 2$:
  $ integral_0^2 sqrt(1 + (2y)^2) dif y = integral_0^2 sqrt(1 + 4y^2) dif y approx 4.647. $
  (This is the length of $y = x^2$ on $[0, 2]$ from Example 11.1, as the mirror image idea says.) So the perimeter is about $4.647 + 4.472 = 9.119$~#box[units]. Check: the curve's length $4.647$ is more than the segment's $4.472$.]
]

#keybox(title: "Which arc length formula?")[
  #set par(justify: false)
  #vtable(
    ([*The curve is given as*], [*Use*]),
    ([$y = f(x)$, $a <= x <= b$, $f'$ continuous], [$s = integral_a^b sqrt(1 + (f'(x))^2) dif x$]),
    ([$x = g(y)$, $c <= y <= d$ (vertical tangent in $x$)], [$s = integral_c^d sqrt(1 + (g'(y))^2) dif y$]),
    ([Length from $a$ to a moving $x$], [$s(x) = integral_a^x sqrt(1 + (f'(t))^2) dif t$]),
    ([Only $f'(x)$ is given], [Put $f'(x)$ into the first formula]),
    ([Several pieces (curves and segments)], [Add the lengths of the pieces]),
  )
  Curves given by parametric equations have their own arc length formula, which comes in Handout 10.
]

#check("12.4")[
  #calc Let $R$ be the region bounded by $y = 4 - x^2$ and the $x$-axis.
  + Find the area of $R$.
  + Find the length of the curved part of the boundary of $R$.
  + Find the perimeter of $R$.
  + Find the volume of the solid made when $R$ is revolved about the $x$-axis.
]

#warnbox[
  - *Forgetting the 1.* The integrand is $sqrt(1 + (f'(x))^2)$, not $sqrt((f'(x))^2) = abs(f'(x))$. Without the $1$, a horizontal line would have length $0$.
  - *Squaring before differentiating.* First find $f'(x)$, then square it. Squaring $f(x)$ and then differentiating, $(f(x)^2)'$, gives a different and wrong integrand.
  - *Squaring the wrong thing.* Only $f'(x)$ is squared. The integrand is not $sqrt(1 + f'(x))$, and it is not $(sqrt(1 + f'(x)))^2 = 1 + f'(x)$.
  - *Wrong variable of integration.* With $x = g(y)$, integrate with respect to $y$ and use $y$-values as limits. For $y = x^(2/3)$ from $(0, 0)$ to $(8, 4)$, the limits are $0$ and $4$, not $0$ and $8$.
  - *Using $f$ instead of $f'$.* The formula $sqrt(1 + (f(x))^2)$ is wrong. Arc length depends on the slope of the curve, not on its height.
]

#practice(12)[
  + Write, but do not evaluate, an integral for the length of $x = y^3$ from $y = 0$ to $y = 2$.
  + Let $f(x) = x^3$ and let $s$ be its arc length function. Find $display((dif s)/(dif x))$, and find its value at $x = 1$.
  + For $x >= 1$, a curve $y = f(x)$ has $f'(x) = sqrt(x^4 - 1)$. Find its length from $x = 1$ to $x = 2$.
  + For $x >= 0$, a curve $y = f(x)$ has $f'(x) = sqrt(e^(2x) - 1)$. Find its length from $x = 0$ to $x = ln 4$.
  + Find the length of $x = display(2/3) (y + 1)^(3/2)$ from $y = 0$ to $y = 2$.
  + Find the length of $x = display(y^3/6 + 1/(2y))$ from $y = 2$ to $y = 3$.
  + The curve $y = (display((3x)/2))^(2/3)$ runs from $(0, 0)$ to $(2 sqrt(3), 3)$. (a) Explain why the formula with $dif x$ is a problem here. (b) Write the curve as $x = g(y)$. (c) Find its length.
  + Let $f(x) = display(x^3/6 + 1/(2x))$ for $x >= 1$. Find the arc length function $s(x)$ measured from $x = 1$, and find $display((dif s)/(dif x))$ at $x = 2$.
  + The arc length function of a curve $y = f(x)$, measured from $x = 0$, is $s(x) = integral_0^x sqrt(1 + cos^2 t) dif t$. Find one function $f$ with $f(0) = 0$ that has this arc length function.
  + #block(breakable: false)[*AP style.* A smooth curve runs from $(0, 1)$ to $(4, 4)$. Which of the following could be its length?
    #choices([$3$], [$4$], [$4.9$], [$5.5$])]
  + Find the exact perimeter of the region bounded by $y = display(2/3) x^(3/2)$, the $x$-axis, and the line $x = 8$.
  + Show that $y = ln x$ from $x = 1$ to $x = e$ and $y = e^x$ from $x = 0$ to $x = 1$ have the same length. (Hint: write $y = ln x$ as $x = e^y$.) Then #calc find this length.
  + #block(breakable: false)[*AP style.* The length of a curve $y = f(x)$ from $x = 0$ to $x = 3$ is $integral_0^3 sqrt(1 + 9x^4) dif x$. Which of the following could be $f(x)$?
    #choices([$3x^2$], [$x^3 + 2$], [$9x^4$], [$display(3/5) x^5$])]
  + #calc *AP style.* Let $R$ be the region bounded by $y = 4 - x^2$ and $y = x + 2$. (a) Find the area of $R$. (b) Find the perimeter of $R$. (c) Find the volume of the solid made when $R$ is revolved about the $x$-axis.
]
