#import "tpl.typ": *

#lesson(5, [Limit Laws and Direct Substitution], [Goal: compute limits exactly with the limit laws, and know when you can simply substitute.])

== The limit laws

Suppose $lim_(x -> c) f(x) = A$ and $lim_(x -> c) g(x) = B$, where $A$ and $B$ are real numbers, and $k$ is a constant. Then:

#align(center, table(
  columns: (auto, auto),
  align: (left + horizon, left + horizon),
  inset: (x: 10pt, y: 7pt),
  stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if y == 0 { accent-light } else { none },
  [*Law*], [*Statement*],
  [Sum and difference], [$lim_(x -> c) [f(x) plus.minus g(x)] = A plus.minus B$],
  [Constant multiple], [$lim_(x -> c) [k f(x)] = k A$],
  [Product], [$lim_(x -> c) [f(x) g(x)] = A B$],
  [Quotient], [$lim_(x -> c) (f(x))/(g(x)) = A/B quad$ *only if* $B != 0$],
  [Power], [$lim_(x -> c) [f(x)]^n = A^n$ for a positive integer $n$],
  [Root], [$lim_(x -> c) root(n, f(x)) = root(n, A)$ (for even $n$, need $A > 0$)],
  [Two basic limits], [$lim_(x -> c) k = k quad$ and $quad lim_(x -> c) x = c$],
))

In words: *the limit of a sum is the sum of the limits*, and so on, as long as every limit involved exists and you never divide by zero.

#example("5.1", [Using the laws])[
  Given $lim_(x -> 3) f(x) = 4$ and $lim_(x -> 3) g(x) = -2$, find
  (a) $lim_(x -> 3) [2 f(x) - g(x)^2]$ #h(1.5em) (b) $lim_(x -> 3) display((f(x))/(g(x)))$ #h(1.5em) (c) $lim_(x -> 3) sqrt(f(x) + 5)$.

  #sol[
  (a) $2(4) - (-2)^2 = 8 - 4 = 4$. #h(1em)
  (b) $display(4/(-2)) = -2$, allowed because $-2 != 0$. #h(1em)
  (c) $sqrt(4 + 5) = sqrt(9) = 3$.]
]

#check("5.1")[
  Use $lim_(x -> 1) f(x) = 6$ and $lim_(x -> 1) g(x) = 2$.
  + $lim_(x -> 1) [f(x) - 4 g(x)]$
  + $lim_(x -> 1) [f(x) g(x)]$
  + $lim_(x -> 1) display((f(x))/(g(x)))$
  + $lim_(x -> 1) [g(x)]^3$
  + $lim_(x -> 1) sqrt(f(x) + 3)$
]

== Direct substitution

Putting the laws together gives a shortcut.

#keybox(title: "Direct substitution")[
  If $f$ is a polynomial, a rational function, a root function, a trigonometric function, an exponential function, or a logarithm, and *$c$ is in the domain of $f$*, then
  $ lim_(x -> c) f(x) = f(c). $
  This also works for sums, differences, products, quotients, and compositions of these functions, as long as $c$ is in the domain.
]

So the *first step* for any limit is: try substituting. If you get a real number, you are done.

#example("5.2", [Direct substitution])[
  (a) $lim_(x -> 2) (x^3 - 4x + 1) = 8 - 8 + 1 = 1$.

  (b) $lim_(x -> -1) display((x^2 + 3)/(x - 1)) = display((1 + 3)/(-2)) = -2$, since the denominator is not $0$.

  (c) $lim_(x -> pi/3) (2 cos x) = 2 dot 1/2 = 1$.

  (d) $lim_(x -> 0) e^x cos x = e^0 cos 0 = 1$.
]

#check("5.2")[
  + $lim_(x -> 3) (x^2 - 5x + 2)$
  + $lim_(x -> 0) display((x + 4)/(x - 2))$
  + $lim_(x -> pi/2) (sin x + cos x)$
  + $lim_(x -> e) ln x$
  + Can you find $lim_(x -> 2) display((x + 2)/(x - 2))$ by direct substitution? Why or why not?
]

== Limits of compositions

If $lim_(x -> c) g(x) = B$ and $f$ is continuous at $B$ (Lesson 9 explains "continuous"; all the functions in the box above are continuous on their domains), then
$ lim_(x -> c) f(g(x)) = f(B). $
For example, $lim_(x -> 2) sqrt(x^2 + 5) = sqrt(9) = 3$, because $x^2 + 5 -> 9$ and the square root is continuous at $9$.

#example("5.3", [When the quotient law does not apply])[
  Given $lim_(x -> 1) f(x) = 3$ and $lim_(x -> 1) g(x) = 0$, can you use the quotient law to find $lim_(x -> 1) (f(x))/(g(x))$?

  #sol[ No. The denominator's limit is $0$, so the quotient law does not apply. In fact, the top approaches $3$ while the bottom approaches $0$, so the quotient becomes huge in size: the limit is not a finite number. Lesson 8 studies this "nonzero over zero" case.]
]

#check("5.3")[
  + $lim_(x -> 2) sqrt(x^3 + 1)$
  + $lim_(x -> 0) e^(sin x)$
  + Given $lim_(x -> 4) f(x) = 0$ and $lim_(x -> 4) g(x) = 7$, find $lim_(x -> 4) display((f(x))/(g(x)))$. Can the quotient law be used here?
]

#warnbox[
  - Using the quotient law when the bottom limit is $0$.
  - Substituting into a function at a point *outside* its domain, such as $ln x$ at $x = 0$ or $sqrt(x)$ at $x = -1$.
  - Substituting and getting $0/0$, then stopping. $0/0$ means "simplify first" (Lesson 6).
]

#practice(5)[
  For problems 1 to 5, use $lim_(x -> 2) f(x) = 4$, $lim_(x -> 2) g(x) = -1$, and $lim_(x -> 2) h(x) = 0$.
  + $lim_(x -> 2) [f(x) + 3 g(x)]$
  + $lim_(x -> 2) [f(x) g(x)]$
  + $lim_(x -> 2) display((f(x))/(g(x)))$
  + $lim_(x -> 2) [f(x)]^(3/2)$
  + Can the quotient law be used to find $lim_(x -> 2) display((g(x))/(h(x)))$? Explain what you can say about this limit.

  Evaluate each limit by direct substitution.
  #set enum(start: 6)
  + $lim_(x -> -1) (3x^3 - 2x + 5)$
  + $lim_(x -> 4) display((x^2 + 1)/(x - 2))$
  + $lim_(x -> pi) (cos x + x/pi)$
  + $lim_(x -> 3) sqrt(x^2 + 16)$
  + $lim_(x -> 0) e^(2x) cos x$
]
