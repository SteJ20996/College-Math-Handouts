#import "tpl.typ": *

#lesson(11, [Higher-Order Derivatives], [Goal: find second, third, and higher derivatives, read their meaning, and spot patterns in repeated derivatives.])

== Derivatives of derivatives

The derivative $f'$ is a function, so it has a derivative too. That is the *second derivative* $f''$. Its derivative is the *third derivative* $f'''$, and so on.

#align(center, table(
  columns: (auto, auto, auto, auto),
  align: (left + horizon, center + horizon, center + horizon, center + horizon),
  inset: (x: 10pt, y: 7pt),
  stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if y == 0 { accent-light } else { none },
  [*Derivative*], [*Prime notation*], [*Function notation*], [*Leibniz notation*],
  [first], [$y'$], [$f'(x)$], [$display((d y)/(d x))$],
  [second], [$y''$], [$f''(x)$], [$display((d^2 y)/(d x^2))$],
  [third], [$y'''$], [$f'''(x)$], [$display((d^3 y)/(d x^3))$],
  [fourth], [$y^((4))$], [$f^((4))(x)$], [$display((d^4 y)/(d x^4))$],
  [$n$th], [$y^((n))$], [$f^((n))(x)$], [$display((d^n y)/(d x^n))$],
))
From the fourth derivative on, the order goes in parentheses: $f^((4))(x)$ is a derivative, but $f^4(x)$ means $[f(x)]^4$.

#example("11.1", [Down to zero])[
  Find all the derivatives of $f(x) = x^4 - 3x^2 + 5x$.

  #sol[ $f'(x) = 4x^3 - 6x + 5$, #h(3pt) $f''(x) = 12x^2 - 6$, #h(3pt) $f'''(x) = 24x$, #h(3pt) $f^((4))(x) = 24$, #h(3pt) $f^((5))(x) = 0$. Every derivative after that is $0$. A polynomial of degree $n$ has $f^((n + 1))(x) = 0$.]
]

#example("11.2", [Second derivatives with the Chain Rule])[
  Find $y''$ for (a) $y = e^(x^2)$ #h(1em) (b) $y = ln(1 + x^2)$.

  #sol[ (a) $y' = 2x e^(x^2)$. Product Rule for $y''$:
  $ y'' = 2e^(x^2) + 2x dot 2x e^(x^2) = (4x^2 + 2) e^(x^2). $
  (b) $display(y' = (2x)/(1 + x^2))$. Quotient Rule:
  $ y'' = (2(1 + x^2) - 2x dot 2x)/(1 + x^2)^2 = (2 - 2x^2)/(1 + x^2)^2. $]
]

#check("11.1")[
  + Find $f''(x)$ for $f(x) = 2x^5 - x^3 + 7$.
  + Find $y''$ for $y = sqrt(x)$.
  + Find $f''(x)$ for $f(x) = sin(3x)$.
  + Find $y''$ for $y = x e^x$.
]

== What the second derivative means

*Motion.* If $s(t)$ is position, then $v(t) = s'(t)$ is velocity, and the *acceleration* is the rate of change of velocity:
$ a(t) = v'(t) = s''(t). $

#example("11.3", [Position, velocity, acceleration])[
  A particle moves on a line with position $s(t) = t^3 - 6t^2 + 9t$ meters at time $t$ seconds. Find $v(t)$ and $a(t)$, and give both at $t = 1$ and $t = 4$.

  #sol[ $v(t) = 3t^2 - 12t + 9$ m/s and $a(t) = 6t - 12$ m/s#super[2].
  \
  At $t = 1$: $v = 0$ and $a = -6$. The particle is stopped for an instant, and its velocity is decreasing.
  \
  At $t = 4$: $v = 9$ and $a = 12$. It moves in the positive direction, and its velocity is increasing.]
]

*Graphs.* $f''$ tells how the slope $f'$ changes. Where $f'' > 0$, slopes increase and the graph bends upward. Where $f'' < 0$, slopes decrease and the graph bends downward. Handout 5 builds on this idea.

#fig("h10_bending", width: 60%, caption: [$f(x) = x^3 - 3x$ has $f''(x) = 6x$. The graph bends down for $x < 0$ and up for $x > 0$.])

#check("11.2")[
  + A particle has position $s(t) = t^3 - 4t^2 + 2$. Find its acceleration at $t = 2$.
  + For $f(x) = x^3 - 6x^2$, find where $f''(x) > 0$.
  + For $y = 4t^2 - t^4$, find $display((d^2 y)/(d t^2))$ at $t = 1$.
]

== Patterns in repeated derivatives

#example("11.4", [The cycle of sine])[
  Find $display((d^(87))/(d x^(87))) [sin x]$.

  #sol[ The derivatives of $sin x$ repeat every four steps:
  $ sin x -> cos x -> -sin x -> -cos x -> sin x -> dots.h $
  Since $87 = 4 dot 21 + 3$, the 87th derivative is the same as the 3rd: $-cos x$.]
]

#example("11.5", [Exponential and reciprocal patterns])[
  Find a formula for the $n$th derivative of (a) $y = e^(3x)$ #h(1em) (b) $y = display(1/x)$.

  #sol[ (a) Each derivative brings out one more factor $3$: $y^((n)) = 3^n e^(3x)$.
  \
  (b) $display(y' = -1/x^2)$, #h(3pt) $display(y'' = 2/x^3)$, #h(3pt) $display(y''' = -6/x^4)$, #h(3pt) $display(y^((4)) = 24/x^5)$. The signs alternate, and the tops are $1, 2, 6, 24$, which are $1!, 2!, 3!, 4!$. So
  $ y^((n)) = ((-1)^n n!)/x^(n + 1). $]
]

#check("11.3")[
  + Find $display((d^(50))/(d x^(50))) [cos x]$.
  + Find a formula for the $n$th derivative of $y = e^(-2x)$.
  + Find $f^((10))(x)$ for $f(x) = x^(10)$.
  + Show that $y = 3 sin(2x)$ satisfies $y'' + 4y = 0$.
]

#warnbox[
  - *Squaring instead of differentiating.* $f''(x)$ is not $[f'(x)]^2$.
  - *Confusing $f^((4))$ with $f^4$.* The parentheses mean "fourth derivative".
  - *Not simplifying $f'$.* Simplify the first derivative before you differentiate it again.
  - *Forgetting the Product Rule the second time.* $y' = 2x e^(x^2)$ is a product, so $y''$ has two terms.
]

#practice(11)[
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
  + Find $f'''(x)$ for $f(x) = x^5 - 4x^3 + x$.
  + Find $y''$ for $y = (2x + 1)^5$.
  + Find $y''$ for $y = display(1/(x + 1))$.
  + Find $y''$ for $y = cos(x^2)$.
  ],
  [
  #set enum(start: 5)
  + Find $y''$ for $y = x ln x$.
  + Find $y''$ for $y = tan x$.
  + Find $f''(x)$ for $f(x) = e^(-x) sin x$.
  + Find $f''(1)$ for $f(x) = arctan x$.
  ])
  #set enum(start: 9)
  + A particle has position $s(t) = t^3 - 9t^2 + 24t$ for $t >= 0$. Find $v(t)$ and $a(t)$. When is the particle at rest, and what is its acceleration at those times?
  + Find $f^((4))(x)$ for $f(x) = e^(5x)$, and a formula for $f^((n))(x)$.
  + Find $display((d^(99))/(d x^(99))) [sin x]$.
  + Find $f^((5))(x)$ for $f(x) = display(1/x)$.
  + Show that $y = e^(2x) + e^(-x)$ satisfies $y'' - y' - 2y = 0$.
  + Find all constants $r$ for which $y = e^(r x)$ satisfies $y'' - 5y' + 6y = 0$.
  + Suppose $f(2) = 3$, $f'(2) = -1$, and $f''(2) = 4$. Let $g(x) = [f(x)]^2$. Find $g''(2)$.
]
