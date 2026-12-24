#import "tpl.typ": *

#part([Quick Reference: Taylor Polynomials and Power Series], about: [Everything from Lessons 1 to 12 on two pages.])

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
#qr([Maclaurin polynomials (Lesson 1)])[
  The *Maclaurin polynomial* of degree $n$ matches $f$ and its first $n$ derivatives at $x = 0$:
  $ P_n (x) = f(0) + f'(0) x + (f''(0))/(2!) x^2 + dots.c + (f^((n)) (0))/(n!) x^n. $
  - *Coefficient rule:* $c_k$ is $f^((k)) (0)$ divided by $k!$, because the $k$th derivative of $x^k$ is $k!$.
  - $P_1$ is the tangent line. The approximation is best near the center and gets worse far away.
  - *Degree* is the highest power; it is not the number of nonzero terms. For $cos x$, $P_4$ has three nonzero terms and $P_5 = P_4$.
]
#qr([Taylor polynomials about $x = a$ (Lesson 2)])[
  $ P_n (x) = sum_(k = 0)^n (f^((k)) (a))/(k!) (x - a)^k $
  - Keep $(x - a)$ unexpanded. Choose $a$ where $f$ is easy to compute.
  - *Reading back:* $f^((k)) (a) = k! dot c_k$, where $c_k$ is the coefficient of $(x - a)^k$.
  - If $f'(a) = 0$: a positive $(x - a)^2$ coefficient gives a local minimum, a negative one a local maximum.
  - The Taylor polynomial of $f'$ is the derivative of $P_n$ (one degree lower). For an antiderivative, integrate $P_n$ term by term.
  - Tangent line estimate: too small if $f'' > 0$ between $a$ and $x$, too big if $f'' < 0$ there.
]
#qr([The Lagrange error bound (Lesson 3)])[
  The *error* (remainder) is $R_n (x) = f(x) - P_n (x)$. If $abs(f^((n + 1)) (z)) <= M$ for every $z$ between $a$ and $x$, then
  $ abs(f(x) - P_n (x)) <= M/((n + 1)!) abs(x - a)^(n + 1). $
  - It is the next term, with $f^((n + 1))$ replaced by its largest size $M$. It gives the size of the error, not its sign.
  - *Choosing $M$:* $sin$, $cos$: $M = 1$. $e^x$ on $[0, b]$: $M = e^b < 3^b$. $ln x$, $x^(-k)$: use the end nearest $0$. Or use the $M$ the problem gives.
]
],
[
#qr([Taylor and Maclaurin series (Lesson 4)])[
  $ sum_(n = 0)^oo (f^((n)) (a))/(n!) (x - a)^n $
  is the *Taylor series* of $f$ about $a$ (Maclaurin series when $a = 0$). Its partial sums are the Taylor polynomials.
  - *General term from the first terms:* odd powers $x^(2n + 1)$, even powers $x^(2n)$, alternating signs $(-1)^n$.
  - The series for $e^x$, $sin x$, $cos x$ equal the function for *every* $x$. At $x = 1$: $e = sum display(1/(n!))$.
  - A function equals its Taylor series only where the series converges and the error goes to $0$.
]
#qr([How many terms? (Lesson 5)])[
  - *Alternating series error bound:* if the numeric series alternates and its terms decrease to $0$, the error is at most the size of the *first unused term*. Its sign tells over or under: positive means the estimate is too small.
  - *Lagrange error bound:* for any Taylor polynomial. Choose $n$ so that the bound is below the allowed error.
  - Count terms and degree carefully: two nonzero terms of $sin x$ have degree $3$.
  - A full answer names the bound, gives the first unused term or $M$, and states the inequality.
]
#qr([Power series (Lesson 6)])[
  $ sum_(n = 0)^oo c_n (x - a)^n = c_0 + c_1 (x - a) + c_2 (x - a)^2 + dots.c $
  has *center* $a$ and *coefficients* $c_n$. Each $x$ gives a numeric series. At $x = a$ it converges to $c_0$.
  - *Three cases:* it converges only at $x = a$ ($R = 0$); for all $x$ ($R = oo$); or for $abs(x - a) < R$ and diverges for $abs(x - a) > R$. Test the endpoints $x = a plus.minus R$ separately.
  - $R$ is the *radius of convergence*. The *interval of convergence* is the set of all $x$ where it converges.
  - Model: $sum x^n = display(1/(1 - x))$ for $abs(x) < 1$; it diverges for $abs(x) >= 1$.
]
]
)
#pagebreak()
#grid(columns: (1fr, 1fr), column-gutter: 12pt,
[
#qr([The radius by the ratio test (Lesson 7)])[
  Use the whole term $a_n$, with $x$ in it:
  $ L = lim_(n -> oo) abs((a_(n + 1))/(a_n)) = abs(x - a) dot lim_(n -> oo) abs((c_(n + 1))/(c_n)). $
  - Solve $L < 1$ and write it as $abs(x - a) < R$.
  - $L = 0$ for every $x$: $R = oo$. $L = oo$ for every $x != a$: $R = 0$.
  - *Powers that skip* ($x^(2n)$): keep $x^2$ in $L$. Do not use the coefficient shortcut.
  - At the endpoints $L = 1$: the ratio test says nothing there.
]
#qr([The interval of convergence (Lesson 8)])[
  + Find $R$ with the ratio test.
  + Put each endpoint $x = a plus.minus R$ into the series and test the numeric series ($p$-series, the alternating series test, the $n$th term test, comparison).
  + Write the interval: a round bracket for an endpoint left out, a square bracket for one included.
  Four shapes: $(a - R, a + R)$, $[a - R, a + R)$, $(a - R, a + R]$, $[a - R, a + R]$. At an endpoint the series may converge absolutely or conditionally.
]
#qr([Functions as geometric series (Lesson 9)])[
  $ a/(1 - r) = sum_(n = 0)^oo a r^n quad "for" abs(r) < 1 $
  - Make the bottom $1 - r$ (factor out a constant first). For $display(1/(1 + x))$, $r = -x$.
  - Center $a$: write the bottom with $(x - a)$.
  - The radius comes from $abs(r) < 1$. A geometric series diverges at both endpoints ($n$th term test).
  - Split a product with partial fractions first.
]
#qr([Term by term (Lesson 10)])[
  Inside $abs(x - a) < R$, a power series can be *differentiated and integrated term by term*. The new series has the *same radius*; check the endpoints again.
  - After differentiating, the index starts one higher ($n >= 1$).
  - After integrating, find $C$ by plugging in the center.
  - $display(1/(1 - x)^2) = sum_(n = 1)^oo n x^(n - 1)$ for $abs(x) < 1$.
]
],
[
#qr([Six series to know (Lesson 11)])[
  #align(center, table(columns: (auto, auto, auto), inset: (x: 5pt, y: 3pt), stroke: 0.5pt + rgb("#9aa7b4"), align: left + horizon,
    fill: (x, y) => if y == 0 { accent-light } else { none },
    [*Function*], [*Series*], [*Interval*],
    [$display(1/(1 - x))$], [$scripts(sum)_(n = 0)^oo x^n$], [$(-1, 1)$],
    [$e^x$], [$scripts(sum)_(n = 0)^oo display(x^n/(n!))$], [all $x$],
    [$sin x$], [$scripts(sum)_(n = 0)^oo display(((-1)^n x^(2n + 1))/((2n + 1)!))$], [all $x$],
    [$cos x$], [$scripts(sum)_(n = 0)^oo display(((-1)^n x^(2n))/((2n)!))$], [all $x$],
    [$ln(1 + x)$], [$scripts(sum)_(n = 1)^oo display(((-1)^(n + 1) x^n)/n)$], [$(-1, 1]$],
    [$arctan x$], [$scripts(sum)_(n = 0)^oo display(((-1)^n x^(2n + 1))/(2n + 1))$], [$[-1, 1]$],
  ))
]
#qr([New series from known ones (Lesson 11)])[
  - *Substitute:* put $x^2$, $-x$, $3x$, ... in place of $x$; change the interval the same way ($abs(2x) <= 1$).
  - *Multiply* by a power of $x$; *add*, *subtract*, or *multiply* series.
  - *Limits:* replace each function by its series and cancel the lowest power.
  - *High derivatives at $0$:* $f^((n)) (0) = n! dot c_n$, with $c_n$ the coefficient of $x^n$.
  - *Integrals* with no elementary antiderivative: integrate the series, then bound the error.
  - *Sums of numeric series:* match a known series at a value of $x$ (watch the starting index).
]
#qr([AP checklist (Lesson 12)])[
  + Write the first terms *and* the general term.
  + Radius: the ratio test, with $L$ and $L < 1$.
  + Endpoints: name the test and its condition at each one.
  + Derivative or antiderivative series: term by term, same radius.
  + Error: give $M$ (Lagrange) or the first unused term (alternating series), then the inequality.
  + Over or under: the sign of the first unused term.
]
#qr([Top mistakes])[
  - Forgetting to divide $f^((k)) (a)$ by $k!$.
  - Expanding $(x - a)^k$, or using powers of $x$ for a center that is not $0$.
  - Forgetting the endpoints, or testing them with the ratio test.
  - Using the coefficient shortcut when powers skip.
]
]
)
