#import "tpl.typ": *

#lesson(9, [The Product Rule], [Goal: differentiate a product of two (or three) functions, and use the rule with tables of values.])

== The derivative of a product is not the product of the derivatives

Try $f(x) = x^2$ and $g(x) = x^3$. Their product is $x^5$, whose derivative is $5x^4$. But #box[$f'(x) g'(x) = 2x dot 3x^2 = 6x^3$]. These are different, so we need a real rule for products.

#defbox(title: "The Product Rule")[
  If $f$ and $g$ are differentiable, then
  $ d/(d x) [f(x) g(x)] = f'(x) g(x) + f(x) g'(x). $
  In words: *derivative of the first times the second, plus the first times the derivative of the second.*
]

*Why it works.* Think of $f(x) g(x)$ as the area of a rectangle with sides $f(x)$ and $g(x)$. When $x$ changes a little, the sides grow by $Delta f$ and $Delta g$. The new area is the old area plus two thin strips, $g Delta f$ and $f Delta g$, plus a tiny corner $Delta f Delta g$.

#fig("g11_product", width: 46%)

So $Delta(f g) = g Delta f + f Delta g + Delta f Delta g$. Divide by $Delta x$ and let $Delta x -> 0$. The first two terms become #box[$g f' + f g'$]. The corner term becomes $f' dot Delta g$, which goes to $0$ because $Delta g -> 0$.

#example("9.1", [Two quick products])[
  Differentiate (a) $y = x^2 sin x$ #h(1em) (b) $f(x) = x e^x$.

  #sol[ (a) $display((d y)/(d x)) = 2x dot sin x + x^2 dot cos x = 2x sin x + x^2 cos x$.
  \
  (b) $f'(x) = 1 dot e^x + x dot e^x = e^x (x + 1)$.]
]

#example("9.2", [Two ways, same answer])[
  Differentiate $f(x) = (3x^2 - 1)(x^3 + 2x)$.

  #sol[ *Product Rule:*
  $ f'(x) &= 6x(x^3 + 2x) + (3x^2 - 1)(3x^2 + 2) \ &= 6x^4 + 12x^2 + 9x^4 + 6x^2 - 3x^2 - 2 = 15x^4 + 15x^2 - 2. $
  *Expand first:* $f(x) = 3x^5 + 5x^3 - 2x$, so $f'(x) = 15x^4 + 15x^2 - 2$. Both methods agree.]
]

#example("9.3", [With a table of values])[
  Let $h(x) = f(x) g(x)$, where $f(2) = 3$, $f'(2) = -1$, $g(2) = 4$, and $g'(2) = 5$. Find $h'(2)$.

  #sol[ $h'(2) = f'(2) g(2) + f(2) g'(2) = (-1)(4) + (3)(5) = 11$.]
]

#check("9.1")[
  + Differentiate $y = x^3 cos x$.
  + Differentiate $f(x) = e^x sin x$.
  + Differentiate $g(x) = sqrt(x) ln x$.
  + Let $h(x) = f(x) g(x)$ with $f(1) = 2$, $f'(1) = 3$, $g(1) = -1$, $g'(1) = 4$. Find $h'(1)$.
]

== Three factors

For a product of three functions, differentiate one factor at a time and add:
$ (f g k)' = f' g k + f g' k + f g k'. $

#example("9.4", [Three factors])[
  Differentiate $y = x e^x sin x$.

  #sol[ $display((d y)/(d x)) = (1) e^x sin x + x (e^x) sin x + x e^x (cos x) = e^x (sin x + x sin x + x cos x)$.]
]

#check("9.2")[
  + Write the tangent line to $y = x ln x$ at $x = 1$.
  + Find the points where $y = x^2 e^x$ has a horizontal tangent line. (Hint: $e^x$ is never $0$.)
  + Differentiate $y = sin x cos x$.
]

#warnbox[
  - $(f g)' != f' g'$. You need *two* terms.
  - Using the Product Rule for a constant times a function. $display(d/(d x)) [5 sin x] = 5 cos x$; the constant rule is enough.
  - Losing a sign: $display(d/(d x)) [x cos x] = cos x - x sin x$.
  - Stopping too early. Factor out common pieces such as $e^x$ when you need to solve $f'(x) = 0$.
]

#practice(9)[
  Differentiate in Problems 1 to 6.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
  + $y = (x + 1)(x^2 - 3)$
  + $f(x) = x^4 e^x$
  + $g(x) = x sin x$
  ],
  [
  #set enum(start: 4)
  + $y = e^x cos x$
  + $f(t) = t^2 ln t$
  + $y = (sqrt(x) + 1)(x - 2)$
  ])
  #set enum(start: 7)
  + Use the table to answer the questions.
    #align(center, table(
      columns: 5, align: center + horizon, inset: (x: 9pt, y: 6pt), stroke: 0.5pt + rgb("#9aa7b4"),
      fill: (x, y) => if y == 0 { accent-light } else { none },
      [$x$], [$f(x)$], [$f'(x)$], [$g(x)$], [$g'(x)$],
      [$1$], [$2$], [$-1$], [$3$], [$4$],
      [$3$], [$0$], [$5$], [$-2$], [$1$],
    ))
    (a) If $h(x) = f(x) g(x)$, find $h'(1)$ and $h'(3)$. #h(1em) (b) If $k(x) = x f(x)$, find $k'(3)$.
  + Write the tangent line to $y = (x + 2) e^x$ at $x = 0$.
  + Find all $x$ in $[0, 2pi)$ where $y = e^x sin x$ has a horizontal tangent line.
  + Differentiate $y = x^2 e^x ln x$.
  + Suppose $f(4) = 2$ and $f'(4) = -3$. If $g(x) = sqrt(x) f(x)$, find $g'(4)$.
]
