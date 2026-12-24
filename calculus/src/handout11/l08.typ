#import "tpl.typ": *

#lesson(8, [The Comparison Tests], [Goal: decide whether a series of positive terms converges by comparing it with a series we already know, either term by term (the direct comparison test) or through a limit (the limit comparison test), and write the reason the way the AP exam expects.], newpage: false)

== The direct comparison test

Most series are not exactly geometric or $p$-series, but many of them *look like* one. For example, when $n$ is large, $display(1/(n^2 + 5))$ is very close to $display(1/n^2)$: the $5$ hardly matters. The comparison tests turn this feeling into a proof. In this lesson every series has *positive* terms (or terms $>= 0$).

*Why comparing works.* When all terms are positive, each partial sum is bigger than the one before: $S_(n + 1) = S_n + a_(n + 1) > S_n$. So the partial sums can do only two things. Either they stay below some number and level off (the series converges), or they grow without bound (it diverges). Now suppose $0 <= a_n <= b_n$ for every $n$. Then every partial sum of $sum a_n$ is at most the matching partial sum of $sum b_n$.
- If $sum b_n$ converges to $B$, the partial sums of $sum a_n$ are increasing and never pass $B$. So they level off: $sum a_n$ converges.
- If $sum a_n$ diverges, its partial sums go to $oo$. The partial sums of $sum b_n$ are even bigger, so they go to $oo$ too.

#floatfig("q08_dct", width: 78%, caption: [Left: each term $a_n = display(1/(n^2 + 5))$ (blue) is below $b_n = display(1/n^2)$ (red). Right: so the partial sums of $sum a_n$ stay below those of $sum b_n$, which level off at $display(pi^2/6)$.])

#keybox(title: "The direct comparison test")[
  #set par(justify: false)
  Suppose $0 <= a_n <= b_n$ for all $n$ (or for all $n >= k$, for some whole number $k$).
  - If $sum b_n$ *converges*, then $sum a_n$ converges. #h(1em) (Smaller than convergent converges.)
  - If $sum a_n$ *diverges*, then $sum b_n$ diverges. #h(1em) (Bigger than divergent diverges.)
]

#warnbox(title: "Two directions that tell nothing")[
  - A series *smaller* than a *divergent* series can do anything. $display(1/n^2) < display(1/n)$ and $sum display(1/n^2)$ converges, while $display(1/(n + 1)) < display(1/n)$ and $sum display(1/(n + 1))$ diverges.
  - A series *bigger* than a *convergent* series can do anything, for the same kind of reason.
  So first guess the answer, then build the inequality that points the useful way.
]

*How to choose the comparison series.* Keep only the *dominant* (largest) term of the top and of the bottom. The result is usually a $p$-series or a geometric series. For $display(1/(n^2 + 5))$ keep $n^2$ in the bottom and compare with $display(1/n^2)$. For $display(1/(3^n + n))$ the term $3^n$ beats $n$, so compare with $display(1/3^n)$.

#example("8.1", [A first comparison])[
  Decide whether $display(sum_(n = 1)^oo 1/(n^2 + 5))$ converges or diverges.

  #sol[ The terms are positive. Since $n^2 + 5 > n^2$, the fraction with the bigger bottom is smaller:
  $ 0 < 1/(n^2 + 5) < 1/n^2 "for all" n >= 1. $
  $sum display(1/n^2)$ converges ($p$-series with $p = 2 > 1$). The given series is smaller term by term, so it converges by the direct comparison test. (The comparison also says that its sum is less than $display(pi^2/6)$. It does not give the sum.)]
]

#example("8.2", [Smaller than a convergent series])[
  Decide whether each series converges or diverges.
  #align(center)[(a) $display(sum_(n = 1)^oo 1/(3^n + n))$ #h(2.2em) (b) $display(sum_(n = 1)^oo (sin^2 n)/n^2)$ #h(2.2em) (c) $display(sum_(n = 1)^oo 1/(n 3^n))$]

  #sol[ (a) $3^n + n > 3^n$, so $0 < display(1/(3^n + n) < 1/3^n)$. $sum display(1/3^n)$ is a geometric series with $r = display(1/3)$ and $abs(r) < 1$, so it converges. By the direct comparison test, the given series converges.

  (b) Since $0 <= sin^2 n <= 1$, we get $0 <= display((sin^2 n)/n^2 <= 1/n^2)$. $sum display(1/n^2)$ converges ($p = 2 > 1$), so the given series converges by the direct comparison test. Here the comparison is easy, while the other tests would struggle with $sin^2 n$.

  (c) For $n >= 1$ the bottom $n 3^n >= 3^n$, so $0 < display(1/(n 3^n) <= 1/3^n)$. The geometric series $sum display(1/3^n)$ converges, so the given series converges by the direct comparison test.]
]

#example("8.3", [Bigger than a divergent series])[
  Decide whether each series converges or diverges.
  #align(center)[(a) $display(sum_(n = 1)^oo (2 + cos n)/n)$ #h(2.2em) (b) $display(sum_(n = 3)^oo (ln n)/n)$ #h(2.2em) (c) $display(sum_(n = 2)^oo 1/(sqrt(n) - 1))$]

  #sol[ (a) Since $cos n >= -1$, the top $2 + cos n >= 1$. So $display((2 + cos n)/n >= 1/n) > 0$. The harmonic series $sum display(1/n)$ diverges, and the given series is bigger, so it diverges by the direct comparison test.

  (b) In Lesson 5 the $n$th term test was inconclusive for this series ($display((ln n)/n) -> 0$). Now we can decide. For $n >= 3$, $ln n >= ln 3 > 1$ (because $3 > e$). So $display((ln n)/n > 1/n)$ for $n >= 3$. The series $sum_(n = 3)^oo display(1/n)$ is the harmonic series without its first two terms, so it diverges. By the direct comparison test, the given series diverges.

  (c) For $n >= 2$, $0 < sqrt(n) - 1 < sqrt(n)$, and a smaller positive bottom gives a bigger fraction: $display(1/(sqrt(n) - 1) > 1/sqrt(n))$. $sum display(1/sqrt(n))$ diverges ($p = display(1/2) <= 1$), so the given series diverges by the direct comparison test.]
]

#check("8.1")[
  Use the direct comparison test. Name the comparison series and say why it converges or diverges.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $display(sum_(n = 1)^oo 1/(n^3 + 2))$
    + $display(sum_(n = 1)^oo 1/(4^n + 3))$
    + $display(sum_(n = 1)^oo (1 + sin n)/n^2)$
  ],
  [
    #set enum(start: 4)
    + $display(sum_(n = 1)^oo (n + 1)/n^2)$
    + $display(sum_(n = 2)^oo 1/(ln n))$ #h(0.3em) (Hint: $ln n < n$.)
  ])
]

== When the inequality goes the wrong way

Sometimes the natural comparison series is right, but the inequality points the useless way.

#example("8.4", [The wrong direction, and a fix])[
  (a) Decide whether $display(sum_(n = 2)^oo 1/(n^2 - 1))$ converges or diverges. #h(0.5em) (b) What goes wrong with $display(sum_(n = 1)^oo 1/(2^n - 1))$?

  #sol[ (a) We expect it to behave like $sum display(1/n^2)$, which converges. But $n^2 - 1 < n^2$, so $display(1/(n^2 - 1) > 1/n^2)$. That is "bigger than convergent", which tells us nothing.

  The fix is to compare with a constant multiple. For $n >= 2$ we have $n^2 >= 4 >= 2$, so $1 <= display(n^2/2)$ and
  $ n^2 - 1 >= n^2 - n^2/2 = n^2/2, quad "so" quad 0 < 1/(n^2 - 1) <= 2/n^2. $
  $sum display(2/n^2)$ is $2$ times a $p$-series with $p = 2 > 1$, so it converges. By the direct comparison test, the given series converges. (With partial fractions and Lesson 3 one can even find its sum, $display(3/4)$.)

  (b) The natural comparison is the geometric series $sum display(1/2^n)$, which converges. But $2^n - 1 < 2^n$, so $display(1/(2^n - 1) > 1/2^n)$: again the useless direction. A trick like the one in part (a) would work, but there is an easier way, the limit comparison test.]
]

== The limit comparison test

In Example 8.4 the terms $display(1/(n^2 - 1))$ and $display(1/n^2)$ are almost the same for large $n$. Their ratio goes to $1$. The limit comparison test uses this ratio directly, and then the direction of the inequality does not matter.

#keybox(title: "The limit comparison test")[
  #set par(justify: false)
  Suppose $a_n > 0$ and $b_n > 0$ for all $n$ (or for all $n >= k$), and
  $ lim_(n -> oo) a_n/b_n = L, quad "where" L "is a number with" 0 < L < oo. $
  Then $sum a_n$ and $sum b_n$ *both converge or both diverge*.
]

*Why it works.* If the ratio $display(a_n/b_n)$ gets close to $L$, then for large $n$ it is between $display(L/2)$ and $2L$. So $display(L/2) b_n < a_n < 2L b_n$, and the direct comparison test can be used in both directions. You do not need to write this down; just compute $L$.

#example("8.5", [Limit comparison in three cases])[
  Decide whether each series converges or diverges.
  #align(center)[(a) $display(sum_(n = 1)^oo 1/(2^n - 1))$ #h(2.2em) (b) $display(sum_(n = 1)^oo (n + 1)/(n^3 + 2))$ #h(2.2em) (c) $display(sum_(n = 1)^oo (2n^2 + 3)/sqrt(n^5 + 1))$]

  #sol[ (a) This is the series of Example 8.4(b), looked at again with the new test. Compare with $b_n = display(1/2^n)$. Both are positive, and
  $ L = lim_(n -> oo) 1/(2^n - 1) dot 2^n/1 = lim_(n -> oo) 2^n/(2^n - 1) = lim_(n -> oo) 1/(1 - 2^(-n)) = 1. $
  (Divide top and bottom by $2^n$; then $2^(-n) -> 0$.)
  Since $0 < 1 < oo$ and the geometric series $sum display(1/2^n)$ converges ($abs(r) = display(1/2) < 1$), the given series converges by the limit comparison test.

  (b) Dominant terms: $display(n/n^3 = 1/n^2)$. So take $b_n = display(1/n^2)$:
  $ L = lim_(n -> oo) (n + 1)/(n^3 + 2) dot n^2/1 = lim_(n -> oo) (n^3 + n^2)/(n^3 + 2) = 1. $
  (Degree rule: same degree, leading coefficients $1$ and $1$.) Since $0 < 1 < oo$ and $sum display(1/n^2)$ converges ($p = 2 > 1$), the given series converges by the limit comparison test.

  #grid(columns: (1fr, 30%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  (c) Dominant terms: $2n^2$ on top and $sqrt(n^5) = n^(5/2)$ on the bottom, so the terms are like $display((2n^2)/n^(5/2) = 2/n^(1/2))$. The constant $2$ does not matter, so take $b_n = display(1/sqrt(n))$:
  $ L = lim_(n -> oo) ((2n^2 + 3) sqrt(n))/sqrt(n^5 + 1) = lim_(n -> oo) (2 + 3/n^2)/sqrt(1 + 1/n^5) = 2. $
  (Divide top and bottom by $n^(5/2)$.) The figure shows the ratio settling at $2$. Since $0 < 2 < oo$ and $sum display(1/sqrt(n))$ diverges ($p = display(1/2) <= 1$), the series diverges by the limit comparison test.
  ], fig("q08_ratio", width: 100%, caption: [The ratio $display(a_n/b_n)$ for part (c), as dots.]))]
]

#example("8.6", [Writing it the AP way])[
  Decide whether each series converges or diverges, with a full justification.
  #align(center)[(a) $display(sum_(n = 1)^oo sin(1/n))$ #h(2.2em) (b) $display(sum_(n = 1)^oo (3n + 1)/(n 2^n))$]

  #sol[ (a) For $n >= 1$, $0 < display(1/n) <= 1 < pi$, so $sin(display(1/n)) > 0$. Compare with $b_n = display(1/n)$. Switch to $x$ and put $u = display(1/x)$; as $x -> oo$, $u -> 0^+$:
  $ L = lim_(x -> oo) sin(1/x)/(1/x) = lim_(u -> 0^+) (sin u)/u = 1 $
  (the known limit from Handout 1, or L'Hôpital's rule). _Write-up:_ "Compare with the harmonic series $sum display(1/n)$, which diverges. Both series have positive terms and $lim_(n -> oo) display(sin(1/n)/(1/n)) = 1$, with $0 < 1 < oo$. By the limit comparison test, $sum sin(display(1/n))$ diverges."

  (b) Dominant terms: $display((3n)/(n 2^n) = 3/2^n)$, so take $b_n = display(1/2^n)$. _Write-up:_ "Both series have positive terms and
  $ lim_(n -> oo) (3n + 1)/(n 2^n) dot 2^n/1 = lim_(n -> oo) (3n + 1)/n = 3, $
  with $0 < 3 < oo$. The geometric series $sum display(1/2^n)$ converges because $abs(r) = display(1/2) < 1$. So $sum display((3n + 1)/(n 2^n))$ converges by the limit comparison test.”]
]

#tipbox(title: "When the limit is 0 or infinity")[
  #set par(justify: false)
  The limit comparison test needs $0 < L < oo$. Two other cases still give an answer, in one direction only:
  - $L = 0$ and $sum b_n$ converges: then $sum a_n$ converges ($a_n$ is eventually smaller than $b_n$).
  - $L = oo$ and $sum b_n$ diverges: then $sum a_n$ diverges ($a_n$ is eventually bigger than $b_n$).
  In any other case, choose a better $b_n$ by keeping the dominant terms.
]

#keybox(title: "What to write on the AP exam")[
  #set par(justify: false)
  + Name the comparison series and say why it converges or diverges ("$p$-series with $p = 2 > 1$", "geometric with $abs(r) = display(1/3) < 1$", "harmonic series").
  + Say that the terms are positive. Then show the inequality (and for which $n$ it holds), or compute the limit $L$ and say that $0 < L < oo$.
  + State the conclusion and name the test: "... converges by the direct comparison test."
]

#check("8.2")[
  Use the limit comparison test. Give $b_n$, the value of $L$, and the conclusion.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $display(sum_(n = 1)^oo 1/(3^n - 2))$
    + $display(sum_(n = 1)^oo (n^2 + 4)/(n^4 + 1))$
    + $display(sum_(n = 1)^oo 1/(2n + 5))$
  ],
  [
    #set enum(start: 4)
    + $display(sum_(n = 1)^oo sqrt(n + 2)/(n^2 + 1))$
    + $display(sum_(n = 1)^oo (5n^3 - n)/(n^4 + 2n + 1))$
    + $display(sum_(n = 1)^oo tan(1/n^2))$
  ])
]

#check("8.3")[
  + A student writes: "$display(1/(sqrt(n) + 2) < 1/sqrt(n))$, and $sum display(1/sqrt(n))$ diverges, so $sum display(1/(sqrt(n) + 2))$ diverges by the direct comparison test." What is wrong? Decide correctly.
  + Decide whether $display(sum_(n = 2)^oo (n + 3)/(n^3 - 5))$ converges or diverges.
  + Decide whether $display(sum_(n = 1)^oo (ln n)/n^3)$ converges or diverges. (Hint: $ln n < n$.)
  + Write a full AP-style justification: does $display(sum_(n = 1)^oo e^(1/n)/n)$ converge or diverge?
]

#warnbox[
  - *Using a direction that tells nothing.* "Smaller than divergent" and "bigger than convergent" prove nothing. Check which way your inequality points before you conclude.
  - *Forgetting that the terms must be positive.* Both comparison tests are for series with positive terms. For a series like $sum display((-1)^n/n^2)$, wait for Lessons 9 and 11.
  - *An inequality that fails for small $n$.* $ln n > 1$ only for $n >= 3$. Say for which $n$ the inequality holds; it is enough that it holds from some $n = k$ on.
  - *A bad choice of $b_n$.* For $display((n + 1)/(n^3 + 2))$, comparing with $display(1/n^3)$ gives $L = oo$, and $sum display(1/n^3)$ converges, so nothing follows. Keep the dominant term of the top *and* of the bottom: $display(n/n^3 = 1/n^2)$.
  - *Stopping at the limit.* $L = 1$ alone is not an answer. Also say that $sum b_n$ converges or diverges, and why.
]

#practice(8)[
  + Decide whether $display(sum_(n = 1)^oo 1/(n^4 + 7))$ converges or diverges, using the direct comparison test.
  + Decide whether $display(sum_(n = 1)^oo 1/(5^n + 2^n))$ converges or diverges.
  + Decide whether $display(sum_(n = 1)^oo (cos^2 n)/3^n)$ converges or diverges.
  + Decide whether $display(sum_(n = 1)^oo 2^n/(5^n + 1))$ converges or diverges.
  + Decide whether $display(sum_(n = 1)^oo (1 + e^(-n))/n)$ converges or diverges.
  + Decide whether $display(sum_(n = 2)^oo 1/(n^3 - 1))$ converges or diverges. Why is the direct comparison with $display(1/n^3)$ not enough?
  + Decide whether $display(sum_(n = 1)^oo (4n + 1)/(n^2 + 3n))$ converges or diverges.
  + Decide whether $display(sum_(n = 1)^oo n/sqrt(n^3 + 4))$ converges or diverges.
  + Decide whether $display(sum_(n = 1)^oo (arctan n)/n^2)$ converges or diverges.
  + Decide whether $display(sum_(n = 1)^oo (2^n + 1)/(3^n - 1))$ converges or diverges.
  + Decide whether $display(sum_(n = 1)^oo (1 - cos(1/n)))$ converges or diverges. (Hint: compare with $display(1/n^2)$.)
  + For which values of the constant $p$ does $display(sum_(n = 1)^oo (n^2 + 1)/(n^p + 1))$ converge?
  + #block(breakable: false)[*AP style.* Which of the following series converge?
    #align(center)[I. $display(sum_(n = 1)^oo 1/(n + sqrt(n)))$ #h(2.2em) II. $display(sum_(n = 1)^oo n/(n^3 + 1))$ #h(2.2em) III. $display(sum_(n = 1)^oo 1/(2^n + n^2))$]
    #choices([I only], [II only], [II and III only], [I, II, and III])]
  + *AP style.* Let $a_n = display(1/(n + ln n))$ for $n >= 1$. (a) Explain why the direct comparison of $a_n$ with $display(1/n)$ cannot show that $sum a_n$ diverges. (b) Use the limit comparison test to show that $sum a_n$ diverges. (c) Does $sum a_n^2$ converge or diverge? Justify your answer.
]
