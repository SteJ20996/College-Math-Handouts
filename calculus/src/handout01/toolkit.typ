#import "tpl.typ": *

#part([Toolkit: What You Need Before You Start], about: [A quick review of the algebra and trigonometry used in this handout. You do not need to memorize this page today; come back to it when you need it.])

== Functions and notation

A *function* $f$ takes an input $x$ and gives exactly one output $f(x)$. For example, if $f(x) = x^2 + 1$, then $f(3) = 3^2 + 1 = 10$. The *domain* is the set of inputs that are allowed. Two common reasons an input is not allowed: it makes a denominator equal to $0$, or it puts a negative number under a square root.

*Interval notation.* $(a, b)$ means $a < x < b$ (endpoints not included). $[a, b]$ means $a <= x <= b$ (endpoints included). $(a, oo)$ means $x > a$. The symbol $union$ joins two intervals, as in $(-oo, 2) union (2, oo)$, which means "every real number except $2$."

== Factoring patterns

#align(center, table(
  columns: (auto, auto),
  align: (left + horizon, left + horizon),
  inset: (x: 9pt, y: 7pt),
  stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if y == 0 { accent-light } else { none },
  [*Pattern*], [*Example*],
  [$a^2 - b^2 = (a - b)(a + b)$], [$x^2 - 9 = (x - 3)(x + 3)$],
  [$a^3 - b^3 = (a - b)(a^2 + a b + b^2)$], [$x^3 - 8 = (x - 2)(x^2 + 2x + 4)$],
  [$a^3 + b^3 = (a + b)(a^2 - a b + b^2)$], [$x^3 + 1 = (x + 1)(x^2 - x + 1)$],
  [$x^2 + (p + q)x + p q = (x + p)(x + q)$], [$x^2 - x - 6 = (x - 3)(x + 2)$],
  [Common factor], [$x^2 + 3x = x(x + 3)$],
))

== Conjugates and fractions

The *conjugate* of $sqrt(a) - b$ is $sqrt(a) + b$. Multiplying them removes the square root:
$ (sqrt(a) - b)(sqrt(a) + b) = a - b^2. $
To combine fractions, use a common denominator:
$ 1/(x + 3) - 1/3 = (3 - (x + 3))/(3(x + 3)) = (-x)/(3(x + 3)). $

== Absolute value

$|x|$ is the distance from $x$ to $0$, so it is never negative. As a piecewise function,
$ |x| = cases(x & "if" x >= 0, -x & "if" x < 0) $
Also, $sqrt(x^2) = |x|$, *not* $x$. For example, $sqrt((-3)^2) = sqrt(9) = 3$.

== Trigonometry (always in radians)

#align(center, table(
  columns: 6,
  align: center + horizon,
  inset: (x: 9pt, y: 7pt),
  stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if x == 0 { accent-light } else { none },
  [$x$], [$0$], [$pi/6$], [$pi/4$], [$pi/3$], [$pi/2$],
  [$sin x$], [$0$], [$1/2$], [$sqrt(2)/2$], [$sqrt(3)/2$], [$1$],
  [$cos x$], [$1$], [$sqrt(3)/2$], [$sqrt(2)/2$], [$1/2$], [$0$],
  [$tan x$], [$0$], [$sqrt(3)/3$], [$1$], [$sqrt(3)$], [undefined],
))

Useful facts: $sin^2 x + cos^2 x = 1$, $tan x = (sin x)/(cos x)$, $-1 <= sin x <= 1$, $-1 <= cos x <= 1$, $sin pi = 0$, $cos pi = -1$.

== Exponentials and logarithms

$e approx 2.718$. The function $e^x$ is always positive, and $e^0 = 1$. The natural logarithm $ln x$ is defined only for $x > 0$, with $ln 1 = 0$ and $ln e = 1$. The two functions undo each other: $ln(e^x) = x$ and $e^(ln x) = x$.
