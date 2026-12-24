#import "tpl.typ": *

#part([Quick Reference: Integration and Accumulation], about: [Everything from Lessons 1 to 12 on two pages.])

#let qr(title, body) = block(width: 100%, stroke: 0.7pt + rgb("#b8c4d0"), radius: 3pt, inset: (x: 9pt, y: 7pt), breakable: false, below: 9pt)[#text(weight: "bold", fill: accent)[#title] #v(2pt) #body]

#set text(size: 10.2pt)
#set par(justify: false, leading: 0.7em)
#show math.equation.where(block: false): it => box(it)

#qr([Basic antiderivatives (add $+ C$ to every one)])[
  #set text(size: 10.5pt)
  #grid(columns: (1fr, 1fr, 1fr), column-gutter: 8pt, row-gutter: 9pt,
  [$integral x^n dif x = display(x^(n + 1)/(n + 1))$, $n != -1$], [$integral display(1/x) dif x = ln abs(x)$], [$integral e^x dif x = e^x$],
  [$integral cos x dif x = sin x$], [$integral sin x dif x = -cos x$], [$integral sec^2 x dif x = tan x$],
  [$integral csc^2 x dif x = -cot x$], [$integral sec x tan x dif x = sec x$], [$integral csc x cot x dif x = -csc x$],
  [$integral display(1/(1 + x^2)) dif x = arctan x$], [$integral display(1/sqrt(1 - x^2)) dif x = arcsin x$], [$integral display(1/(x^2 + a^2)) dif x = display(1/a) arctan display(x/a)$],
  )
]

#grid(columns: (1fr, 1fr), column-gutter: 12pt,
[
#qr([Accumulation of change])[
  The area between a rate graph and the $t$-axis is the amount of change. Units: (rate units) $times$ (input units). Area below the axis counts as a decrease.
  Final amount $=$ starting amount $+$ net change.
]
#qr([Riemann sums])[
  Width $times$ height for each piece, then add. Heights: left end, right end, or midpoint. Unequal widths: use each piece's own width.
  - $f$ increasing: left sum under, right sum over.
  - $f$ decreasing: left sum over, right sum under.
]
#qr([Trapezoidal sum])[
  Each piece: $display(1/2) (f(x_(i-1)) + f(x_i)) Delta x_i$, where $Delta x_i$ is the width of piece $i$. With equal widths, the trapezoidal sum is the average of the left and right sums.
  - $f$ concave up: trapezoid over, midpoint under.
  - $f$ concave down: trapezoid under, midpoint over.
]
],
[
#qr([Definite integral])[
  $ integral_a^b f(x) dif x = lim_(n -> oo) sum_(i = 1)^n f(x_i) Delta x, $
  with $Delta x = display((b - a)/n)$ and $x_i = a + i Delta x$. It is the signed area: above the axis counts $+$, below counts $-$.
]
#qr([Properties])[
  - $integral_a^a f(x) dif x = 0$
  - $integral_b^a f(x) dif x = -integral_a^b f(x) dif x$
  - $integral_a^b k f(x) dif x = k integral_a^b f(x) dif x$
  - $integral_a^b (f + g) dif x = integral_a^b f dif x + integral_a^b g dif x$
  - $integral_a^b f dif x + integral_b^c f dif x = integral_a^c f dif x$
]
])
#pagebreak()
#grid(columns: (1fr, 1fr), column-gutter: 12pt,
[
#qr([Fundamental Theorem, Part 1])[
  If $f$ is continuous and $g(x) = integral_a^x f(t) dif t$, then $g'(x) = f(x)$.
  Chain rule: $display(d/(d x)) integral_a^(u(x)) f(t) dif t = f(u(x)) dot u'(x)$.
]
#qr([Reading $g(x) = integral_a^x f(t) dif t$ from a graph of $f$])[
  - $f > 0$: $g$ increasing. $f < 0$: $g$ decreasing.
  - $f$ changes from $+$ to $-$: relative max of $g$. From $-$ to $+$: relative min.
  - $f$ increasing: $g$ concave up. $f$ decreasing: $g$ concave down.
  - $f$ changes from increasing to decreasing, or back (peaks and valleys of $f$): inflection points of $g$.
  - $g(a) = 0$. For $x < a$, $g(x) = -integral_x^a f(t) dif t$.
]
#qr([Fundamental Theorem, Part 2])[
  If $f$ is continuous and $F' = f$, then $integral_a^b f(x) dif x = lr([F(x)])_a^b = F(b) - F(a)$.
  Net change: $f(b) = f(a) + integral_a^b f'(x) dif x$.
]
],
[
#qr([$u$-substitution])[
  + Pick $u$ = the inside part whose derivative is also there.
  + Write $dif u = u'(x) dif x$ and rewrite everything in $u$.
  + Integrate, then put $x$ back (indefinite), or use $u$-limits (definite):
  $ integral_a^b f(g(x)) g'(x) dif x = integral_(g(a))^(g(b)) f(u) dif u. $
  Useful results: $integral display((f'(x))/f(x)) dif x = ln abs(f(x)) + C$, $integral tan x dif x = -ln abs(cos x) + C$.
]
#qr([Choosing a method])[
  + A basic rule fits? Use it.
  + Can you rewrite (expand, split a fraction, use powers)?
  + Is an inside function's derivative there? Substitute.
  + Top degree $>=$ bottom degree? Divide first.
  + A quadratic in the bottom (or under a root) that no other method handles? Complete the square, then arctan or arcsin.
]
#qr([Top mistakes])[
  - Forgetting $+ C$ on an indefinite integral.
  - Using the wrong endpoint for a left or right sum, or one width for unequal pieces.
  - Mixing $x$-limits with a $u$-integral.
  - Forgetting the factor $u'(x)$ in FTC Part 1.
  - Leaving out units, or the minus sign for area below the axis.
]
])
