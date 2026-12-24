#import "tpl.typ": *

#part([Toolkit: What You Need Before You Start], about: [The limits, algebra, and trigonometry used in this handout. Most of it comes from Handout 1. Come back to this page whenever a step looks unfamiliar.])

== Limits from Handout 1

To find $lim_(x -> c) f(x)$, first *substitute* $x = c$. If you get a real number, that is the limit. If you get $display(0/0)$, rewrite and substitute again:
- *factor and cancel*: $display((x^2 - 9)/(x - 3) = x + 3)$ for $x != 3$;
- *multiply by the conjugate*: multiply $sqrt(a) - b$ by $sqrt(a) + b$ to get $a - b^2$;
- *combine fractions* over a common denominator;
- *expand* powers such as $(a + h)^2$.

Two special limits (radians only):
$ lim_(h -> 0) (sin h)/h = 1 quad quad quad lim_(h -> 0) (cos h - 1)/h = 0 $

== Expanding powers of a sum

#align(center, table(
  columns: (auto, auto),
  align: (left + horizon, left + horizon),
  inset: (x: 9pt, y: 7pt),
  stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if y == 0 { accent-light } else { none },
  [*Power*], [*Expanded*],
  [$(x + h)^2$], [$x^2 + 2x h + h^2$],
  [$(x + h)^3$], [$x^3 + 3x^2 h + 3x h^2 + h^3$],
  [$(x + h)^4$], [$x^4 + 4x^3 h + 6x^2 h^2 + 4x h^3 + h^4$],
))
Notice the pattern: after the first term $x^n$, the next term is always $n x^(n - 1) h$, and every term after that contains $h^2$ or a higher power of $h$.

== Exponent rules for rewriting

#align(center, table(
  columns: (auto, auto, auto),
  align: (left + horizon, left + horizon, left + horizon),
  inset: (x: 9pt, y: 7pt),
  stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if y == 0 { accent-light } else { none },
  [*Rule*], [*Example*], [*Example*],
  [$sqrt(x) = x^(1/2)$, #h(4pt) $root(n, x^m) = x^(m/n)$], [$root(3, x) = x^(1/3)$], [$sqrt(x^3) = x^(3/2)$],
  [$display(1/x^n) = x^(-n)$], [$display(1/x = x^(-1))$], [$display(5/x^2 = 5x^(-2))$],
  [$x^a dot x^b = x^(a + b)$], [$x sqrt(x) = x^(3/2)$], [$x^2 dot x^(-1/2) = x^(3/2)$],
  [$display(x^a/x^b) = x^(a - b)$], [$display(x^3/sqrt(x) = x^(5/2))$], [$display(x/x^3 = x^(-2))$],
))

== Lines

The *slope* of the line through $(x_1, y_1)$ and $(x_2, y_2)$ is $display(m = (y_2 - y_1)/(x_2 - x_1))$. The line with slope $m$ through $(x_1, y_1)$ has *point-slope form*
$ y - y_1 = m(x - x_1). $
Parallel lines have equal slopes. Perpendicular lines have slopes that multiply to $-1$, so a line perpendicular to slope $m$ has slope $display(-1/m)$.

== Trigonometry, exponentials, and logarithms

Angle sum formulas:
$ sin(x + h) = sin x cos h + cos x sin h quad quad cos(x + h) = cos x cos h - sin x sin h $
Identities:
$ sin^2 x + cos^2 x = 1, quad 1 + tan^2 x = sec^2 x $
$ tan x = (sin x)/(cos x), quad cot x = (cos x)/(sin x), quad sec x = 1/(cos x), quad csc x = 1/(sin x) $

Logarithm and exponent rules (for positive inputs):
$ ln(a b) = ln a + ln b, quad ln(a^k) = k ln a, quad ln 1 = 0, quad ln e = 1, quad e^(a + b) = e^a e^b $
