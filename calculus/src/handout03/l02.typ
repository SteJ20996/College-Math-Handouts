#import "tpl.typ": *

#lesson(2, [The Chain Rule], [Goal: differentiate a composite function $f(g(x))$ in Leibniz form and in prime form, starting with one inside function.])

== Rates multiply

Suppose $y$ changes 3 times as fast as $u$, and $u$ changes 2 times as fast as $x$. Then $y$ changes $3 dot 2 = 6$ times as fast as $x$. Rates of change in a chain *multiply*.

#fig("h02_chain", width: 70%)

Here is a check with a function we can already differentiate. Let $y = (2x + 1)^2$. Expanding gives $y = 4x^2 + 4x + 1$, so
$ (d y)/(d x) = 8x + 4 = 2(2x + 1) dot 2. $
Look at the last form. With $u = 2x + 1$ and $y = u^2$, the factor $2(2x + 1)$ is $display((d y)/(d u)) = 2u$, and the final factor $2$ is $display((d u)/(d x))$. The derivative is the product of the two rates.

#defbox(title: "The Chain Rule")[
  *Leibniz form.* If $y = f(u)$ and $u = g(x)$ are differentiable, then
  $ (d y)/(d x) = (d y)/(d u) dot (d u)/(d x). $
  *Prime form.*
  $ d/(d x) [f(g(x))] = f'(g(x)) dot g'(x). $
  In words: *the derivative of the outside, with the inside left alone, times the derivative of the inside.*
]

*Why it works.* For a small change $Delta x$, the inside changes by $Delta u$ and the outside changes by $Delta y$. Then $display((Delta y)/(Delta x) = (Delta y)/(Delta u) dot (Delta u)/(Delta x))$. As $Delta x -> 0$, also $Delta u -> 0$, and each fraction becomes a derivative.

#example("2.1", [Leibniz form])[
  Let $y = u^5$ and $u = 3x^2 + 1$. Find $display((d y)/(d x))$.

  #sol[ $display((d y)/(d u) = 5u^4)$ and $display((d u)/(d x) = 6x)$. So
  $ (d y)/(d x) = 5u^4 dot 6x = 30x (3x^2 + 1)^4. $
  The last step writes the answer in terms of $x$ by putting $u = 3x^2 + 1$ back in.]
]

#example("2.2", [Prime form])[
  Differentiate $h(x) = (4x - 3)^7$.

  #sol[ Outside: $f(u) = u^7$, so $f'(u) = 7u^6$. Inside: $g(x) = 4x - 3$, so $g'(x) = 4$.
  $ h'(x) = 7(4x - 3)^6 dot 4 = 28(4x - 3)^6. $]
]

#check("2.1")[
  + Let $y = u^3$ and $u = 5x - 2$. Find $display((d y)/(d x))$ in terms of $x$.
  + Differentiate $y = (1 - 2x)^6$.
  + Differentiate $f(x) = (x^2 + 4)^3$.
  + Expand $y = (3x - 1)^2$ and differentiate. Then use the Chain Rule instead and compare.
]

== The power of a function

Writing roots and fractions as powers lets the Chain Rule handle them all.

#keybox(title: "Chain Rule for powers")[
  $ d/(d x) [u^n] = n u^(n - 1) dot (d u)/(d x), quad "where" u "is a function of" x. $
]

#example("2.3", [Roots and fractions])[
  Differentiate (a) $y = sqrt(x^2 + 9)$ #h(1em) (b) $f(x) = display(1/(4x - 1)^3)$.

  #sol[ (a) $y = (x^2 + 9)^(1/2)$, so
  $ (d y)/(d x) = 1/2 (x^2 + 9)^(-1/2) dot 2x = x/sqrt(x^2 + 9). $
  (b) $f(x) = (4x - 1)^(-3)$, so
  $ f'(x) = -3(4x - 1)^(-4) dot 4 = -12/(4x - 1)^4. $]
]

#check("2.2")[
  + Differentiate $y = sqrt(5x + 1)$.
  + Differentiate $f(x) = display(2/(x^2 + 1))$ by writing it as $2(x^2 + 1)^(-1)$.
  + Differentiate $g(t) = root(3, t^2 - 8)$.
  + Find $f'(1)$ for $f(x) = (x^3 + 1)^4$.
]

== Chain Rule versions of the basic derivatives

Every basic derivative has a Chain Rule version. Write the basic derivative with $u$ in place of $x$, then multiply by $u'$.

#align(center, table(
  columns: (auto, auto),
  align: (left + horizon, left + horizon),
  inset: (x: 10pt, y: 7pt),
  stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if y == 0 { accent-light } else { none },
  [*Function of* $u = g(x)$], [*Derivative with respect to* $x$],
  [$sin u$], [$cos u dot u'$],
  [$cos u$], [$-sin u dot u'$],
  [$tan u$], [$sec^2 u dot u'$],
  [$sec u$], [$sec u tan u dot u'$],
  [$e^u$], [$e^u dot u'$],
  [$ln u$], [$display(1/u dot u' = (u')/u)$],
))

#example("2.4", [Trig, exponential, and log])[
  Differentiate (a) $y = sin(5x)$ #h(1em) (b) $y = e^(x^2)$ #h(1em) (c) $y = ln(x^2 + 4)$ #h(1em) (d) $y = cos(3x^2)$.

  #sol[ (a) $display((d y)/(d x)) = cos(5x) dot 5 = 5 cos(5x)$.
  \
  (b) $display((d y)/(d x)) = e^(x^2) dot 2x = 2x e^(x^2)$.
  \
  (c) $display((d y)/(d x) = 1/(x^2 + 4) dot 2x = (2x)/(x^2 + 4))$.
  \
  (d) $display((d y)/(d x)) = -sin(3x^2) dot 6x = -6x sin(3x^2)$.]
]

#example("2.5", [A tangent line])[
  Write the tangent line to $y = e^(2x - 4)$ at $x = 2$.

  #sol[ At $x = 2$, $y = e^0 = 1$. The slope is $display((d y)/(d x)) = 2e^(2x - 4)$, which is $2$ at $x = 2$. The tangent line is $y - 1 = 2(x - 2)$, or $y = 2x - 3$.]
]

#check("2.3")[
  + Differentiate $y = cos(7x)$.
  + Differentiate $y = e^(-3x)$.
  + Differentiate $y = tan(x^2)$.
  + Differentiate $y = ln(5x + 2)$.
  + Write the tangent line to $y = sin(2x)$ at $x = 0$.
]

#warnbox[
  - *Forgetting the inside derivative.* $display(d/(d x)) [sin(5x)] = 5 cos(5x)$, not $cos(5x)$.
  - *Changing the inside.* $display(d/(d x)) [cos(x^2)] = -sin(x^2) dot 2x$. The inside stays $x^2$; it does not become $2x$.
  - *Treating $e^(3x)$ like a power.* $display(d/(d x)) [e^(3x)] = 3e^(3x)$, not $3x e^(3x - 1)$. The power rule is only for a variable base with a constant exponent.
  - *Using the Chain Rule when nothing is inside.* $display(d/(d x)) [x^5] = 5x^4$. The inside $x$ has derivative $1$.
]

#practice(2)[
  #block(breakable: false)[Differentiate in Problems 1 to 10.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
  + $y = (2x + 5)^4$
  + $f(x) = (x^3 - x)^5$
  + $y = sqrt(9 - x^2)$
  + $g(x) = display(1/(3x + 2))$
  + $y = sin(x^3)$
  ],
  [
  #set enum(start: 6)
  + $y = e^(5x + 1)$
  + $f(t) = cos(pi t)$
  + $y = ln(1 + x^2)$
  + $y = sec(4x)$
  + $y = display(3/(x^2 - 1)^2)$
  ])]
  #set enum(start: 11)
  + Let $y = sqrt(u)$ and $u = x^2 + 2x$. Find $display((d y)/(d x))$ when $x = 2$.
  + Write the tangent line to $y = (x^2 - 3)^3$ at $x = 2$.
  + Find $f'(0)$ for $f(x) = e^(sin x)$. (Hint: the inside is $sin x$.)
  + A balloon's radius is $r(t) = sqrt(2t + 1)$ cm after $t$ seconds. How fast is the radius growing at $t = 4$? Include units.
]
