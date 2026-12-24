#import "tpl.typ": *

#part([Toolkit: What You Need Before You Start], about: [The derivative rules from Handouts 2 and 3, area formulas from geometry, and the algebra used in this handout. Come back to this page whenever a step looks unfamiliar.])

== Derivative rules from Handouts 2 and 3

Integration undoes differentiation, so every rule below will be read backward in Lessons 8 to 12.

#align(center, table(
  columns: (auto, auto, auto, auto),
  align: (left + horizon, left + horizon, left + horizon, left + horizon),
  inset: (x: 9pt, y: 4.5pt),
  stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if y == 0 { accent-light } else { none },
  [*Function*], [*Derivative*], [*Function*], [*Derivative*],
  [$x^n$], [$n x^(n - 1)$], [$sin x$], [$cos x$],
  [$e^x$], [$e^x$], [$cos x$], [$-sin x$],
  [$ln x$], [$display(1/x)$], [$tan x$], [$sec^2 x$],
  [$arctan x$], [$display(1/(1 + x^2))$], [$sec x$], [$sec x tan x$],
  [$arcsin x$], [$display(1/sqrt(1 - x^2))$], [$cot x$], [$-csc^2 x$],
  [$f(g(x))$], [$f'(g(x)) dot g'(x)$], [$csc x$], [$-csc x cot x$],
))

== Area formulas from geometry

Lessons 1 to 7 find areas under graphs made of straight pieces and circle arcs.

#align(center, table(
  columns: (auto, auto, auto, auto),
  align: (left + horizon, left + horizon, left + horizon, left + horizon),
  inset: (x: 9pt, y: 4.5pt),
  stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if y == 0 { accent-light } else { none },
  [*Shape*], [*Area*], [*Shape*], [*Area*],
  [rectangle], [$b h$], [circle, radius $r$], [$pi r^2$],
  [triangle], [$display(1/2) b h$], [semicircle], [$display(1/2) pi r^2$],
  [trapezoid, parallel sides $h_1$, $h_2$, width $w$], [$display(1/2) (h_1 + h_2) w$], [quarter circle], [$display(1/4) pi r^2$],
))

== Rewriting with exponents

Many integrals become easy once roots and fractions are written as powers.
$ sqrt(x) = x^(1/2), quad root(3, x^2) = x^(2/3), quad 1/x^3 = x^(-3), quad 1/sqrt(x) = x^(-1/2), quad (x^2 + 1)/x = x + x^(-1). $
Rules: $x^a dot x^b = x^(a + b)$, $display(x^a/x^b) = x^(a - b)$, $(x^a)^b = x^(a b)$.

== Logarithms and exponentials

$ln 1 = 0$, $ln e = 1$, $e^0 = 1$, $e^(ln a) = a$, $ln(a b) = ln a + ln b$, $ln display(a/b) = ln a - ln b$, $ln a^k = k ln a$.

== Trig and inverse trig values

On $[0, 2 pi]$: $sin x = 0$ at $0, pi, 2 pi$; $cos x = 0$ at $display(pi/2)$ and $display((3 pi)/2)$. \
$display(sin(pi/6) = cos(pi/3) = 1/2)$, $display(sin(pi/4) = cos(pi/4) = sqrt(2)/2)$, $display(sin(pi/3) = cos(pi/6) = sqrt(3)/2)$.

$arctan 0 = 0$, $display(arctan 1 = pi/4)$, $display(arctan sqrt(3) = pi/3)$, $arcsin 0 = 0$, $display(arcsin 1/2 = pi/6)$, $display(arcsin 1 = pi/2)$.

== Units of a product

When you multiply a rate by a time, the units multiply too: $(5$~#box[gal/min]$) dot (3$~#box[min]$) = 15$~gallons. This is why the area under a rate graph is an *amount*.
