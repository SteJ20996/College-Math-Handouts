#import "tpl.typ": *

#lesson(13, [Choosing a Convergence Test], [Goal: look at a series, pick the test that fits it best, and write a complete reason for "converges" or "diverges" in the AP style.], newpage: false)

== A plan for any series

You now know many tests. On a quiz or on the AP exam, a series does not come with a label that says which test to use. You have to choose. This lesson gives a plan: a short list of questions to ask in order. Stop as soon as one test gives an answer.

Often more than one test works. That is fine. Any test that works is a correct answer, but the quickest one saves time and leaves less room for mistakes.

#let stratbox(body) = colorbox("Strategy for testing a series", body, green-c, green-light, breakable: true)
#stratbox[
  #set par(justify: false)
  + *The $n$th term test first.* Find $lim_(n -> oo) a_n$. If it is not $0$, or it does not exist, the series diverges. If it is $0$, the test says nothing: go on.
  + *A known type?* A geometric series $sum a r^n$ converges exactly when $abs(r) < 1$. A $p$-series $sum 1/n^p$ converges exactly when $p > 1$. For a telescoping series, find $S_n$ and its limit.
  + *Some terms negative?* First test $sum abs(a_n)$ with step 2 or steps 4 to 6. If $sum abs(a_n)$ converges, the series converges absolutely. If it diverges and the series alternates, use the alternating series test (AST): the series may converge conditionally.
  + *Factorials, or $n$ in an exponent* (like $n!$, $3^n$, $n^n$)? Use the ratio test.
  + *A rational or algebraic expression in $n$* (powers and roots of $n$)? Use the limit comparison test (or the direct comparison test) with a $p$-series. To choose the $p$-series, keep only the dominant (largest) term of the top and of the bottom.
  + *$a_n = f(n)$ with $f$ positive, decreasing, and easy to integrate* (often with $ln n$ or $e^(-n^2)$)? Use the integral test.
]

#fig("q13_flow", width: 92%, caption: [The plan as a flowchart. Go down the left column. The first "yes" (or the "no" at the top) tells you which test to use.])

#example("13.1", [The first two steps])[
  Decide whether each series converges or diverges. Find the sum if you can.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 8pt,
    [(a) $sum_(n = 1)^oo (5n^2 - 2)/(n^2 + 7n)$], [(b) $sum_(n = 1)^oo (2^n + 4^n)/8^n$],
    [(c) $sum_(n = 1)^oo root(4, n)/n^2$], [(d) $sum_(n = 1)^oo (1/sqrt(n) - 1/sqrt(n + 1))$])

  #sol[ (a) Step 1. The degrees of the top and bottom are equal, so the limit is the ratio of the leading coefficients: $lim_(n -> oo) (5n^2 - 2)/(n^2 + 7n) = 5$. Since $5 != 0$, the series diverges by the $n$th term test.
  \
  (b) Step 1: the terms go to $0$, so go on. Step 2: split the fraction into two geometric series,
  $ (2^n + 4^n)/8^n = (1/4)^n + (1/2)^n. $
  Both ratios have $abs(r) < 1$. The first terms ($n = 1$) are $1/4$ and $1/2$, so the sum is
  $ (1/4)/(1 - 1/4) + (1/2)/(1 - 1/2) = 1/3 + 1 = 4/3. $
  The series converges to $4/3$.
  \
  (c) Write $root(4, n)/n^2 = n^(1/4)/n^2 = 1/n^(7/4)$. This is a $p$-series with $p = 7/4 > 1$, so it converges by the $p$-series test.
  \
  (d) The terms go to $0$, so step 1 says nothing. The series telescopes:
  $ S_n = (1 - 1/sqrt(2)) + (1/sqrt(2) - 1/sqrt(3)) + dots.c + (1/sqrt(n) - 1/sqrt(n + 1)) = 1 - 1/sqrt(n + 1). $
  Since $lim_(n -> oo) S_n = 1$, the series converges, and its sum is $1$.]
]

#check("13.1")[
  Use step 1 or step 2 of the plan. Decide whether the series converges or diverges, give the reason, and find the sum when the series is geometric or telescoping.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $sum_(n = 1)^oo (4n - 1)/(n + 6)$
    + $sum_(n = 1)^oo root(5, n)/n$
  ],
  [
    #set enum(start: 3)
    + $sum_(n = 2)^oo 3^n/4^(n + 1)$
    + $sum_(n = 1)^oo (1/n^2 - 1/(n + 1)^2)$
  ])
]

== The toolbox: every test in one table

The table lists every test of this handout. The last column is what you must check and write down. On the AP exam, a correct verdict with no reason earns little or no credit.

#[
#set par(justify: false)
#show table: set text(size: 9.5pt)
#block(breakable: false, align(center, table(
  columns: (auto, 1.05fr, 1fr, 1.25fr),
  align: left + horizon,
  inset: (x: 6pt, y: 5pt),
  stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if y == 0 { accent-light } else { none },
  [*Test*], [*Use it when*], [*It can show*], [*Check and write*],
  [$n$th term test], [always, first], [divergence only], [$lim a_n != 0$ or does not exist. A limit of $0$ tells nothing.],
  [Geometric series], [$sum a r^n$: the same ratio $r$ every time], [converges if $abs(r) < 1$ (sum $a/(1 - r)$); diverges if $abs(r) >= 1$], [the first term $a$ and the ratio $r$],
  [Telescoping], [the terms are differences that cancel], [the exact sum], [a formula for $S_n$ and $lim S_n$],
  [$p$-series test], [$sum 1/n^p$], [converges if $p > 1$; diverges if $p <= 1$], [the value of $p$ (rewrite roots as powers)],
  [Integral test], [$a_n = f(n)$, $f$ easy to integrate], [convergence or divergence], [$f$ positive, continuous, decreasing; the value of $integral_1^oo f(x) dif x$ or that it diverges],
  [Direct comparison], [positive terms close to a simple series $b_n$], [convergence (below a convergent one) or divergence (above a divergent one)], [the inequality $0 <= a_n <= b_n$ (or $0 <= b_n <= a_n$) and what $sum b_n$ does],
  [Limit comparison], [positive terms; rational or algebraic in $n$], [the same verdict as $sum b_n$], [$lim a_n / b_n = L$ with $0 < L < oo$, and what $sum b_n$ does],
  [Alternating series test], [$sum (-1)^(n + 1) b_n$ with $b_n > 0$], [convergence only], [the signs alternate, $b_(n + 1) <= b_n$, and $lim b_n = 0$],
  [Ratio test], [factorials, $n$ in an exponent], [absolute convergence ($L < 1$) or divergence ($L > 1$)], [$L = lim abs(a_(n + 1)/a_n)$. $L = 1$ tells nothing.],
  [Absolute convergence], [some terms negative], [convergence (absolute)], [$sum abs(a_n)$ converges by a test for positive terms],
)))
]

#tipbox(title: "What a full answer looks like")[
  #set par(justify: false)
  A full answer has four parts: (1) the name of the test, (2) the conditions of the test, checked for this series, (3) the limit, the inequality, or the integral, with its value, and (4) the conclusion in a sentence. For example: "The terms are positive and $lim_(n -> oo) a_n / b_n = 2$ with $b_n = 1/n^(3/2)$. Since $0 < 2 < oo$ and $sum 1/n^(3/2)$ is a convergent $p$-series ($p = 3/2 > 1$), the series converges by the limit comparison test."
]

== When a test does not work

Each test answers only some series. When a test gives no answer, nothing is wrong with the series. Switch to another test. Three traps come up again and again.
- *The ratio test on a rational or algebraic expression.* For any such expression, $abs(a_(n + 1)/a_n) -> 1$, because $n + 1$ and $n$ are almost equal for large $n$. $L = 1$ means the ratio test is *inconclusive* (it gives no answer).
- *The $n$th term test with a limit of $0$.* A limit of $0$ never proves convergence.
- *The AST on a series that is not alternating.* Terms like $cos n$ or $sin n$ change sign, but not every time. The AST needs the signs to switch at *every* term, and it needs $b_n -> 0$.

#example("13.2", [Tests that fail, and what to use instead])[
  (a) A student uses the ratio test on $sum_(n = 1)^oo (n + 4)/(2n^3 + 1)$. What happens? Decide whether the series converges.
  \
  (b) A student writes: "$lim_(n -> oo) 1/(n + 3 sqrt(n)) = 0$, so $sum_(n = 1)^oo 1/(n + 3 sqrt(n))$ converges by the $n$th term test." Fix the work.
  \
  (c) Can the AST be used on $sum_(n = 1)^oo (cos n)/(n sqrt(n))$? Decide whether the series converges.

  #sol[ (a) The ratio is
  $ abs(a_(n + 1)/a_n) = (n + 5)/(n + 4) dot (2n^3 + 1)/(2(n + 1)^3 + 1) -> 1 dot 1 = 1. $
  So $L = 1$, and the ratio test is inconclusive. Use the limit comparison test instead. The dominant terms give $n/(2n^3)$, so take $b_n = 1/n^2$. Both series have positive terms, and
  $ lim_(n -> oo) a_n/b_n = lim_(n -> oo) (n^3 + 4n^2)/(2n^3 + 1) = 1/2. $
  Since $0 < 1/2 < oo$ and $sum 1/n^2$ is a convergent $p$-series ($p = 2$), the series converges by the limit comparison test.
  \
  (b) The $n$th term test can only show divergence. Here the limit is $0$, so it says nothing. Compare with $b_n = 1/n$ (both positive). Dividing by $1/n$ is the same as multiplying by $n$:
  $ lim_(n -> oo) a_n/b_n = lim_(n -> oo) n/(n + 3 sqrt(n)) = 1. $
  Since $0 < 1 < oo$ and the harmonic series $sum 1/n$ diverges, the series diverges by the limit comparison test.
  \
  (c) No. The signs of $cos n$ for $n = 1, 2, 3, dots, 8$ are $+, -, -, -, +, +, +, -$. They do not switch every time, so the series is not alternating. Test the absolute values instead:
  $ 0 <= abs(cos n)/(n sqrt(n)) <= 1/n^(3/2). $
  The series $sum 1/n^(3/2)$ is a convergent $p$-series ($p = 3/2 > 1$), so $sum abs(a_n)$ converges by the direct comparison test. So the series converges absolutely, and therefore it converges.]
]

#check("13.2")[
  Each student made a mistake. Say what is wrong. Then decide whether the series converges or diverges with a test that works.
  + "$lim_(n -> oo) 1/(5n + 2) = 0$, so $sum_(n = 1)^oo 1/(5n + 2)$ converges by the $n$th term test."
  + "For $sum_(n = 1)^oo (n^2 + 1)/(n^4 + 3)$ the ratio test gives $L = 1$, so the series diverges."
  + "The series $sum_(n = 1)^oo (-1)^(n + 1) (3n + 1)/(n + 2)$ is alternating, so it converges by the AST."
  + "The series $sum_(n = 1)^oo (2 + (-1)^n)/n^2$ has $(-1)^n$ in it, so I use the AST."
]

== Mixed series with positive terms

Most series on the exam have positive terms. Then step 3 is skipped, and the choice is between the ratio test, a comparison test, and the integral test. Look at what the terms are made of.

#example("13.3", [A factorial and a square root])[
  Decide whether each series converges or diverges. Give a full reason.
  \
  (a) $sum_(n = 1)^oo (n!)/((2n + 1)!)$ #h(2em) (b) $sum_(n = 1)^oo sqrt(4n + 1)/(n^2 + 3)$

  #sol[ (a) The limit of the terms is $0$ (the bottom grows much faster), so step 1 says nothing. There are factorials, so use the ratio test. Since $(2(n + 1) + 1)! = (2n + 3)!$ and $(2n + 3)! = (2n + 3)(2n + 2) dot (2n + 1)!$,
  $ abs(a_(n + 1)/a_n) = ((n + 1)!)/((2n + 3)!) dot ((2n + 1)!)/(n!) = (n + 1)/((2n + 3)(2n + 2)) = 1/(2(2n + 3)). $
  So $L = lim_(n -> oo) display(1/(2(2n + 3))) = 0 < 1$, and the series converges by the ratio test.
  \
  (b) An algebraic expression, so compare with a $p$-series. For large $n$, $sqrt(4n + 1) approx 2 sqrt(n)$, so $a_n approx display((2 sqrt(n))/n^2 = 2/n^(3/2))$. Take $b_n = 1/n^(3/2)$. Both are positive, and
  $ lim_(n -> oo) a_n/b_n = lim_(n -> oo) (n^(3/2) sqrt(4n + 1))/(n^2 + 3) = lim_(n -> oo) sqrt(4n^4 + n^3)/(n^2 + 3) = sqrt(4) = 2. $
  Since $0 < 2 < oo$ and $sum 1/n^(3/2)$ is a convergent $p$-series ($p = 3/2 > 1$), the series converges by the limit comparison test.]
]

#example("13.4", [A logarithm, an arctangent, and a cosine])[
  Decide whether each series converges or diverges. Give a full reason.
  \
  (a) $sum_(n = 2)^oo 1/(n root(3, ln n))$ #h(1.5em) (b) $sum_(n = 1)^oo (arctan n)/n^3$ #h(1.5em) (c) $sum_(n = 1)^oo (1 - cos(2/n))$

  #sol[ (a) The function $f(x) = display(1/(x root(3, ln x)))$ is easy to integrate with $u = ln x$. For $x >= 2$, $ln x > 0$, so $f$ is positive and continuous, and it is decreasing because its bottom $x root(3, ln x)$ increases. With $u = ln x$, $dif u = display(1/x) dif x$:
  $ integral_2^oo 1/(x root(3, ln x)) dif x = lim_(b -> oo) [3/2 (ln x)^(2/3)]_2^b = lim_(b -> oo) (3/2 (ln b)^(2/3) - 3/2 (ln 2)^(2/3)) = oo. $
  The integral diverges, so the series diverges by the integral test.
  \
  (b) For every $n >= 1$, $0 < arctan n < display(pi/2)$, so
  $ 0 < (arctan n)/n^3 < pi/(2n^3). $
  The series $sum pi/(2n^3) = pi/2 sum 1/n^3$ converges ($p$-series, $p = 3$). So the series converges by the direct comparison test.
  \
  (c) For $n >= 1$, $0 < 2/n <= 2 < 2 pi$, so $cos(2/n) < 1$ and the terms are positive. For large $n$, $1 - cos(2/n)$ is small, so compare with $b_n = 1/n^2$. Switch to $x$ and let $t = 1/x$, so $t -> 0^+$ as $x -> oo$. By L'Hôpital's rule (twice),
  $ lim_(t -> 0^+) (1 - cos 2t)/t^2 = lim_(t -> 0^+) (2 sin 2t)/(2t) = lim_(t -> 0^+) (4 cos 2t)/2 = 2. $
  Since $0 < 2 < oo$ and $sum 1/n^2$ converges, the series converges by the limit comparison test.]
]

#check("13.3", breakable: false)[
  Name the best test for each series, then decide whether it converges or diverges. Give the reason.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $sum_(n = 1)^oo (2n + 5)/(3n^2 + n)$
    + $sum_(n = 1)^oo n^3/e^n$
    + $sum_(n = 1)^oo (ln n)/n^4$
  ],
  [
    #set enum(start: 4)
    + $sum_(n = 1)^oo n^3 e^(-n^4)$
    + $sum_(n = 1)^oo (n!)/(n^2 3^n)$
  ])
]

== Series with negative terms

When some terms are negative, a series can do one of three things: converge absolutely, converge conditionally, or diverge. Follow the steps in this order.
+ *Step 1.* If $lim abs(a_n) != 0$, the series diverges by the $n$th term test. Stop.
+ *Absolute values.* Test $sum abs(a_n)$ with a test for positive terms. If it converges, the series *converges absolutely*. Stop.
+ *The series itself.* If $sum abs(a_n)$ diverges and the series alternates, use the AST. If the AST works, the series *converges conditionally*.

#example("13.5", [Absolute, conditional, or divergent?])[
  Decide whether each series converges absolutely, converges conditionally, or diverges.
  \
  (a) $sum_(n = 1)^oo (-1)^n 2^n/n^2$ #h(1.5em) (b) $sum_(n = 1)^oo (-1)^(n + 1)/(3n - 1)$ #h(1.5em) (c) $sum_(n = 2)^oo (-1)^n (ln n)/n^2$

  #sol[ (a) Exponentials grow much faster than powers, so $abs(a_n) = 2^n/n^2 -> oo$. The terms do not go to $0$ (their limit does not exist), so the series diverges by the $n$th term test.
  \
  (b) *Absolute values.* $abs(a_n) = display(1/(3n - 1))$. Compare with $b_n = 1/n$: $lim_(n -> oo) display(n/(3n - 1)) = display(1/3)$, with $0 < 1/3 < oo$. The harmonic series diverges, so $sum abs(a_n)$ diverges by the limit comparison test.
  \
  *The series itself.* It alternates with $b_n = display(1/(3n - 1)) > 0$. The bottom $3n - 1$ increases, so $b_(n + 1) < b_n$, and $lim_(n -> oo) b_n = 0$. By the AST the series converges. It converges, but not absolutely, so it *converges conditionally*.
  \
  (c) *Absolute values.* $abs(a_n) = display((ln n)/n^2)$. Use the integral test with $f(x) = display((ln x)/x^2)$. For $x >= 2$, $f$ is positive and continuous, and
  $ f'(x) = (x - 2x ln x)/x^4 = (1 - 2 ln x)/x^3 < 0 quad "when" ln x > 1/2", that is," x > sqrt(e) approx 1.65. $
  So $f$ is decreasing for $x >= 2$. Integration by parts (Handout 9) with $u = ln x$ and $dif v = x^(-2) dif x$ gives
  $ integral_2^oo (ln x)/x^2 dif x = lim_(b -> oo) [-(ln x)/x - 1/x]_2^b = (ln 2)/2 + 1/2 = (1 + ln 2)/2, $
  because $(ln b)/b -> 0$. The integral converges, so $sum abs(a_n)$ converges by the integral test. The series *converges absolutely*.]
]

#check("13.4")[
  Decide whether the series converges absolutely, converges conditionally, or diverges. Give the reasons.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $sum_(n = 1)^oo (-1)^n/(n^3 + 2)$
    + $sum_(n = 1)^oo (-1)^(n + 1)/root(4, n)$
  ],
  [
    #set enum(start: 3)
    + $sum_(n = 1)^oo (-1)^(n + 1) n^2/(n!)$
    + $sum_(n = 2)^oo (-1)^n n/(n^2 - 2)$
  ])
]

== An AP-style question

AP free-response questions often build several series from one sequence $a_n$ and ask a different question about each. The next example shows the full reasons the exam expects.

#example("13.6", [Three series from one sequence])[
  Let $a_n = display(n/(n^2 + 4))$ for $n >= 1$.
  \
  (a) Does $sum_(n = 1)^oo a_n$ converge or diverge? Justify your answer.
  \
  (b) Show that $sum_(n = 1)^oo (-1)^(n + 1) a_n$ converges. Does it converge absolutely or conditionally?
  \
  (c) Does $sum_(n = 1)^oo (a_n)^2$ converge or diverge? Justify your answer.
  \
  (d) Let $S$ be the sum of the series in part (b). Show that $abs(S - S_4) <= 5/29$. Is $S_4$ greater than or less than $S$? Explain.

  #sol[ (a) The terms are positive, and $a_n approx n/n^2 = 1/n$ for large $n$. With $b_n = 1/n$,
  $ lim_(n -> oo) a_n/b_n = lim_(n -> oo) n^2/(n^2 + 4) = 1. $
  Since $0 < 1 < oo$ and the harmonic series $sum 1/n$ diverges, $sum a_n$ diverges by the limit comparison test.]

  #grid(columns: (1fr, 37%), column-gutter: 12pt, align: horizon, [
  #set par(justify: false)
  (b) The series alternates, with $b_n = a_n > 0$. Let $f(x) = display(x/(x^2 + 4))$. By the quotient rule,
  $ f'(x) = ((x^2 + 4) - 2x^2)/(x^2 + 4)^2 = (4 - x^2)/(x^2 + 4)^2, $
  which is negative for $x > 2$. So $b_(n + 1) < b_n$ for $n >= 2$. The first two terms go up ($a_1 = 1/5$, $a_2 = 1/4$), but the AST only needs the terms to decrease *eventually*.
  ], fig("q13_terms", width: 100%, caption: [The terms rise from $a_1$ to $a_2$, then decrease toward $0$. Dotted: $y = f(x)$.]))
  Also $lim_(n -> oo) b_n = 0$ (the degree of the bottom is larger). By the AST, the series converges. By part (a), $sum abs((-1)^(n + 1) a_n) = sum a_n$ diverges, so the series *converges conditionally*.
  \
  (c) $(a_n)^2 = display(n^2/(n^2 + 4)^2) approx display(n^2/n^4 = 1/n^2)$. With $b_n = 1/n^2$ (both positive),
  $ lim_(n -> oo) (a_n)^2/b_n = lim_(n -> oo) n^4/(n^2 + 4)^2 = 1. $
  Since $0 < 1 < oo$ and $sum 1/n^2$ is a convergent $p$-series ($p = 2$), the series converges by the limit comparison test.
  \
  (d) The terms $b_n$ decrease from $b_5$ on and go to $0$, so the alternating series error bound applies. The first unused term is $b_5 = 5/29$:
  $ abs(S - S_4) <= b_5 = 5/29. $
  Here $S_4 = 1/5 - 1/4 + 3/13 - 1/5 = -1/52$. The first unused term, $+b_5$, is positive, so the sum $S$ is to the right of $S_4$ on the number line: $S_4 < S$, and $S_4$ is an underestimate. In fact $S$ lies between $S_4 = -1/52$ and $S_5 = 231/1508 approx 0.153$.
]

#warnbox[
  - *Proving convergence with the $n$th term test.* "$a_n -> 0$, so the series converges" is always wrong. The $n$th term test only shows divergence.
  - *The ratio test on a rational or algebraic expression.* It always gives $L = 1$, which says nothing. Use a comparison with a $p$-series.
  - *Calling a series alternating because it has $sin n$ or $cos n$.* These change sign, but not at every term. Test $sum abs(a_n)$ instead. (But $cos(n pi) = (-1)^n$ does alternate.)
  - *Skipping the conditions.* The integral test needs $f$ positive, continuous, and decreasing. The comparison tests need positive terms. The AST needs $b_(n + 1) <= b_n$ and $b_n -> 0$. Write each condition down.
  - *Stopping too early with negative terms.* "$sum abs(a_n)$ diverges, so the series diverges" is wrong. Test the series itself (often with the AST); it may converge conditionally.
]

#practice(13)[
  #set enum(spacing: 0.8em)
  In Problems 1 to 9, decide whether the series converges or diverges. Name the test and show the condition or limit that makes it work. Find the sum when the series is geometric or telescoping.
  #grid(columns: (1fr, 1fr, 1fr), column-gutter: 12pt, row-gutter: 2pt,
  [
    + $sum_(n = 1)^oo (6n^2 + 1)/(2n^2 + 5)$
    + $sum_(n = 0)^oo 2^n/5^(n + 1)$
  ],
  [
    #set enum(start: 3)
    + $sum_(n = 1)^oo (1/(2n - 1) - 1/(2n + 1))$
    + $sum_(n = 1)^oo n/sqrt(n^4 + 3)$
  ],
  [
    #set enum(start: 5)
    + $sum_(n = 1)^oo sin(1/n^2)$
    + $sum_(n = 1)^oo 4^n/((2n)!)$
  ])
  #set enum(start: 7)
  + $sum_(n = 1)^oo (n!)/((n + 3)!)$. (First explain why the ratio test gives no answer.)
  + $sum_(n = 1)^oo (n/(n + 1))^n$. (Hint: divide the top and bottom of $n/(n + 1)$ by $n$.)
  + $sum_(n = 1)^oo 1/n^2 cos(1/n)$
  #set enum(start: 1)
  In Problems 10 to 12, decide whether the series converges absolutely, converges conditionally, or diverges.
  #grid(columns: (1fr, 1fr, 1fr), column-gutter: 12pt,
  [
    #set enum(start: 10)
    + $sum_(n = 1)^oo (-1)^(n + 1) n/(n^3 + 1)$
  ],
  [
    #set enum(start: 11)
    + $sum_(n = 1)^oo (-1)^n/(sqrt(n) + 1)$
  ],
  [
    #set enum(start: 12)
    + $sum_(n = 1)^oo (sin n + cos n)/n^3$
  ])
  #set enum(start: 13)
  + #block(breakable: false)[*AP style.* Which of the following series converges conditionally?
    #choices([$sum_(n = 1)^oo (-1)^n/n^(5/4)$], [$sum_(n = 1)^oo (-1)^n/n^(3/4)$], [$sum_(n = 1)^oo (-1)^n e^(1/n)$], [$sum_(n = 1)^oo (-1)^n/4^n$])]
  + #block(breakable: false)[*AP style.* Let $a_n = display(sqrt(n)/(2n + 1))$ for $n >= 1$.
    \
    (a) Does $inline(sum_(n = 1)^oo a_n)$ converge or diverge? Justify your answer.
    \
    (b) Show that $inline(sum_(n = 1)^oo (-1)^(n + 1) a_n)$ converges. Does it converge absolutely or conditionally?
    \
    (c) Does $inline(sum_(n = 1)^oo (a_n)^2)$ converge or diverge? Justify your answer.
    \
    (d) Let $S$ be the sum of the series in part (b). Show that $abs(S - S_3) <= 2/9$. Is $S_3$ greater than or less than $S$? Explain.]
]
