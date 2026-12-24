#import "tpl.typ": *

#lesson(10, [Choosing the Right Method], [Goal: look at any derivative problem in this unit and pick the rules you need, in the right order.])

== Look at the last operation

You now have many tools. The hard part is choosing. The *last operation* in the expression decides the first rule you use. After that, each piece may need a rule of its own.

#align(center, table(
  columns: (auto, auto),
  align: (left + horizon, left + horizon),
  inset: (x: 9pt, y: 6pt),
  stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if y == 0 { accent-light } else { none },
  [*If you see*], [*Then*],
  [a sum or difference], [differentiate term by term],
  [a power, root, or $display(1/x^n)$ of $x$], [rewrite as $x^n$, then the Power Rule],
  [a product of two functions], [Product Rule (or expand first)],
  [a quotient], [Quotient Rule, or rewrite if the bottom is a constant or a single term],
  [a function of a function], [Chain Rule, outside to inside],
  [$ln$ of a product, quotient, or power], [log rules first, then differentiate],
  [$a^x$ or $log_a x$ with $a != e$], [$a^x ln a$ and $display(1/(x ln a))$],
  [$arcsin$, $arccos$, $arctan$], [inverse trig formulas, with the Chain Rule],
  [an equation not solved for $y$], [implicit differentiation],
  [$(f^(-1))'(b)$], [find $a$ with $f(a) = b$, then $display(1/(f'(a)))$],
  [$f$ and $g$ given by a table or graph], [the same rules, with numbers],
))

#keybox(title: "Before you start")[
  *Simplify first* when you can: expand, split a fraction with a one-term bottom, use log rules, cancel a common factor. A simpler function means fewer rules and fewer mistakes.
]

#example("10.1", [Name the method, then use it])[
  Differentiate (a) $y = display((x^3 - 2x)/x)$ #h(1em) (b) $y = e^(2x) sin x$ #h(1em) (c) $y = sin(e^x)$ #h(1em) (d) $y = ln(x^2 sqrt(x + 1))$.

  #sol[ (a) *Simplify:* $y = x^2 - 2$ for $x != 0$, so $display((d y)/(d x)) = 2x$.
  \
  (b) *Product*, with a chain in the first factor: $display((d y)/(d x)) = 2e^(2x) sin x + e^(2x) cos x = e^(2x) (2 sin x + cos x)$.
  \
  (c) *Composite:* outside $sin u$, inside $e^x$. $display((d y)/(d x)) = cos(e^x) dot e^x$.
  \
  (d) *Log rules* (for $x > 0$): $y = 2 ln x + display(1/2) ln(x + 1)$, so $display((d y)/(d x) = 2/x + 1/(2(x + 1)))$.]
]

Parts (b) and (c) both contain $e$ and $sin$, but they need different rules. In (b) the last operation is multiplication; in (c) it is the sine.

#example("10.2", [A quotient with a chain])[
  Differentiate $y = display((sin(3x))/x^2)$.

  #sol[ Quotient Rule, with $display(d/(d x)) [sin(3x)] = 3 cos(3x)$:
  $ (d y)/(d x) = (3x^2 cos(3x) - 2x sin(3x))/x^4 = (3x cos(3x) - 2 sin(3x))/x^3. $]
]

#check("10.1")[
  #block(breakable: false)[Name the main rule first. Then differentiate.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
  + $y = 4x^3 - display(5/x^2)$
  + $y = (2x + 1)^3 (x - 1)$
  + $y = cos(ln x)$
  ],
  [
  #set enum(start: 4)
  + $y = display((x^2 + x)/sqrt(x))$
  + $y = 3^x arctan x$
  + $x^2 y + y^3 = 10$
  ])]
]

#warnbox[
  - *Reaching for the Quotient Rule too fast.* $display((x^2 + 1)/x = x + 1/x)$ is easier to differentiate term by term.
  - *Mixing up product and composite.* $e^x sin x$ is a product; $sin(e^x)$ and $e^(sin x)$ are composites.
  - *Losing a layer.* Count the layers before you start, and write one factor for each.
]

#practice(10)[
  #block(breakable: false)[Differentiate in Problems 1 to 10.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
  + $y = x^4 - 3 sqrt(x) + display(2/x)$
  + $y = sin(x^2) cos x$
  + $y = display(e^x/(1 + e^x))$
  + $y = ln((x^3 + 1)^2)$
  + $y = sec(x^2)$
  ],
  [
  #set enum(start: 6)
  + $y = x arctan(2x)$
  + $y = 5^(sin x)$
  + $y = sqrt(x) ln x$
  + $y = display((x^2 - 9)/(x - 3))$
  + $y = e^(x sin x)$
  ])]
  #set enum(start: 11)
  + Find $display((d y)/(d x))$ for $x sin y + y = x^2$.
  + Selected values of $f$, $f'$, $g$, and $g'$ are given. Find the derivative at $x = 1$ of each function.
    #align(center, table(
      columns: 5, align: center + horizon, inset: (x: 10pt, y: 6pt), stroke: 0.5pt + rgb("#9aa7b4"),
      fill: (x, y) => if y == 0 { accent-light } else { none },
      [$x$], [$f(x)$], [$f'(x)$], [$g(x)$], [$g'(x)$],
      [$1$], [$2$], [$3$], [$4$], [$-1$],
      [$2$], [$0$], [$-2$], [$1$], [$6$],
      [$4$], [$3$], [$5$], [$2$], [$1$],
    ))
    (a) $f(x) g(x)$ #h(1em) (b) $f(g(x))$ #h(1em) (c) $g(f(x))$ #h(1em) (d) $display(f(x)/g(x))$
  + Let $f(x) = x^3 + 2x + 5$. Find $(f^(-1))'(5)$.
]
