#import "tpl.typ": *

#lesson(11, [Absolute and Conditional Convergence], [Goal: tell whether a series with negative terms converges absolutely, converges conditionally, or diverges, by testing the series of absolute values first and the series itself second.], newpage: false)

== Two kinds of convergence

Most of our tests (the integral test, the $p$-series test, the comparison tests) work only for series of *positive* terms. Many series have some negative terms. Here is a simple way to bring them back to the positive case: take the *absolute value* of every term. The series $sum_(n = 1)^oo abs(a_n)$ is called the *series of absolute values*. Its terms are never negative, so all the positive-term tests can be used on it.

For example, the series of absolute values of
$ sum_(n = 1)^oo (-1)^(n + 1)/n^2 = 1 - 1/4 + 1/9 - 1/16 + dots.c quad "is" quad sum_(n = 1)^oo 1/n^2 = 1 + 1/4 + 1/9 + 1/16 + dots.c $
The sign $(-1)^(n + 1)$ disappears, because $abs((-1)^(n + 1)) = 1$.

#defbox(title: "Absolute and conditional convergence")[
  #set par(justify: false)
  - The series $sum a_n$ *converges absolutely* if the series of absolute values $sum abs(a_n)$ converges.
  - The series $sum a_n$ *converges conditionally* if $sum a_n$ converges but $sum abs(a_n)$ diverges.
  In words: an absolutely convergent series would still converge with every sign made positive. A conditionally convergent series converges only because its signs let positive and negative terms cancel.
]

#example("11.1", [One of each kind])[
  (a) Show that $display(sum_(n = 1)^oo (-1)^n/n^2)$ converges absolutely.
  \
  (b) Show that the alternating harmonic series $display(sum_(n = 1)^oo (-1)^(n + 1)/n)$ converges conditionally.

  #sol[ (a) The series of absolute values is $display(sum_(n = 1)^oo 1/n^2)$, a $p$-series with $p = 2 > 1$. It converges, so the series converges absolutely.
  \
  (b) The series of absolute values is $display(sum_(n = 1)^oo 1/n)$, the harmonic series. It diverges (Lesson 7), so the series does *not* converge absolutely. But in Lesson 9 the alternating series test (AST) showed that the series itself converges (its sum is $ln 2$). It converges, but not absolutely, so it converges conditionally.]
]

#grid(columns: (1fr, 44%), column-gutter: 14pt, align: horizon, [
#set par(justify: false)
The figure shows what happens in Example 11.1(b). The two series have the *same sizes* of terms: $1, display(1/2), display(1/3), dots$ With all signs positive, the partial sums grow without bound. With the signs switching, each step partly cancels the one before, and the partial sums settle down at $ln 2 approx 0.693$.
], fig("q11_twosums", width: 100%, caption: [Partial sums of $sum 1/n$ (red) and of $sum display((-1)^(n + 1)/n)$ (blue, joined to guide the eye). Both start at $S_1 = 1$.]))

#check("11.1")[
  + Show that $display(sum_(n = 1)^oo (-1)^(n + 1)/n^(5/2))$ converges absolutely.
  + Show that $display(sum_(n = 1)^oo (-1)^n/5^n)$ converges absolutely.
  + Show that $display(sum_(n = 1)^oo (-1)^(n + 1)/root(3, n))$ converges conditionally. Name the test you use for each step.
  + Can a series whose terms are all positive converge conditionally? Explain.
]

== Absolute convergence implies convergence

#keybox(title: "Absolute convergence implies convergence")[
  #set par(justify: false)
  If $sum abs(a_n)$ converges, then $sum a_n$ converges too.
]

Here is the reason in words. The series of absolute values adds every term as if it were positive, and even that total is a finite number. Putting minus signs back can only make some of the terms cancel. It cannot make the sum grow without bound.

#tipbox(title: "Going further: a proof")[
  #set par(justify: false)
  For every $n$, the number $a_n + abs(a_n)$ is either $0$ (when $a_n < 0$) or $2 abs(a_n)$ (when $a_n >= 0$). So $0 <= a_n + abs(a_n) <= 2 abs(a_n)$. Since $sum 2 abs(a_n)$ converges, $sum (a_n + abs(a_n))$ converges by the direct comparison test. Then $sum a_n = sum (a_n + abs(a_n)) - sum abs(a_n)$ is the difference of two convergent series, so it converges (Lesson 3).
]

The converse is false: a series can converge while its series of absolute values diverges. The alternating harmonic series of Example 11.1(b) is the standard example.

This theorem is very useful for series whose signs do *not* simply switch every term. The alternating series test cannot be used on them, but the series of absolute values can still be tested.

#example("11.2", [Signs with no pattern])[
  (a) Decide whether $display(sum_(n = 1)^oo (sin n)/n^2)$ converges. #h(0.5em) (b) Decide whether $display(sum_(n = 1)^oo (cos n)/2^n)$ converges.

  #sol[ (a) The signs of $sin n$ follow no simple pattern: $sin 1, sin 2, sin 3$ are positive, $sin 4, sin 5, sin 6$ are negative, $sin 7$ is positive again. So the series is not alternating, and the AST does not apply. Look at the absolute values instead. Since $abs(sin n) <= 1$,
  $ 0 <= abs((sin n)/n^2) <= 1/n^2. $
  The series $sum 1/n^2$ converges ($p$-series, $p = 2 > 1$), so $sum abs((sin n)/n^2)$ converges by the direct comparison test. The series converges absolutely, so it converges.
  \
  (b) Since $abs(cos n) <= 1$, we have $display(0 <= abs((cos n)/2^n) <= 1/2^n)$. The series $sum 1/2^n$ is geometric with $r = display(1/2)$, and $abs(r) < 1$, so it converges. By the direct comparison test $sum abs((cos n)/2^n)$ converges. The series converges absolutely, so it converges.]
]

*The ratio test gives absolute convergence.* The ratio test (Lesson 10) uses the absolute values $abs(display(a_(n + 1)/a_n))$, so it really tests $sum abs(a_n)$. When $L < 1$, the series converges *absolutely*. When $L > 1$, the terms do not go to $0$, so the series diverges.

#example("11.3", [The ratio test with signs])[
  Show that each series converges absolutely.
  \
  (a) $display(sum_(n = 1)^oo (-1)^n 2^n/n!)$ #h(2em) (b) $display(sum_(n = 1)^oo (-1)^n n^3/3^n)$

  #sol[ (a) The sign has absolute value $1$, so it drops out of the ratio:
  $ abs(a_(n + 1)/a_n) = 2^(n + 1)/(n + 1)! dot n!/2^n = 2/(n + 1) -> 0. $
  $L = 0 < 1$, so the series converges absolutely by the ratio test.
  \
  (b) Group the powers of $n$ and the powers of $3$:
  $ abs(a_(n + 1)/a_n) = (n + 1)^3/3^(n + 1) dot 3^n/n^3 = 1/3 ((n + 1)/n)^3 -> 1/3 dot 1 = 1/3. $
  $L = display(1/3) < 1$, so the series converges absolutely by the ratio test.]
]

#check("11.2")[
  + Show that $display(sum_(n = 1)^oo (cos n)/n^3)$ converges. Explain why the AST is not the right tool.
  + Use the ratio test to show that $display(sum_(n = 1)^oo (-1)^n n/4^n)$ converges absolutely.
  + Use the ratio test to decide whether $display(sum_(n = 1)^oo (-1)^(n + 1) n!/3^n)$ converges or diverges.
  + True or false? Give a reason or an example. #h(0.4em) (a) If $sum abs(a_n)$ converges, then $sum a_n$ converges. #h(0.4em) (b) If $sum a_n$ converges, then $sum abs(a_n)$ converges.
]

== Classifying a series: absolutely, conditionally, or diverges

Every series does exactly one of three things: it converges absolutely, it converges conditionally, or it diverges. The plan below decides which.

#keybox(title: "Three steps to classify a series")[
  #set par(justify: false)
  + *The $n$th term test.* If $lim_(n -> oo) a_n != 0$ (or the limit does not exist), the series diverges. Stop.
  + *Test the series of absolute values* $sum abs(a_n)$ with a positive-term test: geometric, $p$-series, comparison, ratio, or integral. If it converges, the series *converges absolutely*. Stop.
  + *If $sum abs(a_n)$ diverges, test $sum a_n$ itself*, usually with the AST. If it converges, the series *converges conditionally*. If not, it diverges.
]

Step 3 is needed because a divergent $sum abs(a_n)$ does not mean that $sum a_n$ diverges. It only means that the series cannot converge *absolutely*.

#example("11.4", [The family $sum display((-1)^n/n^p)$])[
  (a) Classify $display(sum_(n = 1)^oo (-1)^n/sqrt(n))$. #h(1em) (b) Classify $display(sum_(n = 1)^oo (-1)^n/n^p)$ for every value of $p$.

  #sol[ (a) Step 2: $sum abs(a_n) = sum display(1/sqrt(n)) = sum display(1/n^(1/2))$ is a $p$-series with $p = display(1/2) <= 1$, so it diverges. The series is not absolutely convergent. Step 3: $b_n = display(1/sqrt(n))$ is positive, decreasing, and $b_n -> 0$, so the series converges by the AST (as in Lesson 9). It converges conditionally.
  \
  (b) The series of absolute values is the $p$-series $sum 1/n^p$.
  - If $p > 1$, it converges, so the series converges absolutely.
  - If $0 < p <= 1$, it diverges. But $b_n = display(1/n^p)$ is decreasing with limit $0$, so the AST gives convergence: conditional.
  - If $p <= 0$, then $abs(a_n) = n^(-p) >= 1$, so $a_n$ does not go to $0$. The series diverges by the $n$th term test.]
]

#vtable(
  ([$p$], [$p > 1$], [$0 < p <= 1$], [$p <= 0$]),
  ([$sum display((-1)^n/n^p)$], [converges absolutely], [converges conditionally], [diverges]),
)

#example("11.5", [A rational expression with signs])[
  Classify $display(sum_(n = 1)^oo (-1)^n n/(n^2 + 1))$.

  #sol[ In Lesson 9 the AST showed that this series converges. Now we ask *how* it converges.
  \
  Step 1: $display(n/(n^2 + 1)) -> 0$, so the $n$th term test says nothing.
  \
  Step 2: $abs(a_n) = display(n/(n^2 + 1))$. For large $n$ this behaves like $display(n/n^2 = 1/n)$, so use the limit comparison test with $display(1/n)$. Dividing by $display(1/n)$ is the same as multiplying by $n$:
  $ lim_(n -> oo) n/(n^2 + 1) dot n = lim_(n -> oo) n^2/(n^2 + 1) = 1. $
  Since $0 < 1 < oo$ and the harmonic series diverges, $sum abs(a_n)$ diverges. The series is not absolutely convergent.
  \
  Step 3: the series alternates, $display(n/(n^2 + 1))$ is decreasing for $x >= 1$ (its derivative is $display((1 - x^2)/(x^2 + 1)^2) <= 0$), and its limit is $0$. By the AST the series converges. So it *converges conditionally*.]
]

#example("11.6", [Two more decisions])[
  Classify (a) $display(sum_(n = 2)^oo (-1)^n/(n ln n))$ #h(1em) (b) $display(sum_(n = 1)^oo (-1)^n n/(n + 1))$.

  #sol[ (a) Step 2: $sum display(1/(n ln n))$ diverges by the integral test (Lesson 6): $f(x) = display(1/(x ln x))$ is positive, continuous and decreasing for $x >= 2$, and
  $ integral_2^oo 1/(x ln x) dif x = lim_(b -> oo) [ln(ln x)]_2^b = oo. $
  Step 3: $b_n = display(1/(n ln n))$ is positive, decreasing (the bottom $n ln n$ grows), and $b_n -> 0$. By the AST the series converges. It converges conditionally.
  \
  (b) Step 1: $abs(a_n) = display(n/(n + 1)) -> 1$. The terms are close to $1$ for large even $n$ and close to $-1$ for large odd $n$, so $lim a_n$ does not exist. The series diverges by the $n$th term test (as in Lesson 5). Steps 2 and 3 are not needed.]
]

#check("11.3")[
  Classify each series as absolutely convergent, conditionally convergent, or divergent. Name the tests you use.
  + $display(sum_(n = 1)^oo (-1)^(n + 1)/(n^2 + 7))$
  + $display(sum_(n = 1)^oo (-1)^n (n + 2)/(3n - 1))$
  + $display(sum_(n = 1)^oo (-1)^(n + 1) n^3/n!)$
  + $display(sum_(n = 1)^oo (-1)^n/(3n + 2))$
  + $display(sum_(n = 1)^oo (-1)^n n^2/(n^3 + 1))$
]

#tipbox(title: "Going further: changing the order")[
  #set par(justify: false)
  The terms of an absolutely convergent series can be added in any order and the sum stays the same. A conditionally convergent series is fragile: if you reorder its terms, you can make it add up to any number you like, or even diverge.
]

#warnbox[
  - *"The AST worked, so it converges absolutely."* The AST shows only that $sum a_n$ converges. For absolute convergence you must test $sum abs(a_n)$.
  - *"$sum abs(a_n)$ diverges, so $sum a_n$ diverges."* No. Then go to Step 3 and test $sum a_n$ itself. The alternating harmonic series has a divergent series of absolute values, but it converges.
  - *Thinking "conditionally" means "maybe".* A conditionally convergent series *does* converge. The word only says that the convergence depends on the signs.
  - *Using the AST when the signs do not switch every term.* For $sum display((sin n)/n^2)$ the signs follow no pattern. Use the series of absolute values instead.
  - *Skipping Step 1.* If the terms do not go to $0$, the series diverges, and there is nothing more to test.
]

#practice(11)[
  + Show that $display(sum_(n = 1)^oo (-1)^(n + 1)/n^6)$ converges absolutely.
  + Show that $display(sum_(n = 1)^oo (-1)^n 4/7^n)$ converges absolutely.
  + Show that $display(sum_(n = 1)^oo (-1)^n/(5n))$ converges conditionally.
  + Decide whether $display(sum_(n = 1)^oo (-1)^(n + 1) (2n)/(n + 3))$ converges or diverges.
  + Show that $display(sum_(n = 1)^oo (sin n + cos n)/n^2)$ converges absolutely.
  + Classify $display(sum_(n = 1)^oo (-1)^n/sqrt(n + 3))$ as absolutely convergent, conditionally convergent, or divergent.
  + Classify $display(sum_(n = 1)^oo (-1)^n n^2/2^n)$.
  + Classify $display(sum_(n = 1)^oo (-1)^(n + 1) (arctan n)/n^2)$.
  + Classify $display(sum_(n = 1)^oo (-1)^(n + 1) n!/(2n)!)$.
  + Classify $display(sum_(n = 1)^oo (-1)^n (n + 1)/n^2)$.
  + Classify $display(sum_(n = 2)^oo (-1)^n/(sqrt(n) ln n))$. (Hint: $ln n < sqrt(n)$ for every $n >= 1$.)
  + For which values of $p$ does $display(sum_(n = 1)^oo (-1)^(n + 1)/n^(2p))$ converge absolutely? Conditionally? For which values does it diverge?
  + #block(breakable: false)[*AP style.* Which of the following series converges conditionally?
    #choices2([$display(sum_(n = 1)^oo (-1)^n n/(n + 4))$], [$display(sum_(n = 1)^oo (-1)^n/n^(5/4))$], [$display(sum_(n = 1)^oo (-1)^n/(n + 4))$], [$display(sum_(n = 1)^oo (-1)^n/4^n)$])]
  + *AP style.* Determine whether $display(sum_(n = 1)^oo (-1)^(n + 1) (n + 3)/(n^2 + n))$ converges absolutely, converges conditionally, or diverges. Justify your answer.
]
