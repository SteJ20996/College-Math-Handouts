#import "tpl.typ": *

#part([Toolkit: What You Need Before You Start], about: [The derivative rules from Handouts 2 and 3 and the algebra used in this handout. Come back to this page whenever a step looks unfamiliar.])

== Derivative rules from Handouts 2 and 3

#align(center, table(
  columns: (auto, auto, auto, auto),
  align: (left + horizon, left + horizon, left + horizon, left + horizon),
  inset: (x: 9pt, y: 4.5pt),
  stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if y == 0 { accent-light } else { none },
  [*Function*], [*Derivative*], [*Function*], [*Derivative*],
  [$x^n$], [$n x^(n - 1)$], [$sin u$], [$cos u dot u'$],
  [$f(x) g(x)$], [$f' g + f g'$], [$cos u$], [$-sin u dot u'$],
  [$display(f(x)/g(x))$], [$display((f' g - f g')/g^2)$], [$tan u$], [$sec^2 u dot u'$],
  [$f(g(x))$], [$f'(g(x)) dot g'(x)$], [$e^u$], [$e^u dot u'$],
  [$u^n$], [$n u^(n - 1) dot u'$], [$ln u$], [$display((u')/u)$],
))
*Implicit differentiation.* Differentiate both sides. A quantity that depends on the input gets a factor for its own rate. When $y$ depends on $x$, $display(d/(d x)) [y^2] = 2y display((d y)/(d x))$.

*Second derivative.* $f''$ is the derivative of $f'$. It tells how fast $f'$ changes.

== Interval notation

$(a, b)$ means $a < x < b$ (ends left out). $[a, b]$ means $a <= x <= b$ (ends included). $(-oo, 2)$ means $x < 2$, and $(3, oo)$ means $x > 3$. Infinity never gets a square bracket.

== Solving an inequality with a sign chart

To find where an expression such as $(x - 1)(x + 3)$ is positive or negative:
+ Find where it is $0$ or undefined: here $x = -3$ and $x = 1$.
+ These numbers cut the number line into intervals. On each interval the sign cannot change.
+ Test one number in each interval.

#vtable(([Interval], [$x < -3$], [$-3 < x < 1$], [$x > 1$]), ([Test point], [$x = -4$], [$x = 0$], [$x = 2$]), ([Sign of $(x - 1)(x + 3)$], [$(-)(-) = +$], [$(-)(+) = -$], [$(+)(+) = +$]))

A squared factor such as $(x - 2)^2$ is never negative, so it does not change the sign when $x$ passes $2$.

== Factoring patterns

#align(center, block(breakable: false, table(
  columns: (auto, auto),
  align: (left + horizon, left + horizon),
  inset: (x: 9pt, y: 4.5pt),
  stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if y == 0 { accent-light } else { none },
  [*Pattern*], [*Example*],
  [common factor], [$3x^2 - 12x = 3x(x - 4)$],
  [difference of squares], [$x^2 - 9 = (x - 3)(x + 3)$],
  [trinomial], [$x^2 - x - 6 = (x - 3)(x + 2)$],
  [common power factor], [$x^(1/3) + 2x^(-2/3) = x^(-2/3) (x + 2)$],
  [common exponential factor], [$x e^x + e^x = e^x (x + 1)$],
)))
Since $e^x > 0$ for every $x$, a factor $e^x$ never changes a sign.

== Trig values you will need

On $[0, 2 pi]$: $sin x = 0$ at $0, pi, 2 pi$; $cos x = 0$ at $display(pi/2)$ and $display((3 pi)/2)$. $sin x = cos x$ at $display(pi/4)$ and $display((5 pi)/4)$. $display(sin(pi/6) = 1/2)$, $display(cos(pi/3) = 1/2)$, $display(sin(pi/4) = cos(pi/4) = sqrt(2)/2)$.
