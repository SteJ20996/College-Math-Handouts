#import "tpl.typ": *

#lesson(7, [The Power Rule and the Sum Rules], [Goal: differentiate powers of $x$, constants, and sums of terms in one line each, without the limit definition.])

== The pattern

Look at the derivatives we found with the definition:
#align(center, table(
  columns: 5,
  align: center + horizon,
  inset: (x: 10pt, y: 7pt),
  stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if y == 0 { accent-light } else { none },
  [$f(x)$], [$x^2$], [$x^3$], [$display(1/x) = x^(-1)$], [$sqrt(x) = x^(1/2)$],
  [$f'(x)$], [$2x$], [$3x^2$], [$display(-1/x^2) = -x^(-2)$], [$display(1/(2 sqrt(x))) = display(1/2) x^(-1/2)$],
))
In each case the exponent comes down in front, and the new exponent is one less.

#defbox(title: "The Power Rule")[
  For any real number $n$,
  $ d/(d x) [x^n] = n x^(n - 1). $
  Also, for a constant $c$: #h(4pt) $display(d/(d x) [c] = 0)$ #h(4pt) and #h(4pt) $display(d/(d x) [x] = 1)$.
]

*Why it works for whole numbers $n$.* From the Toolkit,
$ (x + h)^n = x^n + n x^(n - 1) h + ("terms with" h^2 "or higher"). $
So
$ ((x + h)^n - x^n)/h = n x^(n - 1) + ("terms with" h "or higher") -> n x^(n - 1). $
A constant function is a horizontal line, so its slope is $0$ everywhere.

#example("7.1", [Using the Power Rule])[
  Differentiate: #h(4pt) (a) $x^7$ #h(1.2em) (b) $display(1/x^3)$ #h(1.2em) (c) $root(3, x)$ #h(1.2em) (d) $display(1/sqrt(x))$ #h(1.2em) (e) $x^(5/2)$

  #sol[ Rewrite each one as a power of $x$ first.
  #grid(columns: (1fr, 1fr), column-gutter: 14pt, row-gutter: 10pt,
    [(a) $7x^6$],
    [(b) $x^(-3) -> -3x^(-4) = display(-3/x^4)$],
    [(c) $x^(1/3) -> display(1/3) x^(-2/3) = display(1/(3 root(3, x^2)))$],
    [(d) $x^(-1/2) -> display(-1/2) x^(-3/2) = display(-1/(2 x sqrt(x)))$],
    [(e) $display(5/2) x^(3/2)$], [],
  )]
]

#check("7.1")[
  Differentiate.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt,
  [
  + $x^10$
  + $display(1/x^4)$
  ],
  [
  #set enum(start: 3)
  + $x^(3/4)$
  + $display(1/root(3, x))$
  ])
]

== Constant multiples, sums, and differences

#defbox(title: "The Sum Rules")[
  For a constant $c$ and differentiable functions $f$ and $g$:
  $ d/(d x) [c f(x)] = c f'(x), quad quad d/(d x) [f(x) plus.minus g(x)] = f'(x) plus.minus g'(x). $
]

So we differentiate a sum one term at a time, and a constant factor just comes along. These rules follow from the limit laws, because the limit of a sum is the sum of the limits.

#example("7.2", [A polynomial])[
  Differentiate $f(x) = 4x^3 - 5x^2 + 7x - 2$.

  #sol[ $f'(x) = 4(3x^2) - 5(2x) + 7(1) - 0 = 12x^2 - 10x + 7.$]
]

#example("7.3", [Rewrite, then differentiate])[
  Differentiate $display(y = 3 sqrt(x) - 2/x + x^2/4)$.

  #sol[ Rewrite: $y = 3x^(1/2) - 2x^(-1) + display(1/4) x^2$. Then
  $ (d y)/(d x) = 3/2 x^(-1/2) + 2x^(-2) + 1/2 x = 3/(2 sqrt(x)) + 2/x^2 + x/2. $]
]

#example("7.4", [Simplify a product or quotient first])[
  Differentiate (a) $f(x) = (x + 1)^2$ #h(1em) and #h(1em) (b) $g(x) = display((x^2 + 3)/x)$.

  #sol[ (a) Expand: $f(x) = x^2 + 2x + 1$, so $f'(x) = 2x + 2$.
  (b) Divide each term by $x$: #box[$g(x) = x + 3x^(-1)$], so #box[$g'(x) = 1 - 3x^(-2) = 1 - display(3/x^2)$].]
]

#check("7.2")[
  Differentiate.
  + $f(x) = 5x^4 - 3x^2 + 6$
  + $y = display(6/x^2) - 4 sqrt(x)$
  + $f(x) = (2x - 1)^2$
  + $g(x) = display((x^3 - 4x)/x^2)$
]

== Using the rules: slopes, tangent lines, and velocity

#example("7.5", [Horizontal tangents and a tangent line])[
  Let $f(x) = x^3 - 6x^2 + 9x + 1$. (a) Find the points where the tangent line is horizontal. (b) Find the tangent line at $x = 0$.

  #sol[ $f'(x) = 3x^2 - 12x + 9 = 3(x - 1)(x - 3)$.
  (a) $f'(x) = 0$ at $x = 1$ and $x = 3$. The points are $(1, 5)$ and $(3, 1)$.
  (b) $f(0) = 1$ and $f'(0) = 9$, so the tangent line is $y = 9x + 1$.]
]

#example("7.6", [Velocity])[
  A particle's position is $s(t) = t^3 - 6t^2 + 5$ meters at time $t$ seconds. Find its velocity at $t = 1$ and the times when it is at rest.

  #sol[ Velocity is the rate of change of position: $v(t) = s'(t) = 3t^2 - 12t$. So $v(1) = -9$ m/s (moving in the negative direction at $9$ m/s). The particle is at rest when $v(t) = 3t(t - 4) = 0$, at $t = 0$ and $t = 4$ seconds.]
]

#check("7.3")[
  + Write the tangent line to $y = x^4 - 2x$ at $x = 1$.
  + Find the points where $f(x) = 2x^3 - 3x^2 - 12x$ has a horizontal tangent line.
  + A ball's height is $s(t) = 48t - 16t^2$ feet after $t$ seconds. Find its velocity at $t = 1$ and the time when the velocity is $0$.
]

#warnbox[
  - $display(d/(d x)) [display(1/x^3)] != display(1/(3x^2))$. Rewrite as $x^(-3)$ first: the answer is $-3x^(-4)$.
  - Subtracting $1$ in the wrong direction for negative exponents: $x^(-3)$ becomes $x^(-4)$, not $x^(-2)$.
  - The derivative of a constant is $0$, not $1$. Even $pi^2$ and $e^3$ are constants.
  - The Power Rule needs the variable in the base. It does *not* apply to $2^x$, where the variable is in the exponent.
  - Differentiating a product one factor at a time: $display(d/(d x)) [x^2 dot x^3] = 5x^4$, not $2x dot 3x^2$. Simplify first, or use the Product Rule (Lesson 9).
]

#practice(7)[
  Differentiate in Problems 1 to 9.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
  + $f(x) = x^8$
  + $f(x) = 9$
  + $y = -3x^5 + 2x$
  + $f(x) = x^(-2) + x^(-1)$
  + $y = 4 sqrt(x)$
  ],
  [
  #set enum(start: 6)
  + $g(t) = t^(2/3) - t^(1/3)$
  + $f(x) = display(2/x^3 - 1/(4x))$
  + $f(x) = x^2 (x - 3)$
  + $f(x) = display((x^2 - 5x + 2)/sqrt(x))$
  ])
  #set enum(start: 10)
  + Write the tangent line to $y = 2x^2 - x^3$ at $x = 2$.
  + Find the points on $y = x^3 - 3x$ where the tangent line is parallel to the line $y = 9x$.
  + Let $f(x) = a x^2 + b x$. Find $a$ and $b$ if $f(1) = 5$ and $f'(1) = 8$.
]
