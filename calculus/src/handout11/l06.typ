#import "tpl.typ": *

#lesson(6, [The Integral Test], [Goal: decide whether a series of positive, decreasing terms converges by comparing it with an improper integral.], newpage: false)

== A sum as an area

Lesson 5 left an open question: the terms of $1 + display(1/2) + display(1/3) + display(1/4) + dots.c$ go to $0$, so the $n$th term test says nothing. To decide such series, we turn the sum into an area and use the improper integrals of Lesson 5 of Handout 9.

Suppose the terms come from a function: $a_n = f(n)$. Over the interval $[n, n + 1]$, draw a rectangle of width $1$ and height $a_n = f(n)$. Its area is $1 dot a_n = a_n$. So the sum $a_1 + a_2 + a_3 + dots.c$ is the total area of these rectangles. If $f$ is decreasing, each rectangle uses the height at its *left* end, the highest point of $f$ on that interval, so the rectangles stick out *above* the curve (left picture). That gives
$ sum_(n = 1)^oo a_n >= integral_1^oo f(x) dif x. $
Now slide each rectangle one unit to the left: the rectangle of height $a_n$ sits on $[n - 1, n]$ and uses the height at its *right* end, the lowest point of $f$ there. Starting with $a_2$ on $[1, 2]$, these rectangles lie *below* the curve (right picture):
$ sum_(n = 2)^oo a_n <= integral_1^oo f(x) dif x. $

#floatfig("q06_rects", width: 90%, caption: [Rectangles of width $1$ for $f(x) = display(1/x)$. Left: the area of the rectangles, $a_1 + a_2 + dots.c$, is more than the area under the curve. Right: $a_2 + a_3 + dots.c$ is less than the area under the curve.])

The two inequalities tell the whole story. If the integral is infinite, the bigger sum (left picture) is infinite too. If the integral is finite, the sum $a_2 + a_3 + dots.c$ (right picture) is at most that finite number, so its partial sums rise but stay below a ceiling, and they settle at a sum. Adding the single term $a_1$ does not change that (Lesson 3).

#keybox(title: "The integral test")[
  #set par(justify: false)
  Suppose $a_n = f(n)$, where $f$ is *positive*, *continuous*, and *decreasing* on $[1, oo)$. Then
  $ sum_(n = 1)^oo a_n quad "and" quad integral_1^oo f(x) dif x $
  either *both converge* or *both diverge*. If the conditions hold only on $[k, oo)$ for some whole number $k$, use $integral_k^oo f(x) dif x$ instead.
]

*Checking the conditions.* Positive and continuous are usually easy to see. For "decreasing", show that $f'(x) < 0$ (Handout 5 and the Toolkit). On the AP exam, say that the conditions hold before you use the test.

#example("6.1", [The series $1 + display(1/2) + display(1/3) + dots.c$])[
  Use the integral test to decide whether $sum_(n = 1)^oo display(1/n)$ converges or diverges.

  #sol[ Let $f(x) = display(1/x)$. On $[1, oo)$, $f$ is positive and continuous, and $f'(x) = -display(1/x^2) < 0$, so $f$ is decreasing. The conditions hold. Now the integral:
  $ integral_1^oo 1/x dif x = lim_(b -> oo) [ln x]_1^b = lim_(b -> oo) ln b = oo. $
  The integral diverges, so *the series $sum_(n = 1)^oo display(1/n)$ diverges by the integral test*. The terms go to $0$, but the partial sums still grow without bound. Lesson 7 gives this series its name and a second proof.]
]

#example("6.2", [Two series that converge])[
  Use the integral test on each series. #h(1em) (a) $sum_(n = 1)^oo 1/n^2$ #h(1.5em) (b) $sum_(n = 1)^oo 1/(n^2 + 1)$

  #sol[ (a) $f(x) = display(1/x^2)$ is positive and continuous on $[1, oo)$, and $f'(x) = -display(2/x^3) < 0$, so it is decreasing.
  $ integral_1^oo 1/x^2 dif x = lim_(b -> oo) [-1/x]_1^b = lim_(b -> oo) (1 - 1/b) = 1. $
  The integral converges, so the series converges by the integral test.

  (b) $f(x) = display(1/(x^2 + 1))$ is positive and continuous, and $f'(x) = -display((2x)/(x^2 + 1)^2) < 0$ for $x >= 1$. Using $integral display(1/(1 + x^2)) dif x = arctan x + C$ (Toolkit):
  $ integral_1^oo 1/(x^2 + 1) dif x = lim_(b -> oo) [arctan x]_1^b = pi/2 - pi/4 = pi/4. $
  The integral converges, so the series converges by the integral test.]
]

#warnbox(title: "The sum is not the integral")[
  #set par(justify: false)
  The integral test says *whether* a series converges. It does not give the sum. In Example 6.2(a) the integral is $1$, but the sum of the series is more than $1$: already $S_2 = 1 + display(1/4) = display(5/4)$. (It can be shown that the sum is $display(pi^2/6) approx 1.645$.) Write "the series converges by the integral test", never "the series converges to $1$".
]

#check("6.1")[
  Use the integral test. Check the conditions, evaluate the integral, and give the conclusion.
  #grid(columns: (1fr, 1fr, 1fr), column-gutter: 12pt,
  [
    + $sum_(n = 1)^oo 1/(2n + 1)$
  ],
  [
    #set enum(start: 2)
    + $sum_(n = 1)^oo 1/(3n - 1)^2$
  ],
  [
    #set enum(start: 3)
    + $sum_(n = 1)^oo 1/(n^2 + 4)$
  ])
  #set enum(start: 4)
  + The function $f$ is positive, continuous, and decreasing on $[1, oo)$, and $integral_1^oo f(x) dif x$ diverges. What can you say about $sum_(n = 2)^oo f(n)$? Explain.
]

== Integrals that need substitution

The integral in the test is often found with a $u$-substitution (Handout 6, Lessons 10 and 11). Change the limits along with the variable, or go back to $x$ before you put in the limits.

#example("6.3", [A $u$-substitution])[
  Decide whether each series converges or diverges. #h(1em) (a) $sum_(n = 1)^oo n e^(-n^2)$ #h(1.5em) (b) $sum_(n = 1)^oo n/(n^2 + 1)$

  #sol[ (a) $f(x) = x e^(-x^2)$ is positive and continuous. By the product rule, $f'(x) = e^(-x^2) (1 - 2x^2)$, which is negative for $x >= 1$, so $f$ is decreasing. With $u = -x^2$, $dif u = -2x dif x$ (Toolkit), an antiderivative is $-display(1/2) e^(-x^2)$:
  $ integral_1^oo x e^(-x^2) dif x = lim_(b -> oo) [-1/2 e^(-x^2)]_1^b = lim_(b -> oo) (-1/2 e^(-b^2) + 1/(2e)) = 1/(2e). $
  The integral converges, so the series converges by the integral test.

  (b) $f(x) = display(x/(x^2 + 1))$ is positive and continuous, and the Toolkit shows $f'(x) = display((1 - x^2)/(x^2 + 1)^2)$, which is $<= 0$ for $x >= 1$ (it is $0$ only at $x = 1$). So $f$ is decreasing on $[1, oo)$. With $u = x^2 + 1$, $dif u = 2x dif x$:
  $ integral_1^oo x/(x^2 + 1) dif x = lim_(b -> oo) [1/2 ln(x^2 + 1)]_1^b = lim_(b -> oo) 1/2 (ln(b^2 + 1) - ln 2) = oo. $
  The integral diverges, so the series diverges by the integral test. (The $n$th term test could not decide this one: the terms go to $0$.)]
]

Series with $ln n$ in the bottom often start at $n = 2$, because $ln 1 = 0$. Then the test uses $integral_2^oo$.

#example("6.4", [Logarithms])[
  Decide whether each series converges or diverges. #h(1em) (a) $sum_(n = 2)^oo 1/(n ln n)$ #h(1.5em) (b) $sum_(n = 2)^oo 1/(n (ln n)^2)$

  #sol[ (a) For $x >= 2$, $x ln x$ is positive and increasing (its derivative is $ln x + 1 > 0$). So $f(x) = display(1/(x ln x))$ is positive, continuous, and decreasing on $[2, oo)$. With $u = ln x$, $dif u = display(1/x) dif x$, the antiderivative is $ln(ln x)$ (Toolkit):
  $ integral_2^oo 1/(x ln x) dif x = lim_(b -> oo) [ln(ln x)]_2^b = lim_(b -> oo) (ln(ln b) - ln(ln 2)) = oo. $
  The integral diverges, so the series diverges by the integral test. It diverges very slowly: $ln(ln b)$ is only about $2.6$ when $b$ is a million.

  (b) $x (ln x)^2$ is positive and increasing for $x >= 2$, so $f(x) = display(1/(x (ln x)^2))$ is positive, continuous, and decreasing on $[2, oo)$. The same substitution gives $integral display(1/u^2) dif u = -display(1/u) + C$:
  $ integral_2^oo 1/(x (ln x)^2) dif x = lim_(b -> oo) [-1/(ln x)]_2^b = lim_(b -> oo) (-1/(ln b) + 1/(ln 2)) = 1/(ln 2). $
  The integral converges, so the series converges by the integral test. One extra factor of $ln n$ in the bottom made the difference.]
]

#check("6.2")[
  Decide whether each series converges or diverges. Check the conditions of the integral test first.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $sum_(n = 1)^oo n/(n^2 + 1)^2$
    + $sum_(n = 1)^oo n^2 e^(-n^3)$
    + $sum_(n = 1)^oo 1/sqrt(2n + 5)$
  ],
  [
    #set enum(start: 4)
    + $sum_(n = 2)^oo 1/(n sqrt(ln n))$
    + $sum_(n = 1)^oo e^(1/n)/n^2$
  ])
]

== Eventually decreasing, and when not to use the test

The terms only need to decrease *from some point on*. The first few terms never decide whether a series converges (Lesson 3). So if $f$ is decreasing on $[k, oo)$, use the test with $integral_k^oo f(x) dif x$. We call such a function *eventually decreasing*.

#example("6.5", [Integration by parts])[
  #grid(columns: (1fr, 37%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  Decide whether $sum_(n = 1)^oo n e^(-n)$ converges or diverges.

  #sol[ Let $f(x) = x e^(-x)$. It is positive and continuous for $x >= 1$. By the product rule,
  $ f'(x) = e^(-x) - x e^(-x) = e^(-x) (1 - x). $
  Since $e^(-x) > 0$, $f'(x) < 0$ for $x > 1$. So $f$ rises on $[0, 1]$ but decreases on $[1, oo)$, which is all the test needs.]
  ], fig("q06_eventual", width: 100%, caption: [$f(x) = x e^(-x)$ rises until $x = 1$, then falls. The dots are the terms $a_n$.]))
  By parts (Toolkit), $integral x e^(-x) dif x = -x e^(-x) - e^(-x) + C$. So
  $ integral_1^oo x e^(-x) dif x = lim_(b -> oo) [-x e^(-x) - e^(-x)]_1^b = lim_(b -> oo) (-b/e^b - 1/e^b + 2/e) = 2/e, $
  because $display(b/e^b) -> 0$ by L'Hôpital's rule. The integral converges, so the series converges by the integral test.
]

*When the integral test is a bad choice.* The test needs all three conditions, and it needs an integral you can actually find.
- *Terms that are not positive*, like the terms of a series whose signs switch. Lessons 9 and 11 handle those.
- *Terms that do not decrease.* For $sum_(n = 1)^oo display((2 + sin n)/n^2)$ the terms are positive, but they go up now and then: $a_5 approx 0.042$ while $a_6 approx 0.048$. The function $display((2 + sin x)/x^2)$ is not decreasing on any interval $[k, oo)$, so the test does not apply. A comparison test (Lesson 8) handles it instead.
- *Integrals you cannot find*, such as $integral display(1/(x^2 + sqrt(x))) dif x$, which is very hard to find by hand. Then a comparison test (Lesson 8) is easier.

#check("6.3")[
  Can the integral test be used? If not, name the condition that fails. If it can, use it to decide whether the series converges.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt,
  [
    + $sum_(n = 1)^oo (-1)^n/n^3$
  ],
  [
    #set enum(start: 2)
    + $sum_(n = 1)^oo (3 + cos n)/n^3$
  ])
  #set enum(start: 3)
  + $sum_(n = 1)^oo n^2 e^(-n)$ #h(0.5em) (This is $sum display(n^2/e^n)$ from Example 5.5(b), where the $n$th term test was inconclusive. Use $[2, oo)$.)
  + $sum_(n = 1)^oo 1/(n^2 - 4n + 5)$ #h(0.5em) (Hint: $n^2 - 4n + 5 = (n - 2)^2 + 1$.)
]

#tipbox(title: "Going further: how close is a partial sum?")[
  #set par(justify: false)
  The rectangle pictures also say how much is left after $N$ terms. If $f$ meets the conditions of the test and $S$ is the sum, then
  $ integral_(N + 1)^oo f(x) dif x <= S - S_N <= integral_N^oo f(x) dif x. $
  For $sum display(1/n^2)$ with $N = 10$: $S_10 approx 1.5498$, and the two integrals are $display(1/11) approx 0.0909$ and $display(1/10) = 0.1$. So $1.6407 <= S <= 1.6498$, and indeed $display(pi^2/6) approx 1.6449$ lies between.
]

#warnbox[
  - *Skipping the conditions.* Say that $f$ is positive, continuous, and decreasing (show $f'(x) < 0$) before you use the test.
  - *Giving the integral as the sum.* A convergent integral says the series converges. The value of the integral is not the sum of the series.
  - *Forgetting the limit.* An integral to $oo$ is improper: write $lim_(b -> oo)$ and evaluate the limit.
  - *Using the test on terms that are not positive or not decreasing.* Then it does not apply, even if the integral converges.
  - *Starting at the wrong place.* For $sum_(n = 2)^oo$ with $ln n$ in the bottom, integrate from $2$, where the function is defined and positive.
]

#practice(6)[
  + Use the integral test to decide whether $sum_(n = 1)^oo display(1/(4n + 3))$ converges or diverges.
  + Use the integral test to decide whether $sum_(n = 1)^oo display(1/(2n - 1)^3)$ converges or diverges.
  + Explain why the integral test cannot be used for $sum_(n = 1)^oo display((1 + (-1)^n)/n^2)$. (Write out the first four terms.)
  + Decide whether $sum_(n = 1)^oo display(1/(1 + 4n^2))$ converges or diverges.
  + Decide whether $sum_(n = 1)^oo display(e^(-sqrt(n))/sqrt(n))$ converges or diverges.
  + Decide whether $sum_(n = 1)^oo display(n^2/(n^3 + 1))$ converges or diverges. Where is $f(x) = display(x^2/(x^3 + 1))$ decreasing?
  + Decide whether $sum_(n = 1)^oo display(n/(n^2 + 3)^(3/2))$ converges or diverges. Where is the function decreasing?
  + Decide whether $sum_(n = 1)^oo display((ln n)/n^2)$ converges or diverges.
  + Decide whether $sum_(n = 1)^oo display((arctan n)/(1 + n^2))$ converges or diverges.
  + For which numbers $p > 0$ does $sum_(n = 2)^oo display(1/(n (ln n)^p))$ converge? (Hint: $u = ln x$.)
  + #calc (a) Find $S_5$ for $sum_(n = 1)^oo display(1/n^3)$. (b) Use the bounds in the Going further box with $N = 5$ to give an interval that must contain the sum $S$.
  + #block(breakable: false)[*AP style.* The function $f$ is positive, continuous, and decreasing on $[1, oo)$, and $integral_1^oo f(x) dif x = 4$. Which of the following must be true?
    #choices2([$sum_(n = 1)^oo f(n) = 4$], [$sum_(n = 1)^oo f(n)$ converges, and its sum is more than $4$], [$sum_(n = 1)^oo f(n)$ diverges], [$lim_(n -> oo) f(n) = 4$])]
  + *AP style.* The function $f$ is positive, continuous, and decreasing for $x >= 1$, with $f(1) = display(3/2)$ and
    $ integral_1^b f(x) dif x = 3 - 3/sqrt(b) quad "for every" b > 1. $
    (a) Find $integral_1^oo f(x) dif x$. #h(0.5em) (b) Does $sum_(n = 1)^oo f(n)$ converge or diverge? Justify your answer. #h(0.5em) (c) Explain why the sum $S$ of the series satisfies $3 <= S <= display(9/2)$.
]
