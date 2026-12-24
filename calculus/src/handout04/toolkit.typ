#import "tpl.typ": *

#part([Toolkit: What You Need Before You Start], about: [The derivative rules from Handouts 2 and 3 and the geometry used in this handout. Come back to this page whenever a step looks unfamiliar.])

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
*Implicit differentiation.* Differentiate both sides. A quantity that depends on the input gets a factor for its own rate. In this handout the input is usually time $t$, so $display(d/(d t)) [r^2] = 2r display((d r)/(d t))$.

*Second derivative.* $f''$ is the derivative of $f'$. If $f'' > 0$ the graph of $f$ bends up; if $f'' < 0$ it bends down.

== Geometry formulas

#align(center, table(
  columns: (auto, auto, auto, auto),
  align: (left + horizon, left + horizon, left + horizon, left + horizon),
  inset: (x: 9pt, y: 4.5pt),
  stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if y == 0 { accent-light } else { none },
  [*Shape*], [*Formula*], [*Shape*], [*Formula*],
  [circle, area], [$A = pi r^2$], [sphere, volume], [$V = display(4/3) pi r^3$],
  [circle, circumference], [$C = 2 pi r$], [sphere, surface area], [$S = 4 pi r^2$],
  [square, area], [$A = s^2$], [cube, volume], [$V = s^3$],
  [triangle, area], [$A = display(1/2) b h$], [cylinder, volume], [$V = pi r^2 h$],
  [right triangle], [$a^2 + b^2 = c^2$], [cone, volume], [$V = display(1/3) pi r^2 h$],
))

== Similar triangles and right-triangle trig

Two triangles with the same angles are *similar*: their matching sides are in the same ratio. If a small triangle with legs $a$ and $b$ sits inside a large one with matching legs $A$ and $B$, then $display(a/b = A/B)$.

In a right triangle with angle $theta$: $display(sin theta = "opp"/"hyp")$, $display(cos theta = "adj"/"hyp")$, $display(tan theta = "opp"/"adj")$.
