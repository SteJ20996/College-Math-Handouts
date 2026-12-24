#import "tpl.typ": *

#lesson(7, [Applying Properties of Definite Integrals], [Goal: use the rules of definite integrals to reverse, combine, and split integrals, and evaluate them from geometry and given values.], newpage: false)

== Two special cases: equal limits and reversed limits

In Lesson 4 the definite integral $integral_a^b f(x) dif x$ was the limit of Riemann sums with width $Delta x = display((b - a)/n)$. Two simple cases follow from this.

*Equal limits:* if $a = b$, every rectangle has width $0$, so the integral is $0$. *Reversed limits:* going from $b$ back to $a$ makes $Delta x = display((a - b)/n)$, the negative of before, so every term of the sum and the integral change sign.

#keybox(title: "Equal and reversed limits")[
  $ integral_a^a f(x) dif x = 0 #h(3em) integral_b^a f(x) dif x = - integral_a^b f(x) dif x $
  Switching the limits switches the sign.
]

#example("7.1", [Using the two rules])[
  (a) Find $integral_5^5 sqrt(x^3 + 1) dif x$. #h(2em) (b) Given $integral_1^4 f(x) dif x = 6$, find $integral_4^1 f(x) dif x$. \
  (c) Use a triangle to find $integral_0^4 x dif x$. Then find $integral_4^0 x dif x$.

  #sol[ (a) The limits are equal, so the integral is $0$. We do not need to know anything about $sqrt(x^3 + 1)$.
  \
  (b) Reversing the limits changes the sign: $integral_4^1 f(x) dif x = -6$.
  \
  (c) On $[0, 4]$ the region under $y = x$ is a triangle with base $4$ and height $4$, so $integral_0^4 x dif x = display(1/2) dot 4 dot 4 = 8$. Then $integral_4^0 x dif x = -8$.]
]

#check("7.1")[
  + Find $integral_3^3 e^(x^2) dif x$.
  + Given $integral_2^7 f(x) dif x = 9$, find $integral_7^2 f(x) dif x$.
  + Use a triangle to find $integral_0^2 x dif x$. Then find $integral_2^0 x dif x$.
  + Suppose $integral_a^b f(x) dif x = integral_b^a f(x) dif x$. What must $integral_a^b f(x) dif x$ be? Explain.
]

== Constant multiples, sums, and differences

A definite integral is a limit of sums, and sums follow simple rules. A constant factor can come out of a sum, and the sum of two sums can be split. So the same is true for integrals.

#keybox(title: "Linearity rules")[
  For a constant $k$:
  $ integral_a^b k f(x) dif x = k integral_a^b f(x) dif x #h(3em) integral_a^b (f(x) plus.minus g(x)) dif x = integral_a^b f(x) dif x plus.minus integral_a^b g(x) dif x $
  The integral of a constant is a rectangle: $integral_a^b k dif x = k(b - a)$.
]

#example("7.2", [Using given values])[
  Suppose $integral_0^3 f(x) dif x = 5$ and $integral_0^3 g(x) dif x = -2$. Find \
  (a) $integral_0^3 (2 f(x) - 3 g(x)) dif x$ #h(2em) (b) $integral_0^3 (f(x) + 4) dif x$ #h(2em) (c) $integral_0^3 (f(x) - 2x) dif x$

  #sol[ (a) Split, then take out the constants: $2 dot 5 - 3 dot (-2) = 10 + 6 = 16$.
  \
  (b) $integral_0^3 f(x) dif x + integral_0^3 4 dif x = 5 + 4 dot 3 = 17$. The $4$ is integrated over the width $3$; it is *not* just added once.
  \
  (c) $integral_0^3 2x dif x$ is a triangle with base $3$ and height $2 dot 3 = 6$, so it equals $display(1/2) dot 3 dot 6 = 9$. Then $integral_0^3 (f(x) - 2x) dif x = 5 - 9 = -4$.]
]

#check("7.2")[
  + Given $integral_1^4 f(x) dif x = 3$ and $integral_1^4 g(x) dif x = -5$, find $integral_1^4 (f(x) + g(x)) dif x$.
  + With the same values, find $integral_1^4 (4 f(x) - g(x)) dif x$ and $integral_1^4 (f(x) + 2) dif x$.
  + Use geometry and the rules to find $integral_0^2 (3x + 5) dif x$.
  + Use a semicircle to find $integral_(-2)^2 5 sqrt(4 - x^2) dif x$.
]

== Splitting an interval

#grid(columns: (1fr, 44%), column-gutter: 16pt, align: horizon, [
If $b$ is between $a$ and $c$, the area from $a$ to $c$ is the area from $a$ to $b$ plus the area from $b$ to $c$. This is called *additivity*.
#keybox(title: "Additivity")[
  $ integral_a^b f(x) dif x + integral_b^c f(x) dif x = integral_a^c f(x) dif x $
]
Thanks to the reversed-limits rule, this is true for *any* order of $a$, $b$, $c$. To find an unknown piece, write this equation and solve it.
], fig("n07_split", width: 100%, caption: [The whole area from $a$ to $c$ is $A + B$.]))

#example("7.3", [Finding an unknown piece])[
  Suppose $integral_0^5 f(x) dif x = 7$, $integral_2^5 f(x) dif x = 3$, and $integral_5^8 f(x) dif x = -4$. Find \
  (a) $integral_0^2 f(x) dif x$ #h(2em) (b) $integral_0^8 f(x) dif x$ #h(2em) (c) $integral_8^2 f(x) dif x$ #h(2em) (d) $integral_0^2 (3 f(x) - 1) dif x$

  #sol[ (a) By additivity, $integral_0^2 f(x) dif x + 3 = 7$, so $integral_0^2 f(x) dif x = 4$.
  \
  (b) $integral_0^8 f(x) dif x = integral_0^5 f(x) dif x + integral_5^8 f(x) dif x = 7 + (-4) = 3$.
  \
  (c) $integral_2^8 f(x) dif x = 3 + (-4) = -1$. Reverse the limits: $integral_8^2 f(x) dif x = 1$.
  \
  (d) Use part (a) and the rules: $3 dot 4 - 1 dot (2 - 0) = 12 - 2 = 10$.]
]

#check("7.3")[
  + Given $integral_0^3 f(x) dif x = 4$ and $integral_3^7 f(x) dif x = 6$, find $integral_0^7 f(x) dif x$.
  + Given $integral_1^9 f(x) dif x = 12$ and $integral_1^5 f(x) dif x = 8$, find $integral_5^9 f(x) dif x$.
  + Given $integral_(-2)^4 g(x) dif x = 1$ and $integral_0^4 g(x) dif x = 7$, find $integral_(-2)^0 g(x) dif x$ and $integral_0^(-2) g(x) dif x$.
  + Given $integral_0^2 h(x) dif x = 3$ and $integral_0^5 h(x) dif x = -1$, find $integral_2^5 h(x) dif x$ and $integral_5^2 2 h(x) dif x$.
]

== Piecewise functions, absolute values, and jumps

For a function given in pieces, split the integral where the formula changes. Then find each piece with geometry.

A *jump discontinuity* does not stop us. A single point has width $0$, so the value of the function at that one point does not change any area. The integral of a function with a few jumps is still defined.

An absolute value such as $abs(x - 2)$ is a V shape with its corner at $x = 2$. Split at the corner.


#example("7.4", [A jump and an absolute value])[
  (a) Let $f(x) = cases(x + 1 & "if " x < 1, 3 & "if " x >= 1)$. Find $integral_(-1)^4 f(x) dif x$. #h(2em) (b) Find $integral_0^5 abs(x - 2) dif x$.

  #sol[ (a) Split at $x = 1$. On $[-1, 1]$: a triangle with base $2$ and height $2$, area $2$. On $[1, 4]$: a rectangle $3$ by $3$, area $9$. The jump at $x = 1$ does not matter. So $integral_(-1)^4 f(x) dif x = 2 + 9 = 11$.
  \
  (b) Split at the corner $x = 2$. On $[0, 2]$: a triangle with base $2$ and height $2$, area $2$. On $[2, 5]$: a triangle with base $3$ and height $3$, area $display(9/2)$. So $integral_0^5 abs(x - 2) dif x = 2 + display(9/2) = display(13/2)$.]
]

#fig("n07_pieces", width: 70%, caption: [Numbers are areas. (a) The function of Example 7.4(a). (b) $y = abs(x - 2)$ on $[0, 5]$.])

#grid(columns: (1fr, 42%), column-gutter: 16pt, align: horizon, [
#example("7.5", [Properties with a graph])[
  The graph of $f$ on $[-4, 5]$ is made of a semicircle and two line segments, as shown. Find \
  (a) $integral_(-4)^0 f(x) dif x$ #h(1.5em) (b) $integral_0^5 f(x) dif x$ \
  (c) $integral_5^(-4) f(x) dif x$ #h(1.5em) (d) $integral_0^5 (2 f(x) + 1) dif x$

  #sol[ (a) The semicircle has radius $2$ and lies below the axis: $-display(1/2) pi (2)^2 = -2 pi$.
  \
  (b) Triangles: $2$ on $[0, 2]$, $2$ on $[2, 4]$, and $-display(1/2)$ on $[4, 5]$ (below). Total $display(7/2)$.
  \
  (c) $integral_(-4)^5 f(x) dif x = display(7/2) - 2 pi$. Reverse: $2 pi - display(7/2)$.
  \
  (d) $2 dot display(7/2) + 1 dot 5 = 12$.]
]
], fig("n07_graph", width: 100%, caption: [The graph of $f$ for Example 7.5. Blue area counts as positive, red as negative.]))

#check("7.4")[
  + Find $integral_(-3)^3 abs(x) dif x$.
  + Find $integral_0^6 abs(x - 4) dif x$.
  + Let $f(x) = cases(1 & "if " x < 2, 4 & "if " x >= 2)$. Find $integral_0^5 f(x) dif x$.
  + Let $f(x) = cases(x + 3 & "if " x < 0, x - 2 & "if " x >= 0)$. Find $integral_(-3)^4 f(x) dif x$.
]

#warnbox[
  - *Adding a constant only once.* $integral_0^3 (f(x) + 4) dif x$ is $integral_0^3 f(x) dif x + 12$, not $+ 4$. The constant is integrated over the width.
  - *Multiplying integrals.* There is no product rule. The integral of $f(x) g(x)$ is usually *not* the product of the two integrals. In the same way, the integral of $(f(x))^2$ is usually not the square of the integral of $f(x)$.
  - *Forgetting the sign when the limits are reversed.* $integral_5^2 f(x) dif x = - integral_2^5 f(x) dif x$.
  - *Subtracting the wrong way.* Write the full additivity equation before you subtract. In Example 7.3 the equation $integral_0^2 f(x) dif x + 3 = 7$ shows that the missing piece is $7 - 3 = 4$.
  - *Treating area below the axis as positive.* A region below the $x$-axis adds a negative amount to the integral.
]

#practice(7)[
  + Find $integral_2^2 (x^3 + 7) dif x$.
  + Given $integral_1^5 f(x) dif x = -4$, find $integral_5^1 f(x) dif x$ and $integral_1^5 3 f(x) dif x$.
  + Find $integral_(-1)^3 5 dif x$.
  + Use geometry to find $integral_0^6 (display(x/2) + 1) dif x$.
  + Use geometry to find $integral_(-3)^3 sqrt(9 - x^2) dif x$.
  + Given $integral_0^4 f(x) dif x = 6$ and $integral_0^4 g(x) dif x = 2$, find $integral_0^4 (f(x) - 2 g(x) + 3) dif x$.
  + Given $integral_(-2)^6 f(x) dif x = 10$ and $integral_(-2)^1 f(x) dif x = 4$, find $integral_1^6 f(x) dif x$ and $integral_6^1 f(x) dif x$.
  + Given $integral_0^3 f(x) dif x = 2$ and $integral_3^8 f(x) dif x = 5$, find $integral_8^0 f(x) dif x$.
  + Find $integral_(-2)^4 abs(x - 1) dif x$.
  + Let $f(x) = cases(2 & "if " x < 2, x - 1 & "if " x >= 2)$. Find $integral_0^5 f(x) dif x$.
  + Find $integral_0^4 (abs(x - 2) - 1) dif x$. Explain your answer with a sketch.
  + Given $integral_1^4 f(x) dif x = 12$, find the constant $k$ so that $integral_1^4 (f(x) + k) dif x = 0$.
  + *AP style.* Use the graph of $f$ in Example 7.5. Find \
    (a) $integral_(-4)^(-2) f(x) dif x$ #h(1.5em) (b) $integral_2^5 f(x) dif x$ #h(1.5em) (c) $integral_(-2)^4 f(x) dif x$ #h(1.5em) (d) $integral_(-4)^5 (3 - 2 f(x)) dif x$
  + *AP style.* The function $f$ is continuous, and \
    $integral_0^10 f(x) dif x = 18$, #h(1em) $integral_0^4 f(x) dif x = 5$, #h(1em) $integral_7^10 f(x) dif x = 4$. \
    (a) Find $integral_4^7 f(x) dif x$. #h(1.5em) (b) Find $integral_7^4 (2 f(x) - 1) dif x$. \
    (c) A student says $integral_0^4 (f(x))^2 dif x = 25$. Is this correct? Explain.
]
