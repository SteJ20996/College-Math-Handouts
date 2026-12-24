#import "tpl.typ": *

#lesson(7, [The Harmonic Series and $p$-Series], [Goal: show in a second way that the harmonic series diverges, use the $p$-series test to decide at a glance whether $sum 1/n^p$ converges, and rewrite a series so that its power $p$ can be read off.], newpage: false)

== The harmonic series

The series
$ sum_(n = 1)^oo 1/n = 1 + 1/2 + 1/3 + 1/4 + 1/5 + dots.c $
is called the *harmonic series*. The name comes from music. A string that vibrates in $2$, $3$, $4$, ... equal parts makes notes called *harmonics*, and their wavelengths are $display(1/2)$, $display(1/3)$, $display(1/4)$, ... of the whole string.

In Lesson 5 we saw that its terms go to $0$, so the $n$th term test tells us nothing. In Lesson 6 the integral test showed that the series *diverges*. Because this fact is so important, here is a second proof that uses only adding.

*The grouping proof.* Keep the first two terms, then put the other terms in groups of $2$, $4$, $8$, $16$, ... terms:
$ 1 + 1/2 + (1/3 + 1/4) + (1/5 + 1/6 + 1/7 + 1/8) + (1/9 + dots.c + 1/16) + dots.c $
In each group, every term is at least as big as the last term of the group. So
$ 1/3 + 1/4 > 1/4 + 1/4 = 1/2, quad quad 1/5 + 1/6 + 1/7 + 1/8 > 4 dot 1/8 = 1/2, quad quad 1/9 + dots.c + 1/16 > 8 dot 1/16 = 1/2. $
Every group adds up to more than $display(1/2)$, and there are endlessly many groups. Adding $display(1/2)$ again and again with no end gives no finite total, so the partial sums grow without bound.

#fig("q07_groups", width: 60%, caption: [Bar $n$ has height $display(1/n)$. In each colored group, every bar is at least as tall as the dashed level.])

#example("7.1", [Grouping the terms])[
  Let $S_n$ be the $n$th partial sum of the harmonic series. Show that $S_4 >= 2$, $S_8 >= display(5/2)$, and $S_16 >= 3$. Then find a rule for $S_(2^k)$ and use it to explain why the harmonic series diverges.

  #sol[ $S_4 = 1 + display(1/2) + (display(1/3 + 1/4)) > 1 + display(1/2 + 1/2) = 2$. Each new group adds more than $display(1/2)$:
  $ S_8 > 2 + 1/2 = 5/2, quad quad S_16 > 5/2 + 1/2 = 3. $
  (The true values are $S_4 = display(25/12) approx 2.083$, $S_8 approx 2.718$, and $S_16 approx 3.381$.)

  $S_2 = 1 + display(1/2)$ has one half. $S_4$ adds one group, $S_8$ two groups, and $S_(2^k)$ adds $k - 1$ groups. So it has at least $k$ halves in all:
  $ S_(2^k) >= 1 + k/2. $
  As $k -> oo$, the right side goes to $oo$. So the partial sums $S_n$ have no upper bound, $lim_(n -> oo) S_n = oo$, and the harmonic series diverges.]
]

*It grows very slowly.* The partial sums do go to infinity, but at a snail's pace. They stay close to $ln n + 0.577$ (the number $0.577 dots$ is called Euler's constant).
#vtable(([$n$], [$10$], [$100$], [$1000$], [$10^6$]), ([$S_n$], [$2.929$], [$5.187$], [$7.485$], [$14.393$]), ([$ln n + 0.577$], [$2.880$], [$5.182$], [$7.485$], [$14.393$]))
Adding a million terms gives a total of only about $14.4$. To pass $20$ you need more than $272$ million terms. A calculator that adds terms one by one would suggest that the series levels off. It does not: a calculator can never decide whether an infinite series converges.

#check("7.1")[
  + Write the first six terms of the harmonic series and find $S_6$ as a fraction.
  + Use the grouping rule $S_(2^k) >= 1 + display(k/2)$ to show that $S_32 >= display(7/2)$.
  + Explain why the series $display(1/2 + 1/4 + 1/6 + 1/8 + dots.c) = sum_(n = 1)^oo display(1/(2n))$ diverges. (Hint: Lesson 3.)
  + Use the grouping rule to find a number of terms $N$ for which $S_N >= 11$.
  + #calc Find $S_20$ of the harmonic series to three decimal places, and compare it with $ln 20 + 0.577$.
]

== The $p$-series test

The harmonic series has the form $display(1/n^p)$ with $p = 1$. Changing the power gives a whole family of series.

#defbox(title: [$p$-series])[
  #set par(justify: false)
  A *$p$-series* is a series of the form
  $ sum_(n = 1)^oo 1/n^p = 1 + 1/2^p + 1/3^p + 1/4^p + dots.c, $
  where $p$ is a constant. The index $n$ is in the *base*, and the power $p$ stays the same. For $p = 1$ it is the harmonic series.
]

#keybox(title: [The $p$-series test])[
  #set par(justify: false)
  The $p$-series $display(sum_(n = 1)^oo 1/n^p)$ *converges* if $p > 1$ and *diverges* if $p <= 1$.
]

#vtable(([$p$], [$-1$], [$0$], [$display(1/3)$], [$1$], [$2$], [$3$]), ([series], [$sum n$], [$sum 1$], [$sum display(1/root(3, n))$], [$sum display(1/n)$], [$sum display(1/n^2)$], [$sum display(1/n^3)$]), ([verdict], [diverges], [diverges], [diverges], [diverges], [converges], [converges]))

#grid(columns: (1fr, 38%), column-gutter: 14pt, align: horizon, [
#set par(justify: false)
*Why it is true.* Take $p > 0$ first. The function $f(x) = display(1/x^p) = x^(-p)$ is positive and continuous on $[1, oo)$, and $f'(x) = -p x^(-p - 1) = -display(p/x^(p + 1)) < 0$, so $f$ is decreasing. By the integral test (Lesson 6), the series behaves like $display(integral_1^oo 1/x^p dif x)$. By the $p$-integral (Lesson 5 of Handout 9), that integral converges when $p > 1$ and diverges when $p <= 1$. If $p = 0$, every term is $1$; if $p < 0$, the terms $n^(-p)$ grow without bound. In both cases the terms do not go to $0$, so the series diverges by the $n$th term test (Lesson 5). The figure shows the partial sums for $p = 1$ and $p = 2$.
], fig("q07_psums", width: 100%, caption: [Partial sums $S_n$ for $p = 1$ and $p = 2$. Dotted: $ln n + 0.577$.]))

*The sum is not the integral.* The test tells us *whether* a $p$-series converges, not what it adds up to. For $p = 2$ the integral is $display(integral_1^oo 1/x^2 dif x) = 1$, but it can be shown that
$ sum_(n = 1)^oo 1/n^2 = 1 + 1/4 + 1/9 + dots.c = pi^2/6 approx 1.645. $
For most other $p > 1$ there is no simple formula for the sum.

*Rewrite first.* Before you use the test, write each term as $display(1/n^p)$ with the exponent rules: $sqrt(n) = n^(1/2)$, $root(3, n^2) = n^(2/3)$, $n dot n^(1/2) = n^(3/2)$, and $n^(-a) = display(1/n^a)$.

#example("7.2", [Reading off $p$ after rewriting])[
  Decide whether each series converges or diverges.
  #align(center)[(a) $display(sum_(n = 1)^oo 1/sqrt(n))$ #h(2.2em) (b) $display(sum_(n = 1)^oo 1/(n sqrt(n)))$ #h(2.2em) (c) $display(sum_(n = 1)^oo 1/root(3, n^2))$]

  #sol[ (a) $sqrt(n) = n^(1/2)$, so this is a $p$-series with $p = display(1/2)$. Since $p = display(1/2) <= 1$, the series diverges by the $p$-series test. (Its terms go to $0$, but that is not enough.)

  (b) $n sqrt(n) = n^1 dot n^(1/2) = n^(3/2)$, so $p = display(3/2)$. Since $p = display(3/2) > 1$, the series converges by the $p$-series test.

  (c) $root(3, n^2) = n^(2/3)$, so $p = display(2/3)$. Since $p = display(2/3) <= 1$, the series diverges by the $p$-series test.]
]

#example("7.3", [More rewriting])[
  Decide whether each series converges or diverges.
  #align(center)[(a) $display(sum_(n = 1)^oo n^2/n^5)$ #h(2.2em) (b) $display(sum_(n = 1)^oo n^(-pi))$ #h(2.2em) (c) $display(sum_(n = 1)^oo 1/n^(101/100))$ #h(2.2em) (d) $display(sum_(n = 1)^oo n/sqrt(n))$]

  #sol[ (a) $display(n^2/n^5 = 1/n^3)$, so $p = 3 > 1$: the series converges by the $p$-series test.

  (b) $n^(-pi) = display(1/n^pi)$ and $p = pi approx 3.14 > 1$: the series converges by the $p$-series test. The power does not have to be a whole number.

  (c) $p = display(101/100) > 1$, so the series converges by the $p$-series test, even though $p$ is only a little bigger than $1$. (It can be shown that the sum is about $100.6$. The partial sums climb very slowly, but they do level off.)

  (d) $display(n/sqrt(n)) = n^(1 - 1/2) = n^(1/2) = display(1/n^(-1/2))$, so $p = -display(1/2) <= 1$ and the series diverges by the $p$-series test. The $n$th term test also works: $sqrt(n) -> oo$, not $0$.]
]

#check("7.2")[
  Decide whether each series converges or diverges. Give the value of $p$ and name the test.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $display(sum_(n = 1)^oo 1/n^5)$
    + $display(sum_(n = 1)^oo 1/root(4, n))$
    + $display(sum_(n = 1)^oo 1/(n^2 sqrt(n)))$
  ],
  [
    #set enum(start: 4)
    + $display(sum_(n = 1)^oo root(3, n)/n^2)$
    + $display(sum_(n = 1)^oo 1/n^(ln 2))$
  ])
  6. For which values of the constant $p$ does $display(sum_(n = 1)^oo 1/n^(2p - 1))$ converge?
]

== Multiples, shifts, sums, and differences

Many series are a $p$-series in disguise. Three facts from Lesson 3 help.

- *Constant multiples.* If $c != 0$, then $sum c a_n$ and $sum a_n$ both converge or both diverge.
- *Shifts.* Adding, removing, or changing finitely many terms does not change whether a series converges. A new starting index does not either.
- *Sums and differences.* If $sum a_n$ and $sum b_n$ both converge, so do $sum (a_n + b_n)$ and $sum (a_n - b_n)$. If one converges and the other diverges, then the sum and the difference both *diverge*.

#example("7.4", [A constant multiple and two shifts])[
  Decide whether each series converges or diverges. Find the sum when you can.
  #align(center)[(a) $display(sum_(n = 1)^oo 5/n^2)$ #h(2.2em) (b) $display(sum_(n = 1)^oo 1/(n + 3))$ #h(2.2em) (c) $display(sum_(n = 2)^oo 1/(n - 1)^2)$]

  #sol[ (a) $display(sum 5/n^2 = 5 sum 1/n^2)$, five times a $p$-series with $p = 2 > 1$. So it converges, and its sum is $5 dot display(pi^2/6 = (5 pi^2)/6) approx 8.225$.

  (b) Write out the terms:
  $ sum_(n = 1)^oo 1/(n + 3) = 1/4 + 1/5 + 1/6 + dots.c $
  This is the harmonic series with its first three terms, $1 + display(1/2 + 1/3)$, removed. Removing finitely many terms does not change divergence, so the series diverges. (Do not call it a $p$-series: $display(1/(n + 3))$ is not $display(1/n^p)$. Writing out the terms shows what it really is.)

  (c) Write out the terms:
  $ sum_(n = 2)^oo 1/(n - 1)^2 = 1/1^2 + 1/2^2 + 1/3^2 + dots.c = sum_(k = 1)^oo 1/k^2. $
  It is the $p$-series with $p = 2 > 1$, only with a new name for the index. So it converges, and its sum is $display(pi^2/6)$.]
]

#example("7.5", [Sums and differences])[
  Decide whether each series converges or diverges.
  #align(center)[(a) $display(sum_(n = 1)^oo (1/n^2 + 1/3^n))$ #h(2.2em) (b) $display(sum_(n = 1)^oo (1/n - 1/n^2))$ #h(2.2em) (c) $display(sum_(n = 1)^oo (n + sqrt(n))/n^3)$]

  #sol[ (a) $sum display(1/n^2)$ converges ($p$-series, $p = 2 > 1$). $sum display(1/3^n)$ converges (geometric series with $r = display(1/3)$, and $abs(r) < 1$; Lesson 4). Both converge, so their sum converges. The geometric part has first term $display(1/3)$ and ratio $display(1/3)$, so it adds up to $display((1/3)/(1 - 1/3)) = display(1/2)$. The whole sum is $display(pi^2/6 + 1/2) approx 2.145$.

  (b) $sum display(1/n)$ diverges (harmonic series) and $sum display(1/n^2)$ converges. A divergent series minus a convergent series diverges. So the series diverges. (If it converged, then $sum display(1/n) = sum (display(1/n - 1/n^2)) + sum display(1/n^2)$ would be a sum of two convergent series and would converge, which is false.)

  (c) Split the fraction: $display((n + sqrt(n))/n^3 = n/n^3 + n^(1/2)/n^3 = 1/n^2 + 1/n^(5/2))$. Both are $p$-series with $p > 1$ ($p = 2$ and $p = display(5/2)$). So the series converges.]
]

#check("7.3")[
  Decide whether each series converges or diverges. Give a reason.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $display(sum_(n = 1)^oo 7/n^3)$
    + $display(sum_(n = 1)^oo 2/(n + 5))$
    + $display(sum_(n = 1)^oo (1/n^3 + 2/5^n))$
  ],
  [
    #set enum(start: 4)
    + $display(sum_(n = 1)^oo (1/sqrt(n) - 1/n^2))$
    + $display(sum_(n = 0)^oo 1/(n + 1)^2)$. If it converges, find its sum.
  ])
]

#warnbox[
  - *"The terms go to $0$, so the series converges."* The harmonic series has terms that go to $0$, and it diverges. Terms that go to $0$ are needed, but they are not enough.
  - *Mixing up $p$-series and geometric series.* In $display(1/n^2)$ the index $n$ is in the base: a $p$-series with $p = 2$. In $display(1/2^n)$ the index $n$ is in the exponent: a geometric series with $r = display(1/2)$ (Lesson 4).
  - *The boundary case.* The test says $p > 1$, not $p >= 1$. At $p = 1$ (the harmonic series) the series diverges.
  - *Rewriting errors.* $n sqrt(n) = n^(3/2)$, not $n^(1/2)$, and $root(3, n^2) = n^(2/3)$, not $n^(3/2)$. Write each power as $n^("something")$ before you read off $p$.
  - *Using the integral as the sum.* $display(integral_1^oo 1/x^2 dif x) = 1$, but $sum display(1/n^2) = display(pi^2/6) != 1$. Also, two divergent series can add up to a convergent one: $sum display(1/n)$ and $sum (-display(1/n))$ both diverge, but their sum is $sum 0 = 0$. Only "convergent plus divergent" always diverges.
]

#practice(7)[
  + Decide whether $display(sum_(n = 1)^oo 1/n^6)$ converges or diverges. Name the test.
  + Decide whether $display(sum_(n = 1)^oo 1/root(4, n^3))$ converges or diverges. Give the value of $p$.
  + Decide whether $display(sum_(n = 1)^oo 3/(n^2 root(3, n)))$ converges or diverges.
  + Decide whether $display(sum_(n = 1)^oo root(5, n^2)/n^2)$ converges or diverges.
  + Decide whether $display(sum_(n = 1)^oo 1/n^(pi/4))$ converges or diverges.
  + Decide whether $display(sum_(n = 0)^oo 1/(n + 2)^3)$ converges or diverges. (Write out the first few terms.)
  + Use $display(sum_(n = 1)^oo 1/n^2 = pi^2/6)$ to find (a) $display(sum_(n = 2)^oo 1/n^2)$ and (b) $display(sum_(n = 1)^oo 3/n^2)$.
  + Decide whether $display(sum_(n = 1)^oo (2/n^3 + (3/4)^n))$ converges or diverges.
  + Decide whether $display(sum_(n = 1)^oo (1/n^2 + 1/root(3, n)))$ converges or diverges.
  + Decide whether $display(sum_(n = 1)^oo (n^2 + 1)/n^4)$ converges or diverges. (Split the fraction first.)
  + For which values of the constant $p$ does $display(sum_(n = 1)^oo n^p/n^3)$ converge?
  + #calc Find $S_50$ of $display(sum_(n = 1)^oo 1/n^2)$ to three decimal places. How far is it from the sum $display(pi^2/6)$?
  + #block(breakable: false)[*AP style.* Which of the following series converges?
    #choices([$display(sum_(n = 1)^oo 1/n^(4/5))$], [$display(sum_(n = 1)^oo 3/(n + 2))$], [$display(sum_(n = 1)^oo n/root(3, n^7))$], [$display(sum_(n = 1)^oo (1/n + 1/n^3))$])]
  + #block(breakable: false)[*AP style.* Let $p$ be a constant. For which values of $p$ do *both* series $display(sum_(n = 1)^oo 1/n^(2p))$ and $display(sum_(n = 1)^oo 1/n^(p + 1))$ converge?
    #choices([$p > 0$], [$p > display(1/2)$], [$p > 1$], [$p > 2$])]
]
