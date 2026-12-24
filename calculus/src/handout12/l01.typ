#import "tpl.typ": *

#lesson(1, [Polynomial Approximations], [Goal: build the polynomial that matches a function and its first $n$ derivatives at $x = 0$ (the Maclaurin polynomial), and use it to estimate values of the function near $0$.])

== Why polynomials?

A calculator cannot "look up" a number like $e^(0.1)$ or $sin 0.5$. All it can really do is add, subtract, multiply, and divide. A *polynomial*, such as $1 + x + 3x^2$, needs nothing more than that. So if we can find a polynomial that stays close to $e^x$ near $x = 0$, we can use it to estimate $e^(0.1)$ by hand.

A value that is close to the true value, but not exactly equal to it, is called an *approximation* (or an *estimate*). In this lesson every polynomial is built around the point $x = 0$. Lesson 2 moves the point.

*The tangent line, again.* In Handout 4 we used the tangent line at $x = 0$ to estimate values near $0$:
$ L(x) = f(0) + f'(0) x. $
The tangent line is a polynomial of degree $1$. It has the same value as $f$ at $0$, because $L(0) = f(0)$, and the same slope, because $L'(x) = f'(0)$ for every $x$. Of all lines, it is the one that fits $f$ best near $x = 0$. But a line cannot bend, so it soon leaves the curve. To follow the bend of the graph we need an $x^2$ term.

== Matching the second derivative

Look for a polynomial of degree $2$, $P_2(x) = c_0 + c_1 x + c_2 x^2$, whose value, slope, *and* second derivative at $0$ match those of $f$. The numbers $c_0$, $c_1$, $c_2$ are its *coefficients*. Differentiate twice and put in $x = 0$:
$ P_2(x) = c_0 + c_1 x + c_2 x^2 & quad "so" quad P_2(0) = c_0, \
  P'_2(x) = c_1 + 2 c_2 x & quad "so" quad P'_2(0) = c_1, \
  P''_2(x) = 2 c_2 & quad "so" quad P''_2(0) = 2 c_2. $
To match $f$ we need $c_0 = f(0)$, $c_1 = f'(0)$, and $2 c_2 = f''(0)$. So
$ P_2(x) = f(0) + f'(0) x + (f''(0))/2 x^2. $
The first two terms are the tangent line. The new term $display((f''(0))/2) x^2$ makes the graph bend the same way as $f$ at $0$: up if $f''(0) > 0$ and down if $f''(0) < 0$.

#example("1.1", [A line and a parabola for $e^x$])[
  Let $f(x) = e^x$. (a) Find the tangent line $P_1(x)$ and the quadratic $P_2(x)$ at $x = 0$. (b) Use each one to estimate $e^(0.1)$, and compare with the calculator value $e^(0.1) approx 1.1051709$.

  #sol[ (a) Every derivative of $e^x$ is $e^x$, so $f(0) = f'(0) = f''(0) = e^0 = 1$. Then
  $ P_1(x) = 1 + x, quad quad P_2(x) = 1 + x + 1/2 x^2. $
  (b) $P_1(0.1) = 1.1$. The error is about $1.1051709 - 1.1 approx 0.0052$.
  \
  $P_2(0.1) = 1 + 0.1 + display(1/2) (0.01) = 1.105$. The error is about $0.00017$, thirty times smaller. Matching one more derivative made the estimate much better.]
]

#check("1.1")[
  + A function $f$ has $f(0) = 3$, $f'(0) = -2$, and $f''(0) = 8$. Write $P_2(x)$.
  + Find $P_2(x)$ at $x = 0$ for $f(x) = display(1/(1 + x)^2)$.
  + #calc Use your answer to item 2 to estimate $display(1/1.1^2)$. Compare with the calculator value.
  + Find $P_2(x)$ at $x = 0$ for $f(x) = sec x$. (Recall $display(dif/(dif x)) sec x = sec x tan x$.)
]

== The general pattern: factorials

To go further we need *factorials*. For a whole number $k >= 1$,
$ k! = k (k - 1) (k - 2) dots.c 3 dot 2 dot 1, $
the product of the whole numbers from $1$ to $k$. So $1! = 1$, $2! = 2$, $3! = 6$, $4! = 24$, $5! = 120$, and by agreement $0! = 1$. Factorials grow very fast. It helps to know that $(k + 1)! = (k + 1) dot k!$, so for example $display((6!)/(4!) = (6 dot 5 dot 4!)/(4!)) = 30$.

*Why factorials appear.* Differentiate $x^3$ three times: $x^3 -> 3x^2 -> 3 dot 2 x -> 3 dot 2 dot 1 = 3!$. In the same way, the $k$th derivative of $x^k$ is the number $k!$. At $x = 0$, the $k$th derivative of every *other* power of $x$ is $0$: a lower power has already become $0$, and a higher power still has a factor of $x$. So the $k$th derivative of $P_n (x) = c_0 + c_1 x + dots.c + c_n x^n$ at $0$ is $k! dot c_k$. To match $f^((k)) (0)$, the $k$th derivative of $f$ at $0$, we need $k! dot c_k = f^((k)) (0)$.

#defbox(title: "Maclaurin polynomial")[
  #set par(justify: false)
  The *Maclaurin polynomial of degree $n$* for $f$ matches $f(0), f'(0), dots, f^((n)) (0)$:
  $ P_n (x) = f(0) + f'(0) x + (f''(0))/(2!) x^2 + dots.c + (f^((n)) (0))/(n!) x^n = sum_(k = 0)^n (f^((k)) (0))/(k!) x^k. $
  The coefficient of $x^k$ is $c_k = display((f^((k)) (0))/(k!))$.
]

Here $f^((0))$ means $f$ itself, and $0! = 1$, so the $k = 0$ term is $f(0)$. The *degree* $n$ tells how many derivatives are matched. Some coefficients can be $0$, so the polynomial may have fewer than $n + 1$ terms.

#keybox(title: "The derivative table method")[
  #set par(justify: false)
  + Make a table with columns $k$, $f^((k)) (x)$, $f^((k)) (0)$, and the coefficient $display((f^((k)) (0))/(k!))$, for $k = 0, 1, dots, n$.
  + Find each derivative from the one above it. Then put in $x = 0$.
  + Divide by $k!$. Write $P_n (x)$ as the sum of (coefficient) $times x^k$.
]

#example("1.2", [The Maclaurin polynomials of $e^x$])[
  (a) Find $P_1$, $P_2$, $P_3$, and $P_4$ for $f(x) = e^x$. (b) Use $P_3$ to estimate $e^(0.1)$.

  #sol[ (a) Every derivative of $e^x$ is $e^x$, so every value at $0$ is $1$.
  #vtable(
    ([$k$], [$0$], [$1$], [$2$], [$3$], [$4$]),
    ([$f^((k)) (x)$], [$e^x$], [$e^x$], [$e^x$], [$e^x$], [$e^x$]),
    ([$f^((k)) (0)$], [$1$], [$1$], [$1$], [$1$], [$1$]),
    ([$display((f^((k)) (0))/(k!))$], [$1$], [$1$], [$display(1/2)$], [$display(1/6)$], [$display(1/24)$]),
  )
  So $P_1(x) = 1 + x$, #h(0.3em) $P_2(x) = 1 + x + display(x^2/(2!))$, #h(0.3em) $P_3(x) = 1 + x + display(x^2/(2!) + x^3/(3!))$, and
  $ P_4(x) = 1 + x + x^2/(2!) + x^3/(3!) + x^4/(4!) = 1 + x + x^2/2 + x^3/6 + x^4/24. $
  Each one is the one before plus one new term.
  \
  (b) $P_3(0.1) = 1 + 0.1 + 0.005 + display(0.001/6) approx 1.1051667$. The calculator gives $e^(0.1) approx 1.1051709$, so the error is only about $0.000004$.]
]

#grid(columns: (1fr, 46%), column-gutter: 14pt, align: horizon, [
#set par(justify: false)
The figure shows $e^x$ with $P_1$, $P_2$, and $P_3$. All of them pass through $(0, 1)$. Near $x = 0$ the curves are almost on top of each other. Farther away they separate, and $P_3$ stays close to $e^x$ the longest. Each extra matched derivative keeps the polynomial near the curve over a wider stretch.
], fig("t01_exp", width: 100%, caption: [$y = e^x$ (thick) and its Maclaurin polynomials $P_1$, $P_2$, $P_3$.]))

#example("1.3", [Two more functions])[
  (a) Find $P_3(x)$ for $f(x) = e^(2x)$. #h(0.5em) (b) Find every Maclaurin polynomial of $g(x) = 2 - x + 3x^3$.

  #sol[ (a) By the chain rule each derivative brings out a factor $2$: $f'(x) = 2 e^(2x)$, $f''(x) = 4 e^(2x)$, $f'''(x) = 8 e^(2x)$. At $0$ the values are $1, 2, 4, 8$, that is, $2^k$. The coefficients are $display(2^k/(k!))$:
  $ P_3(x) = 1 + 2x + 4/(2!) x^2 + 8/(3!) x^3 = 1 + 2x + 2x^2 + 4/3 x^3. $
  (b) $g(0) = 2$; $g'(x) = -1 + 9x^2$, so $g'(0) = -1$; $g''(x) = 18x$, so $g''(0) = 0$; $g'''(x) = 18$, so the coefficient of $x^3$ is $display(18/(3!)) = 3$. Every higher derivative is $0$. So
  $ P_1(x) = P_2(x) = 2 - x, quad quad P_3(x) = P_4(x) = dots.c = 2 - x + 3x^3. $
  A polynomial of degree $3$ is its own Maclaurin polynomial of every degree $n >= 3$. This is a good check that the formula works.]
]

#check("1.2")[
  + Simplify $display((7!)/(5!))$ and $display(((n + 2)!)/(n!))$.
  + Find $P_3(x)$ for $f(x) = x e^x$. (Hint: $f'(x) = (x + 1) e^x$.)
  + Find $P_2(x)$ and $P_4(x)$ for $f(x) = (1 + x)^4$. What is $P_6(x)$?
  + Find $P_3(x)$ for $f(x) = ln(1 + 2x)$.
]

== Only even or only odd powers: $cos x$ and $sin x$

The derivatives of $cos x$ and $sin x$ repeat in a cycle of four, so their tables are quick to fill in. Many of the values at $0$ are $0$, so many coefficients are $0$.

#example("1.4", [The Maclaurin polynomials of $cos x$])[
  Find $P_2$, $P_4$, and $P_5$ for $f(x) = cos x$.

  #sol[ The derivatives cycle: $cos x$, $-sin x$, $-cos x$, $sin x$, $cos x$, $-sin x$.
  #vtable(
    ([$k$], [$0$], [$1$], [$2$], [$3$], [$4$], [$5$]),
    ([$f^((k)) (x)$], [$cos x$], [$-sin x$], [$-cos x$], [$sin x$], [$cos x$], [$-sin x$]),
    ([$f^((k)) (0)$], [$1$], [$0$], [$-1$], [$0$], [$1$], [$0$]),
    ([coefficient], [$1$], [$0$], [$-display(1/(2!))$], [$0$], [$display(1/(4!))$], [$0$]),
  )
  $ P_2(x) = 1 - x^2/(2!) = 1 - x^2/2, quad quad P_4(x) = 1 - x^2/(2!) + x^4/(4!) = 1 - x^2/2 + x^4/24. $
  The coefficient of $x^5$ is $0$, so $P_5(x) = P_4(x)$. (In the same way, $P_3(x) = P_2(x)$.) Only even powers appear, and the signs alternate.]
]

*Degree and number of terms are different things.* $P_4$ for $cos x$ has degree $4$ but only *three nonzero terms*: $1$, $-display(x^2/2)$, and $display(x^4/24)$. When a question asks for "the first three nonzero terms", count only the terms that are not $0$.

#example("1.5", [The Maclaurin polynomials of $sin x$])[
  Find $P_1$, $P_3$, and $P_5$ for $f(x) = sin x$.

  #sol[ The derivatives are $sin x$, $cos x$, $-sin x$, $-cos x$, $sin x$, $cos x$, with values $0, 1, 0, -1, 0, 1$ at $x = 0$. The even-numbered coefficients are $0$:
  $ P_1(x) = x, quad P_3(x) = x - x^3/(3!) = x - x^3/6, quad P_5(x) = x - x^3/(3!) + x^5/(5!) = x - x^3/6 + x^5/120. $
  Only odd powers appear, and the signs alternate. Also $P_2 = P_1$ and $P_4 = P_3$.]
]

#grid(columns: (1fr, 55%), column-gutter: 14pt, align: horizon, [
#set par(justify: false)
$cos x$ is an *even* function ($cos(-x) = cos x$), and its Maclaurin polynomials have only even powers. $sin x$ is an *odd* function ($sin(-x) = -sin x$), and its polynomials have only odd powers. The figure shows how $P_1$, $P_3$, and $P_5$ for $sin x$ follow the curve over a wider and wider stretch.
], fig("t01_sin", width: 100%, caption: [$y = sin x$ (thick) with $P_1$, $P_3$, $P_5$. The $y$-values are cut off at $plus.minus 2$.]))

#check("1.3")[
  + How many nonzero terms does $P_7(x)$ for $sin x$ have? How many does $P_8(x)$ for $cos x$ have?
  + #calc Use $P_2(x)$ for $cos x$ to estimate $cos 0.2$. Compare with the calculator value.
  + Find $P_4(x)$ for $f(x) = cos 2x$ from its derivatives.
  + Find $P_3(x)$ for $f(x) = sin 2x$ from its derivatives. Why is $P_4(x)$ the same?
]

== How good is the approximation?

So far each estimate was compared with a calculator value. The next example and the table after it show what happens to the error as $x$ moves away from the center $0$.

#example("1.6", [A square root])[
  (a) Find $P_2(x)$ for $f(x) = sqrt(1 + x)$. #h(0.5em) (b) #calc Use it to estimate $sqrt(1.1)$ and $sqrt(1.5)$, and compare each with the calculator value.

  #sol[ (a) Write $f(x) = (1 + x)^(1/2)$. Then
  $ f'(x) = 1/2 (1 + x)^(-1/2), quad quad f''(x) = -1/4 (1 + x)^(-3/2). $
  At $0$: $f(0) = 1$, $f'(0) = display(1/2)$, $f''(0) = -display(1/4)$. The coefficient of $x^2$ is $display((-1 \/ 4)/(2!)) = -display(1/8)$, so
  $ P_2(x) = 1 + x/2 - x^2/8. $
  (b) $x = 0.1$: $P_2(0.1) = 1 + 0.05 - display(0.01/8) = 1.04875$, while $sqrt(1.1) approx 1.04881$. The error is about $0.00006$.
  \
  $x = 0.5$: $P_2(0.5) = 1 + 0.25 - display(0.25/8) = 1.21875$, while $sqrt(1.5) approx 1.22474$. The error is about $0.006$, a hundred times bigger.]
]

The same thing happens for $e^x$. Here is $P_3(x) = 1 + x + display(x^2/2 + x^3/6)$ from Example 1.2 at a few points.
#vtable(
  ([$x$], [$0.1$], [$0.5$], [$1$], [$2$]),
  ([$P_3(x)$], [$1.10517$], [$1.64583$], [$2.66667$], [$6.33333$]),
  ([$e^x$], [$1.10517$], [$1.64872$], [$2.71828$], [$7.38906$]),
  ([error], [$0.000004$], [$0.003$], [$0.05$], [$1.06$]),
)

#keybox(title: "Near the center")[
  #set par(justify: false)
  A Maclaurin polynomial is built from information at $x = 0$ only. It is very good near $0$ and gets worse as $x$ moves away from $0$. A higher degree usually keeps it good over a wider interval. Lesson 3 shows how to put a number on the error without a calculator.
]

#check("1.4")[
  + Find $P_2(x)$ for $f(x) = root(3, 1 + x)$.
  + #calc Use your answer to item 1 to estimate $root(3, 1.03)$. Compare with the calculator value.
  + #calc Find $P_2(x)$ for $f(x) = display(1/sqrt(1 + x))$ and use it to estimate $display(1/sqrt(1.2))$.
  + #calc For $sin x$, compute $P_1(3)$, $P_3(3)$, and $P_5(3)$ (Example 1.5), and compare them with $sin 3 approx 0.141$. What does this show?
]

#warnbox[
  - *Forgetting to divide by $k!$.* The coefficient of $x^k$ is $display((f^((k)) (0))/(k!))$, not $f^((k)) (0)$. For $e^x$ the coefficient of $x^3$ is $display(1/6)$, not $1$.
  - *Leaving $x$ in a coefficient.* Put $x = 0$ into each derivative first. Coefficients are numbers, such as $-display(1/8)$, never expressions such as $-display(1/8) (1 + x)^(-3/2)$.
  - *Mixing up degree and number of terms.* $P_4$ for $cos x$ has degree $4$ but three nonzero terms. "The first three nonzero terms" of $sin x$ go up to $x^5$.
  - *Losing the constant term.* The $k = 0$ term is $f(0)$, because $0! = 1$ and $x^0 = 1$. For $sin x$ it is $0$; for $cos x$ it is $1$.
  - *Trusting the polynomial far from $0$.* $P_3$ for $e^x$ is off by more than $1$ at $x = 2$.
]

#practice(1)[
  + Find $P_3(x)$ for $f(x) = e^(-2x)$.
  + A function $f$ has $f(0) = -1$, $f'(0) = 4$, $f''(0) = 6$, and $f'''(0) = -12$. Write $P_3(x)$.
  + Write $P_6(x)$ for $sin x$. How many nonzero terms does it have?
  + Let $f(x) = 5 + 2x - x^2 + 4x^3 - x^5$. Find $P_3(x)$ and $P_5(x)$ without computing any derivative. Explain.
  + Find $P_2(x)$ for $f(x) = display(1/(1 + x)^3)$.
  + Find $P_2(x)$ for $f(x) = (1 + x)^(3/2)$.
  + #calc Use $P_4(x)$ for $cos x$ (Example 1.4) to estimate $cos 0.3$. Compare with the calculator value.
  + Find $P_3(x)$ for $f(x) = tan x$.
  + Find $P_4(x)$ for $f(x) = sin^2 x$. (Hint: $f'(x) = 2 sin x cos x = sin 2x$.)
  + Find $P_4(x)$ for $f(x) = ln(cos x)$.
  + #block(breakable: false)[*AP style.* A function $f$ has $f(0) = 1$, $f'(0) = 4$, $f''(0) = -6$, and $f'''(0) = 12$. What is the coefficient of $x^3$ in the Maclaurin polynomial of degree $3$ for $f$?
    #choices([$12$], [$4$], [$2$], [$display(1/2)$])]
  + #block(breakable: false)[*AP style.* Which of the following is the Maclaurin polynomial of degree $3$ for $f(x) = e^(3x)$?
    #choices2([$1 + 3x + 9x^2 + 27x^3$], [$1 + 3x + display(9/2) x^2 + display(9/2) x^3$], [$1 + 3x + display(3/2) x^2 + display(1/2) x^3$], [$3 + 9x + display(27/2) x^2 + display(27/2) x^3$])]
  + Let $f(x) = (1 + x)^p$, where $p$ is a constant. (a) Find $P_3(x)$ in terms of $p$. (b) Check that $p = display(1/2)$ gives $P_2$ of Example 1.6. (c) Show that $p = 3$ gives $(1 + x)^3$ multiplied out.
]
