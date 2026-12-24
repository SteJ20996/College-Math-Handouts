#import "tpl.typ": *

#part([Quick Reference: Limits and Continuity], about: [Everything from Lessons 1 to 10 on two pages.])

#let qr(title, body) = block(width: 100%, stroke: 0.7pt + rgb("#b8c4d0"), radius: 3pt, inset: (x: 9pt, y: 7pt), breakable: false, below: 8pt)[#text(weight: "bold", fill: accent)[#title] #v(2pt) #body]

#set text(size: 10pt)
#set par(justify: false, leading: 0.7em)

#columns(2, gutter: 12pt)[
#qr([Rates of change])[
  Average rate of change on $[a, b]$: $display((f(b) - f(a))/(b - a))$ (slope of the secant line). The instantaneous rate is the limit of these slopes as the interval shrinks.
]
#qr([Meaning of a limit])[
  $lim_(x -> c) f(x) = L$: $f(x)$ gets as close to $L$ as we like when $x$ is close enough to $c$ (from both sides, $x != c$). The value $f(c)$ does not matter.
]
#qr([One-sided limits])[
  $lim_(x -> c) f(x) = L$ exactly when $lim_(x -> c^(-)) f(x) = L$ and $lim_(x -> c^(+)) f(x) = L$.
]
#qr([A limit does not exist when])[
  - the one-sided limits differ (jump);
  - the values are unbounded ($plus.minus oo$);
  - the values oscillate.
]
#qr([Limit laws])[
  Limits of sums, differences, constant multiples, products, powers, and roots are found term by term. Quotients too, if the bottom limit is not $0$.
]
#qr([Direct substitution])[
  For polynomials, rational, root, trig, exponential, and log functions: if $c$ is in the domain, $lim_(x -> c) f(x) = f(c)$.
]
#qr([Special trig limits (radians)])[
  $ lim_(x -> 0) (sin x)/x = 1 quad quad lim_(x -> 0) (1 - cos x)/x = 0 $
  $ lim_(x -> 0) (sin k x)/x = k quad quad lim_(x -> 0) (tan x)/x = 1 $
]
#qr([Squeeze Theorem])[
  If $g(x) <= f(x) <= h(x)$ near $c$ and $g$, $h$ both approach $L$, then $f$ approaches $L$. Typical tool: $-1 <= sin("anything") <= 1$.
]
#qr([Strategy after substituting])[
  #table(
    columns: (auto, 1fr),
    inset: (x: 6pt, y: 5pt),
    stroke: 0.5pt + rgb("#9aa7b4"),
    fill: (x, y) => if y == 0 { accent-light } else { none },
    [*You get*], [*Then*],
    [a number], [That is the limit.],
    [$display("nonzero"/0)$], [Infinite behavior. Check signs on each side.],
    [$display(0/0)$], [Factor, use a conjugate, combine fractions, expand, or use a trig limit. Then substitute again.],
    [abs. value or piecewise], [Find each one-sided limit.],
  )
]
#qr([Vertical asymptote $x = c$])[
  At least one one-sided limit at $c$ is $plus.minus oo$. For rational functions: zeros of the bottom that remain after canceling. A canceled factor gives a *hole*.
]
#qr([Horizontal asymptote $y = L$])[
  $lim_(x -> oo) f(x) = L$ or $lim_(x -> -oo) f(x) = L$. Rational functions (top degree $n$, bottom degree $m$):
  - $n < m$: $y = 0$;
  - $n = m$: $y = $ ratio of leading coefficients;
  - $n > m$: no horizontal asymptote.
  With $sqrt(x^2)$, remember $sqrt(x^2) = -x$ for $x < 0$.
]
#qr([Growth order as $x -> oo$])[
  $ln x << x^p << b^x quad (p > 0, b > 1)$
]
#qr([Continuity at $c$ (all three)])[
  + $f(c)$ is defined;
  + $lim_(x -> c) f(x)$ exists;
  + $lim_(x -> c) f(x) = f(c)$.
  Types of discontinuity: removable (limit exists), jump (one-sided limits differ), infinite (vertical asymptote).
]
#qr([Intermediate Value Theorem])[
  If $f$ is continuous on $[a, b]$ and $N$ is between $f(a)$ and $f(b)$, then $f(c) = N$ for at least one $c$ in $(a, b)$.
]
]

#warnbox(title: "Top 8 mistakes to avoid")[
  #set par(leading: 0.65em)
  #grid(columns: (1fr, 1fr), column-gutter: 14pt, row-gutter: 6pt,
  [1. Answering "$0/0$" (it means keep working).],
  [2. Canceling terms instead of factors.],
  [3. Reading the dot at $x = c$ instead of the curve.],
  [4. Checking only one side of $c$.],
  [5. Calling a hole a vertical asymptote.],
  [6. Writing $sqrt(x^2) = x$ for negative $x$.],
  [7. Forgetting a condition in a continuity proof.],
  [8. Using the IVT without stating continuity on $[a, b]$.],
  )
]
