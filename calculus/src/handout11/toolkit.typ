#import "tpl.typ": *

#part([Toolkit: What You Need Before You Start], about: [The rules from Handouts 1 to 10 that this handout uses again and again. Come back to these pages whenever a step looks unfamiliar.])

== Limits at infinity (Handout 1, Lesson 8)

Most questions in this handout ask what happens to an expression when $n$ gets very large. For a *rational expression* (a polynomial divided by a polynomial), compare the highest powers on top and bottom.

#align(center, table(
  columns: (auto, auto, auto),
  align: (left + horizon, center + horizon, left + horizon),
  inset: (x: 9pt, y: 6pt),
  stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if y == 0 { accent-light } else { none },
  [*Degrees*], [*Limit as $x -> oo$*], [*Example*],
  [top lower than bottom], [$0$], [$display((3x + 1)/(x^2 + 4)) -> 0$],
  [top equal to bottom], [ratio of leading coefficients], [$display((2x^2 - x)/(5x^2 + 3)) -> display(2/5)$],
  [top higher than bottom], [$oo$ or $-oo$], [$display((x^3 + 1)/(4x^2)) -> oo$],
))

The same idea works with roots: keep only the *dominant* (largest) term of the top and of the bottom. For example, $sqrt(9x^2 + 1) approx 3x$ when $x$ is large, so
$ lim_(x -> oo) (sqrt(9x^2 + 1))/(2x - 5) = 3/2. $
Two more limits to know: $display(1/x^p) -> 0$ for every $p > 0$, and $e^(-x) -> 0$.

== L'Hôpital's rule (Handout 4, Lesson 10)

If $display(f(x)/g(x))$ has the form $display(0/0)$ or $display(oo/oo)$ as $x -> oo$, then
$ lim_(x -> oo) f(x)/g(x) = lim_(x -> oo) (f'(x))/(g'(x)) $
when the right side exists. Use it again if the new fraction has the same form. Examples:
$ lim_(x -> oo) (ln x)/x = lim_(x -> oo) (1/x)/1 = 0, quad quad lim_(x -> oo) x^2/e^x = lim_(x -> oo) (2x)/e^x = lim_(x -> oo) 2/e^x = 0. $

*Growth of the standard functions.* For large $x$, every power of $x$ beats $ln x$, and every exponential $b^x$ with $b > 1$ beats every power of $x$:
$ lim_(x -> oo) (ln x)/x^p = 0 quad (p > 0), quad quad lim_(x -> oo) x^p/b^x = 0 quad (b > 1). $
Lesson 2 adds factorials to this list.

== The squeeze theorem (Handout 1, Lesson 7)

If $g(x) <= f(x) <= h(x)$ and $g$ and $h$ have the same limit $L$, then $f$ also has the limit $L$. It is useful with $sin$ and $cos$, because $-1 <= sin x <= 1$ and $-1 <= cos x <= 1$. For example, $display(-1/x <= (sin x)/x <= 1/x)$ for $x > 0$, and both outer limits are $0$, so $display((sin x)/x) -> 0$ as $x -> oo$.

== Exponents, logarithms, and factorials

- $a^(n + 1) = a dot a^n$, #h(0.5em) $display(a^(n + 1)/a^n) = a$, #h(0.5em) $a^n b^n = (a b)^n$, #h(0.5em) $display(a^n/b^n = (a/b)^n)$, #h(0.5em) $a^(-n) = display(1/a^n)$.
- $(-1)^n$ is $1$ when $n$ is even and $-1$ when $n$ is odd. Also $(-1)^(2n) = 1$ and $(-1)^(n + 1) = -(-1)^n$.
- $ln(a b) = ln a + ln b$, #h(0.5em) $ln(a/b) = ln a - ln b$, #h(0.5em) $ln(a^k) = k ln a$, #h(0.5em) $ln 1 = 0$, #h(0.5em) $e^(ln a) = a$.
- *Factorial:* for a whole number $n >= 1$, $n! = n (n - 1) (n - 2) dots.c 3 dot 2 dot 1$, the product of the whole numbers from $1$ to $n$. So $1! = 1$, $2! = 2$, $3! = 6$, $4! = 24$, $5! = 120$, and by agreement $0! = 1$. Lesson 1 shows how to simplify them.

== Summation notation (Handout 6, Lesson 4)

The Greek letter $sum$ (sigma) means "add up". The letter under it is the *index*; it runs through the whole numbers from the bottom value to the top value.
$ sum_(k = 1)^4 k^2 = 1^2 + 2^2 + 3^2 + 4^2 = 30, quad quad sum_(k = 0)^3 2^k = 1 + 2 + 4 + 8 = 15. $
Constants come out of a sum: $display(sum_(k = 1)^n c a_k = c sum_(k = 1)^n a_k)$, and a sum of two expressions splits into two sums. Lesson 3 lets the top value be $oo$.

== Partial fractions (Handout 9, Lessons 3 and 4)

A fraction whose bottom factors into different linear factors splits into simpler fractions. For example,
$ 1/(n(n + 1)) = A/n + B/(n + 1), quad 1 = A(n + 1) + B n. $
Put $n = 0$: $A = 1$. Put $n = -1$: $B = -1$. So $display(1/(n(n + 1)) = 1/n - 1/(n + 1))$. Lesson 3 uses this to add up *telescoping* series.

== Integrals: substitution, parts, and improper integrals

- *$u$-substitution* (Handout 6): $display(integral x e^(-x^2) dif x)$ with $u = -x^2$, $dif u = -2x dif x$ gives $-display(1/2) e^(-x^2) + C$.
- *Integration by parts* (Handout 9, Lessons 1 and 2): $integral u dif v = u v - integral v dif u$. For example, $integral x e^(-x) dif x = -x e^(-x) - e^(-x) + C$.
- *Improper integrals* (Handout 9, Lesson 5): an integral to $oo$ is a limit,
  $ integral_1^oo f(x) dif x = lim_(b -> oo) integral_1^b f(x) dif x. $
  It *converges* if this limit is a finite number and *diverges* otherwise.
- *The $p$-integral* (Handout 9, Lesson 5): $display(integral_1^oo 1/x^p dif x)$ converges (to $display(1/(p - 1))$) if $p > 1$ and diverges if $p <= 1$. For example, $display(integral_1^oo 1/x^2 dif x = 1)$, while $display(integral_1^oo 1/x dif x = lim_(b -> oo) ln b = oo)$.
- Two more you will meet: $display(integral 1/(1 + x^2) dif x = arctan x + C)$ (and $arctan x -> display(pi/2)$ as $x -> oo$), and $display(integral 1/(x ln x) dif x = ln(ln x) + C)$ (with $u = ln x$).

== Increasing and decreasing (Handout 5)

A function is *decreasing* on an interval where $f'(x) < 0$. Several tests in this handout need the terms of a series to get smaller. If $a_n = f(n)$ and $f'(x) < 0$ for $x >= 1$, then $a_1 > a_2 > a_3 > dots.c$. For example, $f(x) = display(x/(x^2 + 1))$ has
$ f'(x) = ((x^2 + 1) - x dot 2x)/(x^2 + 1)^2 = (1 - x^2)/(x^2 + 1)^2 < 0 quad "for" x > 1. $

== Calculator use

On #calc questions, write the expression you evaluate, then give the answer to three decimal places. Most questions in this handout need no calculator. A calculator helps to add up the first few terms of a series, but it can never tell you whether an *infinite* series converges: that always needs a test.
