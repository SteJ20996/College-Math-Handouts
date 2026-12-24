#import "tpl.typ": *

#part([Quick Reference: Sequences and Series], about: [Everything from Lessons 1 to 13 on two pages.])

#let qr(title, body) = block(width: 100%, stroke: 0.7pt + rgb("#b8c4d0"), radius: 3pt, inset: (x: 9pt, y: 7pt), breakable: false, below: 8pt)[#text(weight: "bold", fill: accent)[#title] #v(2pt) #body]

#set text(size: 9.5pt)
#set par(justify: false, leading: 0.6em)
#set list(spacing: 0.55em)
#set enum(spacing: 0.55em)
#show math.equation.where(block: false): it => box(it)
#show math.equation.where(block: true): set block(above: 6pt, below: 6pt)
#show table: set text(size: 9.5pt)

#grid(columns: (1fr, 1fr), column-gutter: 12pt,
[
#qr([Sequences (Lesson 1)])[
  A *sequence* ${a_n}$ is an endless, ordered list $a_1, a_2, a_3, dots$; $n$ is the *index*. An *explicit* formula is $a_n = f(n)$. The graph is a set of *dots*, not a curve.
  - $n! = n (n - 1) dots.c 2 dot 1$, $0! = 1$, $(n + 1)! = (n + 1) n!$, but $(2n)! != 2 dot n!$.
  - $(-1)^n$ starts with $-$, $(-1)^(n + 1)$ with $+$; $cos(n pi) = (-1)^n$.
  - *Decreasing:* $a_(n + 1) <= a_n$, or $f'(x) < 0$.
]
#qr([Limits of sequences (Lesson 2)])[
  ${a_n}$ *converges* to $L$ if $a_n$ gets as close to $L$ as we like for all large $n$; otherwise it *diverges*.
  - If $lim_(x -> oo) f(x) = L$ and $a_n = f(n)$, then $a_n -> L$ (use L'Hôpital's rule on $f(x)$).
  - $r^n -> 0$ if $abs(r) < 1$, $r^n -> 1$ if $r = 1$; it diverges if $r > 1$ or $r <= -1$.
  - *Growth order:* $ln n$, $n^p$, $b^n$, $n!$, $n^n$ ($p > 0$, $b > 1$): each grows much faster than the one before. A slower one over a faster one goes to $0$.
  - *Squeeze:* $b_n <= a_n <= c_n$ with $b_n, c_n -> L$ gives $a_n -> L$. If $abs(a_n) -> 0$, then $a_n -> 0$. Also $(1 + display(1/n))^n -> e$.
]
#qr([Series and partial sums (Lesson 3)])[
  $sum a_n = a_1 + a_2 + a_3 + dots.c$ has *partial sums* $S_n = a_1 + dots.c + a_n$. It *converges* to $S$ if $lim S_n = S$; otherwise it *diverges*.
  - $a_n = S_n - S_(n - 1)$ for $n >= 2$.
  - *Telescoping:* $sum (b_n - b_(n + 1))$ has $S_n = b_1 - b_(n + 1)$. Use partial fractions first.
  - A constant times a convergent series, and the sum or difference of two convergent series, converge. Convergent $+$ divergent diverges.
  - Changing finitely many terms or the starting index changes the sum, not *whether* it converges.
]
],
[
#qr([Geometric series (Lesson 4)])[
  $ sum_(n = 0)^oo a r^n = a + a r + a r^2 + dots.c, quad S_n = (a(1 - r^n))/(1 - r) $
  - Converges to $display(a/(1 - r))$ if $abs(r) < 1$; diverges if $abs(r) >= 1$.
  - $r$ is a term divided by the one before; $a$ is the first term actually added.
  - Two geometric series added: add their sums.
  - $0.overline(36) = display(36/100 + 36/100^2) + dots.c = display(4/11)$.
]
#qr([The $n$th term test (Lesson 5)])[
  If $lim a_n != 0$ or it does not exist, $sum a_n$ *diverges*. If $lim a_n = 0$, the test is *inconclusive*. Never write "converges by the $n$th term test".
]
#qr([The integral test (Lesson 6)])[
  If $f$ is *positive, continuous, and decreasing* on $[1, oo)$ and $a_n = f(n)$, then $sum_(n = 1)^oo a_n$ and $integral_1^oo f(x) dif x$ both converge or both diverge.
  - The sum is *not* equal to the integral.
  - Show $f'(x) < 0$; "eventually decreasing" is enough.
  - $integral_1^oo display(1/x^p) dif x$ converges exactly when $p > 1$ (Handout 9).
]
#qr([Harmonic series and $p$-series (Lesson 7)])[
  $ sum_(n = 1)^oo 1/n^p "converges if" p > 1 "and diverges if" p <= 1. $
  - The *harmonic series* $sum 1/n$ ($p = 1$) diverges, slowly: $S_n approx ln n$.
  - Rewrite roots as powers: $display(1/sqrt(n))$ has $p = display(1/2)$.
  - $sum 1/n^2 = display(pi^2/6)$ (a stated fact).
  - Removing the first few terms changes nothing: $sum_(n = 1)^oo display(1/(n + 3))$ diverges like the harmonic series.
]
]
)
#pagebreak()
#grid(columns: (1fr, 1fr), column-gutter: 12pt,
[
#qr([The comparison tests (Lesson 8)])[
  For positive terms. Choose $b_n$ by keeping the dominant terms of the top and bottom.
  - *Direct:* $0 <= a_n <= b_n$ and $sum b_n$ converges: $sum a_n$ converges. $0 <= b_n <= a_n$ and $sum b_n$ diverges: $sum a_n$ diverges. The other two directions tell nothing.
  - *Limit:* $a_n, b_n > 0$ and $lim display(a_n/b_n) = L$ with $0 < L < oo$: both converge or both diverge.
]
#qr([The alternating series test (Lesson 9)])[
  $sum (-1)^(n + 1) b_n$ with $b_n > 0$ (signs switch at every term) converges if $b_(n + 1) <= b_n$ (at least eventually) and $lim b_n = 0$.
  - The partial sums zigzag above and below $S$.
  - It only shows convergence. If $b_n$ does not go to $0$, the series diverges by the $n$th term test.
  - $1 - display(1/2 + 1/3 - 1/4) + dots.c$ converges (to $ln 2$).
]
#qr([The ratio test (Lesson 10)])[
  $ L = lim_(n -> oo) abs(a_(n + 1)/a_n) $
  - $L < 1$: converges (absolutely). $L > 1$ or $L = oo$: diverges. $L = 1$: *inconclusive*.
  - Use it for factorials and for $n$ in an exponent: $display(((n + 1)!)/(n!) = n + 1)$, $display(3^(n + 1)/3^n = 3)$.
  - $p$-series and rational expressions always give $L = 1$.
]
#qr([Absolute and conditional convergence (Lesson 11)])[
  *Absolutely:* $sum abs(a_n)$ converges (then $sum a_n$ converges). *Conditionally:* $sum a_n$ converges but $sum abs(a_n)$ diverges. For $sum (-1)^n/n^p$: $p > 1$ absolute, $0 < p <= 1$ conditional, $p <= 0$ diverges.
  - Steps: the $n$th term test; then $sum abs(a_n)$; if it diverges, test $sum a_n$ itself (usually with the AST).
]
],
[
#qr([The alternating series error bound (Lesson 12)])[
  If the series meets the conditions of the AST and has sum $S$, then
  $ abs(S - S_n) <= b_(n + 1), $
  the size of the *first unused term*. $S$ lies between $S_n$ and $S_(n + 1)$.
  - First unused term positive: $S_n < S$ (*underestimate*); negative: $S_n > S$ (*overestimate*).
  - *How many terms?* Solve $b_(n + 1) <$ (allowed error), then count the terms (the index may start at $0$).
]
#qr([Choosing a test (Lesson 13)])[
  + *$n$th term test:* $lim a_n != 0$ means it diverges.
  + *Known type:* geometric, $p$-series, telescoping.
  + *Negative terms:* test $sum abs(a_n)$; if it diverges and the series alternates, use the AST.
  + *Factorials or $n$ in an exponent:* ratio test.
  + *Rational or algebraic in $n$:* compare with a #box[$p$-series].
  + *$f(n)$ positive, decreasing, easy to integrate:* integral test.
  Every verdict needs the name of the test and the condition or limit that makes it work.
]
#qr([What each test can show])[
  #align(center, table(columns: (auto, auto, auto), inset: (x: 5pt, y: 3pt), stroke: 0.5pt + rgb("#9aa7b4"), align: left + horizon,
    fill: (x, y) => if y == 0 { accent-light } else { none },
    [*Test*], [*Converges*], [*Diverges*],
    [$n$th term test], [never], [yes],
    [geometric, $p$-series], [yes], [yes],
    [integral, comparison], [yes], [yes],
    [alternating series], [yes], [never],
    [ratio test], [yes (absolute)], [yes],
  ))
]
#qr([Top mistakes])[
  - "$a_n -> 0$, so it converges." Never.
  - The ratio test on a rational expression: $L = 1$ says nothing.
  - The AST on $sin n$ or $cos n$ terms: they do not alternate.
  - "$sum abs(a_n)$ diverges, so it diverges." Test $sum a_n$ itself too.
]
]
)
