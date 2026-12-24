#import "tpl.typ": *

#lesson(4, [The Chain Rule with Tables, Graphs, and Units], [Goal: use the Chain Rule when $f$ and $g$ are given by tables or graphs instead of formulas, and read the Chain Rule as a product of rates with units.])

== Composites from a table

The prime form of the Chain Rule needs four numbers. For $h(x) = f(g(x))$,
$ h'(a) = f'(g(a)) dot g'(a). $
The key step is the *inside value* $g(a)$. You must find it first, because $f'$ is evaluated there, not at $a$.

#example("4.1", [Reading a table])[
  Use the table. Let $h(x) = f(g(x))$ and $k(x) = g(f(x))$.
  #align(center, table(
    columns: 5, align: center + horizon, inset: (x: 10pt, y: 6pt), stroke: 0.5pt + rgb("#9aa7b4"),
    fill: (x, y) => if y == 0 { accent-light } else { none },
    [$x$], [$f(x)$], [$f'(x)$], [$g(x)$], [$g'(x)$],
    [$1$], [$3$], [$2$], [$2$], [$-1$],
    [$2$], [$1$], [$4$], [$3$], [$3$],
    [$3$], [$2$], [$-2$], [$1$], [$5$],
  ))
  (a) Find $h'(1)$. #h(1em) (b) Find $k'(1)$.

  #sol[ (a) Inside value: $g(1) = 2$. Then $h'(1) = f'(g(1)) dot g'(1) = f'(2) dot g'(1) = 4 dot (-1) = -4$.
  \
  (b) Inside value: $f(1) = 3$. Then $k'(1) = g'(f(1)) dot f'(1) = g'(3) dot f'(1) = 5 dot 2 = 10$.]
]

#example("4.2", [Other shapes of composites])[
  Use the table in Example 4.1. Find \
  (a) $p'(2)$ for $p(x) = [f(x)]^3$ #h(1.5em) (b) $q'(1)$ for $q(x) = f(x^2)$ #h(1.5em) (c) $r'(3)$ for $r(x) = e^(g(x))$.

  #sol[ (a) $p'(x) = 3[f(x)]^2 f'(x)$, so $p'(2) = 3(1)^2 (4) = 12$.
  \
  (b) $q'(x) = f'(x^2) dot 2x$, so $q'(1) = f'(1) dot 2 = 4$.
  \
  (c) $r'(x) = e^(g(x)) g'(x)$, so $r'(3) = e^1 dot 5 = 5e$.]
]

#check("4.1")[
  Use the table in Example 4.1.
  + Let $h(x) = f(g(x))$. Find $h'(3)$.
  + Let $k(x) = g(f(x))$. Find $k'(2)$.
  + Let $p(x) = [g(x)]^2$. Find $p'(2)$.
  + Let $q(x) = f(2x + 1)$. Find $q'(1)$.
  + Write the tangent line to $y = f(g(x))$ at $x = 1$.
]

== Composites from a graph

When $f$ and $g$ are drawn as graphs made of line segments, read each value from the graph and each derivative as the *slope of the segment*.

#fig("h03_graphs_fg", width: 92%, caption: [The graphs of $f$ and $g$ are made of line segments.])

#example("4.3", [Reading two graphs])[
  Use the graphs above. Let $h(x) = f(g(x))$ and $k(x) = g(f(x))$. Find $h'(3)$ and $k'(1)$.

  #sol[ For $h'(3)$: the inside value is $g(3) = 4$. The slope of $f$ at $4$ is $1$, and the slope of $g$ at $3$ is $-1$. So $h'(3) = f'(4) dot g'(3) = (1)(-1) = -1$.
  \
  For $k'(1)$: the inside value is $f(1) = 3$. The slope of $g$ at $3$ is $-1$, and the slope of $f$ at $1$ is $-1$. So $k'(1) = g'(3) dot f'(1) = (-1)(-1) = 1$.]
]

#check("4.2")[
  Use the graphs of $f$ and $g$ above.
  + Let $h(x) = f(g(x))$. Find $h'(5)$.
  + Let $k(x) = g(f(x))$. Find $k'(5)$.
  + Let $p(x) = [g(x)]^2$. Find $p'(1)$.
  + Let $q(x) = f(2x)$. Find $q'(1)$.
]

== The Chain Rule with units

In Leibniz form, units behave like fractions. This is a quick way to check a setup.

#example("4.4", [Fuel cost])[
  A car uses $display(1/25)$ gallon of fuel per mile, and fuel costs \$4 per gallon. How fast does the fuel cost $C$ grow per mile $m$ driven?

  #sol[ Let $g$ be the gallons used. Then
  $ (d C)/(d m) = (d C)/(d g) dot (d g)/(d m) = (4 " dollars")/("gallon") dot (1/25 " gallon")/("mile") = 0.16 " dollars per mile". $
  The gallons cancel, just like the $d g$ terms.]
]

#warnbox[
  - *Evaluating at the wrong place.* For $h = f compose g$, $h'(1) = f'(g(1)) g'(1)$, not $f'(1) g'(1)$.
  - *Using a height for a slope.* On a graph, $f'(4)$ is the slope of the segment at $x = 4$, not the $y$-value there.
  - *Forgetting $g'$.* $h'(a)$ always has two factors.
]

#practice(4)[
  #block(breakable: false)[
  Problems 1 to 4 use the graphs of $f$ and $g$ below. Both are made of line segments.
  #fig("h04_graphs_practice", width: 92%)]
  + Let $h(x) = f(g(x))$. Find (a) $h'(1)$ #h(1em) (b) $h'(4)$.
  + Let $k(x) = g(f(x))$. Find $k'(1)$.
  + Let $m(x) = [f(x)]^2$. Find $m'(3)$.
  + Let $n(x) = g(x^2)$. Find $n'(2)$.
  #block(breakable: false)[
  Problems 5 to 9 use this table.
  #align(center, table(
    columns: 5, align: center + horizon, inset: (x: 10pt, y: 6pt), stroke: 0.5pt + rgb("#9aa7b4"),
    fill: (x, y) => if y == 0 { accent-light } else { none },
    [$x$], [$f(x)$], [$f'(x)$], [$g(x)$], [$g'(x)$],
    [$0$], [$2$], [$-3$], [$1$], [$4$],
    [$1$], [$0$], [$5$], [$2$], [$-2$],
    [$2$], [$1$], [$2$], [$0$], [$3$],
  ))]
  #set enum(start: 5)
  + Let $h(x) = f(g(x))$. Find $h'(0)$ and $h'(2)$.
  + Let $k(x) = g(f(x))$. Find $k'(2)$.
  + Let $p(x) = sqrt(f(x))$. Find $p'(0)$.
  + Let $q(x) = g(x^3)$. Find $q'(1)$.
  + Write the tangent line to $y = g(f(x))$ at $x = 1$.
  + A weather balloon rises at $0.2$ km per minute. The air temperature falls $6.5 degree"C"$ per km of height. How fast is the temperature at the balloon changing, in $degree"C"$ per minute?
  + A function $F$ has $F'(x) = sqrt(x^2 + 3)$. Let $y = F(2x)$. Find $display((d y)/(d x))$ at $x = display(1/2)$.
]
