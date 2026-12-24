#import "tpl.typ": *

#lesson(3, [Longer Chains and Mixed Rules], [Goal: differentiate functions with several layers, and combine the Chain Rule with the Product and Quotient Rules.])

== Peeling layers one at a time

When there are three or more layers, the Chain Rule simply repeats. Work from the *outside in*: differentiate the outer layer and leave its inside alone, then multiply by the derivative of the next layer, and so on until you reach $x$.

#keybox(title: "Three layers")[
  If $y = f(u)$, $u = g(v)$, and $v = k(x)$, then
  $ (d y)/(d x) = (d y)/(d u) dot (d u)/(d v) dot (d v)/(d x). $
  In prime form: $display(d/(d x)) [f(g(k(x)))] = f'(g(k(x))) dot g'(k(x)) dot k'(x)$.
]

#example("3.1", [Power of a trig function of a linear function])[
  Differentiate $y = sin^3(4x)$.

  #sol[ The layers are: cube, then sine, then $4x$ (Example 1.3).
  $ (d y)/(d x) = underbrace(3 sin^2(4x), "cube") dot underbrace(cos(4x), "sine") dot underbrace(4, 4x) = 12 sin^2(4x) cos(4x). $]
]

#example("3.2", [More nested chains])[
  Differentiate (a) $y = e^(cos(2x))$ #h(1em) (b) $y = sqrt(1 + sin^2 x)$.

  #sol[ (a) $display((d y)/(d x)) = e^(cos(2x)) dot (-sin(2x)) dot 2 = -2 sin(2x) e^(cos(2x))$.
  \
  (b) The layers are: square root, then $1 + u^2$, then $sin x$.
  $ (d y)/(d x) = 1/(2 sqrt(1 + sin^2 x)) dot 2 sin x dot cos x = (sin x cos x)/sqrt(1 + sin^2 x). $]
]

#check("3.1")[
  + Differentiate $y = cos^2(3x)$.
  + Differentiate $y = (1 + e^(2x))^5$.
  + Differentiate $y = ln(sin(x^2))$.
  + Differentiate $y = sqrt(tan(5x))$.
]

== Simplify with log rules first

The log rules $ln(a b) = ln a + ln b$, $ln(a/b) = ln a - ln b$, and $ln(a^k) = k ln a$ often turn a long chain into short pieces.

#example("3.3", [Logs make it easy])[
  Differentiate (a) $y = ln sqrt(x^2 + 1)$ #h(1em) (b) $y = ln display(((x - 1)^3)/(x + 2))$.

  #sol[ (a) $y = display(1/2) ln(x^2 + 1)$, so $display((d y)/(d x) = 1/2 dot (2x)/(x^2 + 1) = x/(x^2 + 1))$.
  \
  (b) $y = 3 ln(x - 1) - ln(x + 2)$, so $display((d y)/(d x) = 3/(x - 1) - 1/(x + 2))$.]
]

== The Chain Rule inside the Product and Quotient Rules

Find the *main structure* first. If the whole function is a product, use the Product Rule, and use the Chain Rule for each factor that has an inside.

#example("3.4", [Product with a chain])[
  Differentiate $y = x^2 e^(-3x)$.

  #sol[ Product Rule, with $display(d/(d x)) [e^(-3x)] = -3e^(-3x)$:
  $ (d y)/(d x) = 2x e^(-3x) + x^2 (-3e^(-3x)) = x e^(-3x) (2 - 3x). $]
]

#example("3.5", [Factor the answer])[
  Differentiate $f(x) = (x + 1)^3 (2x - 1)^4$ and factor the result.

  #sol[ Product Rule, with the Chain Rule on each factor:
  $ f'(x) = 3(x + 1)^2 (2x - 1)^4 + (x + 1)^3 dot 4(2x - 1)^3 dot 2. $
  Both terms contain $(x + 1)^2 (2x - 1)^3$. Factor it out:
  $ f'(x) = (x + 1)^2 (2x - 1)^3 [3(2x - 1) + 8(x + 1)] = (x + 1)^2 (2x - 1)^3 (14x + 5). $]
]

#example("3.6", [Quotient with a chain])[
  Differentiate $y = display(x/sqrt(x^2 + 1))$.

  #sol[ Quotient Rule. The derivative of the bottom is $display(x/sqrt(x^2 + 1))$ (Example 2.3).
  $ (d y)/(d x) = (sqrt(x^2 + 1) - x dot display(x/sqrt(x^2 + 1)))/(x^2 + 1). $
  Multiply the top and the bottom by $sqrt(x^2 + 1)$:
  $ (d y)/(d x) = ((x^2 + 1) - x^2)/((x^2 + 1) sqrt(x^2 + 1)) = 1/(x^2 + 1)^(3/2). $]
]

#check("3.2")[
  + Differentiate $y = x sin(2x)$.
  + Differentiate $y = x sqrt(1 - x^2)$ and write the answer as one fraction.
  + Differentiate $f(x) = display(e^(2x)/(x + 1))$.
  + Find where $y = (x^2 - 4)^3$ has a horizontal tangent line.
]

#warnbox[
  - *Missing a layer.* In $sin^3(4x)$ there are three layers and three factors: $3 sin^2(4x)$, $cos(4x)$, and $4$.
  - *Using the Chain Rule on a product.* $x^2 e^(-3x)$ is a product; it needs the Product Rule first.
  - *Not factoring.* To solve $f'(x) = 0$, factor out the common powers. Each factor that can be zero gives a solution.
]

#practice(3)[
  #block(breakable: false)[Differentiate in Problems 1 to 8.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
  + $y = sin^4 x$
  + $y = e^(sqrt(x))$
  + $y = (x^2 + 1)^3 (x - 2)$
  + $f(x) = x^3 cos(2x)$
  ],
  [
  #set enum(start: 5)
  + $y = tan^2(3x)$
  + $y = ln(cos x)$
  + $g(x) = display(((x - 1)/(x + 1))^2)$
  + $y = e^(-x) sin(3x)$
  ])]
  #set enum(start: 9)
  + Use log rules first: $y = ln display((x^2 (x + 1))/(x - 3))$.
  + Differentiate $f(x) = (3x - 1)^4 (x + 2)^5$ and factor the answer.
  + Find all $x$ where $y = x^2 e^(-x)$ has a horizontal tangent line.
  + Differentiate $y = sqrt(x + sqrt(x))$.
  + Write the tangent line to $y = x sqrt(x^2 + 5)$ at $x = 2$.
  + Find all $x$ in $[0, 2pi)$ where $y = sin^2 x$ has a horizontal tangent line.
]
