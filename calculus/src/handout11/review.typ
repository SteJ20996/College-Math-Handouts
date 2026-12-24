#import "tpl.typ": *

#part([Mixed Review: AP-Style Questions], about: [Questions in the style of the AP Calculus BC exam, mixing all thirteen lessons. No calculator unless a question carries the calculator label. Choose the best answer for each multiple-choice question.])

== Section I: Multiple Choice

#set enum(numbering: "1.", spacing: 1.3em)
#let mc(q, a, b, c, d, wide: false, stack: false) = block(breakable: false)[#q #v(2pt) #if stack { grid(columns: 1, row-gutter: 6pt, [(A) #a], [(B) #b], [(C) #c], [(D) #d]) } else if wide { choices2(a, b, c, d) } else { choices(a, b, c, d) }]

+ #mc([The first four terms of a sequence are $display(2/3), -display(4/9), display(8/27), -display(16/81), dots$ Which formula, for $n = 1, 2, 3, dots$, gives this sequence?], [$a_n = (-1)^n (display(2/3))^n$], [$a_n = (-display(2/3))^(n - 1)$], [$a_n = (-1)^(n + 1) display((2n)/3^n)$], [$a_n = (-1)^(n + 1) (display(2/3))^n$], wide: true)
+ #mc([What is $lim_(n -> oo) (ln(4n^2 + 1) - 2 ln n)$?], [$0$], [$ln 2$], [$ln 4$], [The limit does not exist.], wide: true)
+ #mc([The $n$th partial sum of the series $sum_(n = 1)^oo a_n$ is $S_n = display((3n)/(n + 2))$. Which of the following is true?], [$a_5 = display(15/7)$, and the series converges to $3$.], [$a_5 = display(1/7)$, and the series converges to $3$.], [$a_5 = display(1/7)$, and the series converges to $0$.], [$a_5 = display(15/7)$, and the series diverges.], wide: true)
+ #mc([What is the sum of the series $sum_(n = 1)^oo display(2/(n^2 + 6n + 8))$?], [$display(7/12)$], [$display(1/3)$], [$display(7/6)$], [$display(9/20)$])
+ #mc([What is the sum of the series $sum_(n = 1)^oo display((-2)^n/5^(n - 1))$?], [$-display(10/3)$], [$display(25/7)$], [$-display(10/7)$], [The series diverges.])
+ #mc([Which of the following series diverges by the $n$th term test?], [$sum_(n = 1)^oo display(1/root(3, n))$], [$sum_(n = 1)^oo display(2^n/(2^n + n^2))$], [$sum_(n = 1)^oo ln(1 + display(1/n))$], [$sum_(n = 1)^oo display((-1)^n/n^2)$])
+ #mc([The integral test is applied to the series $sum_(n = 1)^oo display(1/(2n + 1)^3)$. Which of the following is a correct conclusion with a correct reason?], [The series converges, and its sum is $display(1/36)$.], [The series converges, because $integral_1^oo display(1/(2x + 1)^3) dif x = display(1/36)$ is finite.], [The series diverges, because $integral_1^oo display(1/(2x + 1)^3) dif x$ diverges.], [The integral test cannot be used, because $f(x) = display(1/(2x + 1)^3)$ is not decreasing.], stack: true)
+ #mc([Which of the following series converge? #v(4pt) #h(1.5em) I. $sum_(n = 1)^oo display(n/sqrt(n^5))$ #h(2.5em) II. $sum_(n = 1)^oo display(n/root(3, n^5))$ #h(2.5em) III. $sum_(n = 1)^oo display(root(4, n^3)/n^2)$ #v(2pt)], [I only], [II only], [I and III only], [I, II, and III])
+ #mc([The limit comparison test is used to decide whether $sum_(n = 1)^oo display((sqrt(n) + 2)/(n^2 + 1))$ converges. Which comparison series gives a limit $display(lim_(n -> oo) a_n/b_n)$ that is positive and finite, and what is the conclusion?], [Compare with $sum display(1/n^2)$; the series converges.], [Compare with $sum display(1/sqrt(n))$; the series diverges.], [Compare with $sum display(1/n^(3/2))$; the series diverges.], [Compare with $sum display(1/n^(3/2))$; the series converges.], stack: true)
+ #mc([The ratio test is applied to the series $sum_(n = 1)^oo display((3^n (n!)^2)/((2n)!))$. Let $L = lim_(n -> oo) abs(a_(n + 1)/a_n)$. Which of the following is true?], [$L = display(3/4)$; the series converges.], [$L = display(3/2)$; the series diverges.], [$L = 3$; the series diverges.], [$L = display(1/4)$; the series converges.], wide: true)
+ #mc([Which of the following series converges conditionally?], [$sum_(n = 1)^oo (-1)^n (display(3/4))^n$], [$sum_(n = 1)^oo (-1)^n display((n + 3)/(2n))$], [$sum_(n = 1)^oo display((-1)^n/(n^2 + 2))$], [$sum_(n = 1)^oo display((-1)^n/(5n + 3))$])
+ #mc([Which of the following statements is true?], [$sum_(n = 1)^oo display(1/(n^3 + n))$ converges by the direct comparison test with $sum_(n = 1)^oo display(1/n^3)$.], [The ratio test shows that $sum_(n = 1)^oo display(1/n^4)$ converges.], [Since $lim_(n -> oo) display(1/root(5, n)) = 0$, the series $sum_(n = 1)^oo display(1/root(5, n))$ converges by the $n$th term test.], [The alternating series test shows that $sum_(n = 1)^oo (-1)^n display((n + 1)/n)$ diverges.], stack: true)
+ #mc([#calc #h(3pt) What is $lim_(n -> oo) (1 + display(0.4/n))^(3n)$?], [$1.000$], [$1.492$], [$2.744$], [$3.320$])
+ #mc([#calc #h(3pt) The geometric series $sum_(n = 0)^oo 5 (0.8)^n$ has sum $25$. What is the least number of terms of the series whose sum is greater than $24$?], [$8$], [$14$], [$15$], [$16$])
+ #mc([#calc #h(3pt) For the harmonic series, let $S_n = 1 + display(1/2) + display(1/3) + dots.c + display(1/n)$. What is the least value of $n$ for which $S_n > 4$?], [$30$], [$31$], [$55$], [$128$])
+ #mc([#calc #h(3pt) The series $sum_(n = 1)^oo display((-1)^(n + 1)/(n! + 1))$ converges to $S$ by the alternating series test. Using the partial sum $S_4$ and the alternating series error bound, which interval must contain $S$?], [$0.229 < S < 0.270$], [$0.269 < S < 0.278$], [$0.261 < S < 0.270$], [$0.278 < S < 0.286$], wide: true)
+ #mc([#calc #h(3pt) Let $S$ be the sum of $sum_(n = 1)^oo display((-1)^(n + 1)/(n dot 3^n))$, and let $S_n$ be its $n$th partial sum. What is the least value of $n$ for which the alternating series error bound guarantees that $abs(S - S_n) < 0.001$?], [$4$], [$5$], [$6$], [$7$])

#v(10pt)
#block(breakable: false)[#tipbox(title: "Writing Free-Response Answers")[
  - *Name the test and check its conditions* in words: "positive, continuous, and decreasing" for the integral test, "$a_n > 0$" for the comparison tests, all three conditions for the alternating series test. Show $f'(x) < 0$ when you say "decreasing".
  - *$n$th term test:* use it only to show divergence: "Since $lim_(n -> oo) a_n = 3 != 0$, the series diverges by the $n$th term test." A limit of $0$ proves nothing.
  - *Comparison tests:* name the series you compare with and say why it converges or diverges ($p$-series with $p = 3 > 1$, geometric with $abs(r) < 1$). Write the inequality, or the limit $L$ with $0 < L < oo$.
  - *Ratio test:* write the limit $L$ and compare it with $1$. If $L = 1$, the test tells you nothing.
  - *Sums:* the sum of a series is not the value of the integral. For a geometric series, use $display(a/(1 - r))$ with $a$ the first term that is actually added.
  - *Error bound:* $abs(S - S_n) <= b_(n + 1)$, the first unused term. Its sign tells you if $S_n$ is too big or too small. Calculator answers: *three decimal places*.
]]

#set enum(spacing: 1.3em)
== Section II: Free Response

#set enum(numbering: "(a)", spacing: 0.85em, start: 1)
#let frq(n, body) = block(width: 100%, above: 12pt, below: 8pt, breakable: true)[#block(sticky: true, below: 8pt, text(weight: "bold", fill: accent, size: 11.5pt)[Question #n]) #body]

#frq(1)[
  For $n = 1, 2, 3, dots$, let
  $ a_n = (5n^2 - 1)/(2n^2 + 3n), quad b_n = 4/(n^2 + 4n), quad "and" quad c_n = (2^(n + 1) + 3^n)/5^n. $
  + Find $lim_(n -> oo) a_n$. Does the series $sum_(n = 1)^oo a_n$ converge or diverge? Give a reason for your answer.
  + Write $b_n$ as a difference of two fractions. Find an expression for the $n$th partial sum $S_n$ of $sum_(n = 1)^oo b_n$, and find the sum of the series.
  + Find the sum of the series $sum_(n = 1)^oo c_n$.
  + Find the sum of the series $sum_(n = 1)^oo (3 b_n - c_n)$. Explain why the series $sum_(n = 1)^oo (a_n + b_n)$ diverges.
]

#frq(2)[
  Consider the alternating series
  $ sum_(n = 1)^oo (-1)^(n + 1) (n + 2)/n^2 = 3 - 4/4 + 5/9 - 6/16 + dots.c $
  Let $b_n = display((n + 2)/n^2)$, and let $S_n$ be the $n$th partial sum of the series.
  + Show that the series converges. Name the test you use and show that each of its conditions holds.
  + Does the series converge absolutely or conditionally? Justify your answer.
  + Find the exact value of $S_4$. Let $S$ be the sum of the series. Use the alternating series error bound to show that $abs(S - S_4) < display(3/10)$. Is $S_4$ greater than $S$ or less than $S$? Explain.
  + #calc #h(3pt) Find the least value of $n$ for which the alternating series error bound guarantees that $abs(S - S_n) < 0.01$.
]

#frq(3)[
  #grid(columns: (1fr, 40%), column-gutter: 12pt, align: (top, horizon),
  [Let $f(x) = display((3x)/(x^2 + 2)^2)$, and consider the series $sum_(n = 1)^oo a_n$ with $a_n = f(n) = display((3n)/(n^2 + 2)^2)$. Let $S$ be the sum of the series, if it converges. The figure shows the graph of $f$ for $x >= 1$ and rectangles of width $1$ on the intervals $[1, 2]$, $[2, 3]$, $[3, 4]$, and so on. The height of each rectangle is the value of $f$ at the right end of its interval.],
  fig("q14_frq2", width: 100%, caption: [The graph of $f$ and the rectangles.]))
  + Show that $f$ is positive, continuous, and decreasing for $x >= 1$.
  + Find the value of $integral_1^oo f(x) dif x$. Use the integral test to decide whether $sum_(n = 1)^oo a_n$ converges or diverges.
  + Use the figure to explain why $sum_(n = 2)^oo a_n < integral_1^oo f(x) dif x$. Use this to show that $display(1/3) < S < display(5/6)$.
  + Give a second reason that $sum_(n = 1)^oo a_n$ converges, using the direct comparison test with a $p$-series.
]

#frq(4)[
  + Use the ratio test to determine whether the series $sum_(n = 1)^oo display((2^n dot n!)/((2n)!))$ converges or diverges.
  + Use the limit comparison test to determine whether the series $sum_(n = 1)^oo display((2n + 5)/(n^2 + 7))$ converges or diverges.
  + Consider the series $sum_(n = 1)^oo 3 (display((2x - 1)/5))^n$. Find all values of $x$ for which the series converges. For those values of $x$, find the sum of the series in terms of $x$. What is the sum when $x = 1$?
  + Let $c$ be a positive constant. For which values of $c$ does the series $sum_(n = 1)^oo display((n c^n)/3^n)$ converge? Justify your answer, including the case $c = 3$.
]
