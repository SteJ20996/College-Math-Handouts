#import "tpl.typ": *

#lesson(5, [The $n$th Term Test for Divergence], [Goal: use the limit of the terms to show that a series diverges, and know when this test gives no answer at all.], newpage: false)

== Terms that do not shrink

Lessons 3 and 4 found the sums of some series exactly. Most series do not have a nice formula for $S_n$, so from now on we ask an easier question first: does the series converge at all? The tools that answer it are called *convergence tests*. This lesson gives the simplest one.

Look at the series
$ sum_(n = 1)^oo n/(2n + 1) = 1/3 + 2/5 + 3/7 + 4/9 + dots.c $
Its terms get closer and closer to $display(1/2)$ (divide top and bottom by $n$). So after the first few terms, we keep adding numbers that are almost $display(1/2)$. Each new term pushes the total up by almost $display(1/2)$, and the partial sums grow without bound.

#vtable(
  ([$n$], [$1$], [$2$], [$3$], [$4$], [$5$], [$10$]),
  ([$a_n$], [$0.333$], [$0.400$], [$0.429$], [$0.444$], [$0.455$], [$0.476$]),
  ([$S_n$], [$0.333$], [$0.733$], [$1.162$], [$1.606$], [$2.061$], [$4.410$]),
)

#fig("q05_panels", width: 84%, caption: [Left: the terms of $display(n/(2n + 1))$ level off at $display(1/2)$. Right: the partial sums keep climbing, by almost $display(1/2)$ each step.])

== The $n$th term test

The same thing happens whenever the terms do not go to $0$. Here is the reason. Suppose a series converges to a number $S$, so $S_n -> S$. The $n$th term is the difference of two partial sums (Lesson 3):
$ a_n = S_n - S_(n - 1). $
As $n -> oo$, both $S_n$ and $S_(n - 1)$ go to $S$, so $a_n -> S - S = 0$. In words: *if a series converges, its terms must go to $0$.* Turn this around: if the terms do *not* go to $0$, the series cannot converge.

#keybox(title: [The $n$th term test for divergence])[
  #set par(justify: false)
  If $lim_(n -> oo) a_n != 0$, or if this limit does not exist, then the series $sum_(n = 1)^oo a_n$ *diverges*.

  The name comes from $a_n$, the *$n$th term* of the series. The test can only show that a series *diverges*. It can never show that a series converges.
]

To use the test, find $lim_(n -> oo) a_n$ with the limit tools of Lesson 2 and the Toolkit. On the AP exam, write the limit, say that it is not $0$, and name the test.

#example("5.1", [The AP wording])[
  Show that each series diverges. #h(1em) (a) $sum_(n = 1)^oo n/(2n + 1)$ #h(1.5em) (b) $sum_(n = 1)^oo (n^2 + 1)/(3n^2 - n)$

  #sol[ (a) Top and bottom have the same degree, so the limit is the ratio of the leading coefficients (Toolkit):
  $ lim_(n -> oo) n/(2n + 1) = 1/2. $
  *Since $lim_(n -> oo) a_n = display(1/2) != 0$, the series diverges by the $n$th term test.*

  (b) Again the degrees are equal (both $2$), so
  $ lim_(n -> oo) (n^2 + 1)/(3n^2 - n) = 1/3. $
  Since $lim_(n -> oo) a_n = display(1/3) != 0$, the series diverges by the $n$th term test.]
]

Some limits only need you to put the limit inside a continuous function, as in Handout 1. If $1/n -> 0$, then $cos(1/n) -> cos 0$.

#example("5.2", [Limits inside a function])[
  Show that each series diverges. #h(1em) (a) $sum_(n = 1)^oo cos(1/n)$ #h(1.5em) (b) $sum_(n = 1)^oo arctan n$

  #sol[ (a) As $n -> oo$, $display(1/n) -> 0$, and cosine is continuous, so
  $ lim_(n -> oo) cos(1/n) = cos 0 = 1. $
  Since the limit is $1 != 0$, the series diverges by the $n$th term test.

  (b) As $x -> oo$, the graph of $y = arctan x$ rises to its horizontal asymptote $y = display(pi/2)$ (Handout 3). So $lim_(n -> oo) arctan n = display(pi/2) != 0$, and the series diverges by the $n$th term test.]
]

#check("5.1", breakable: false)[
  Show that each series diverges. Give the limit and name the test.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $sum_(n = 1)^oo (3n - 1)/(4n + 5)$
    + $sum_(n = 1)^oo (5 - n^2)/(2n^2 + 1)$
  ],
  [
    #set enum(start: 3)
    + $sum_(n = 1)^oo sqrt(4n^2 + 1)/(n + 3)$
    + $sum_(n = 1)^oo e^(1/n)$
  ])
]

== Harder limits

When the limit is not easy to see, use the tools of Lesson 2: L'Hôpital's rule (after switching from $n$ to $x$), known limits, and the order of growth.

#example("5.3", [Limits that need a tool])[
  Show that each series diverges.
  #h(1em) (a) $sum_(n = 1)^oo n sin(1/n)$ #h(1.5em) (b) $sum_(n = 1)^oo (1 + 1/n)^n$ #h(1.5em) (c) $sum_(n = 1)^oo e^n/n^5$

  #sol[ (a) As $n -> oo$, $n -> oo$ and $sin(1/n) -> 0$, so the product has the form $oo dot 0$. Switch to $x$ and write it as a fraction:
  $ lim_(x -> oo) x sin(1/x) = lim_(x -> oo) (sin(1/x))/(1/x). $
  Now put $t = 1/x$. As $x -> oo$, $t -> 0^+$, and the fraction becomes $display((sin t)/t)$. It has the form $display(0/0)$, so use L'Hôpital's rule:
  $ lim_(t -> 0^+) (sin t)/t = lim_(t -> 0^+) (cos t)/1 = cos 0 = 1. $
  So $lim_(n -> oo) a_n = 1 != 0$, and the series diverges by the $n$th term test.

  (b) Lesson 2 showed that $(1 + display(1/n))^n -> e$. Since $lim_(n -> oo) a_n = e != 0$, the series diverges by the $n$th term test.

  (c) An exponential $b^n$ with $b > 1$ grows faster than any power of $n$ (Lesson 2), so $display(e^n/n^5) -> oo$. The limit is not $0$ (it is not even a number), so the series diverges by the $n$th term test.]
]

The test also works when the terms have no limit at all. "The limit does not exist" is just as good as "the limit is not $0$".

#example("5.4", [Terms that bounce])[
  Show that $sum_(n = 1)^oo (-1)^n n/(n + 1)$ diverges.

  #sol[ The sizes $display(n/(n + 1))$ go to $1$, and the signs switch. So the terms come close to $-1$ for odd $n$ and close to $1$ for even $n$:
  $ -1/2, quad 2/3, quad -3/4, quad 4/5, quad -5/6, quad dots.c $
  The terms do not approach one number, so $lim_(n -> oo) (-1)^n n/(n + 1)$ does not exist (Lesson 2). In particular the terms do not go to $0$. The series diverges by the $n$th term test.]
]

#check("5.2")[
  Show that each series diverges. Give the limit (or explain why it does not exist) and name the test. In 4, find the limit of $ln a_n$ first.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $sum_(n = 1)^oo sin((n pi)/2)$
    + $sum_(n = 2)^oo n/(ln n)$
  ],
  [
    #set enum(start: 3)
    + $sum_(n = 1)^oo (ln n)/(ln(n + 1))$
    + $sum_(n = 3)^oo (1 - 2/n)^n$
  ])
]

== When the limit is $0$, the test says nothing

The $n$th term test has one direction only. If the terms go to $0$, the series *may* converge and it *may* diverge. The test is then *inconclusive*: it gives no answer, and we must use another test.

Two series from this handout show why. Both have terms that go to $0$:
- $sum_(n = 1)^oo 1/2^n = 1/2 + 1/4 + 1/8 + dots.c$ converges to $1$ (Lesson 3).
- $sum_(n = 1)^oo 1/n = 1 + 1/2 + 1/3 + dots.c$ diverges (Lesson 6 proves it). So does $sum_(n = 1)^oo 1/sqrt(n)$ (Lesson 7).

So "the terms go to $0$" is *needed* for convergence, but it is *not enough*. The terms of $sum 1/n$ shrink, but too slowly.

#grid(columns: (1fr, 37%), column-gutter: 14pt, align: horizon, [
#set par(justify: false)
#keybox(title: "What the test can conclude")[
  #set par(justify: false)
  - $lim_(n -> oo) a_n != 0$ or does not exist: the series *diverges*.
  - $lim_(n -> oo) a_n = 0$: *no conclusion*. Try another test.
  - Never write "converges by the $n$th term test".
]
], fig("q05_flow", width: 100%, caption: [Use the $n$th term test first. It can only say "diverges".]))

#example("5.5", [Inconclusive])[
  What does the $n$th term test say about each series? #h(1em) (a) $sum_(n = 1)^oo (ln n)/n$ #h(1.5em) (b) $sum_(n = 1)^oo n^2/e^n$

  #sol[ (a) Lesson 2 found $lim_(n -> oo) display((ln n)/n) = 0$ (by L'Hôpital's rule, $lim_(x -> oo) display((ln x)/x) = lim_(x -> oo) display(1/x) = 0$). The limit is $0$, so *the $n$th term test is inconclusive*. It does not say that the series converges. (In fact this series diverges; Lesson 8 proves it.)

  (b) Powers lose to exponentials, so $display(n^2/e^n) -> 0$ (or use L'Hôpital twice). The limit is $0$, so the $n$th term test is inconclusive again. (This series converges; you will show it with the integral test in Check 6.3.)

  The two series behave in opposite ways, and the $n$th term test cannot tell them apart.]
]

#check("5.3")[
  For each series, find $lim_(n -> oo) a_n$. Then write "diverges by the $n$th term test" or "the $n$th term test is inconclusive".
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $sum_(n = 1)^oo 4/(n + 1)$
    + $sum_(n = 1)^oo 3^n/(3^n + 2^n)$
    + $sum_(n = 1)^oo arctan(1/n)$
  ],
  [
    #set enum(start: 4)
    + $sum_(n = 1)^oo ln((2n + 1)/n)$
    + $sum_(n = 1)^oo n (1 - cos(1/n))$
  ])
]

#check("5.4")[
  + True or false: if $lim_(n -> oo) a_n = 0$, then $sum_(n = 1)^oo a_n$ converges. Explain.
  + True or false: if $sum_(n = 1)^oo a_n$ converges, then $lim_(n -> oo) a_n = 0$. Explain.
  + A student writes: "$lim_(n -> oo) display(1/n^4) = 0$, so $sum_(n = 1)^oo display(1/n^4)$ converges by the $n$th term test." What is wrong?
]

#warnbox[
  - *Using the test to show convergence.* A limit of $0$ proves nothing. "Converges by the $n$th term test" is always wrong.
  - *Mixing up the two sequences.* The test looks at the terms $a_n$, not the partial sums $S_n$. If $S_n -> 5$, the series converges; that says $a_n -> 0$, not $a_n -> 5$.
  - *Taking the limit of the wrong thing.* For $sum (n^2 + 1)/(3n^2 - n)$, the limit of the terms is $display(1/3)$. It is not the sum of the series, and it is not $0$.
  - *Using L'Hôpital's rule on $n$.* Switch to $x$ first: $a_n = f(n)$, find $lim_(x -> oo) f(x)$, then use it for $a_n$ (Lesson 2).
  - *Forgetting "does not exist".* If the terms bounce near two values, the limit does not exist. That is not $0$, so the series diverges.
]

#practice(5)[
  + Show that $sum_(n = 1)^oo (7n + 2)/(2n - 1)$ diverges.
  + Show that $sum_(n = 1)^oo (n^3 - 2n)/(5n^3 + 4)$ diverges.
  + What does the $n$th term test say about $sum_(n = 1)^oo (n + 4)/(n^2 + 1)$?
  + Show that $sum_(n = 1)^oo sqrt(n)/(sqrt(n) + 2)$ diverges.
  + Show that $sum_(n = 1)^oo (-1)^(n + 1) (3n)/(n + 5)$ diverges.
  + Show that $sum_(n = 1)^oo 2^n/n^10$ diverges.
  + Show that $sum_(n = 1)^oo (n^2 + 2^n)/(3 + 2^n)$ diverges.
  + What does the $n$th term test say about $sum_(n = 1)^oo ln((n^2 + 1)/n^2)$?
  + Show that $sum_(n = 1)^oo n^(1/n)$ diverges. (Hint: $ln(n^(1/n)) = display((ln n)/n)$.)
  + The partial sums of a series are $S_n = display((2n + 1)/(n + 4))$. Does the series converge? What is $lim_(n -> oo) a_n$? Explain without finding a formula for $a_n$.
  + Give an example of a series whose terms go to $0$ but which diverges, and an example of a series whose terms go to $0$ and which converges. Name the lesson that decides each one.
  + #block(breakable: false)[*AP style.* Which of the following series diverges by the $n$th term test?
    #choices2([$sum_(n = 1)^oo 2/(n^2 + 3)$], [$sum_(n = 1)^oo n/(10n + 1)$], [$sum_(n = 1)^oo (ln n)/n^3$], [$sum_(n = 1)^oo 1/3^n$])]
  + #block(breakable: false)[*AP style.* The series $sum_(n = 1)^oo a_n$ converges, its sum is $5$, and $S_n$ is its $n$th partial sum. Which of the following must be true? #h(0.5em) I. $lim_(n -> oo) a_n = 0$ #h(0.8em) II. $lim_(n -> oo) S_n = 5$ #h(0.8em) III. $lim_(n -> oo) a_n = 5$
    #choices([I only], [II only], [I and II only], [I, II, and III])]
]
