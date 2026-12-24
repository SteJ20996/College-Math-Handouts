#import "tpl.typ": *

#lesson(11, [New Series from Known Ones], [Goal: build the power series of a new function from six series you know by heart, and use series to find limits, high derivatives at $0$, definite integrals, and the sums of number series.], newpage: false)

== Six series to know by heart

Finding a Taylor series from derivatives can be slow. Try to find the tenth derivative of $e^(-x^2)$ at $0$: each derivative is longer than the one before. There is a much faster way. We take a series we already know and change it a little: we *substitute* an expression for $x$, *multiply* by a power of $x$, *add* two series, or *differentiate* and *integrate* them as in Lesson 10.

All of this starts from six series. You met each of them earlier in this handout: $e^x$, $sin x$ and $cos x$ in Lesson 4, the geometric series in Lessons 6 and 9, and the series for $ln(1 + x)$ and $arctan x$ in Lesson 10. Learn them by heart, *with* the $x$-values where they are true.

#keybox(title: "Six Maclaurin series to memorize")[
  #set par(justify: false)
  #align(center, table(
    columns: (auto, auto, auto),
    align: (left + horizon, left + horizon, center + horizon),
    inset: (x: 7pt, y: 6pt),
    stroke: 0.5pt + rgb("#9aa7b4"),
    fill: (x, y) => if y == 0 { white } else { none },
    [*Function*], [*Series*], [*True for*],
    [$display(1/(1 - x))$], [$1 + x + x^2 + x^3 + dots.c = sum_(n = 0)^oo x^n$], [$-1 < x < 1$],
    [$e^x$], [$1 + x + x^2/(2!) + x^3/(3!) + dots.c = sum_(n = 0)^oo x^n/(n!)$], [all $x$],
    [$sin x$], [$x - x^3/(3!) + x^5/(5!) - dots.c = sum_(n = 0)^oo ((-1)^n x^(2n + 1))/((2n + 1)!)$], [all $x$],
    [$cos x$], [$1 - x^2/(2!) + x^4/(4!) - dots.c = sum_(n = 0)^oo ((-1)^n x^(2n))/((2n)!)$], [all $x$],
    [$ln(1 + x)$], [$x - x^2/2 + x^3/3 - dots.c = sum_(n = 1)^oo ((-1)^(n + 1) x^n)/n$], [$-1 < x <= 1$],
    [$arctan x$], [$x - x^3/3 + x^5/5 - dots.c = sum_(n = 0)^oo ((-1)^n x^(2n + 1))/(2n + 1)$], [$-1 <= x <= 1$],
  ))
]

#tipbox(title: "Why the new series is the Taylor series")[
  #set par(justify: false)
  A function can have only one power series centered at $0$. If $f(x) = sum c_n x^n$ on an interval around $0$, then $c_n = display((f^((n)) (0))/(n!))$ (Lesson 4). So any correct way of getting a power series for $f$, however quick, gives *the* Maclaurin series of $f$.
]

== Substitution

To get the series of $e^(-x^2)$, write the series of $e^u$ and put $u = -x^2$ in *every* term. Put parentheses around the whole expression, so the coefficient is raised to the power too: $(3x)^3 = 27x^3$, not $3x^3$.

#example("11.1", [Substitute into a known series])[
  Find the first four nonzero terms and the general term of the Maclaurin series.
  \
  (a) $e^(-x^2)$ #h(2em) (b) $sin(3x)$ #h(2em) (c) $cos(x^2)$

  #sol[ (a) Start from $e^u = 1 + u + display(u^2/(2!) + u^3/(3!)) + dots.c$ and put $u = -x^2$:
  $ e^(-x^2) = 1 - x^2 + x^4/(2!) - x^6/(3!) + dots.c = sum_(n = 0)^oo ((-x^2)^n)/(n!) = sum_(n = 0)^oo ((-1)^n x^(2n))/(n!). $
  The series for $e^u$ is true for every $u$, so this one is true for every $x$.
  \
  (b) Put $u = 3x$ into $sin u = u - display(u^3/(3!) + u^5/(5!) - u^7/(7!)) + dots.c$:
  $ sin(3x) = 3x - (27 x^3)/(3!) + (243 x^5)/(5!) - (2187 x^7)/(7!) + dots.c = 3x - 9/2 x^3 + 81/40 x^5 - 243/560 x^7 + dots.c $
  The general term is $display(((-1)^n (3x)^(2n + 1))/((2n + 1)!) = ((-1)^n 3^(2n + 1) x^(2n + 1))/((2n + 1)!))$, for all $x$.
  \
  (c) Put $u = x^2$ into the cosine series. Since $(x^2)^(2n) = x^(4n)$,
  $ cos(x^2) = 1 - x^4/(2!) + x^8/(4!) - x^12/(6!) + dots.c = sum_(n = 0)^oo ((-1)^n x^(4n))/((2n)!), quad "for all" x. $]
]

When the known series is true only on an interval, the new input must stay in that interval. Write the condition for the *new* input, then solve it for $x$.

#example("11.2", [The interval after a substitution])[
  Find the general term and the interval where the series is true.
  \
  (a) $arctan(2x)$ #h(2em) (b) $ln(1 + x^3)$

  #sol[ (a) Put $u = 2x$ into $arctan u = sum_(n = 0)^oo display(((-1)^n u^(2n + 1))/(2n + 1))$:
  $ arctan(2x) = 2x - (8x^3)/3 + (32 x^5)/5 - dots.c = sum_(n = 0)^oo ((-1)^n 2^(2n + 1) x^(2n + 1))/(2n + 1). $
  The arctangent series is true for $-1 <= u <= 1$. So we need $-1 <= 2x <= 1$, that is, $display(-1/2) <= x <= display(1/2)$. The interval is $[-display(1/2), display(1/2)]$.
  \
  (b) Put $u = x^3$ into $ln(1 + u) = sum_(n = 1)^oo display(((-1)^(n + 1) u^n)/n)$:
  $ ln(1 + x^3) = x^3 - x^6/2 + x^9/3 - dots.c = sum_(n = 1)^oo ((-1)^(n + 1) x^(3n))/n. $
  We need $-1 < x^3 <= 1$. Taking cube roots keeps the order, so $-1 < x <= 1$. The interval is $(-1, 1]$.]
]

#check("11.1")[
  + Find the first four terms and the general term of the Maclaurin series for $e^(x/2)$.
  + Find the first three nonzero terms and the general term of the Maclaurin series for $sin(x^2)$.
  + Find the first three nonzero terms and the general term of the Maclaurin series for $arctan(display(x/3))$, and the interval where it is true.
  + Find the first three nonzero terms and the general term of the Maclaurin series for $ln(1 + 4x^2)$, and the interval where it is true.
]

== Powers of $x$, sums, and products

*Multiplying by $x^k$* raises every power by $k$, and *dividing by $x$* lowers every power by $1$. *Adding or subtracting* two series is done term by term: add the coefficients of the same power. The new series is true wherever both old series are true.

#example("11.3", [Multiply, divide, subtract])[
  Find the general term of the Maclaurin series.
  \
  (a) $x^2 e^x$ #h(2em) (b) $display((sin x)/x)$ #h(2em) (c) $e^x - e^(-x)$

  #sol[ (a) Multiply each term of the $e^x$ series by $x^2$:
  $ x^2 e^x = x^2 + x^3 + x^4/(2!) + x^5/(3!) + dots.c = sum_(n = 0)^oo x^(n + 2)/(n!), quad "for all" x. $
  (b) Divide each term of the sine series by $x$ (for $x != 0$):
  $ (sin x)/x = 1 - x^2/(3!) + x^4/(5!) - dots.c = sum_(n = 0)^oo ((-1)^n x^(2n))/((2n + 1)!). $
  The function $display((sin x)/x)$ is not defined at $0$, but the series gives $1$ there. So the series belongs to the function that equals $display((sin x)/x)$ for $x != 0$ and $1$ at $x = 0$. (This also shows again that $display((sin x)/x) -> 1$ as $x -> 0$.)
  \
  (c) Put $u = -x$ into the $e^u$ series: $e^(-x) = 1 - x + display(x^2/(2!) - x^3/(3!)) + dots.c$ Now subtract term by term. The even powers cancel, and the odd powers double:
  $ e^x - e^(-x) = 2x + (2x^3)/(3!) + (2x^5)/(5!) + dots.c = sum_(n = 0)^oo (2 x^(2n + 1))/((2n + 1)!), quad "for all" x. $]
]

To *multiply two series*, we usually need only the first few terms. Multiply as you would multiply two polynomials, but keep only the powers up to the one you want. Collect each power carefully: every pair of terms whose powers add up to it gives a part of its coefficient.

#example("11.4", [The product of two series])[
  Find the terms up to $x^3$ of the Maclaurin series.
  \
  (a) $e^x sin x$ #h(2em) (b) $display(e^x/(1 - x))$

  #sol[ (a) Use $e^x = 1 + x + display(x^2/2 + x^3/6) + dots.c$ and $sin x = x - display(x^3/6) + dots.c$ Collect each power:
  - $x$: $1 dot x = x$.
  - $x^2$: $x dot x = x^2$.
  - $x^3$: $1 dot (-display(x^3/6)) + display(x^2/2) dot x = (-display(1/6) + display(1/2)) x^3 = display(1/3) x^3$.
  So $e^x sin x = x + x^2 + display(1/3) x^3 + dots.c$
  \
  (b) Write it as the product $e^x dot display(1/(1 - x))$, with $display(1/(1 - x)) = 1 + x + x^2 + x^3 + dots.c$ for $abs(x) < 1$:
  - $x^0$: $1$. #h(1.5em) $x$: $1 + 1 = 2$. #h(1.5em) $x^2$: $1 + 1 + display(1/2) = display(5/2)$.
  - $x^3$: $1 + 1 + display(1/2 + 1/6) = display(8/3)$.
  So $display(e^x/(1 - x)) = 1 + 2x + display(5/2) x^2 + display(8/3) x^3 + dots.c$ for $-1 < x < 1$. (Each coefficient is a partial sum of $1 + 1 + display(1/(2!) + 1/(3!)) + dots.c$)]
]

#check("11.2")[
  + Find the first three nonzero terms and the general term of the Maclaurin series for $x^3 cos x$.
  + Find the first four terms and the general term of the Maclaurin series for $display((e^x - 1)/x)$. What value does the series give at $x = 0$?
  + Find the general term of the Maclaurin series for $display((e^x + e^(-x))/2)$.
  + Find the terms up to $x^3$ of the Maclaurin series for $e^x cos x$.
]

== Limits and high derivatives

Series turn hard limits into easy ones. Near $x = 0$, replace each function by its series, cancel, and divide. Every term that still has an $x$ goes to $0$. This often replaces two or three rounds of L'Hôpital's rule (Handout 4).

#example("11.5", [Limits with series])[
  Find each limit.
  \
  (a) $lim_(x -> 0) (1 - cos x)/x^2$ #h(1.5em) (b) $lim_(x -> 0) (sin x - x)/x^3$ #h(1.5em) (c) $lim_(x -> 0) (e^(2x) - 1 - 2x)/x^2$

  #sol[ (a) $1 - cos x = 1 - (1 - display(x^2/2 + x^4/24) - dots.c) = display(x^2/2 - x^4/24) + dots.c$, so
  $ (1 - cos x)/x^2 = 1/2 - x^2/24 + dots.c -> 1/2. $
  (b) $sin x - x = -display(x^3/6 + x^5/120) - dots.c$, so $display((sin x - x)/x^3) = -display(1/6 + x^2/120) - dots.c -> -display(1/6)$.
  \
  (c) Put $u = 2x$ into the $e^u$ series: $e^(2x) = 1 + 2x + display((4x^2)/2 + (8x^3)/6) + dots.c = 1 + 2x + 2x^2 + display(4/3) x^3 + dots.c$ So
  $ (e^(2x) - 1 - 2x)/x^2 = (2x^2 + 4/3 x^3 + dots.c)/x^2 = 2 + 4/3 x + dots.c -> 2. $]
]

Series also give high derivatives at $0$ with almost no work. The coefficient rule from Lesson 4 says $c_n = display((f^((n)) (0))/(n!))$, so
$ f^((n)) (0) = n! dot c_n = n! dot ("the coefficient of" x^n). $
If the power $x^n$ does not appear in the series, its coefficient is $0$, and $f^((n)) (0) = 0$.

#example("11.6", [The ninth derivative at $0$])[
  Let $f(x) = x^3 e^(x^2)$. Find $f^((9)) (0)$ and $f^((8)) (0)$.

  #sol[ Put $u = x^2$ into the $e^u$ series and multiply by $x^3$:
  $ f(x) = x^3 (1 + x^2 + x^4/(2!) + x^6/(3!) + dots.c) = x^3 + x^5 + x^7/(2!) + x^9/(3!) + dots.c = sum_(n = 0)^oo x^(2n + 3)/(n!). $
  The coefficient of $x^9$ is $display(1/(3!))$ (the term with $2n + 3 = 9$, so $n = 3$). So
  $ f^((9)) (0) = 9! dot 1/(3!) = 362880/6 = 60480. $
  Every power in the series is odd, so $x^8$ does not appear, and $f^((8)) (0) = 0$. (Finding nine derivatives by hand would take a very long time.)]
]

#check("11.3")[
  + Find $display(lim_(x -> 0) (x - arctan x)/x^3)$.
  + Find $display(lim_(x -> 0) (ln(1 + x) - x)/x^2)$.
  + Let $f(x) = x^4 e^(-x)$. Find $f^((7)) (0)$.
  + Let $f(x) = arctan(x^2)$. Find $f^((6)) (0)$ and $f^((7)) (0)$.
]

== Definite integrals and sums of number series

Some functions, like $e^(-x^2)$, have no antiderivative that can be written with the usual functions. But their *series* can be integrated term by term (Lesson 10). When the result is an alternating series that meets the conditions of the alternating series test (AST), the alternating series error bound (Lesson 12 of Handout 11) tells how good the estimate is.

#grid(columns: (1fr, 44%), column-gutter: 12pt, align: horizon, [
#set par(justify: false)
The figure shows $e^(-x^2)$ with its Taylor polynomials of degree $2$, $4$, and $6$ from Example 11.1. On $[0, display(1/2)]$ they are all very close to the curve, so integrating the series there should work well. The shaded area is the integral in Example 11.7.
], fig("t11_gauss", width: 100%, caption: [$y = e^(-x^2)$ (blue) with $P_2$, $P_4$, $P_6$. Shaded: the area from $0$ to $display(1/2)$.]))

#example("11.7", [An integral with no elementary antiderivative])[
  Use the first three nonzero terms of a series to estimate $display(integral_0^(1/2) e^(-x^2) dif x)$. Bound the error, and tell whether the estimate is too big or too small.

  #sol[ This looks again at the series of Example 11.1, now to integrate it. Integrate term by term:
  $ integral_0^(1/2) (1 - x^2 + x^4/2 - x^6/6 + dots.c) dif x = [x - x^3/3 + x^5/10 - x^7/42 + dots.c]_0^(1/2) = 1/2 - 1/24 + 1/320 - 1/5376 + dots.c $
  The first three nonzero terms give
  $ 1/2 - 1/24 + 1/320 = (480 - 40 + 3)/960 = 443/960 approx 0.46146. $
  The general term of this number series is $display((-1)^n/((2n + 1) n!) (1/2)^(2n + 1))$. It alternates, and its sizes are positive, decreasing (the top shrinks and the bottom grows), with limit $0$. So the alternating series error bound applies. The first unused term is $-display(1/5376)$:
  $ abs("error") <= 1/5376 approx 0.00019. $
  The first unused term is negative, so the estimate is *too big*. (A calculator gives $0.46128$.)]
]

Finally, a number series is sometimes one of the six series *at a particular $x$*. Match the pattern, find the $x$, and watch the starting index.

#example("11.8", [Which series, at which $x$?])[
  Find the sum of each series.
  \
  (a) $sum_(n = 1)^oo 3^n/(n!)$ #h(1.5em) (b) $sum_(n = 0)^oo (-1)^n/(3^(2n + 1) (2n + 1)!)$ #h(1.5em) (c) $sum_(n = 1)^oo (-1)^(n + 1)/(n dot 4^n)$

  #sol[ (a) This is $sum display(x^n/(n!))$ with $x = 3$, but it starts at $n = 1$. The full series from $n = 0$ is $e^3$, and its $n = 0$ term is $display(3^0/(0!)) = 1$. So the sum is $e^3 - 1$.
  \
  (b) Write $display(1/3^(2n + 1)) = (display(1/3))^(2n + 1)$. Then the series is $sum display(((-1)^n x^(2n + 1))/((2n + 1)!))$ with $x = display(1/3)$, the sine series. The sum is $sin(display(1/3))$.
  \
  (c) This is the series for $ln(1 + x)$ with $x = display(1/4)$, because $display((1/4)^n) = display(1/4^n)$. The value $display(1/4)$ is inside $(-1, 1]$, so the sum is $ln(1 + display(1/4)) = ln display(5/4)$.]
]

#check("11.4")[
  + Find the sum of $display(sum_(n = 0)^oo 1/(2^n n!))$.
  + Find the sum of $display(sum_(n = 1)^oo (-1)^(n + 1) 2^n/(n dot 3^n))$.
  + Find the sum of $display(sum_(n = 0)^oo (-1)^n/((2n + 1) 3^n))$. (Hint: $3^n = (sqrt(3))^(2n)$, so multiply and divide by $sqrt(3)$.)
  + Integrate the first three nonzero terms of your series for $sin(x^2)$ from Check 11.1 to estimate $display(integral_0^1 sin(x^2) dif x)$. Bound the error.
  + Use the first two nonzero terms of a series to estimate $display(integral_0^(1/2) x e^(-x^3) dif x)$. Is the estimate too big or too small? Explain.
]

#warnbox[
  - *Substituting into only part of a term.* In $sin(3x)$ the cube is $(3x)^3 = 27x^3$, not $3x^3$. Put the whole new input in parentheses.
  - *Keeping the old interval.* After a substitution the interval changes: $arctan(2x)$ needs $-1 <= 2x <= 1$, so it is true only for $abs(x) <= display(1/2)$.
  - *Missing cross terms in a product.* The $x^3$ coefficient of a product collects *every* pair of terms whose powers add up to $3$, not only the first terms of each series.
  - *Forgetting the $n!$.* The coefficient of $x^n$ is $c_n = display((f^((n)) (0))/(n!))$, so $f^((n)) (0) = n! dot c_n$, not $c_n$.
  - *Ignoring the starting index of a number series.* $sum_(n = 1)^oo display(3^n/(n!))$ is $e^3 - 1$, not $e^3$, because the $n = 0$ term $1$ is missing.
]

#practice(11)[
  + Find the first four terms and the general term of the Maclaurin series for $e^(-3x)$.
  + Find the first three nonzero terms and the general term of the Maclaurin series for $x cos(2x)$.
  + Find the general term of the Maclaurin series for $arctan(x^3)$, and the interval where it is true.
  + Find the first three nonzero terms and the general term of the Maclaurin series for $ln(1 + display(x/2))$, and the interval where it is true.
  + Find the first three nonzero terms of the Maclaurin series for $e^(x^2) cos x$.
  + Use series to find $display(lim_(x -> 0) (x sin x)/(1 - cos x))$.
  + Let $f(x) = x^2 arctan x$. Find $f^((5)) (0)$ and $f^((6)) (0)$.
  + Let $f(x) = e^(x^3)$. Find $f^((12)) (0)$ and $f^((13)) (0)$. (You may leave factorials in the answer.)
  + Use series to find $display(lim_(x -> 0) (cos x - e^(-x^2/2))/x^4)$.
  + Use the first two nonzero terms of a series to estimate $display(integral_0^(1/2) ln(1 + x^2) dif x)$. Bound the error, and tell whether the estimate is too big or too small.
  + Find the sum of each series.
    \
    (a) $display(sum_(n = 0)^oo ((-1)^n 4^n)/((2n)!))$ #h(1.5em) (b) $display(sum_(n = 0)^oo (-1)^n/((2n + 1) 2^(2n + 1)))$ #h(1.5em) (c) $display(sum_(n = 1)^oo (-1)^(n + 1) 3^n/(n dot 4^n))$
  + #block(breakable: false)[*AP style.* What is the coefficient of $x^5$ in the Maclaurin series for $sin(2x)$?
    #choices([$-display(4/15)$], [$-display(1/120)$], [$display(2/15)$], [$display(4/15)$])]
  + #block(breakable: false)[*AP style.* What is $display(lim_(x -> 0) (1 - cos(3x))/(x sin x))$?
    #choices([$0$], [$display(3/2)$], [$display(9/2)$], [$9$])]
  + *AP style.* Let $f(x) = display((x - arctan x)/x^3)$ for $x != 0$ and $f(0) = display(1/3)$. (Check 11.3 found the limit of this function at $0$; now we use its series.)
    \
    (a) Find the first three nonzero terms and the general term of the Maclaurin series for $f$.
    \
    (b) Use the series to show that $x = 0$ is a critical point of $f$. Is it a relative maximum, a relative minimum, or neither? Justify your answer.
    \
    (c) Use the first two nonzero terms of the series to estimate $display(integral_0^(1/2) f(x) dif x)$. Show that the estimate differs from the true value by less than $display(1/1000)$.
]
