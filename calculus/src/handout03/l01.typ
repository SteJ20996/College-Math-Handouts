#import "tpl.typ": *

#lesson(1, [Composite Functions], [Goal: build a function out of two functions, evaluate it from formulas, tables, and graphs, and split a function into an inside part and an outside part.])

== One function inside another

A *composite function* feeds the output of one function into another function. If $g$ acts first and $f$ acts second, we write
$ (f compose g)(x) = f(g(x)). $
Read $f(g(x))$ as "$f$ of $g$ of $x$". The function $g$ is the *inside* function and $f$ is the *outside* function. Think of two machines in a row: $x$ goes into $g$, and whatever comes out of $g$ goes into $f$.

#fig("h01_machines", width: 74%)

#example("1.1", [Evaluating from formulas])[
  Let $f(x) = x^2 + 1$ and $g(x) = 3x - 2$. Find (a) $f(g(2))$ #h(1em) (b) $g(f(2))$ #h(1em) (c) a formula for $f(g(x))$ and for $g(f(x))$.

  #sol[ (a) Work from the inside out: $g(2) = 4$, then $f(4) = 17$. So $f(g(2)) = 17$.
  \
  (b) $f(2) = 5$, then $g(5) = 13$. So $g(f(2)) = 13$.
  \
  (c) Replace every $x$ in $f$ by $g(x)$: $f(g(x)) = (3x - 2)^2 + 1$. In the other order, $g(f(x)) = 3(x^2 + 1) - 2 = 3x^2 + 1$.]
]

Parts (a) and (b) give different answers. *The order matters:* $f(g(x))$ and $g(f(x))$ are usually different functions.

#example("1.2", [Evaluating from a table])[
  Use the table to find $f(g(1))$ and $g(f(3))$.
  #vtable(([$x$], [$1$], [$2$], [$3$], [$4$]), ([$f(x)$], [$3$], [$4$], [$1$], [$2$]), ([$g(x)$], [$2$], [$3$], [$4$], [$1$]))

  #sol[ $g(1) = 2$, and $f(2) = 4$, so $f(g(1)) = 4$. Next, $f(3) = 1$ and $g(1) = 2$, so $g(f(3)) = 2$.]
]

#check("1.1")[
  + Let $f(x) = sqrt(x)$ and $g(x) = x + 5$. Find $f(g(4))$ and $g(f(4))$.
  + For the same $f$ and $g$, write formulas for $f(g(x))$ and $g(f(x))$.
  + Let $f(x) = 2x - 1$ and $g(x) = x^3$. Find $f(g(-1))$ and a formula for $g(f(x))$.
  + Use the table in Example 1.2 to find $f(f(2))$ and $g(g(4))$.
]

== Finding the inside and the outside

To use the Chain Rule in the next lesson, you must look at a function and see which part is inside and which part is outside. A good question to ask is: *if I computed this on a calculator, what would I do last?* The last step is the outside function. Everything it acts on is the inside.

#align(center, table(
  columns: (auto, auto, auto, auto),
  align: (left + horizon, left + horizon, left + horizon, left + horizon),
  inset: (x: 9pt, y: 7pt),
  stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if y == 0 { accent-light } else { none },
  [*Function*], [*Last step*], [*Inside* $u = g(x)$], [*Outside* $f(u)$],
  [$(2x + 1)^5$], [raise to the 5th power], [$u = 2x + 1$], [$u^5$],
  [$sin(x^2)$], [take the sine], [$u = x^2$], [$sin u$],
  [$sin^2 x = (sin x)^2$], [square], [$u = sin x$], [$u^2$],
  [$e^(3x)$], [exponential], [$u = 3x$], [$e^u$],
  [$sqrt(x^3 + 1)$], [square root], [$u = x^3 + 1$], [$sqrt(u)$],
  [$ln(cos x)$], [natural log], [$u = cos x$], [$ln u$],
  [$display(1/(4 - x^2))$], [take the reciprocal], [$u = 4 - x^2$], [$display(1/u)$],
))

#example("1.3", [Two layers or three?])[
  Split $y = sin^3(4x)$ into simple pieces.

  #sol[ $sin^3(4x)$ means $(sin(4x))^3$. To compute it you would first find $4x$, then take the sine, then cube. So there are three layers:
  $ v = 4x, quad u = sin v, quad y = u^3. $]
]

#check("1.2")[
  #block(breakable: false)[For each function, name an inside function $u = g(x)$ and an outside function $f(u)$ so that $y = f(g(x))$.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
  + $y = (x^2 - 7)^4$
  + $y = cos(5x)$
  + $y = e^(x^2 + 1)$
  ],
  [
  #set enum(start: 4)
  + $y = sqrt(1 - 2x)$
  + $y = tan^2 x$
  + $y = ln(x^4 + 3)$
  ])]
]

#warnbox[
  - $sin^2 x$ means $(sin x)^2$, but $sin x^2$ means $sin(x^2)$. They are different functions with different inside parts.
  - $f(g(x))$ is *not* $f(x) dot g(x)$. Composition means "plug in", not "multiply".
  - In $f(g(2))$, start with the inside: find $g(2)$ first.
]

#practice(1)[
  Use $f(x) = x^2 - 3$ and $g(x) = 2x + 1$ in Problems 1 to 3.
  + Find $f(g(1))$ and $g(f(1))$.
  + Write formulas for $f(g(x))$ and $g(f(x))$. Are they the same function?
  + Find $f(f(2))$.
  + Use the table to find each value.
    #vtable(([$x$], [$0$], [$1$], [$2$], [$3$]), ([$f(x)$], [$2$], [$0$], [$3$], [$1$]), ([$g(x)$], [$1$], [$3$], [$0$], [$2$]))
    (a) $f(g(0))$ #h(1em) (b) $g(f(0))$ #h(1em) (c) $f(g(3))$ #h(1em) (d) $g(g(1))$
  #block(breakable: false)[Name an inside function and an outside function in Problems 5 to 8.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
  #set enum(start: 5)
  + $y = (3 - x)^8$
  + $y = sec(x^3)$
  ],
  [
  #set enum(start: 7)
  + $y = sqrt(cos x)$
  + $y = display(1/(x^2 + 9)^2)$
  ])]
  #set enum(start: 9)
  + Split $y = e^(sin(2x))$ into three layers.
  + Find two functions $f$ and $g$ with $f(g(x)) = sqrt(x^2 + 16)$. Then find $f(g(3))$.
]
