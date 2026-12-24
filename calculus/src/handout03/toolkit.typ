#import "tpl.typ": *

#part([Toolkit: What You Need Before You Start], about: [The derivative rules from Handout 2 and the algebra and trigonometry used in this handout. Come back to this page whenever a step looks unfamiliar.])

== Derivative rules from Handout 2

#align(center, table(
  columns: (auto, auto, auto, auto),
  align: (left + horizon, left + horizon, left + horizon, left + horizon),
  inset: (x: 9pt, y: 7pt),
  stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if y == 0 { accent-light } else { none },
  [*Function*], [*Derivative*], [*Function*], [*Derivative*],
  [$c$ (constant)], [$0$], [$sin x$], [$cos x$],
  [$x^n$], [$n x^(n - 1)$], [$cos x$], [$-sin x$],
  [$c f(x)$], [$c f'(x)$], [$tan x$], [$sec^2 x$],
  [$f(x) plus.minus g(x)$], [$f'(x) plus.minus g'(x)$], [$cot x$], [$-csc^2 x$],
  [$f(x) g(x)$], [$f' g + f g'$], [$sec x$], [$sec x tan x$],
  [$display(f(x)/g(x))$], [$display((f' g - f g')/g^2)$], [$csc x$], [$-csc x cot x$],
  [$e^x$], [$e^x$], [$ln x$], [$display(1/x)$],
))

== Exponents and logarithms

#align(center, table(
  columns: (auto, auto),
  align: (left + horizon, left + horizon),
  inset: (x: 9pt, y: 7pt),
  stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if y == 0 { accent-light } else { none },
  [*Rule*], [*Example*],
  [$sqrt(x) = x^(1/2)$, #h(4pt) $root(n, x^m) = x^(m/n)$, #h(4pt) $display(1/x^n) = x^(-n)$], [$display(1/sqrt(x^2 + 1) = (x^2 + 1)^(-1/2))$],
  [$ln(a b) = ln a + ln b$, #h(4pt) $ln display(a/b) = ln a - ln b$], [$ln display((x^2)/(x + 1)) = 2 ln x - ln(x + 1)$],
  [$ln(a^k) = k ln a$], [$ln sqrt(x) = display(1/2) ln x$],
  [$e^(ln x) = x$ #h(4pt) $(x > 0)$, #h(4pt) $ln(e^x) = x$], [$e^(3 ln x) = x^3$],
  [$a = e^(ln a)$, so $a^x = e^(x ln a)$], [$2^x = e^(x ln 2)$],
  [change of base: $display(log_a x = (ln x)/(ln a))$], [$display(log_2 x = (ln x)/(ln 2))$],
))

== Inverse functions

$f$ and $g$ are inverses when $f(g(x)) = x$ and $g(f(x)) = x$. We write $g = f^(-1)$.
- $f(a) = b$ exactly when $f^(-1)(b) = a$.
- The graph of $f^(-1)$ is the graph of $f$ reflected across the line $y = x$: the point $(a, b)$ becomes $(b, a)$.
- A function has an inverse only if it is one-to-one (each output comes from one input). A function that is always increasing, or always decreasing, is one-to-one.
- $f^(-1)(x)$ is *not* $display(1/(f(x)))$.

== Exact trig values

#align(center, table(
  columns: (auto, auto, auto, auto, auto, auto),
  align: center + horizon,
  inset: (x: 10pt, y: 7pt),
  stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if x == 0 { accent-light } else { none },
  [$theta$], [$0$], [$display(pi/6)$], [$display(pi/4)$], [$display(pi/3)$], [$display(pi/2)$],
  [$sin theta$], [$0$], [$display(1/2)$], [$display(sqrt(2)/2)$], [$display(sqrt(3)/2)$], [$1$],
  [$cos theta$], [$1$], [$display(sqrt(3)/2)$], [$display(sqrt(2)/2)$], [$display(1/2)$], [$0$],
  [$tan theta$], [$0$], [$display(sqrt(3)/3)$], [$1$], [$sqrt(3)$], [undefined],
))
Identities: $sin^2 x + cos^2 x = 1$ and $1 + tan^2 x = sec^2 x$. Sine is odd: $sin(-x) = -sin x$, and so is tangent.

== Lines

The line with slope $m$ through $(x_1, y_1)$ is $y - y_1 = m(x - x_1)$. A line perpendicular to slope $m$ has slope $display(-1/m)$. A horizontal line has slope $0$; a vertical line has no slope.
