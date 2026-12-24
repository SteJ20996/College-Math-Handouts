#import "tpl.typ": *

#lesson(12, [The Alternating Series Error Bound], [Goal: use the first unused term to bound the error of a partial sum of an alternating series, tell whether a partial sum is too big or too small, and find how many terms give a required accuracy.], newpage: false)

== How far is $S_n$ from the sum?

In Lesson 9 we saw that the partial sums of an alternating series zigzag: one step up, a smaller step down, a smaller step up, and so on. The sum $S$ is always caught between two partial sums next to each other. Now we turn that picture into a number.

When we stop after $n$ terms, the partial sum $S_n$ is an *estimate* of $S$. The *error* of the estimate is the distance $abs(S - S_n)$. We usually cannot find the error exactly, because we do not know $S$. But we can find an *error bound*: a number that the error is sure to be smaller than (or equal to).

#keybox(title: "The alternating series error bound")[
  #set par(justify: false)
  Suppose the alternating series $sum_(n = 1)^oo (-1)^(n + 1) b_n$ meets the conditions of the alternating series test (AST): $b_n > 0$, $b_(n + 1) <= b_n$, and $lim_(n -> oo) b_n = 0$. Let $S$ be its sum. Then:
  + The error of the $n$th partial sum is at most the *first unused term*: #h(0.3em) $abs(S - S_n) <= b_(n + 1)$.
  + $S$ lies between $S_n$ and $S_(n + 1)$. So $S - S_n$ has the *same sign as the first unused term*. If that term is positive, $S_n$ is too small (an *underestimate*). If it is negative, $S_n$ is too big (an *overestimate*).
]
The same is true for series written with $(-1)^n$ and for any starting index.

#example("12.1", [The alternating harmonic series])[
  The series $display(sum_(n = 1)^oo (-1)^(n + 1)/n)$ has sum $ln 2$ (Lesson 9). Use $S_4$ to estimate the sum. Bound the error, and tell whether $S_4$ is an overestimate or an underestimate.

  #sol[ $S_4 = 1 - display(1/2 + 1/3 - 1/4) = display((12 - 6 + 4 - 3)/12 = 7/12) approx 0.583$.
  \
  The series meets the AST conditions: $b_n = display(1/n)$ is positive, decreasing, with limit $0$. The first unused term is $b_5 = display(1/5)$, so
  $ abs(S - S_4) <= 1/5 = 0.2. $
  The first unused term is $+display(1/5)$, which is positive, so $S > S_4$: the estimate $S_4$ is an *underestimate*.
  \
  *Check.* $ln 2 approx 0.693$, so the true error is about $0.693 - 0.583 = 0.110$, which is indeed less than $0.2$, and $S_4$ is below $S$.]
]

#grid(columns: (1fr, 50%), column-gutter: 14pt, align: horizon, [
#set par(justify: false)
*Why it works.* The next partial sum is $S_(n + 1) = S_n plus.minus b_(n + 1)$, so the step from $S_n$ to $S_(n + 1)$ has length $b_(n + 1)$. Since $S$ lies between them, $S$ is no farther from $S_n$ than this step.
], fig("q12_bound", width: 100%, caption: [$S$ lies between $S_4$ and $S_5$, so the error $abs(S - S_4)$ is less than the step $b_5$.]))

#example("12.2", [A faster series])[
  Estimate $S = display(sum_(n = 1)^oo (-1)^(n + 1)/n^3)$ with $S_3$, and bound the error.

  #sol[ $S_3 = 1 - display(1/8 + 1/27 = (216 - 27 + 8)/216 = 197/216) approx 0.912$.
  \
  $b_n = display(1/n^3)$ is positive, decreasing, and goes to $0$, so the bound applies. The first unused term is $b_4 = display(1/4^3 = 1/64)$:
  $ abs(S - S_3) <= 1/64 approx 0.016. $
  The terms shrink much faster than in Example 12.1, so three terms already give a small error.]
]

#check("12.1")[
  + For $display(sum_(n = 1)^oo (-1)^(n + 1)/(n^2 + n + 1))$, what is the largest possible error of $S_9$?
  + For $display(sum_(n = 1)^oo (-1)^(n + 1)/(2n - 1))$, find $S_3$, bound the error, and tell whether $S_3$ is an overestimate or an underestimate.
  + For $display(sum_(n = 1)^oo (-1)^(n + 1)/2^n)$, find $S_4$ and the error bound. This series is geometric, so you can also find $S$ (Lesson 4). Find the true error and compare it with the bound.
  + For $display(sum_(n = 1)^oo (-1)^(n + 1)/(n 2^n))$, find $S_3$ and an upper bound for $abs(S - S_3)$.
]

== Intervals and AP wording

The second fact in the Key Idea gives an *interval* that must contain $S$: the interval between $S_n$ and $S_(n + 1)$. On the AP exam, a full answer names the AST conditions, names the first unused term, and states the conclusion.

#example("12.3", [Too big or too small?])[
  Let $S = display(sum_(n = 1)^oo (-1)^(n + 1) n/3^n)$. (It can be shown that $S = display(3/16)$. Example 10.1 used the ratio test on the same terms without the signs; now we estimate the sum.)
  \
  (a) Show that $b_n = display(n/3^n)$ is decreasing.
  \
  (b) Is $S_5$ greater than or less than $S$? Explain.
  \
  (c) Give an interval that must contain $S$.

  #sol[ (a) $display(b_(n + 1)/b_n = (n + 1)/3^(n + 1) dot 3^n/n = (n + 1)/(3n))$. For $n >= 1$, $n + 1 <= 2n < 3n$, so the ratio is less than $1$ and $b_(n + 1) < b_n$.
  \
  (b) $S_5 = display(1/3 - 2/9 + 3/27 - 4/81 + 5/243 = (81 - 54 + 27 - 12 + 5)/243 = 47/243) approx 0.193$.
  The series alternates, $b_n$ is positive and decreasing, and $b_n -> 0$, so the AST conditions hold. The first unused term is $(-1)^7 display(6/3^6 = -6/729)$, which is negative. So $S < S_5$: $S_5$ is *greater* than $S$ (an overestimate).
  \
  (c) $S$ lies between $S_5$ and $S_6 = display(47/243 - 6/729 = 141/729 - 6/729 = 135/729 = 5/27) approx 0.185$. So
  $ 5/27 < S < 47/243. $
  This agrees with $S = display(3/16) = 0.1875$.]
]

#example("12.4", [A "show that" question])[
  Let $S = display(sum_(n = 1)^oo (-1)^(n + 1)/(n^3 + 1))$. Show that $abs(S - S_4) < display(1/100)$.

  #sol[ The series alternates, and $b_n = display(1/(n^3 + 1))$ is positive. It is decreasing, because the bottom $n^3 + 1$ grows as $n$ grows, and $lim b_n = 0$. So the alternating series error bound applies:
  $ abs(S - S_4) <= b_5 = 1/(5^3 + 1) = 1/126 < 1/100. $]
]

#check("12.2")[
  + For $display(sum_(n = 1)^oo (-1)^(n + 1)/(2n + 3))$, is $S_5$ greater than or less than $S$? Explain.
  + The series $display(sum_(n = 1)^oo (-1)^(n + 1) b_n)$ meets the AST conditions. Its partial sum is $S_10 = 1.234$ and $b_11 = 0.006$. Give an interval that must contain $S$. Is $S_10$ an overestimate or an underestimate?
  + For $display(sum_(n = 1)^oo (-1)^(n + 1)/(n!)^2)$, find $S_3$ and $S_4$ as fractions, and give an interval that must contain $S$.
  + Let $S = display(sum_(n = 1)^oo (-1)^(n + 1)/(n^2 2^n))$. Show that $abs(S - S_3) < 0.01$.
  + The series $display(sum_(n = 1)^oo (cos n)/n^2)$ converges absolutely. Explain why the alternating series error bound cannot be used to estimate its sum.
]

== How many terms are enough?

Often the question is turned around: how many terms do we need so that the error is less than a given number? Choose $n$ so that the first unused term $b_(n + 1)$ is less than the required accuracy. Then the error is less than that accuracy too.

#example("12.5", [The index starts at $0$])[
  It can be shown that $display(sum_(n = 0)^oo (-1)^n/n! = 1/e)$. How many terms are needed to estimate $display(1/e)$ with error less than $0.001$? Find that estimate.

  #sol[ The series is $1 - 1 + display(1/2! - 1/3! + 1/4! - dots.c)$, and $b_n = display(1/n!)$ is positive, decreasing, with limit $0$.
  \
  Suppose we add the terms for $n = 0, 1, dots, N$. The first unused term is the one with $n = N + 1$, of size $display(1/(N + 1)!)$. We need $display(1/(N + 1)! < 0.001)$, that is, $(N + 1)! > 1000$. Now $6! = 720$ is too small and $7! = 5040$ is big enough, so $N + 1 = 7$ and $N = 6$. We add the terms for $n = 0$ to $6$, which is *seven* terms:
  $ 1 - 1 + 1/2 - 1/6 + 1/24 - 1/120 + 1/720 = (360 - 120 + 30 - 6 + 1)/720 = 265/720 = 53/144 approx 0.36806. $
  The error is at most $display(1/5040) approx 0.0002$. (In fact $display(1/e) approx 0.36788$.)]
]

#tipbox(title: "Counting the terms")[
  #set par(justify: false)
  If you add the terms up to $n = N$, the first unused term is the one with $n = N + 1$, whatever the starting index. When the index starts at $1$, the terms up to $n = N$ are $N$ terms. When it starts at $0$, they are $N + 1$ terms.
]

#example("12.6", [A slow series])[
  It can be shown that $display(sum_(n = 1)^oo (-1)^(n + 1)/n^2 = pi^2/12)$. (Its series of absolute values is $sum display(1/n^2)$, so it converges absolutely, as in Lesson 11. Now we estimate its sum.)
  \
  (a) How many terms guarantee an error less than $0.001$? #h(0.5em) (b) #calc Find that partial sum and compare.

  #sol[ (a) The AST conditions hold for $b_n = display(1/n^2)$. We need $b_(n + 1) = display(1/(n + 1)^2 < 0.001)$, so $(n + 1)^2 > 1000$. Since $31^2 = 961$ and $32^2 = 1024$, we need $n + 1 = 32$, so $n = 31$ terms. ($n = 30$ is not enough: its bound is $display(1/961) > 0.001$.)
  \
  (b) $S_31 approx 0.823$, while $display(pi^2/12) approx 0.822$. The true error is about $0.0005$, below the bound $display(1/1024) approx 0.00098$.]
]

#check("12.3")[
  + For $display(sum_(n = 1)^oo (-1)^(n + 1)/(10 n))$, how many terms guarantee an error less than $0.003$?
  + For $display(sum_(n = 1)^oo (-1)^(n + 1)/(2^n + n))$, find the smallest $n$ for which the error bound guarantees $abs(S - S_n) < 0.01$.
  + It can be shown that $display(sum_(n = 0)^oo (-1)^n/(2n)! = cos 1)$. How many terms are needed to estimate $cos 1$ with error less than $0.0001$?
  + #calc For $display(sum_(n = 1)^oo (-1)^(n + 1)/(n ln(n + 1)))$, find $S_4$ to three decimal places, give the error bound, and tell whether $S_4$ is too big or too small.
]

== When the bound does not apply

The bound uses all three AST conditions. It cannot be used when the series is not alternating, or when $b_n$ does not decrease (for the terms after $S_n$), or when $b_n$ does not go to $0$. For example, all terms of $display(sum_(n = 1)^oo 1/n^2)$ are positive. Its first partial sum is $S_1 = 1$ and the next term is $display(1/4)$, but the true error is $display(pi^2/6) - 1 approx 0.645$, much more than $display(1/4)$. For a series of positive terms the partial sums only go up, so $S$ is not caught between two of them.

In Handout 12 you will meet a different error bound (the Lagrange error bound) for Taylor polynomials.

#warnbox[
  - *Using the last term used instead of the first unused term.* The error of $S_n$ is bounded by $b_(n + 1)$, not by $b_n$.
  - *Counting terms wrong when the index starts at $0$.* The terms for $n = 0$ to $6$ are seven terms. Find the first unused term from its index.
  - *Saying the error equals $b_(n + 1)$.* The bound says the error is *at most* $b_(n + 1)$. The true error is usually smaller.
  - *Mixing up over and under.* Look at the sign of the first unused term. A positive next term means $S_n$ is too small; a negative next term means $S_n$ is too big.
  - *Using the bound on a series that is not alternating,* or before checking that $b_n$ decreases to $0$.
]

#practice(12)[
  + For $display(sum_(n = 1)^oo (-1)^(n + 1)/n^4)$, find $S_3$ as a fraction and an upper bound for $abs(S - S_3)$.
  + The geometric series $display(sum_(n = 0)^oo (-1)^n/3^n)$ has sum $display(3/4)$. Add the terms for $n = 0$ to $3$. Is this an overestimate or an underestimate? Compare the true error with the error bound.
  + For $display(sum_(n = 0)^oo (-1)^n/(3n + 1))$, a student adds the terms for $n = 0$ to $4$. Is the result too big or too small? Explain.
  + Let $S = display(sum_(n = 1)^oo (-1)^(n + 1)/(3n^2))$. Show that $abs(S - S_5) < 0.01$.
  + For $display(sum_(n = 1)^oo (-1)^(n + 1)/(n (n + 1)))$, find $S_3$ and $S_4$ as fractions, and give an interval that must contain $S$.
  + For $display(sum_(n = 0)^oo (-1)^n/(2n + 1)^3)$, a student adds the terms for $n = 0, 1, 2, 3$ and says that the error is at most $display(1/7^3)$. Find the mistake and give the correct error bound.
  + The series $display(sum_(n = 1)^oo 1/3^n)$ has sum $display(1/2)$. Compute $S - S_2$ and compare it with the next term $display(1/3^3)$. Why does the "first unused term" rule fail here?
  + How many terms of $display(sum_(n = 1)^oo (-1)^(n + 1)/n^5)$ guarantee an error less than $10^(-6)$?
  + It can be shown that $display(sum_(n = 0)^oo (-1)^n/(2n + 1)! = sin 1)$. How many terms are needed to estimate $sin 1$ with error less than $0.00001$? Give the estimate as a fraction.
  + #calc For $display(sum_(n = 1)^oo (-1)^(n + 1)/(2n^2 + 1))$, find $S_5$ to three decimal places, give the error bound, and tell whether $S_5$ is too big or too small.
  + #block(breakable: false)[*AP style.* For the series $display(sum_(n = 1)^oo (-1)^(n + 1)/(3n + 1))$, what is the smallest $n$ for which the alternating series error bound guarantees $abs(S - S_n) < 0.02$?
    #choices([$15$], [$16$], [$17$], [$49$])]
  + *AP style.* Let $S = display(sum_(n = 1)^oo (-1)^(n + 1) (n + 1)/5^n)$.
    (a) Show that the series meets the conditions of the AST.
    (b) Find $S_3$ and show that $abs(S - S_3) < display(1/100)$.
    (c) Is $S_3$ greater than or less than $S$? Explain.
  + For $display(sum_(n = 1)^oo (-1)^(n + 1) n/(n^2 + 10))$: (a) Compute $b_1$, $b_2$, $b_3$, $b_4$ and show that $b_n$ does not decrease at the start. (b) Show that $b_n$ is decreasing for $n >= 4$. (c) Explain why $abs(S - S_6) <= b_7$ is still true, and find $b_7$.
]
