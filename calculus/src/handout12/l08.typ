#import "tpl.typ": *

#lesson(8, [The Interval of Convergence], [Goal: find the interval of convergence of a power series by finding the radius with the ratio test and then testing each endpoint with a test from Handout 11, and justify each step in AP style.], newpage: false)

== Why the endpoints need their own test

The *interval of convergence* of a power series is the set of all $x$-values where it converges (Lesson 6). Lesson 7 found the radius $R$ with the ratio test: the series converges for $abs(x - a) < R$ and diverges for $abs(x - a) > R$. That leaves the two *endpoints* $x = a - R$ and $x = a + R$. There the ratio test gives $L = 1$, which tells us nothing.

The endpoints really can go either way. Both series below have center $0$ and radius $1$ (the ratio test gives $L = abs(x)$ for each), but they behave differently at $x = plus.minus 1$:
#vtable(
  ([series], [at $x = 1$], [at $x = -1$], [interval]),
  ([$display(sum_(n = 1)^oo n x^n)$], [$display(sum n)$: diverges], [$display(sum (-1)^n n)$: diverges], [$(-1, 1)$]),
  ([$display(sum_(n = 1)^oo x^n/n^2)$], [$display(sum 1/n^2)$: converges], [$display(sum (-1)^n/n^2)$: converges], [$[-1, 1]$]),
)
The first one diverges at both endpoints by the $n$th term test (its terms do not go to $0$). The second one converges at both by the $p$-series test ($p = 2 > 1$) and absolute convergence. So each endpoint needs its own test.

#keybox(title: "Three steps to find the interval of convergence")[
  #set par(justify: false)
  + *Radius.* Use the ratio test to find $L$, solve $L < 1$ as $abs(x - a) < R$, and write the open interval $(a - R, a + R)$ (Lesson 7).
  + *Endpoints.* Put $x = a + R$ into the series, simplify, and test the series of numbers you get. Do the same for $x = a - R$. Use the tests of Handout 11: the $p$-series test, the alternating series test (AST), the $n$th term test, the geometric series test, a comparison test.
  + *Write the interval.* Use a square bracket [ or ] for an endpoint where the series converges, and a round bracket ( or ) for an endpoint where it diverges.
]

#example("8.1", [One endpoint in, one endpoint out])[
  Find the interval of convergence of $display(sum_(n = 1)^oo x^n/(n 4^n))$.

  #sol[ *Step 1.* The center is $0$, and
  $ abs((a_(n + 1))/(a_n)) = abs(x)^(n + 1)/abs(x)^n dot 4^n/4^(n + 1) dot n/(n + 1) = abs(x)/4 dot n/(n + 1) -> abs(x)/4. $
  $L = display(abs(x)/4) < 1$ gives $abs(x) < 4$, so $R = 4$, and the series converges on $(-4, 4)$.

  *Step 2.* At $x = 4$: the powers cancel, since $4^n/4^n = 1$:
  $ sum_(n = 1)^oo 4^n/(n 4^n) = sum_(n = 1)^oo 1/n. $
  This is the harmonic series, a $p$-series with $p = 1 <= 1$, so it *diverges*.

  At $x = -4$: $(-4)^n = (-1)^n 4^n$, so
  $ sum_(n = 1)^oo (-4)^n/(n 4^n) = sum_(n = 1)^oo (-1)^n/n. $
  This series alternates, $b_n = display(1/n)$ decreases, and $b_n -> 0$, so it *converges* by the AST.

  *Step 3.* Include $-4$ and leave out $4$: the interval of convergence is $[-4, 4)$.]
]

At $x = -4$ the series of absolute values is $sum display(1/n)$, which diverges. So the series converges *conditionally* at $x = -4$ (Lesson 11 of Handout 11). For every $x$ strictly inside $(-4, 4)$, the ratio test gave $L < 1$, so there the series converges *absolutely*. An endpoint is the only place where conditional convergence can happen.

#example("8.2", [Both endpoints in])[
  Find the interval of convergence of $display(sum_(n = 1)^oo (x - 1)^n/(n^2 3^n))$.

  #sol[ *Step 1.* The center is $1$.
  $ abs((a_(n + 1))/(a_n)) = abs(x - 1)/3 dot (n/(n + 1))^2 -> abs(x - 1)/3. $
  $L < 1$ gives $abs(x - 1) < 3$, so $R = 3$ and the open interval is $(1 - 3, 1 + 3) = (-2, 4)$.

  *Step 2.* At $x = 4$: $x - 1 = 3$, and the series is $display(sum_(n = 1)^oo 3^n/(n^2 3^n) = sum_(n = 1)^oo 1/n^2)$, a $p$-series with $p = 2 > 1$. It *converges*.

  At $x = -2$: $x - 1 = -3$, and the series is $display(sum_(n = 1)^oo (-1)^n/n^2)$. Its series of absolute values is $display(sum 1/n^2)$, which converges. So it *converges absolutely*.

  *Step 3.* Both endpoints are included: the interval of convergence is $[-2, 4]$.]
]

#check("8.1", breakable: false)[
  Find the interval of convergence. Name the test you use at each endpoint.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $display(sum_(n = 1)^oo x^n/(n^2 2^n))$
    + $display(sum_(n = 1)^oo x^n/(sqrt(n) 3^n))$
    + $display(sum_(n = 1)^oo (x - 2)^n/n^4)$
  ],
  [
    #set enum(start: 4)
    + $display(sum_(n = 1)^oo ((-1)^n x^n)/(n 7^n))$
    + $display(sum_(n = 2)^oo x^n/(ln n))$ #h(0.4em) (Hint: $ln n < n$.)
  ])
]

== Endpoints where the terms do not go to $0$

The AST is not the only tool. When the terms at an endpoint do not go to $0$, the series diverges there by the $n$th term test. And a factor $(-1)^n$ in the series can cancel with the sign of $(x - a)^n$, so the plain harmonic or $p$-series can turn up at the *left* endpoint.

#example("8.3", [A sign that cancels])[
  Find the interval of convergence of $display(sum_(n = 1)^oo ((-1)^n (x + 2)^n)/(sqrt(n) 2^n))$.

  #sol[ *Step 1.* The center is $-2$. The sign drops out of the absolute value:
  $ abs((a_(n + 1))/(a_n)) = abs(x + 2)/2 dot sqrt(n)/sqrt(n + 1) = abs(x + 2)/2 dot sqrt(n/(n + 1)) -> abs(x + 2)/2. $
  $L < 1$ gives $abs(x + 2) < 2$, so $R = 2$ and the open interval is $(-4, 0)$.

  *Step 2.* At $x = 0$: $x + 2 = 2$, and the series is $display(sum_(n = 1)^oo ((-1)^n 2^n)/(sqrt(n) 2^n) = sum_(n = 1)^oo (-1)^n/sqrt(n))$. It alternates, $b_n = display(1/sqrt(n))$ decreases, and $b_n -> 0$, so it *converges* by the AST. Its absolute values give $sum display(1/sqrt(n))$, a $p$-series with $p = display(1/2) <= 1$, which diverges. So the convergence at $x = 0$ is conditional.

  At $x = -4$: $x + 2 = -2$. Since $(-1)^n (-1)^n = (-1)^(2n) = 1$,
  $ (-1)^n (-2)^n = (-1)^n (-1)^n 2^n = 2^n. $
  So the series is
  $ sum_(n = 1)^oo 2^n/(sqrt(n) 2^n) = sum_(n = 1)^oo 1/sqrt(n), $
  a $p$-series with $p = display(1/2) <= 1$. It *diverges*.

  *Step 3.* The interval of convergence is $(-4, 0]$.]
]

#example("8.4", [Neither endpoint in])[
  Find the interval of convergence of $display(sum_(n = 1)^oo (n (x - 5)^n)/6^n)$.

  #sol[ *Step 1.* The center is $5$.
  $ abs((a_(n + 1))/(a_n)) = (n + 1)/n dot abs(x - 5)/6 -> abs(x - 5)/6. $
  $L < 1$ gives $abs(x - 5) < 6$, so $R = 6$ and the open interval is $(-1, 11)$.

  *Step 2.* At $x = 11$: $x - 5 = 6$, and the series is $display(sum_(n = 1)^oo (n 6^n)/6^n = sum_(n = 1)^oo n = 1 + 2 + 3 + dots.c)$. The terms grow without bound, so they do not go to $0$, and the series *diverges* by the $n$th term test.

  At $x = -1$: $x - 5 = -6$, and the series is $display(sum_(n = 1)^oo (-1)^n n = -1 + 2 - 3 + dots.c)$. The sizes $n$ do not go to $0$, so $lim_(n -> oo) (-1)^n n$ does not exist, and the series *diverges* by the $n$th term test. (The AST does not apply, because $b_n = n$ does not go to $0$.)

  *Step 3.* Neither endpoint is included: the interval of convergence is $(-1, 11)$.]
]

#grid(columns: (1fr, 48%), column-gutter: 14pt, align: horizon, [
#set par(justify: false)
*The four possible shapes.* A power series with $0 < R < oo$ has one of four intervals:
$ (a - R, a + R), quad [a - R, a + R), $
$ (a - R, a + R], quad [a - R, a + R]. $
The figure shows one of each, from Examples 8.1 to 8.4. A filled dot marks an endpoint where the series converges, and an open dot one where it diverges. If $R = oo$, the interval is $(-oo, oo)$, with no endpoints to test. If $R = 0$, the series converges only at the single point $x = a$.
], fig("t08_shapes", width: 100%, caption: [The intervals of Examples 8.1 to 8.4. The center is marked with a small tick.]))

#check("8.2")[
  Find the interval of convergence. Name the test you use at each endpoint.
  #grid(columns: (1fr, 1fr, 1fr), column-gutter: 12pt, row-gutter: 2pt,
  [
    + $display(sum_(n = 1)^oo n^2 x^n)$
  ],
  [
    #set enum(start: 2)
    + $display(sum_(n = 0)^oo ((n + 1) (x + 3)^n)/4^n)$
  ],
  [
    #set enum(start: 3)
    + $display(sum_(n = 1)^oo (x + 4)^n/(root(3, n) thin 5^n))$
  ])
  #set enum(start: 4)
  + A power series centered at $x = 2$ has radius of convergence $5$. It converges at $x = -3$ and diverges at $x = 7$. Write its interval of convergence.
]

== Absolute or conditional, even powers, and AP wording

At an endpoint, a full answer often says *how* the series converges. Test the series of absolute values first. If it converges, the series converges absolutely there. If it diverges but the series itself converges (usually by the AST), the convergence is conditional.

When a series has only even powers, both endpoints can give the *same* series of numbers, because $(-c)^(2n) = c^(2n)$.

#example("8.5", [Only even powers])[
  Find the interval of convergence of $display(sum_(n = 1)^oo ((-1)^n x^(2n))/(n 3^n))$. At which $x$-values does it converge conditionally?

  #sol[ *Step 1.* The power goes up by $2$ each time:
  $ abs((a_(n + 1))/(a_n)) = x^2/3 dot n/(n + 1) -> x^2/3. $
  $L < 1$ gives $x^2 < 3$, that is, $abs(x) < sqrt(3)$. So $R = sqrt(3)$ and the open interval is $\(-sqrt(3), sqrt(3)\)$.

  *Step 2.* At $x = sqrt(3)$ and at $x = -sqrt(3)$ the power is the same: $x^(2n) = (x^2)^n = 3^n$. So both endpoints give
  $ sum_(n = 1)^oo ((-1)^n 3^n)/(n 3^n) = sum_(n = 1)^oo (-1)^n/n. $
  This series alternates, $b_n = display(1/n)$ decreases, and $b_n -> 0$, so it converges by the AST. Its series of absolute values is the harmonic series, which diverges. So it converges conditionally.

  *Step 3.* The interval of convergence is $\[-sqrt(3), sqrt(3)\]$. The series converges conditionally at $x = plus.minus sqrt(3)$ and absolutely for $-sqrt(3) < x < sqrt(3)$.]
]

#example("8.6", [An AP-style question])[
  Let $f(x) = display(sum_(n = 1)^oo (x - 4)^n/((n + 1) 3^n))$.
  \
  (a) Find the interval of convergence. Justify your answer.
  \
  (b) Does the series converge at $x = 7$? At $x = 1$? At $x = 7.5$? If it converges, does it converge absolutely or conditionally?

  #sol[ (a) The ratio of consecutive terms is
  $ abs((a_(n + 1))/(a_n)) = abs(x - 4)/3 dot (n + 1)/(n + 2) -> abs(x - 4)/3. $
  The series converges when $display(abs(x - 4)/3) < 1$, that is, $1 < x < 7$. The radius is $3$.

  At $x = 7$ the series is $display(sum_(n = 1)^oo 1/(n + 1)) = display(1/2 + 1/3 + 1/4 + dots.c)$. This is the harmonic series without its first term, so it diverges. (Or: limit comparison with $display(1/n)$ gives $display(n/(n + 1)) -> 1$, and $sum display(1/n)$ diverges.)

  At $x = 1$ the series is $display(sum_(n = 1)^oo (-1)^n/(n + 1))$. It alternates, $b_n = display(1/(n + 1))$ decreases, and $b_n -> 0$, so it converges by the AST.

  The interval of convergence is $[1, 7)$.

  (b) At $x = 7$: no, it diverges (part (a)). At $x = 1$: yes. The series of absolute values is $sum display(1/(n + 1))$, which diverges, so the convergence is conditional. At $x = 7.5$: $abs(7.5 - 4) = 3.5 > 3$, so $L = display(3.5/3) > 1$ and the series diverges by the ratio test.]
]

#tipbox(title: "What to write on the AP exam")[
  #set par(justify: false)
  For each endpoint, write the series of numbers you get, name the test, and say why its conditions hold. A model answer for Example 8.1 at $x = -4$: "At $x = -4$ the series is $display(sum (-1)^n/n)$. It is alternating, the terms $display(1/n)$ decrease, and $display(lim_(n -> oo) 1/n = 0)$, so it converges by the alternating series test." Never write only "converges" or only "diverges": a bare verdict earns no credit.
]

#check("8.3")[
  + Find the interval of convergence of $display(sum_(n = 0)^oo x^(2n)/((n + 1) 6^n))$.
  + Find the interval of convergence of $display(sum_(n = 1)^oo ((-1)^n (x - 6)^n)/(n^(3/2) 2^n))$. At which endpoints does it converge absolutely?
  + The series $display(sum_(n = 1)^oo (x + 1)^n/(n 3^n))$ has center $-1$ and radius $3$. Does it converge at $x = 2$? At $x = -4$? At $x = 3$? Give a reason for each.
  + Find the interval of convergence of $display(sum_(n = 1)^oo (2x + 5)^n/n^2)$.
  + A student writes: "At $x = -4$ the ratio test gives $L = 1$, so the series of Example 8.3 diverges at $x = -4$." The conclusion is right. What is wrong with the reason? Give a correct reason.
]

#warnbox[
  - *Skipping the endpoints.* The radius gives only the open interval. An interval of convergence is not complete until both endpoints are tested.
  - *Using the ratio test at an endpoint.* There $L = 1$, which is no answer. Plug the endpoint in and use another test.
  - *Sign errors at the left endpoint.* $(-c)^n = (-1)^n c^n$. With a factor $(-1)^n$ already in the series, $(-1)^n (-1)^n = 1$, and the series has no signs left.
  - *Saying "diverges by the AST".* When $b_n$ does not go to $0$, the reason for divergence is the $n$th term test.
  - *Mixing up the brackets.* A square bracket means the endpoint is *included* (the series converges there). A round bracket means it is left out.
]

#practice(8)[
  Find the interval of convergence of each series. Name the test you use at each endpoint.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $display(sum_(n = 1)^oo x^n/(n^2 5^n))$
    + $display(sum_(n = 1)^oo (x - 3)^n/sqrt(n))$
    + $display(sum_(n = 0)^oo (n + 4) (x + 1)^n)$
    + $display(sum_(n = 1)^oo ((-1)^(n + 1) (x - 2)^n)/(n 10^n))$
  ],
  [
    #set enum(start: 5)
    + $display(sum_(n = 1)^oo (x + 5)^n/(n (n + 1)))$
    + (a) $display(sum_(n = 0)^oo x^n/((n + 2)!))$ #h(0.5em) (b) $display(sum_(n = 0)^oo (n + 1)! thin (x - 2)^n)$
    + $display(sum_(n = 1)^oo (3x)^n/n)$
    + $display(sum_(n = 1)^oo x^(2n)/(n^2 9^n))$
  ])
  #set enum(start: 9)
  + $display(sum_(n = 1)^oo ((-1)^n (2x - 3)^n)/(n 5^n))$
  + $display(sum_(n = 2)^oo x^n/(n (ln n)^2))$ #h(0.5em) (Hint: the integral test, Lesson 6 of Handout 11.)
  + $display(sum_(n = 1)^oo (n x^n)/(n^2 + 4))$. At $x = -1$, from which $n$ on do the sizes $b_n$ decrease?
  + #block(breakable: false)[*AP style.* What is the interval of convergence of $display(sum_(n = 1)^oo (x - 2)^n/(n 3^n))$?
    #choices([$(-1, 5)$], [$[-1, 5)$], [$(-1, 5]$], [$[-1, 5]$])]
  + #block(breakable: false)[*AP style.* Which of the following series converges at $x = -2$ and diverges at $x = 2$?
    #choices2([$display(sum_(n = 1)^oo x^n/(n 2^n))$], [$display(sum_(n = 1)^oo x^n/(n^2 2^n))$], [$display(sum_(n = 1)^oo ((-1)^n x^n)/(n 2^n))$], [$display(sum_(n = 0)^oo x^n/2^n)$])]
  + *AP style.* Let $p > 0$ be a constant, and consider $display(sum_(n = 1)^oo (x - 1)^n/(n^p 2^n))$. (a) Find the radius of convergence. (b) For $p = display(1/2)$, find the interval of convergence. Justify your answer. (c) For which values of $p$ is the interval of convergence $[-1, 3]$?
]
