#import "tpl.typ": *

#lesson(9, [The Alternating Series Test], [Goal: recognize an alternating series, check the three conditions of the alternating series test, and use the test (or the $n$th term test) to decide whether the series converges.], newpage: false)

== Alternating series

The tests of Lessons 6 to 8 work only for series whose terms are all positive. Many important series have signs that switch: plus, minus, plus, minus, and so on. Such a series is called *alternating*.

#defbox(title: "Alternating series")[
  #set par(justify: false)
  A series is *alternating* if its terms switch sign every term. It can be written as
  $ sum_(n = 1)^oo (-1)^(n + 1) b_n = b_1 - b_2 + b_3 - b_4 + dots.c quad "or" quad sum_(n = 1)^oo (-1)^n b_n = -b_1 + b_2 - b_3 + dots.c $
  where every $b_n > 0$. The number $b_n$ is the *size* of the $n$th term, without its sign.
]

The factor $(-1)^(n + 1)$ makes the first term positive, and $(-1)^n$ makes the first term negative. To find $b_n$, drop the factor $(-1)^n$ or $(-1)^(n + 1)$. Watch for signs in disguise: $cos(n pi) = (-1)^n$ (Lesson 1), so a series with $cos(n pi)$ is alternating too. But not every series with some negative terms is alternating. The sign has to switch *every* term.

#example("9.1", [Is it alternating? What is $b_n$?])[
  (a) Write the first four terms of $display(sum_(n = 1)^oo (-1)^(n + 1) n/(n + 3))$ and give $b_n$.

  (b) Write $2 - display(3/2) + display(4/3) - display(5/4) + dots.c$ in sigma notation.

  (c) Is $display(sum_(n = 1)^oo (sin n)/n)$ an alternating series?

  #sol[ (a) Put $n = 1, 2, 3, 4$: the terms are $display(1/4)$, $-display(2/5)$, $display(3/6)$, $-display(4/7)$. The signs switch every term, and $b_n = display(n/(n + 3))$.

  (b) The tops are $2, 3, 4, 5, dots$, so the top is $n + 1$. The bottoms are $1, 2, 3, 4, dots$, so the bottom is $n$. The first term is positive, so use $(-1)^(n + 1)$:
  $ 2 - 3/2 + 4/3 - 5/4 + dots.c = sum_(n = 1)^oo (-1)^(n + 1) (n + 1)/n. $
  (c) In radians, $sin 1 approx 0.84$, $sin 2 approx 0.91$, $sin 3 approx 0.14$ and $sin 4 approx -0.76$. The first three terms are all positive, so the signs do not switch every term. The series is *not* alternating. (Lesson 11 shows how to handle series like this one.)]
]

#check("9.1")[
  + Write the first four terms of $display(sum_(n = 1)^oo (-1)^n/(n + 2))$ and give $b_n$.
  + Write $display(1/2 - 1/4 + 1/6 - 1/8 + dots.c)$ in sigma notation, and give $b_n$.
  + Is $display(sum_(n = 1)^oo (-1)^(2n + 1)/sqrt(n))$ alternating? Explain.
  + Is $display(sum_(n = 1)^oo 1/n sin((n pi)/2))$ alternating? Write its first four terms.
  + Write $display(sum_(n = 1)^oo (n cos(n pi))/(n^2 + 5))$ with the factor $(-1)^n$, and give $b_n$.
]

== The alternating series test

The best known alternating series is the *alternating harmonic series*
$ sum_(n = 1)^oo (-1)^(n + 1)/n = 1 - 1/2 + 1/3 - 1/4 + 1/5 - dots.c $
It has the same sizes $b_n = display(1/n)$ as the harmonic series of Lesson 7, which diverges. Does changing every other sign make a difference? Look at the partial sums.

#example("9.2", [The alternating harmonic series])[
  #grid(columns: (1fr, 46%), column-gutter: 12pt, align: horizon, [
  #set par(justify: false)
  Find the partial sums $S_1$ to $S_6$ of the alternating harmonic series and describe how they move.

  #sol[ Add one term at a time:
  $S_1 = 1$, #h(0.3em) $S_2 = 1 - display(1/2) = display(1/2)$, #h(0.3em) $S_3 = display(1/2 + 1/3) = display(5/6)$, #h(0.3em) $S_4 = display(5/6 - 1/4) = display(7/12)$, #h(0.3em) $S_5 = display(7/12 + 1/5) = display(47/60)$, #h(0.3em) $S_6 = display(47/60 - 1/6) = display(37/60)$.]
  ], fig("q09_zigzag", width: 100%, caption: [Partial sums of $1 - display(1/2) + display(1/3) - dots.c$, joined to guide the eye. They zigzag and close in on $ln 2$.]))
  The partial sums go down, up, down, up. Each step is one term, and each term is smaller than the one before, so each step goes back *less* than the step before it. The odd partial sums $S_1, S_3, S_5, dots$ come down, the even partial sums $S_2, S_4, S_6, dots$ go up, and the gap between them shrinks to $0$. The partial sums close in on one number $S$, so the series converges. It can be shown that its sum is $ln 2 approx 0.693$.
]

The same reasoning works for every alternating series whose sizes $b_n$ get smaller and go to $0$.

#keybox(title: "The alternating series test (AST)")[
  #set par(justify: false)
  Suppose the series $display(sum (-1)^(n + 1) b_n)$ (or $display(sum (-1)^n b_n)$) satisfies all three conditions:
  + it is alternating, with every $b_n > 0$;
  + the sizes decrease: $b_(n + 1) <= b_n$ for every $n$ (it is enough that this holds for all $n >= k$, for some number $k$);
  + $lim_(n -> oo) b_n = 0$.
  Then the series *converges*.
]

*Why it works, in words.* Starting from $S_1 = b_1$, the partial sums step down by $b_2$, up by $b_3$, down by $b_4$, and so on. Because $b_(n + 1) <= b_n$, each step goes back less than the step before, so the partial sums never pass the place they were two steps earlier. They zigzag in a shrinking band. Because $b_n -> 0$, the width of the band goes to $0$, and the partial sums are squeezed onto one number $S$. The picture also shows a useful fact: *the sum $S$ lies between any two consecutive partial sums.* For example, $display(7/12) < ln 2 < display(47/60)$. Lesson 12 turns this into an error bound.

#example("9.3", [Writing the test out in full])[
  Does $display(sum_(n = 1)^oo (-1)^(n + 1)/sqrt(n))$ converge or diverge?

  #sol[ Here $b_n = display(1/sqrt(n)) > 0$, and the factor $(-1)^(n + 1)$ makes the signs switch every term.
  - *Decreasing:* $sqrt(n + 1) > sqrt(n)$, so $b_(n + 1) = display(1/sqrt(n + 1)) < display(1/sqrt(n)) = b_n$.
  - *Limit:* $lim_(n -> oo) display(1/sqrt(n)) = 0$.
  The series is alternating, $b_n$ decreases, and $b_n -> 0$, so the series *converges by the alternating series test*.

  Notice that $display(sum 1/sqrt(n))$, the same series without the signs, diverges (a $p$-series with $p = display(1/2) <= 1$, Lesson 7). The signs are what make this series converge.]
]

#check("9.2", breakable: false)[
  Decide whether each series converges or diverges. Check all three conditions of the AST.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $display(sum_(n = 0)^oo (-1)^n/(2n + 1))$
    + $display(sum_(n = 1)^oo (-1)^(n + 1)/root(3, n))$
  ],
  [
    #set enum(start: 3)
    + $display(sum_(n = 1)^oo (-1)^n/(n^2 + 3))$
    + $display(sum_(n = 1)^oo (-1)^(n + 1) sin(1/n))$
  ])
]

== Checking that the terms decrease

The second condition takes the most work. There are two ways to check it.

- *Compare directly.* Show $b_(n + 1) <= b_n$ with algebra. This is easy when $n$ appears in only one place, as in $display(1/sqrt(n))$ in Example 9.3: a bigger bottom gives a smaller fraction.
- *Use a derivative.* Write $b_n = f(n)$ and show $f'(x) < 0$ for $x >= k$ (Handout 5 and the Toolkit). Then $b_k > b_(k + 1) > b_(k + 2) > dots.c$. Remember that you cannot differentiate with respect to $n$, which only takes whole number values. Switch to $x$ first.

The sizes only need to decrease *eventually*, that is, for all $n$ from some point on. A few larger terms at the start change the sum, but not whether the series converges (Lesson 3).

#example("9.4", [Decreasing by the derivative])[
  Does $display(sum_(n = 1)^oo (-1)^n n/(n^2 + 1))$ converge or diverge?

  #sol[ The series is alternating with $b_n = display(n/(n^2 + 1)) > 0$. Here $n$ is in the top and the bottom, so it is not clear which way $b_n$ moves. Let $f(x) = display(x/(x^2 + 1))$. By the quotient rule,
  $ f'(x) = ((x^2 + 1) dot 1 - x dot 2x)/(x^2 + 1)^2 = (1 - x^2)/(x^2 + 1)^2. $
  For $x > 1$, the top $1 - x^2$ is negative and the bottom is positive, so $f'(x) < 0$ and $f$ is decreasing on $[1, oo)$. So $b_1 > b_2 > b_3 > dots.c$ $(display(1/2 > 2/5 > 3/10 > dots.c))$.

  *Limit:* the top has degree $1$ and the bottom degree $2$, so $lim_(n -> oo) display(n/(n^2 + 1)) = 0$ (degree rule, Toolkit).

  All three conditions hold, so the series converges by the AST.]
]

#example("9.5", [Decreasing only from $n = 3$ on])[
  #grid(columns: (1fr, 40%), column-gutter: 12pt, align: horizon, [
  #set par(justify: false)
  Does $display(sum_(n = 2)^oo (-1)^n (ln n)/n)$ converge or diverge?

  #sol[ Here $b_n = display((ln n)/n) > 0$ for $n >= 2$, since $ln n > 0$ there. Let $f(x) = display((ln x)/x)$. By the quotient rule,
  $ f'(x) = (x dot display(1/x) - ln x)/x^2 = (1 - ln x)/x^2. $]
  ], fig("q09_lnn", width: 100%, caption: [The sizes $b_n = display((ln n)/n)$ go up from $n = 2$ to $n = 3$, then go down.]))
  $f'(x) < 0$ when $ln x > 1$, that is, when $x > e approx 2.718$. So $b_n$ decreases for $n >= 3$. (It does not decrease at the very start: $b_2 approx 0.347 < b_3 approx 0.366$. That is fine, because "eventually decreasing" is enough.)

  *Limit:* by L'Hôpital's rule (differentiate the top and the bottom),
  $ lim_(x -> oo) (ln x)/x = lim_(x -> oo) (1/x)/1 = lim_(x -> oo) 1/x = 0, $
  so $b_n -> 0$.

  The series is alternating, $b_n$ is decreasing for $n >= 3$, and $b_n -> 0$, so the series converges by the AST.
]

#check("9.3")[
  Decide whether each series converges or diverges. Show how you know that the sizes decrease.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $display(sum_(n = 1)^oo (-1)^(n + 1)/(sqrt(n) + 2))$ #h(0.5em) (compare directly)
  ],
  [
    #set enum(start: 2)
    + $display(sum_(n = 1)^oo (-1)^n sqrt(n)/(n + 1))$ #h(0.5em) (use a derivative)
  ])
  #set enum(start: 3)
  + $display(sum_(n = 1)^oo (-1)^n n^2/2^n)$. Find $b_1$ to $b_4$ first. From which $n$ on do the sizes decrease?
  + $display(sum_(n = 1)^oo (-1)^(n + 1) (ln n)/sqrt(n))$. From which $n$ on do the sizes decrease?
]

== When the sizes do not go to $0$

If $lim_(n -> oo) b_n$ is not $0$, the AST does not apply. Then the terms $(-1)^n b_n$ do not go to $0$ either. If $b_n -> L$ with $L > 0$, the terms bounce between numbers near $L$ and $-L$. If $b_n -> oo$, they grow. So the series *diverges by the $n$th term test* (Lesson 5).

#example("9.6", [Three series to sort])[
  #block(breakable: false)[Decide whether each series converges or diverges.

  (a) $display(sum_(n = 1)^oo (-1)^n n/(2n + 1))$ #h(2em) (b) $display(sum_(n = 1)^oo (cos(n pi))/n)$ #h(2em) (c) $display(sum_(n = 2)^oo (-1)^n/(ln n))$]

  #sol[ (a) The sizes are $b_n = display(n/(2n + 1))$, and $lim_(n -> oo) display(n/(2n + 1)) = display(1/2)$ (equal degrees, Toolkit). For large $n$ the terms are close to $display(1/2)$ when $n$ is even and close to $-display(1/2)$ when $n$ is odd, so $lim_(n -> oo) (-1)^n display(n/(2n + 1))$ does not exist. Since the terms do not go to $0$, the series *diverges by the $n$th term test*.

  (b) $cos(n pi) = (-1)^n$, so the series is $display(sum_(n = 1)^oo (-1)^n/n) = -1 + display(1/2) - display(1/3) + dots.c$. It is alternating with $b_n = display(1/n)$, which decreases and goes to $0$. It converges by the AST. (It is the alternating harmonic series with every sign flipped, so its sum is $-ln 2$.)

  (c) $b_n = display(1/(ln n)) > 0$ for $n >= 2$. Since $ln x$ is increasing, $ln(n + 1) > ln n$, so $b_(n + 1) < b_n$. Also $ln n -> oo$, so $b_n -> 0$. The series converges by the AST, even though $b_n$ goes to $0$ very slowly.]
]

#block(breakable: false, warnbox(title: "The AST never proves divergence")[
  #set par(justify: false)
  The alternating series test can only say "converges". When one of its conditions fails, the AST gives no answer at all. To show that a series diverges, use another test, usually the $n$th term test. Never write "diverges by the alternating series test".
])

#tipbox(title: "What to write on the AP exam")[
  #set par(justify: false)
  Name the test and all three conditions. A model answer: "The series $display(sum (-1)^n n/(n^2 + 1))$ is alternating. The terms $b_n = display(n/(n^2 + 1))$ are decreasing for $n >= 1$ because $f'(x) = display((1 - x^2)/(x^2 + 1)^2) < 0$ for $x > 1$, and $lim_(n -> oo) b_n = 0$. Therefore the series converges by the alternating series test."
]

#tipbox(title: "Going further: why condition 2 matters")[
  #set par(justify: false)
  The sizes must decrease. Look at $1 - 1 + display(1/2 - 1/4 + 1/3 - 1/9 + 1/4 - 1/16) + dots.c$, where the sizes go $1, 1, display(1/2), display(1/4), display(1/3), display(1/9), dots$ (alternately $display(1/k)$ and $display(1/k^2)$). The signs alternate and the sizes go to $0$, but they do not decrease. Grouping the terms in pairs gives $display(sum (1/k - 1/k^2))$, which diverges (harmonic minus a convergent $p$-series, Lesson 7). So without condition 2 an alternating series can diverge.
]

#check("9.4")[
  Decide whether each series converges or diverges. Name the test you use.
  + $display(sum_(n = 1)^oo (-1)^n (3n)/(n + 4))$
  + $display(sum_(n = 1)^oo (-1)^(n + 1) e^(1/n))$
  + $display(sum_(n = 1)^oo (-1)^n/(n - ln n))$ #h(1fr) (Hint: $display(dif/(dif x)) (x - ln x) = 1 - display(1/x)$.)
  + A student writes: "For $display(sum (-1)^n (2n)/(n + 1))$, the sizes go to $2$, not $0$, so the series diverges by the alternating series test." What is wrong with this answer? Write a correct answer.
]

#warnbox[
  - *Forgetting a condition.* All three conditions are needed. Write each one: alternating, decreasing, limit $0$.
  - *Using the AST to show divergence.* If $b_n$ does not go to $0$, the reason for divergence is the $n$th term test.
  - *Taking the limit of the wrong thing.* Condition 3 is about the size $b_n$, without the sign. The limit of $(-1)^n b_n$ itself often does not exist.
  - *Calling a series alternating too early.* $(-1)^(2n) = 1$ for every $n$, so a factor $(-1)^(2n)$ makes no signs switch. Write out a few terms if you are not sure.
  - *Differentiating with respect to $n$.* To check "decreasing" with a derivative, write $f(x)$ and work with $x$.
]

#practice(9)[
  + Find $S_1$ to $S_4$ for $display(sum_(n = 1)^oo (-1)^(n + 1)/(n + 1))$. Do they zigzag? Does the series converge?
  Decide whether each series converges or diverges. Give a reason.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    #set enum(start: 2)
    + $display(sum_(n = 1)^oo (-1)^n/(4n + 1))$
    + $display(sum_(n = 1)^oo (-1)^(n + 1)/n^(3/4))$
    + $display(sum_(n = 1)^oo (-1)^n n^2/(n^2 + 1))$
  ],
  [
    #set enum(start: 5)
    + $display(sum_(n = 1)^oo (-1)^n arctan(1/n))$
    + $display(sum_(n = 1)^oo (-1)^(n + 1) ln(1 + 1/n))$
    + $display(sum_(n = 1)^oo (-1)^(n + 1) n/(ln(n + 1)))$
  ])
  #set enum(start: 8)
  + $display(sum_(n = 1)^oo (-1)^n n^2/(n^3 + 1))$: converges or diverges? From which $n$ on do the sizes decrease?
  + $display(sum_(n = 1)^oo (-1)^n cos(n pi)/n)$: is it alternating? Converges or diverges?
  + $display(sum_(n = 1)^oo (-1)^n (sqrt(n + 1) - sqrt(n)))$: converges or diverges? (Hint: multiply $sqrt(n + 1) - sqrt(n)$ by $display((sqrt(n + 1) + sqrt(n))/(sqrt(n + 1) + sqrt(n)))$.)
  + $display(sum_(n = 1)^oo (-1)^(n + 1) (ln n)^2/n)$: converges or diverges? From which $n$ on do the sizes decrease?
  + #block(breakable: false)[*AP style.* Which of the following series converge?
    #align(center)[I. $display(sum_(n = 1)^oo (-1)^n 3/(n + 2))$ #h(2.5em) II. $display(sum_(n = 1)^oo (-1)^n (n + 2)/(3n))$ #h(2.5em) III. $display(sum_(n = 1)^oo (-1)^n/root(3, n + 1))$]
    #choices([I only], [II only], [I and III only], [I, II, and III])]
  + *AP style.* Consider the series $display(sum_(n = 1)^oo (-1)^(n + 1) (n + 2)/(n^2 + 2))$, with $b_n = display((n + 2)/(n^2 + 2))$. \
    (a) Let $f(x) = display((x + 2)/(x^2 + 2))$. Show that $f'(x) < 0$ for $x >= 1$. \
    (b) Find $lim_(n -> oo) b_n$. \
    (c) Does the series converge or diverge? Justify your answer. \
    (d) Does the series $display(sum_(n = 1)^oo b_n)$, with all signs positive, converge or diverge? Justify your answer.
]
