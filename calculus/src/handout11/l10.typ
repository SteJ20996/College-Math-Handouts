#import "tpl.typ": *

#lesson(10, [The Ratio Test], [Goal: decide whether a series converges by looking at the ratio of each term to the one before it, simplify such ratios with factorials and powers, and know when the ratio test gives no answer.], newpage: false)

== From geometric series to ratios

In a geometric series (Lesson 4), each term is the one before it times the same number $r$. So the *ratio* of two consecutive terms is always $r$:
$ a_(n + 1)/a_n = r, $
and the series converges when $abs(r) < 1$. Most series are not geometric, so their ratio $display(a_(n + 1)/a_n)$ changes with $n$. But if the ratio settles down to a number $L$ as $n -> oo$, then for large $n$ each term is about $L$ times the one before. Far out, the series behaves like a geometric series with ratio about $L$. This is the idea of the ratio test.

#keybox(title: "The ratio test")[
  #set par(justify: false)
  For a series $display(sum a_n)$ with nonzero terms, find
  $ L = lim_(n -> oo) abs(a_(n + 1)/a_n). $
  - If $L < 1$, the series *converges*.
  - If $L > 1$ (or $L = oo$), the series *diverges*.
  - If $L = 1$, the test is *inconclusive*: it tells you nothing, and you must use another test.
]

#grid(columns: (1fr, 44%), column-gutter: 12pt, align: horizon, [
#set par(justify: false)
The absolute value lets the test work for series with negative terms too. When all terms are positive, simply drop it. When $L < 1$ the test gives more than convergence: the series converges *absolutely*, a stronger kind of convergence that Lesson 11 explains.

The figure shows the ratios $display(a_(n + 1)/a_n)$ for two series from Examples 10.1 and 10.2. The blue ratios settle at $display(1/3) < 1$, so that series converges. The red ratios settle at $display(3/2) > 1$, so that series diverges.
], fig("q10_ratios", width: 100%, caption: [Ratios of consecutive terms for $display(n/3^n)$ (blue) and $display(3^n/(n dot 2^n))$ (red).]))

#example("10.1", [A power of $n$ over a power of $3$])[
  Does $display(sum_(n = 1)^oo n/3^n)$ converge or diverge?

  #sol[ Here $a_n = display(n/3^n)$. To get $a_(n + 1)$, replace every $n$ by $n + 1$: $a_(n + 1) = display((n + 1)/3^(n + 1))$. Dividing by a fraction means multiplying by its flip, so
  $ a_(n + 1)/a_n = (n + 1)/3^(n + 1) dot 3^n/n = (n + 1)/n dot 3^n/3^(n + 1). $
  Now simplify each piece: $display(3^n/3^(n + 1)) = display(1/3)$, and $display((n + 1)/n) = 1 + display(1/n) -> 1$. So
  $ L = lim_(n -> oo) (n + 1)/(3n) = 1/3. $
  Since $L = display(1/3) < 1$, the series *converges by the ratio test*. The blue dots in the figure show these ratios: $display(2/3), display(1/2), display(4/9), dots$, settling at $display(1/3)$.]
]

The tidy way to work is always the same: *write $a_(n + 1)$, flip $a_n$ and multiply, group the like pieces (powers with powers, factorials with factorials, polynomials with polynomials), and simplify each group before taking the limit.* Two facts do most of the work:
$ b^(n + 1)/b^n = b quad "and" quad ((n + 1)/n)^k = (1 + 1/n)^k -> 1 quad "for any fixed power" k. $

#example("10.2", [One converges, one diverges])[
  (a) $display(sum_(n = 1)^oo n^2 (2/3)^n)$ #h(3em) (b) $display(sum_(n = 1)^oo 3^n/(n dot 2^n))$

  #sol[ (a) Group the polynomial part and the power part. Dividing $(display(2/3))^(n + 1)$ by $(display(2/3))^n$ leaves one factor $display(2/3)$, so
  $ a_(n + 1)/a_n = (n + 1)^2/n^2 dot 2/3 = ((n + 1)/n)^2 dot 2/3 -> 1 dot 2/3 = 2/3. $
  Since $L = display(2/3) < 1$, the series converges by the ratio test.

  (b) Group the powers of $3$, the powers of $2$, and the $n$'s:
  $ a_(n + 1)/a_n = 3^(n + 1)/3^n dot 2^n/2^(n + 1) dot n/(n + 1) = 3 dot 1/2 dot n/(n + 1) -> 3/2. $
  Since $L = display(3/2) > 1$, the series diverges by the ratio test. These are the red dots in the figure above. The first ratio is $display(3/4)$, below $1$, but only the limit counts.]
]

#check("10.1", breakable: false)[
  + Let $a_n = display(4^n/n)$. Write $a_(n + 1)$, simplify $display(a_(n + 1)/a_n)$, and find $L$. Does $display(sum a_n)$ converge?
  Use the ratio test to decide whether each series converges or diverges.
  #grid(columns: (1fr, 1fr, 1fr), column-gutter: 12pt, row-gutter: 2pt,
  [
    #set enum(start: 2)
    + $display(sum_(n = 1)^oo n^4/5^n)$
  ],
  [
    #set enum(start: 3)
    + $display(sum_(n = 1)^oo (n + 2)/2^n)$
  ],
  [
    #set enum(start: 4)
    + $display(sum_(n = 1)^oo 5^n/(n^2 dot 4^n))$
  ])
]

== Factorials

The ratio test is at its best with factorials, because the ratio of two consecutive factorials is simple. Since $(n + 1)! = (n + 1) dot n!$ (Lesson 1),
$ (n + 1)!/n! = n + 1, quad quad n!/(n + 1)! = 1/(n + 1), quad quad (2(n + 1))!/(2n)! = (2n + 2)!/(2n)! = (2n + 2)(2n + 1). $
In the last one, careful: when $n$ goes up by $1$, the number $2n$ goes up by $2$, so *two* new factors appear.

#example("10.3", [Factorials in the bottom or the top])[
  (a) $display(sum_(n = 0)^oo 1/n!)$ #h(2.5em) (b) $display(sum_(n = 0)^oo 2^n/n!)$ #h(2.5em) (c) $display(sum_(n = 1)^oo n!/10^n)$

  #sol[ (a) Flip $a_n = display(1/n!)$ and multiply:
  $ a_(n + 1)/a_n = 1/(n + 1)! dot n!/1 = n!/(n + 1)! = 1/(n + 1) -> 0. $
  Since $L = 0 < 1$, the series converges by the ratio test. (It can be shown that its sum is $e$.)

  (b) Group the powers of $2$ and the factorials:
  $ a_(n + 1)/a_n = 2^(n + 1)/2^n dot n!/(n + 1)! = 2 dot 1/(n + 1) = 2/(n + 1) -> 0. $
  Since $L = 0 < 1$, the series converges by the ratio test.

  (c) Now the factorial is on top:
  $ a_(n + 1)/a_n = (n + 1)!/n! dot 10^n/10^(n + 1) = (n + 1) dot 1/10 = (n + 1)/10 -> oo. $
  Since $L = oo$, the series diverges by the ratio test. The first few terms are small ($display(1/10)$, $display(2/100)$, ...), but once $n > 9$ each term is bigger than the one before, and the terms grow without bound. (So the $n$th term test also shows divergence.)]
]

Parts (a) and (b) show the growth order of Lesson 2 at work: $n!$ grows faster than any power $b^n$, so $display(b^n/n!)$ shrinks very fast, and the ratio $display(b/(n + 1))$ goes to $0$ for every number $b$.

#example("10.4", [A factorial of $2n$])[
  Does $display(sum_(n = 1)^oo (2n)!/(n!)^2)$ converge or diverge?

  #sol[ Group the factorials of $2n$ and of $n$. Since $((n + 1)!)^2 = (n + 1)^2 (n!)^2$,
  $ a_(n + 1)/a_n = (2n + 2)!/(2n)! dot (n!)^2/((n + 1)!)^2 = ((2n + 2)(2n + 1))/(n + 1)^2. $
  Factor $2n + 2 = 2(n + 1)$ and cancel one factor $n + 1$:
  $ a_(n + 1)/a_n = (2(2n + 1))/(n + 1) = (4n + 2)/(n + 1) -> 4. $
  Since $L = 4 > 1$, the series diverges by the ratio test.]
]

#check("10.2", breakable: false)[
  Simplify $display(a_(n + 1)/a_n)$, find $L$, and decide whether the series converges or diverges.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $display(sum_(n = 0)^oo 1/(2n)!)$
    + $display(sum_(n = 0)^oo 7^n/n!)$
  ],
  [
    #set enum(start: 3)
    + $display(sum_(n = 1)^oo n^2/n!)$
    + $display(sum_(n = 1)^oo (n!)^2/(2n)!)$
  ])
]

== When $L = 1$

The ratio test fails when $L = 1$. Look at the harmonic series and a $p$-series:
$ sum 1/n: quad a_(n + 1)/a_n = n/(n + 1) -> 1, quad quad quad sum 1/n^2: quad a_(n + 1)/a_n = n^2/(n + 1)^2 = (n/(n + 1))^2 -> 1. $
Both give $L = 1$, but the first series diverges and the second converges (Lesson 7). So $L = 1$ cannot tell you which way a series goes.

#block(breakable: false, warnbox(title: [Do not use the ratio test on $p$-series or rational expressions])[
  #set par(justify: false)
  If $a_n$ is a power of $n$, a polynomial over a polynomial, or roots of these, then $display(a_(n + 1)/a_n)$ always goes to $1$: the ratio test will always be inconclusive. For such series, use the $p$-series test or a comparison test (Lessons 7 and 8). The ratio test is useful only when $a_n$ has a factorial or a power with $n$ in the exponent.
])

#check("10.3")[
  + Find $L$ for $display(sum_(n = 1)^oo 1/sqrt(n))$. What does the ratio test say? Which test decides this series, and what does it decide?
  + Find $L$ for $display(sum_(n = 1)^oo (2n + 1)/(n^3 + 1))$. Then decide whether the series converges, with another test.
  + Find $L$ for $display(sum_(n = 1)^oo (-1)^(n + 1)/(n + 2))$ (use absolute values). Which test from Lesson 9 decides it?
  + True or false: "If $L = 1$, then the series diverges." Give an example.
]

== Harder ratios: $n^n$ and alternating signs

When $n$ appears both in the base and in the exponent, as in $n^n$, the ratio leads to the number $e$. Lesson 2 stated that
$ lim_(n -> oo) (1 + 1/n)^n = e approx 2.718. $
Since $display((n + 1)/n) = 1 + display(1/n)$, this also says $display(((n + 1)/n)^n -> e)$, and flipping the fraction gives $display((n/(n + 1))^n -> 1/e)$.

#example("10.5", [Two series with $n^n$])[
  #grid(columns: (1fr, 36%), column-gutter: 12pt, align: horizon, [
  #set par(justify: false)
  (a) $display(sum_(n = 1)^oo n!/n^n)$ #h(2em) (b) $display(sum_(n = 1)^oo n^n/n!)$

  #sol[ (a) Write $(n + 1)^(n + 1) = (n + 1) dot (n + 1)^n$. Then
  $ a_(n + 1)/a_n = (n + 1)!/n! dot n^n/(n + 1)^(n + 1) = (n + 1) dot n^n/((n + 1) dot (n + 1)^n). $
  Cancel the factor $n + 1$:
  $ a_(n + 1)/a_n = n^n/(n + 1)^n = (n/(n + 1))^n -> 1/e. $]
  ], fig("q10_nn", width: 100%, caption: [The ratios $display((n/(n + 1))^n)$ of part (a) settle at $display(1/e)$.]))
  Since $L = display(1/e) approx 0.368 < 1$, the series converges by the ratio test.

  (b) This ratio is the flip of the one in (a):
  $ a_(n + 1)/a_n = ((n + 1)/n)^n = (1 + 1/n)^n -> e. $
  Since $L = e > 1$, the series diverges by the ratio test.
]

#example("10.6", [A series with alternating signs])[
  Does $display(sum_(n = 0)^oo (-1)^n 5^n/n!)$ converge or diverge?

  #sol[ The signs switch, so use the absolute value. The factor $(-1)^n$ disappears:
  $ abs(a_(n + 1)/a_n) = 5^(n + 1)/5^n dot n!/(n + 1)! = 5/(n + 1) -> 0. $
  Since $L = 0 < 1$, the series converges by the ratio test. Notice that the sizes $display(5^n/n!)$ first grow ($1, 5, display(25/2), display(125/6), display(625/24), dots$) and only start to shrink after $n = 5$. The ratio test does not care about the first terms: it looks only at the limit.]
]

#tipbox(title: "When to reach for the ratio test")[
  #set par(justify: false)
  Use the ratio test when $a_n$ contains a *factorial* ($n!$, $(2n)!$), a *power with $n$ in the exponent* ($3^n$, $(2/3)^n$, $n^n$), or a product of these with powers of $n$. On the AP exam, write the ratio, show the simplified form, give the value of $L$, compare it with $1$, and name the test. (Handout 12 uses the ratio test again, on series that contain $x$.)
]

#check("10.4", breakable: false)[
  Decide whether each series converges or diverges. Give the value of $L$.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $display(sum_(n = 1)^oo (2^n n!)/n^n)$
    + $display(sum_(n = 1)^oo (3^n n!)/n^n)$
  ],
  [
    #set enum(start: 3)
    + $display(sum_(n = 1)^oo (-1)^(n + 1) n/6^n)$
    + $display(sum_(n = 1)^oo (-1)^n 4^n/(n dot 3^n))$
  ])
]

#block(breakable: false, warnbox[
  - *Flipping the wrong fraction.* The ratio is $a_(n + 1)$ divided by $a_n$: write $a_(n + 1)$, then multiply by the flip of $a_n$.
  - *Replacing only one $n$.* To get $a_(n + 1)$, replace *every* $n$ by $n + 1$, including the one in the exponent and the one inside the factorial.
  - *Simplifying $(2n + 2)!/(2n)!$ as $2n + 2$.* Two new factors appear: $(2n + 2)(2n + 1)$.
  - *Saying "diverges" when $L = 1$.* $L = 1$ means the test gives no answer. Use another test.
  - *Using the ratio test on a $p$-series or a rational expression.* It always gives $L = 1$ there.
])

#practice(10)[
  + Let $a_n = display(n!/2^n)$. Simplify $display(a_(n + 1)/a_n)$ and decide whether $display(sum_(n = 1)^oo a_n)$ converges.
  Decide whether each series converges or diverges. Give the value of $L$.
  #grid(columns: (1fr, 1fr, 1fr), column-gutter: 12pt, row-gutter: 2pt,
  [
    #set enum(start: 2)
    + $display(sum_(n = 1)^oo (3n)/2^n)$
    + $display(sum_(n = 1)^oo 5^n/n^3)$
  ],
  [
    #set enum(start: 4)
    + $display(sum_(n = 0)^oo 6^n/(n + 1)!)$
    + $display(sum_(n = 1)^oo n^10/2^n)$
  ],
  [
    #set enum(start: 6)
    + $display(sum_(n = 1)^oo (2n)!/5^n)$
    + $display(sum_(n = 1)^oo (-1)^(n + 1) n^2/4^n)$
  ])
  #set enum(start: 8)
  + Show that the ratio test is inconclusive for $display(sum_(n = 1)^oo n/(n^3 + 1))$. Then decide with another test.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    #set enum(start: 9)
    + $display(sum_(n = 1)^oo (n!)^2/(3n)!)$: converges or diverges?
  ],
  [
    #set enum(start: 10)
    + $display(sum_(n = 1)^oo n^n/(3^n n!))$: converges or diverges?
  ])
  #set enum(start: 11)
  + The top of $a_n = display((1 dot 3 dot 5 dots.c (2n - 1))/n!)$ is the product of the first $n$ odd numbers. Simplify $display(a_(n + 1)/a_n)$ and decide whether $display(sum_(n = 1)^oo a_n)$ converges.
  + Show that $display(sum_(n = 0)^oo c^n/n!)$ converges for every number $c$.
  + #block(breakable: false)[*AP style.* For which series is the ratio test inconclusive?
    #choices([$display(sum_(n = 1)^oo 3^n/n^2)$], [$display(sum_(n = 1)^oo n^3/(n^5 + 2))$], [$display(sum_(n = 1)^oo n!/4^n)$], [$display(sum_(n = 1)^oo n^2/5^n)$])]
  + #block(breakable: false)[*AP style.* The ratio test is applied to $display(sum_(n = 1)^oo (n dot 3^n)/2^(2n))$. What is $L$, and what does the test say?
    #choices2([$L = display(3/2)$; diverges], [$L = display(3/4)$; converges], [$L = display(4/3)$; diverges], [$L = 1$; inconclusive])]
]
