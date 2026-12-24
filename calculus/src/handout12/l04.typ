#import "tpl.typ": *

#lesson(4, [Taylor and Maclaurin Series], [Goal: write the Taylor series of a function from its derivatives, know the series for $e^x$, $sin x$ and $cos x$, write the general term, and move between coefficients and derivatives.], newpage: false)

== From polynomials to series

A Taylor polynomial stops at some degree $n$. Lessons 1 to 3 showed that a higher degree usually gives a better estimate. So what happens if we never stop? Then we get an infinite series (Handout 11) whose terms are powers of $(x - a)$.

#defbox(title: "Taylor series and Maclaurin series")[
  #set par(justify: false)
  Let $f$ have derivatives of all orders at $x = a$. The *Taylor series* of $f$ centered at $a$ is
  $ sum_(n = 0)^oo (f^((n)) (a))/(n!) (x - a)^n = f(a) + f'(a) (x - a) + (f''(a))/(2!) (x - a)^2 + (f'''(a))/(3!) (x - a)^3 + dots.c $
  The number $c_n = display((f^((n)) (a))/(n!))$ is the *coefficient* of $(x - a)^n$. When the center is $a = 0$, the series is called the *Maclaurin series* of $f$.
]

The Taylor polynomials are the *partial sums* of the Taylor series: if we keep the terms up to $(x - a)^n$, we get exactly $P_n (x)$. The expression $c_n (x - a)^n$ is the *general term* (or the $n$th term). It is a formula that gives every term of the series when we put in $n = 0$, $n = 1$, $n = 2$, and so on. To find a Taylor series, we find a pattern in the derivatives and write the general term.

#example("4.1", [The Maclaurin series of $e^x$])[
  Find the Maclaurin series of $f(x) = e^x$.

  #sol[ Every derivative of $e^x$ is $e^x$ (Lesson 1). So $f^((n)) (0) = e^0 = 1$ for every $n$, and every coefficient is $c_n = display(1/(n!))$:
  $ e^x quad "has the Maclaurin series" quad sum_(n = 0)^oo x^n/(n!) = 1 + x + x^2/(2!) + x^3/(3!) + x^4/(4!) + dots.c $
  The polynomials $P_1$, $P_2$, $P_3$ of Lesson 1 are its first partial sums.]
]

#example("4.2", [The Maclaurin series of $sin x$ and $cos x$])[
  Find the Maclaurin series of $sin x$ and of $cos x$, and write each with a general term.

  #sol[ The derivatives of $sin x$ repeat in a cycle of four:
  #vtable(
    ([$n$], [$0$], [$1$], [$2$], [$3$], [$4$], [$5$]),
    ([$f^((n)) (x)$], [$sin x$], [$cos x$], [$-sin x$], [$-cos x$], [$sin x$], [$cos x$]),
    ([$f^((n)) (0)$], [$0$], [$1$], [$0$], [$-1$], [$0$], [$1$]),
  )
  The even-numbered values are $0$, so only odd powers appear, and their signs alternate:
  $ sin x: quad x - x^3/(3!) + x^5/(5!) - x^7/(7!) + dots.c = sum_(n = 0)^oo (-1)^n x^(2n + 1)/((2n + 1)!). $
  *General term.* The odd numbers $1, 3, 5, dots$ are $2n + 1$ for $n = 0$, $1$, $2$, and so on. The factorial matches the power. The signs $+, -, +, dots$ are $(-1)^n$, which is $+1$ when $n = 0$.
  \
  For $cos x$ the values $f^((n)) (0)$ are $1, 0, -1, 0, 1, dots$, so only even powers appear:
  $ cos x: quad 1 - x^2/(2!) + x^4/(4!) - x^6/(6!) + dots.c = sum_(n = 0)^oo (-1)^n x^(2n)/((2n)!). $
  The even numbers $0, 2, 4, dots$ are $2n$.]
]

#tipbox(title: "Writing the general term")[
  #set par(justify: false)
  + *Powers.* All powers: $x^n$. Odd powers only: $x^(2n + 1)$. Even powers only: $x^(2n)$. Every third power: $x^(3n)$.
  + *Signs.* Alternating, first term positive: $(-1)^n$. Alternating, first term negative: $(-1)^(n + 1)$. (If the index starts at $n = 1$ and the first term is positive, use $(-1)^(n + 1)$.)
  + *Check.* Put $n = 0, 1, 2$ into your formula and compare with the first three terms.
]

#keybox(title: "Three Maclaurin series to know")[
  #set par(justify: false)
  For *every* real number $x$:
  $ e^x = sum_(n = 0)^oo x^n/(n!), quad quad sin x = sum_(n = 0)^oo (-1)^n x^(2n + 1)/((2n + 1)!), quad quad cos x = sum_(n = 0)^oo (-1)^n x^(2n)/((2n)!). $
]

#check("4.1")[
  + In the Maclaurin series of $sin x$, what is the coefficient of $x^7$? Of $x^8$?
  + Write the general term of $display(1 + x^2/(2!) + x^4/(4!) + x^6/(6!) + dots.c)$ and the sum in sigma notation.
  + Write the general term of $display(x + x^3/(3!) + x^5/(5!) + x^7/(7!) + dots.c)$ and the sum in sigma notation.
  + Write $display(x - x^2/(2!) + x^3/(3!) - x^4/(4!) + dots.c)$ in sigma notation with the index starting at $n = 1$.
  + Write $display(1 - 2x + (4x^2)/(2!) - (8x^3)/(3!) + dots.c)$ in sigma notation.
]

== Does the series equal the function?

The keybox says that each of the three series *equals* its function for every $x$. Here is the reason for $e^x$. Fix a number $x$. The difference between $e^x$ and the partial sum $P_n (x)$ is the error $R_n (x)$ of Lesson 3. For $z$ between $0$ and $x$ we have $e^z <= e^(abs(x))$, so the Lagrange error bound with $M = e^(abs(x))$ gives
$ abs(e^x - P_n (x)) <= e^(abs(x)) dot abs(x)^(n + 1)/((n + 1)!). $
Now let $n -> oo$. The number $e^(abs(x))$ does not change, and $display(abs(x)^(n + 1)/((n + 1)!)) -> 0$ because factorials grow faster than powers (Lesson 2 of Handout 11). So the error goes to $0$, the partial sums $P_n (x)$ go to $e^x$, and the series converges to $e^x$. For $sin x$ and $cos x$ the same steps work with $M = 1$.

#floatfig("t04_cos", width: 88%, caption: [$cos x$ (black) and its Maclaurin polynomials $P_2$, $P_4$, $P_6$, $P_8$, $P_(10)$. Each one hugs $cos x$ on a wider interval.])

The figure shows this for $cos x$. Each partial sum follows $cos x$ closely near $0$ and then leaves. As the degree grows, the interval where it hugs $cos x$ gets wider. Every $x$ is reached in the end.

*Two famous sums.* Put $x = 1$ into the series of $e^x$:
$ e = sum_(n = 0)^oo 1/(n!) = 1 + 1 + 1/(2!) + 1/(3!) + 1/(4!) + dots.c approx 2.71828. $
Handout 11 showed that this series converges. Now we know its sum. In the same way, putting $x = 1$ into the series of $cos x$ explains the fact "$1 - display(1/(2!) + 1/(4!) - dots.c) = cos 1$" that Handout 11 used.

#tipbox(title: "A function and its Taylor series")[
  #set par(justify: false)
  We can always *write down* the Taylor series of a function that has all its derivatives. But the series equals $f(x)$ only for the $x$-values where the series converges *and* the error $R_n (x)$ goes to $0$. For $e^x$, $sin x$ and $cos x$ this is every $x$. For other functions it may be only some $x$-values. For example, we will see that the Maclaurin series $1 + x + x^2 + dots.c$ of $display(1/(1 - x))$ converges only for $-1 < x < 1$. Lessons 6 to 8 show how to find where a series converges.
]

== Taylor series with center $a != 0$

The steps are the same at any center: find $f^((n)) (a)$, divide by $n!$, and keep $(x - a)^n$ as it is. Do not multiply out the powers of $(x - a)$.

#example("4.3", [Two series centered at $a != 0$])[
  (a) Find the Taylor series of $e^x$ centered at $a = 2$.
  \
  (b) Find the first four nonzero terms and the general term of the Taylor series of $cos x$ centered at $a = pi$.

  #sol[ (a) Every derivative of $e^x$ is $e^x$, so $f^((n)) (2) = e^2$ for every $n$:
  $ sum_(n = 0)^oo e^2/(n!) (x - 2)^n = e^2 + e^2 (x - 2) + e^2/(2!) (x - 2)^2 + e^2/(3!) (x - 2)^3 + dots.c $
  (b) The derivatives of $cos x$ are $cos x$, $-sin x$, $-cos x$, $sin x$, and then they repeat. At $x = pi$, where $cos pi = -1$ and $sin pi = 0$, the values are
  $ f(pi) = -1, quad f'(pi) = 0, quad f''(pi) = 1, quad f'''(pi) = 0, quad f^((4)) (pi) = -1, dots $
  Only even powers of $(x - pi)$ appear, and the signs alternate starting with $-$:
  $ -1 + (x - pi)^2/(2!) - (x - pi)^4/(4!) + (x - pi)^6/(6!) - dots.c = sum_(n = 0)^oo (-1)^(n + 1) (x - pi)^(2n)/((2n)!). $
  Check: $n = 0$ gives $(-1)^1 dot 1 = -1$. Good.]
]

#example("4.4", [The Taylor series of $ln x$ at $a = 1$])[
  Find the Taylor series of $f(x) = ln x$ centered at $a = 1$, with its general term.

  #sol[ Make a derivative table and look for the pattern.
  #align(center, table(
    columns: 4, align: center + horizon, inset: (x: 8pt, y: 5pt), stroke: 0.5pt + rgb("#9aa7b4"),
    fill: (x, y) => if y == 0 { accent-light } else { none },
    [$n$], [$f^((n)) (x)$], [$f^((n)) (1)$], [$c_n = display((f^((n)) (1))/(n!))$],
    [$0$], [$ln x$], [$0$], [$0$],
    [$1$], [$x^(-1)$], [$1$], [$1$],
    [$2$], [$-x^(-2)$], [$-1$], [$-display(1/2)$],
    [$3$], [$2 x^(-3)$], [$2$], [$display(2/6 = 1/3)$],
    [$4$], [$-6 x^(-4)$], [$-6$], [$-display(6/24 = -1/4)$],
  ))
  For $n >= 1$ the pattern is $f^((n)) (1) = (-1)^(n + 1) (n - 1)!$. Since $n! = n dot (n - 1)!$,
  $ c_n = ((-1)^(n + 1) (n - 1)!)/(n!) = (-1)^(n + 1)/n. $
  The term for $n = 0$ is $0$, so the series starts at $n = 1$:
  $ (x - 1) - (x - 1)^2/2 + (x - 1)^3/3 - (x - 1)^4/4 + dots.c = sum_(n = 1)^oo (-1)^(n + 1) (x - 1)^n/n. $
  The factorials cancel, so this series has no factorials. Its first three terms are the $P_3$ of Lesson 2.]
]

#check("4.2")[
  + Find the first four terms and the general term of the Taylor series of $e^x$ centered at $a = -1$.
  + Find the first three nonzero terms and the general term of the Taylor series of $sin x$ centered at $a = display(pi/2)$.
  + Find the Taylor series of $f(x) = x^3$ centered at $a = 1$. Multiply it out to check that you get $x^3$ back.
  + Find the first four terms and the general term of the Taylor series of $ln x$ centered at $a = 2$. (Start from the derivative table of Example 4.4.)
]

== Coefficients and derivatives

In a Taylor series the coefficient is $c_n = display((f^((n)) (a))/(n!))$. Read the other way:
#keybox(title: "The coefficient rule")[
  #set par(justify: false)
  If $display(sum_(n = 0)^oo c_n (x - a)^n)$ is the Taylor series of $f$ centered at $a$, then
  $ f^((n)) (a) = n! dot c_n. $
  So a derivative at the center can be read from the series, and a series can be built from a formula for the derivatives.
]

#example("4.5", [Derivatives from a series])[
  The Maclaurin series of a function $f$ is $display(sum_(n = 0)^oo ((n + 1) x^n)/3^n)$.
  \
  (a) Write the first four terms. #h(0.5em) (b) Find $f'''(0)$. #h(0.5em) (c) Find $f^((10)) (0)$.

  #sol[ (a) Put $n = 0, 1, 2, 3$: $display(1 + (2x)/3 + (3x^2)/9 + (4x^3)/27 + dots.c = 1 + 2/3 x + 1/3 x^2 + 4/27 x^3 + dots.c)$
  \
  (b) The coefficient of $x^3$ is $c_3 = display(4/27)$, so $f'''(0) = 3! dot c_3 = display(6 dot 4/27 = 8/9)$.
  \
  (c) $c_10 = display(11/3^10)$, so $f^((10)) (0) = 10! dot display(11/3^10)$. (We leave it in this form.)]
]

#example("4.6", [A series from a derivative formula])[
  (a) A function $f$ has $f^((n)) (0) = display((n + 1)/2^n)$ for every $n >= 0$. Write the first four terms and the general term of its Maclaurin series.
  \
  (b) A function $g$ has $g^((n)) (3) = display(((-1)^n n!)/5^n)$ for every $n >= 0$. Write the first four terms and the general term of its Taylor series centered at $3$.

  #sol[ (a) $c_n = display((f^((n)) (0))/(n!) = (n + 1)/(2^n n!))$. So $c_0 = 1$, $c_1 = display(2/2 = 1)$, $c_2 = display(3/(4 dot 2) = 3/8)$, $c_3 = display(4/(8 dot 6) = 1/12)$:
  $ 1 + x + 3/8 x^2 + 1/12 x^3 + dots.c = sum_(n = 0)^oo ((n + 1) x^n)/(2^n n!). $
  (b) $c_n = display(((-1)^n n!)/(5^n n!) = (-1)^n/5^n)$. The $n!$ cancels:
  $ 1 - (x - 3)/5 + (x - 3)^2/25 - (x - 3)^3/125 + dots.c = sum_(n = 0)^oo (-1)^n (x - 3)^n/5^n. $]
]

#check("4.3")[
  + The Maclaurin series of $f$ is $display(sum_(n = 0)^oo x^n/(n + 2))$. Find $f(0)$ and $f''(0)$.
  + The Maclaurin series of $g$ is $display(sum_(n = 0)^oo ((-1)^n x^(2n))/(n + 1))$. Find $g'''(0)$ and $g^((4)) (0)$.
  + A function has $f^((n)) (0) = (-1)^n (n + 1)!$. Write the first four terms and the general term of its Maclaurin series.
  + A function has $h^((n)) (1) = display(2^n/(n + 1))$. Write the first four terms and the general term of its Taylor series centered at $1$. Simplify $(n + 1) dot n!$.
]

#warnbox[
  - *Forgetting the factorial.* The coefficient is $display((f^((n)) (a))/(n!))$, not $f^((n)) (a)$.
  - *Mixing up the coefficient and the derivative.* $f^((n)) (a) = n! dot c_n$. For example, if $c_3 = display(4/27)$, then $f'''(0) = display(8/9)$, not $display(4/27)$.
  - *Multiplying out $(x - a)^n$.* Keep the powers of $(x - a)$ as they are.
  - *A wrong start or wrong signs in the general term.* Check the formula with $n = 0, 1, 2$. The series of $ln x$ at $1$ starts at $n = 1$.
  - *Saying a Taylor series equals $f$ everywhere.* It equals $f(x)$ only where it converges and the error goes to $0$.
]

#practice(4)[
  + Find the Maclaurin series of $f(x) = (1 - 2x)^3$. What do you notice?
  + Find the coefficient of $x^6$ in the Maclaurin series of $cos x$, of $x^7$ in the series of $e^x$, and of $x^8$ in the series of $sin x$.
  + Write $display(1 + x^3/(3!) + x^6/(6!) + x^9/(9!) + dots.c)$ in sigma notation.
  + Find the first four terms and the general term of the Taylor series of $e^x$ centered at $a = 3$.
  + Find the first three nonzero terms and the general term of the Taylor series of $cos x$ centered at $a = display(pi/2)$.
  + Let $f(x) = x e^(-x)$. Show that $f^((n)) (x) = (-1)^n (x - n) e^(-x)$ for $n = 1, 2, 3$, and use the pattern to write the first four nonzero terms and the general term of the Maclaurin series of $f$.
  + The Maclaurin series of $f$ is $display(sum_(n = 0)^oo ((n^2 + 1) x^n)/2^n)$. Find $f''(0)$ and $f'''(0)$.
  + A function has $f^((n)) (0) = n + 1$ for every $n >= 0$. Write the first four terms and the general term of its Maclaurin series.
  + A function has $f^((n)) (2) = (-1)^n 2^n$ for every $n >= 0$. Write the first four terms and the general term of its Taylor series centered at $2$.
  + Use the Lagrange error bound to explain why the Maclaurin series of $cos x$ converges to $cos x$ for every $x$.
  + The Maclaurin series of a function $f$ is $1 + x + x^2 + x^3 + dots.c$. A student puts in $x = 2$ and writes $ f(2) = 1 + 2 + 4 + 8 + dots.c $ What is wrong?
  + #block(breakable: false)[*AP style.* What is the coefficient of $(x - pi)^3$ in the Taylor series of $sin x$ centered at $x = pi$?
    #choices([$-display(1/6)$], [$display(1/6)$], [$-display(1/3)$], [$1$])]
  + *AP style.* A function $g$ has derivatives of all orders, and $g^((n)) (1) = display(((-1)^n (n + 2)!)/(2 dot 4^n))$ for $n >= 0$.
    (a)~Write the first four terms of the Taylor series of $g$ centered at $1$.
    (b)~Write the general term.
    (c)~Find $g''(1)$. Is the graph of $g$ concave up or concave down at $x = 1$?
    (d)~Is $g$ increasing or decreasing at $x = 1$? Explain.
]
