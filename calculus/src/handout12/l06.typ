#import "tpl.typ": *

#lesson(6, [Power Series], [Goal: read the center and the coefficients of a power series, see it as a function of $x$, find where a geometric power series converges, and use the radius and the interval of convergence.], newpage: false)

== A series with $x$ in it

The Taylor series of Lesson 4 are infinite sums of powers of $x - a$. Many other series have the same shape, even when we do not know which function they come from. They are called power series.

#defbox(title: "Power series")[
  #set par(justify: false)
  A *power series centered at $a$* is a series of the form
  $ sum_(n = 0)^oo c_n (x - a)^n = c_0 + c_1 (x - a) + c_2 (x - a)^2 + c_3 (x - a)^3 + dots.c $
  The number $a$ is the *center*. The numbers $c_0, c_1, c_2, dots$ are the *coefficients*: $c_n$ is the number in front of $(x - a)^n$. When $a = 0$ the series is $sum c_n x^n$.
]

A power series is a *function* of $x$. Each time you choose a number for $x$, you get a series of numbers, like those in Handout 11. That number series converges or diverges. Where it converges, its sum is the value of the function at that $x$.

To find the center, write the power as $(x - a)^n$. For example, $(x + 1)^n = (x - (-1))^n$, so the center is $-1$, not $1$.

#example("6.1", [Center and coefficients])[
  Give the center and the coefficient $c_n$, and write the first four terms.

  (a) $display(sum_(n = 0)^oo (x - 4)^n/(n + 1)^2)$ #h(1.2em) (b) $display(sum_(n = 0)^oo (2^n (x + 1)^n)/(n + 3))$ #h(1.2em) (c) $display(sum_(n = 0)^oo x^n/(n!))$

  #sol[ (a) Center $4$, $c_n = display(1/(n + 1)^2)$. The first four terms ($n = 0, 1, 2, 3$) are
  $ 1 + (x - 4)/4 + (x - 4)^2/9 + (x - 4)^3/16. $
  (b) $(x + 1)^n = (x - (-1))^n$, so the center is $-1$, and $c_n = display(2^n/(n + 3))$. The first four terms are
  $ 1/3 + (2(x + 1))/4 + (4(x + 1)^2)/5 + (8(x + 1)^3)/6 = 1/3 + (x + 1)/2 + (4(x + 1)^2)/5 + (4(x + 1)^3)/3. $
  (c) This is the Maclaurin series of $e^x$ from Lesson 4. Center $0$, $c_n = display(1/(n!))$, first terms $1 + x + display(x^2/2 + x^3/6)$.]
]

#example("6.2", [Putting in numbers])[
  Let $f(x) = display(sum_(n = 0)^oo (x - 4)^n/(n + 1)^2)$, the series of Example 6.1(a). Write the number series for $f(4)$, $f(5)$, $f(3)$ and $f(6)$, and decide whether each converges.

  #sol[ *At $x = 4$* (the center): every term after the first has a factor $0^n = 0$. So $f(4) = 1 + 0 + 0 + dots.c = 1$.
  \
  *At $x = 5$:* $x - 4 = 1$, so the series is $display(sum_(n = 0)^oo 1/(n + 1)^2 = 1 + 1/4 + 1/9 + dots.c)$. This is a $p$-series with $p = 2 > 1$ (start counting at $n + 1 = 1$), so it converges.
  \
  *At $x = 3$:* $x - 4 = -1$, so the series is $display(sum_(n = 0)^oo (-1)^n/(n + 1)^2 = 1 - 1/4 + 1/9 - dots.c)$. Its absolute values form the series at $x = 5$, so it converges absolutely.
  \
  *At $x = 6$:* $x - 4 = 2$, so the series is $display(sum_(n = 0)^oo 2^n/(n + 1)^2)$. The terms $display(2^n/(n + 1)^2)$ grow without bound (an exponential beats a power), so the series diverges by the $n$th term test.
  \
  So this one formula gives a number at some $x$ and no number at others. Lessons 7 and 8 show how to find *all* the $x$ where a power series converges.]
]

#check("6.1")[
  + Give the center and $c_n$ for $display(sum_(n = 0)^oo (x + 3)^n/(2n + 1))$.
  + Write the first four terms of $display(sum_(n = 0)^oo ((n + 1)(x - 1)^n)/2^n)$.
  + Write $display(1 - x/2 + x^2/3 - x^3/4 + dots.c)$ in sigma notation, starting at $n = 0$.
  + Let $h(x) = display(sum_(n = 0)^oo x^n/(n + 2)^2)$. Find $h(0)$. Write the number series for $h(-1)$ and for $h(2)$, and decide whether each converges.
]

== The model example: a geometric power series

The simplest power series has every coefficient equal to $1$:
$ sum_(n = 0)^oo x^n = 1 + x + x^2 + x^3 + dots.c $
For each $x$ this is a geometric series with first term $1$ and common ratio $r = x$ (Lesson 4 of Handout 11). By the geometric series test it converges when $abs(x) < 1$, with sum $display(1/(1 - x))$, and it diverges when $abs(x) >= 1$. So
$ sum_(n = 0)^oo x^n = 1/(1 - x) quad "for" -1 < x < 1, $
and at $x = 1$ ($1 + 1 + 1 + dots.c$) and at $x = -1$ ($1 - 1 + 1 - dots.c$) it diverges. Lesson 9 turns this fact around and uses it to write other functions as power series. Here we only use it to see *where* a series converges.

#keybox(title: "Geometric power series")[
  #set par(justify: false)
  If a power series can be written as $1 + r + r^2 + r^3 + dots.c$, where $r$ is an expression in $x$, it converges exactly when $abs(r) < 1$, and then its sum is $display(1/(1 - r))$. Where $abs(r) >= 1$ it diverges, and this includes both endpoints.
]

#example("6.3", [Center $2$])[
  For which $x$ does $display(sum_(n = 0)^oo ((x - 2)/5)^n)$ converge? Find its sum, and check it at $x = 4$.

  #sol[ The common ratio is $r = display((x - 2)/5)$. The series converges when
  $ abs((x - 2)/5) < 1 quad <=> quad abs(x - 2) < 5 quad <=> quad -3 < x < 7. $
  At $x = 7$ and $x = -3$, $r = 1$ and $r = -1$, so the series diverges there (its terms do not go to $0$). For $-3 < x < 7$ the sum is
  $ 1/(1 - (x - 2) \/ 5) = 5/(5 - (x - 2)) = 5/(7 - x). $
  *Check at $x = 4$:* the series is $sum (display(2/5))^n = display(1/(1 - 2 \/ 5) = 5/3)$, and the formula gives $display(5/(7 - 4) = 5/3)$.]
]

#example("6.4", [Only even powers])[
  For which $x$ does $display(sum_(n = 0)^oo x^(2n)/9^n = 1 + x^2/9 + x^4/81 + dots.c)$ converge? Find its sum.

  #sol[ Write $display(x^(2n)/9^n = (x^2/9)^n)$. This is geometric with $r = display(x^2/9)$. It converges when
  $ x^2/9 < 1 quad <=> quad x^2 < 9 quad <=> quad abs(x) < 3, $
  that is, for $-3 < x < 3$. At $x = plus.minus 3$, $r = 1$ and the series is $1 + 1 + 1 + dots.c$, which diverges. For $abs(x) < 3$ the sum is
  $ 1/(1 - x^2 \/ 9) = 9/(9 - x^2). $
  The odd powers are missing, so their coefficients are $0$. The series is still a power series centered at $0$.]
]

#check("6.2")[
  + For which $x$ does $display(sum_(n = 0)^oo ((x + 3)/2)^n)$ converge? Find its sum.
  + For which $x$ does $display(sum_(n = 0)^oo ((-1)^n (x + 1)^n)/4^n)$ converge? Find its sum.
  + For which $x$ does $display(sum_(n = 0)^oo 4^n (x - 1)^n)$ converge? Find its sum.
  + For which $x$ does $display(sum_(n = 0)^oo ((-1)^n x^(2n))/4^n)$ converge? Find its sum.
  + A student puts $x = 2$ into $display(sum_(n = 0)^oo x^n = 1/(1 - x))$ and writes $1 + 2 + 4 + 8 + dots.c = -1$. What is wrong?
]

== The radius and the interval of convergence

In every example so far, the series converged on an interval centered at its center. This is always true. It is the main fact about power series.

#keybox(title: "Where a power series converges")[
  #set par(justify: false)
  For a power series $sum_(n = 0)^oo c_n (x - a)^n$, exactly one of these is true:
  + It converges only at $x = a$.
  + It converges for every $x$.
  + There is a number $R > 0$ such that it converges (absolutely) when $abs(x - a) < R$ and diverges when $abs(x - a) > R$. At the two *endpoints* $x = a - R$ and $x = a + R$ it may converge or diverge: each endpoint must be checked on its own.
]

#grid(columns: (1fr, 40%), column-gutter: 14pt, align: horizon, [
#set par(justify: false)
#defbox(title: "Radius and interval of convergence")[
  #set par(justify: false)
  The *radius of convergence* is $R = 0$ in case 1, $R = oo$ in case 2, and the number $R$ in case 3. The *interval of convergence* is the set of all $x$ where the series converges.
]
], fig("t06_cases", width: 100%, caption: [The three cases.]))

In case 3 the interval of convergence runs from $a - R$ to $a + R$, so its midpoint is the center and $R$ is *half* its length. Since the endpoints are tested separately, the interval can have one of four shapes: $(a - R, a + R)$, $[a - R, a + R)$, $(a - R, a + R]$ or $[a - R, a + R]$. For a geometric power series both endpoints always fail, so its interval is open.

#fig("t06_radius", width: 60%, caption: [Inside the interval of convergence the series converges; outside it diverges; the endpoints need their own test.])

*Taylor series are power series.* Lesson 4 stated that the Maclaurin series of $e^x$, $sin x$ and $cos x$ equal the function for every $x$. So these three series have $R = oo$, and their interval of convergence is $(-oo, oo)$.

#example("6.5", [One series for each case])[
  Give the radius and the interval of convergence.

  (a) $display(sum_(n = 0)^oo ((x - 2)/5)^n)$ #h(1.2em) (b) $display(sum_(n = 0)^oo x^n/(n!))$ #h(1.2em) (c) $display(sum_(n = 1)^oo n^n x^n)$

  #sol[ (a) By Example 6.3 it converges exactly for $-3 < x < 7$. The center is $2$, so $R = 5$, and the interval is $(-3, 7)$.
  \
  (b) This is the series of $e^x$, which converges for every $x$: $R = oo$, interval $(-oo, oo)$.
  \
  (c) At $x = 0$ every term is $0$, so the series converges. Now fix any $x != 0$. The term is $n^n x^n = (n x)^n$. Once $n > display(1/abs(x))$ we have $abs(n x) > 1$, so $abs((n x)^n) > 1$. The terms do not go to $0$, so the series diverges by the $n$th term test. It converges only at $x = 0$: $R = 0$.]
]

#example("6.6", [What can we say from two facts?])[
  A power series $sum_(n = 0)^oo c_n (x - 3)^n$ converges at $x = 7$ and diverges at $x = -2$. What can you say about its radius $R$? Does it converge at $x = 0$? At $x = 9$? At $x = 8$? At $x = -1$?

  #sol[ The center is $3$. The point $x = 7$ is at distance $4$ from the center. If $R$ were less than $4$, the series would diverge at $x = 7$. So $R >= 4$. The point $x = -2$ is at distance $5$. If $R$ were more than $5$, the series would converge at $x = -2$. So $R <= 5$. Together, $4 <= R <= 5$.
  - $x = 0$: distance $3 < 4 <= R$, so it *converges*.
  - $x = 9$: distance $6 > 5 >= R$, so it *diverges*.
  - $x = 8$: distance $5$. If $R < 5$ it diverges; if $R = 5$ it is an endpoint. *We cannot tell.*
  - $x = -1$: distance $4$. If $R > 4$ it converges; if $R = 4$ it is an endpoint, and the other endpoint $x = 7$ tells us nothing about it. *We cannot tell.*]
]

#check("6.3")[
  + A power series centered at $0$ has radius $R = 2$. At which of $x = 1$, $x = -1.5$, $x = 3$, $x = -2$ must it converge, must it diverge, or can we not tell?
  + A power series $sum c_n (x - a)^n$ has interval of convergence $[-6, 2)$. Find $a$ and $R$. Does it converge at $x = 2$? At $x = -6$? At $x = 1$?
  + Explain why every power series $sum_(n = 0)^oo c_n (x - 5)^n$ converges at $x = 5$. What is its sum there?
  + A power series $sum c_n x^n$ converges at $x = -4$ and diverges at $x = 6$. What can you say about $R$? Decide at $x = 3$, $x = 7$, $x = -5$ and $x = 5$.
  + Could the interval of convergence of a power series centered at $2$ be $[0, 3)$? Explain.
]

#warnbox[
  - *Reading the center with the wrong sign.* In $(x + 3)^n$ the center is $-3$.
  - *Using the sum formula outside the interval.* $display(1/(1 - x))$ equals $sum x^n$ only for $-1 < x < 1$. At $x = 2$ the formula gives $-1$, but the series diverges.
  - *Assuming both endpoints behave the same.* Convergence at $a + R$ says nothing about $a - R$. Test each endpoint on its own.
  - *Calling the length of the interval the radius.* $R$ is the distance from the center to an endpoint, half the length of the interval.
  - *Forgetting the center.* Every power series converges at its center, to $c_0$. "$R = 0$" means it converges there and nowhere else.
]

#practice(6)[
  + Give the center and the first four terms of $display(sum_(n = 0)^oo (x - 6)^n/(n + 2))$.
  + Write $display(1 + 2(x + 1) + 3(x + 1)^2 + 4(x + 1)^3 + dots.c)$ in sigma notation, starting at $n = 0$. What is the center?
  + Let $g(x) = display(sum_(n = 0)^oo (x - 3)^n/(2^n + 1))$. (a) Find $g(3)$. (b) Does the number series for $g(4)$ converge? (c) Does the one for $g(5)$ converge? Give a test for each.
  + For which $x$ does $display(sum_(n = 0)^oo ((2 - x)/3)^n)$ converge? Find its sum.
  + For which $x$ does $display(sum_(n = 0)^oo (-1)^n 5^n x^n)$ converge? Find its sum.
  + For which $x$ does $display(sum_(n = 0)^oo 2^n x^(2n))$ converge? Give the radius and the sum.
  + For which $x$ does $display(sum_(n = 0)^oo x^(2n + 1)/4^n)$ converge? Find its sum. (Hint: take out one factor $x$.)
  + A power series $sum c_n (x + 1)^n$ converges at $x = 3$ and diverges at $x = -7$. What can you say about $R$? Decide at $x = 2$, $x = 6$, $x = -5$ and $x = -6$.
  + A power series has interval of convergence $(-2, 8]$. Find its center and radius. Explain why it cannot be a geometric series $sum r^n$ with $r$ a multiple of $(x - a)$.
  + Show that $display(sum_(n = 0)^oo 2^(n^2) x^n)$ converges only at $x = 0$. (Hint: write the term as $(2^n x)^n$.)
  + Show that $display(sum_(n = 1)^oo x^n/n^n)$ converges for every $x$. (Hint: once $n >= 2abs(x)$, compare $abs(x/n)^n$ with $(display(1/2))^n$.)
  + #block(breakable: false)[*AP style.* What is the interval of convergence of $display(sum_(n = 0)^oo ((x + 2)/3)^n)$?
    #choices([$(-5, 1)$], [$[-5, 1]$], [$(-1, 5)$], [$(-3, 3)$])]
  + #block(breakable: false)[*AP style.* A power series $sum c_n (x - 2)^n$ converges at $x = 5$. Which of these must be true?
    #choices2([It converges at $x = -1$.], [It converges at $x = 0$.], [It diverges at $x = 6$.], [It converges at $x = 6$.])]
  + *AP style.* Let $f(x) = display(sum_(n = 0)^oo (x - 1)^(2n)/4^n)$.
    (a) Write the first three terms and the general term. What is the center?
    (b) Find the interval of convergence. Justify what happens at each endpoint.
    (c) Find a formula for $f(x)$ on that interval, and use it to find $f(2)$.
    (d) Check your value of $f(2)$ by summing the number series for $f(2)$ directly.
]
