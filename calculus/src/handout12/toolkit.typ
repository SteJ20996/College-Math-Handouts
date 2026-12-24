#import "tpl.typ": *

#part([Toolkit: What You Need Before You Start], about: [The rules from Handouts 1 to 11 that this handout uses again and again. Come back to these pages whenever a step looks unfamiliar.])

== Derivatives you must know (Handouts 2 and 3)

#align(center, table(
  columns: (auto, auto, auto, auto),
  align: (center + horizon, center + horizon, center + horizon, center + horizon),
  inset: (x: 10pt, y: 6pt),
  stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if y == 0 { accent-light } else { none },
  [*$f(x)$*], [*$f'(x)$*], [*$f(x)$*], [*$f'(x)$*],
  [$x^p$], [$p x^(p - 1)$], [$e^x$], [$e^x$],
  [$sin x$], [$cos x$], [$e^(k x)$], [$k e^(k x)$],
  [$cos x$], [$-sin x$], [$ln x$], [$display(1/x)$],
  [$display(1/(1 - x))$], [$display(1/(1 - x)^2)$], [$arctan x$], [$display(1/(1 + x^2))$],
))

*The chain rule.* The derivative of $f(g(x))$ is $f'(g(x)) dot g'(x)$. For example, the derivative of $sin(3x)$ is $3 cos(3x)$, and the derivative of $(1 + x)^(1/2)$ is $display(1/2) (1 + x)^(-1/2)$.

== Higher derivatives and patterns

The second derivative $f''$ is the derivative of $f'$, the third derivative $f'''$ is the derivative of $f''$, and from the fourth on we write $f^((4)), f^((5)), dots$ with the number in parentheses (so it does not look like a power). In this handout we often need many derivatives at one point, so look for a *pattern*:

- $f(x) = e^(2x)$: #h(0.4em) $f' = 2 e^(2x)$, #h(0.3em) $f'' = 4 e^(2x)$, #h(0.3em) $f''' = 8 e^(2x)$, so $f^((n)) (x) = 2^n e^(2x)$.
- $f(x) = sin x$: #h(0.4em) $cos x$, $-sin x$, $-cos x$, $sin x$, and then the cycle of four repeats.
- $f(x) = 1/x = x^(-1)$: #h(0.4em) $f' = -x^(-2)$, #h(0.3em) $f'' = 2 x^(-3)$, #h(0.3em) $f''' = -6 x^(-4)$, #h(0.3em) $f^((4)) = 24 x^(-5)$. The numbers are $1, 2, 6, 24$, which are factorials, and the signs switch.

== Factorials

For a whole number $n >= 1$, $n! = n (n - 1) (n - 2) dots.c 2 dot 1$, and by agreement $0! = 1$.

#align(center, table(
  columns: 9,
  align: center + horizon,
  inset: (x: 8pt, y: 5pt),
  stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if x == 0 { accent-light } else { none },
  [$n$], [$0$], [$1$], [$2$], [$3$], [$4$], [$5$], [$6$], [$7$],
  [$n!$], [$1$], [$1$], [$2$], [$6$], [$24$], [$120$], [$720$], [$5040$],
))

Simplify by writing the larger factorial down to the smaller one: $(n + 1)! = (n + 1) dot n!$, so
$ ((n + 1)!)/(n!) = n + 1, quad quad ((2n + 2)!)/((2n)!) = (2n + 2)(2n + 1), quad quad (n!)/((n + 1)!) = 1/(n + 1). $
Watch out: $(2n)!$ is not $2 dot n!$. For example, $(2 dot 3)! = 720$ but $2 dot 3! = 12$.

== The tangent line approximation (Handout 4)

Near $x = a$ a smooth curve looks like its tangent line, so
$ f(x) approx f(a) + f'(a)(x - a). $
For example, with $f(x) = sqrt(x)$ and $a = 9$: $sqrt(9.2) approx 3 + display(1/6) (0.2) approx 3.033$. If the graph is *concave up* near $a$ ($f'' > 0$), the tangent line lies below the curve and the estimate is too small; if it is *concave down* ($f'' < 0$), the estimate is too big. Lesson 1 starts from this idea and improves it.

== Geometric series (Handout 11, Lesson 4)

A geometric series has a first term $a$ and a common ratio $r$:
$ a + a r + a r^2 + a r^3 + dots.c = sum_(n = 0)^oo a r^n = a/(1 - r) quad "when" abs(r) < 1. $
If $abs(r) >= 1$, the series diverges. For example, $display(1 + 1/4 + 1/16 + dots.c = 1/(1 - 1/4) = 4/3)$. Lessons 6, 9 and 10 use this formula with an $x$ inside $r$.

== Absolute value inequalities

$abs(x - a) < R$ means "the distance from $x$ to $a$ is less than $R$", so
$ abs(x - a) < R quad <==> quad a - R < x < a + R. $
For example, $abs(x - 3) < 2$ means $1 < x < 5$, and $abs(2x + 1) < 1$ means $-1 < 2x + 1 < 1$, that is, $-1 < x < 0$.

== The convergence tests of Handout 11

#align(center, table(
  columns: (auto, 1fr),
  align: (left + horizon, left + horizon),
  inset: (x: 8pt, y: 6pt),
  stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if y == 0 { accent-light } else { none },
  [*Test*], [*What it says*],
  [$n$th term test], [If $lim_(n -> oo) a_n != 0$ (or the limit does not exist), $sum a_n$ diverges. If the limit is $0$, the test says nothing.],
  [geometric series], [$sum a r^n$ converges when $abs(r) < 1$ and diverges when $abs(r) >= 1$.],
  [$p$-series test], [$sum display(1/n^p)$ converges when $p > 1$ and diverges when $p <= 1$.],
  [comparison tests], [Compare a positive series with a $p$-series or a geometric series (directly, or with the limit of the ratio of terms).],
  [alternating series test (AST)], [If the signs alternate, the sizes $b_n$ decrease, and $b_n -> 0$, then $sum (-1)^n b_n$ converges.],
  [ratio test], [Let $L = lim_(n -> oo) abs(a_(n + 1)/a_n)$. If $L < 1$ the series converges absolutely; if $L > 1$ it diverges; if $L = 1$ the test says nothing.],
))

A series *converges absolutely* if $sum abs(a_n)$ converges. It *converges conditionally* if $sum a_n$ converges but $sum abs(a_n)$ diverges. The alternating harmonic series $1 - display(1/2 + 1/3 - 1/4) + dots.c$ converges conditionally (its sum is $ln 2$).

== The alternating series error bound (Handout 11, Lesson 12)

If an alternating series meets the conditions of the AST, its sum $S$ and its partial sum $S_n$ satisfy
$ abs(S - S_n) <= b_(n + 1), $
the size of the *first unused term*. Also $S$ lies between $S_n$ and $S_(n + 1)$, so if the first unused term is positive, $S_n$ is too small, and if it is negative, $S_n$ is too big. Lessons 5, 11 and 12 use this bound again.

== Two more tools from Handouts 4 and 6

- *L'Hôpital's rule* (Handout 4): if $display(f(x)/g(x))$ has the form $display(0/0)$ as $x -> 0$, then $display(lim f(x)/g(x) = lim (f'(x))/(g'(x)))$ when the right side exists. For example, $display(lim_(x -> 0) (e^x - 1)/x = lim_(x -> 0) e^x/1 = 1)$. Lesson 11 finds limits like this one with series instead.
- *Integrals of powers* (Handout 6): $display(integral x^n dif x = x^(n + 1)/(n + 1) + C)$ for $n != -1$, and a polynomial is integrated one term at a time:
$ integral_0^x (1 - t + t^2) dif t = x - x^2/2 + x^3/3. $
  Lesson 10 does the same thing with a series that never ends.

== Writing out a sum with powers of $x$

In this handout the terms of a series often hold a power of $x$. Write out the first terms by putting in $n = 0, 1, 2, dots$ one at a time, and use $x^0 = 1$ (also when $x = 0$) and $0! = 1$:
$ sum_(n = 0)^oo ((-1)^n x^n)/(2^n) = 1 - x/2 + x^2/4 - x^3/8 + dots.c, quad quad sum_(n = 1)^oo x^(2n)/n = x^2 + x^4/2 + x^6/3 + dots.c $
The same series can be written with another starting index. Replacing $n$ by $n - 1$ moves the start up by one:
$ sum_(n = 0)^oo x^(n + 1)/(n + 1) = sum_(n = 1)^oo x^n/n = x + x^2/2 + x^3/3 + dots.c $
Always check a new form by writing out its first two or three terms.

== Calculator use

On #calc questions, write the expression you evaluate, then give the answer to three decimal places. Use radian mode. Most questions in this handout need no calculator: the numbers in error bounds are chosen so that they are easy to work out by hand.
