#import "tpl.typ": *

#lesson(10, [Differentiating and Integrating Power Series], [Goal: differentiate and integrate a power series term by term, find the constant of integration, check the endpoints again, and use this to get the series for $ln(1 + x)$ and $arctan x$.], newpage: false)

== Term by term

A polynomial is differentiated one term at a time: the derivative of $1 + 2x + 5x^3$ is $2 + 15x^2$. A power series is like a polynomial with infinitely many terms, and inside its interval of convergence it can be treated the same way. *Term by term* means: do the operation to each term on its own, and add up the results.

#keybox(title: "Differentiating and integrating a power series")[
  #set par(justify: false)
  Suppose $f(x) = sum_(n = 0)^oo c_n (x - a)^n$ has radius of convergence $R > 0$. Then for $abs(x - a) < R$:
  $ f'(x) = sum_(n = 1)^oo n c_n (x - a)^(n - 1) = c_1 + 2 c_2 (x - a) + 3 c_3 (x - a)^2 + dots.c $
  $ integral f(x) dif x = C + sum_(n = 0)^oo c_n (x - a)^(n + 1)/(n + 1) = C + c_0 (x - a) + c_1 (x - a)^2/2 + dots.c $
  - Both new series have the *same radius* $R$.
  - The *endpoints may change*: a series may gain or lose an endpoint. Test them again.
  - The derivative series starts at $n = 1$, because the constant term $c_0$ has derivative $0$.
]

#example("10.1", [Differentiate the geometric series])[
  (a) Differentiate $display(1/(1 - x) = sum_(n = 0)^oo x^n)$ term by term to find a series for $1/(1 - x)^2$, and give its interval.
  \
  (b) Find a series for $x/(1 - x)^2$, and use it to find the sum $sum_(n = 1)^oo n/5^n$.

  #sol[ (a) The derivative of $(1 - x)^(-1)$ is $(1 - x)^(-2)$. Term by term,
  $ 1/(1 - x)^2 = d/(d x) (1 + x + x^2 + x^3 + dots.c) = 0 + 1 + 2x + 3x^2 + dots.c = sum_(n = 1)^oo n x^(n - 1). $
  The radius stays $R = 1$. At $x = 1$ the series is $1 + 2 + 3 + dots.c$, and at $x = -1$ it is $1 - 2 + 3 - dots.c$. In both cases the terms do not go to $0$, so the series diverges by the $n$th term test. The interval is $(-1, 1)$.

  (b) Multiply by $x$: #h(0.3em) $x/(1 - x)^2 = sum_(n = 1)^oo n x^n = x + 2x^2 + 3x^3 + dots.c$ for $abs(x) < 1$. Now put $x = 1/5$, which is inside $(-1, 1)$:
  $ sum_(n = 1)^oo n/5^n = (1 \/ 5)/(1 - 1 \/ 5)^2 = (1 \/ 5)/(16 \/ 25) = 1/5 dot 25/16 = 5/16. $
  The tests of Handout 11 only tell us that this series converges. Term-by-term differentiation finds its sum.]
]

#example("10.2", [The series of $e^x$, $sin x$ and $cos x$ fit together])[
  Use the series of Lesson 4 to check that $d/(d x) e^x = e^x$ and $d/(d x) sin x = cos x$ term by term.

  #sol[ Start with the series of $e^x$:
  $ e^x = 1 + x + x^2/(2!) + x^3/(3!) + x^4/(4!) + dots.c $
  Differentiate each term. For $n >= 1$, #h(0.3em) $d/(d x) (x^n/(n!)) = (n x^(n - 1))/(n!) = x^(n - 1)/((n - 1)!)$, because $n! = n dot (n - 1)!$. So
  $ d/(d x) e^x = 0 + 1 + x + x^2/(2!) + x^3/(3!) + dots.c = e^x. $
  Now the sine. Differentiate each term of its series:
  $ sin x = x - x^3/(3!) + x^5/(5!) - x^7/(7!) + dots.c $
  $ d/(d x) sin x = 1 - (3x^2)/(3!) + (5x^4)/(5!) - (7x^6)/(7!) + dots.c = 1 - x^2/(2!) + x^4/(4!) - x^6/(6!) + dots.c $
  This is the series of $cos x$. Both series converge for every $x$ ($R = oo$), so there are no endpoints to check.]
]

#check("10.1")[
  + Differentiate the series of $1/(1 + x)$ from Example 9.1 term by term to find a power series for $1/(1 + x)^2$. Give its first four terms and the general term.
  + Differentiate the series of $cos x$ term by term. Show that you get the series of $-sin x$.
  + Use the series of $x/(1 - x)^2$ from Example 10.1 to find $sum_(n = 1)^oo n/7^n$.
  + Differentiate the series $display(1/(1 - x)^2 = sum_(n = 1)^oo n x^(n - 1))$ once more to find a power series for $1/(1 - x)^3$. Give its first four terms and its interval.
]

== Integrating term by term: the series for $ln(1 + x)$

Integrating a series gives a new series *plus a constant* $C$. To find $C$, put in the *center* $x = a$: every term with a power of $(x - a)$ is then $0$, so only $C$ is left.

#example("10.3", [The natural log series])[
  Integrate the series of $1/(1 + x)$ to find a power series for $ln(1 + x)$. Find its interval of convergence.

  #sol[ From Example 9.1, $display(1/(1 + x) = 1 - x + x^2 - x^3 + dots.c)$ for $abs(x) < 1$. An antiderivative of $1/(1 + x)$ is $ln(1 + x)$. Integrate term by term:
  $ ln(1 + x) = C + x - x^2/2 + x^3/3 - x^4/4 + dots.c $
  *The constant.* Put in the center $x = 0$: $ln 1 = C + 0$, so $C = 0$.

  *Sigma form.* The term $(-1)^n x^n$ integrates to $(-1)^n x^(n + 1)/(n + 1)$. To get a neater form, shift the index: put $n$ in place of $n + 1$ (so $n$ becomes $n - 1$, and the sum starts at $n = 1$). Since $(-1)^(n - 1) = (-1)^(n + 1)$,
  $ ln(1 + x) = sum_(n = 0)^oo ((-1)^n x^(n + 1))/(n + 1) = sum_(n = 1)^oo ((-1)^(n + 1) x^n)/n. $
  *The radius* is still $R = 1$. *The endpoints:*
  - $x = 1$: the series is $1 - 1/2 + 1/3 - 1/4 + dots.c$, the alternating harmonic series. Here $b_n = 1/n$ is positive, decreasing, and goes to $0$, so it converges by the AST (conditionally).
  - $x = -1$: every term is $((-1)^(n + 1) (-1)^n)/n = -1/n$, so the series is $-(1 + 1/2 + 1/3 + dots.c)$. It diverges by the $p$-series test ($p = 1$).
  The interval of convergence is $(-1, 1]$. The series of $1/(1 + x)$ diverged at $x = 1$, but the integrated series converges there: it *gained* an endpoint.]
]

It can be shown that the series equals $ln(1 + x)$ at the endpoint $x = 1$ too. This gives a famous sum:
$ ln 2 = 1 - 1/2 + 1/3 - 1/4 + dots.c $

#grid(columns: (1fr, 47%), column-gutter: 14pt, align: horizon, [
#set par(justify: false)
The figure shows $y = ln(1 + x)$ (thick blue) with the partial sums $S_2$, $S_5$ and $S_10$ of its series. On $(-1, 1]$ (shaded) they close in on the curve as the degree grows, slowly near the ends. For $x > 1$ they swing away. Near $x = -1$ the function goes down to $-oo$, and the series diverges at $x = -1$.
], fig("t10_ln", width: 100%, caption: [$y = ln(1 + x)$ and partial sums of its series.]))

#example("10.4", [The series for $-ln(1 - x)$])[
  Integrate $display(1/(1 - x) = sum_(n = 0)^oo x^n)$ to find a power series for $-ln(1 - x)$, and its interval.

  #sol[ An antiderivative of $1/(1 - x)$ is $-ln(1 - x)$ (chain rule: the inside $1 - x$ has derivative $-1$). Term by term,
  $ -ln(1 - x) = C + x + x^2/2 + x^3/3 + dots.c $
  At the center $x = 0$: $-ln 1 = 0 = C$. So
  $ -ln(1 - x) = sum_(n = 0)^oo x^(n + 1)/(n + 1) = sum_(n = 1)^oo x^n/n, quad R = 1. $
  This is the series whose radius Lesson 7 found with the ratio test. At $x = 1$ it is the harmonic series $sum 1/n$, which diverges by the $p$-series test ($p = 1$). At $x = -1$ it is $sum (-1)^n/n$, which converges by the AST ($1/n$ is positive, decreasing, with limit $0$). The interval is $[-1, 1)$.]
]

#check("10.2")[
  + Use Example 10.4 with $x = 1/10$ to find the sum $sum_(n = 1)^oo 1/(n dot 10^n)$.
  + Can the series of $ln(1 + x)$ be used to find $ln 3$? Explain.
  + Use the first three terms of the series of $ln(1 + x)$ to estimate $ln(1.1)$. Bound the error with the alternating series error bound, and tell whether the estimate is too big or too small.
  + Integrate the series $display(1/(1 - x)^2 = sum_(n = 1)^oo n x^(n - 1))$ term by term from $0$ to $x$. Show that you get $sum_(n = 1)^oo x^n$, and check that this equals $display(integral_0^x 1/(1 - t)^2 dif t)$.
  + Integrate a series for $1/(2 + x)$ to find a power series for $ln(2 + x)$ centered at $0$. Find the constant, the radius, and the interval of convergence.
]

== The series for $arctan x$

#example("10.5", [The arctangent series])[
  Integrate the series of $1/(1 + x^2)$ to find a power series for $arctan x$. Find its interval of convergence.

  #sol[ From Example 9.1(c), $display(1/(1 + x^2) = 1 - x^2 + x^4 - x^6 + dots.c)$ for $abs(x) < 1$. An antiderivative of $1/(1 + x^2)$ is $arctan x$ (Handout 3). Integrate term by term:
  $ arctan x = C + x - x^3/3 + x^5/5 - x^7/7 + dots.c $
  At the center, $arctan 0 = 0$, so $C = 0$. The term $(-1)^n x^(2n)$ integrates to $(-1)^n x^(2n + 1)/(2n + 1)$:
  $ arctan x = sum_(n = 0)^oo ((-1)^n x^(2n + 1))/(2n + 1), quad R = 1. $
  - $x = 1$: $1 - 1/3 + 1/5 - 1/7 + dots.c$. Here $b_n = 1/(2n + 1)$ is positive, decreasing, and goes to $0$, so it converges by the AST.
  - $x = -1$: every term is the negative of the term at $x = 1$, so it also converges by the AST.
  The interval is $[-1, 1]$. The series of $1/(1 + x^2)$ diverged at *both* endpoints, but the arctangent series converges at both.]
]

#grid(columns: (1fr, 45%), column-gutter: 14pt, align: horizon, [
#set par(justify: false)
It can be shown that the series equals $arctan x$ at the endpoints too. At $x = 1$, $arctan 1 = pi/4$, so
$ pi/4 = 1 - 1/3 + 1/5 - 1/7 + dots.c $
This series converges very slowly, but it was one of the first formulas ever found for $pi$. The figure shows that the partial sums stay close to $arctan x$ on $[-1, 1]$ and leave it quickly outside.
], fig("t10_atan", width: 100%, caption: [$y = arctan x$ with the partial sums $S_3$ and $S_11$.]))

#check("10.3")[
  + Differentiate the arctangent series term by term. Show that you get the series of $1/(1 + x^2)$.
  + Use the first three nonzero terms of the arctangent series to estimate $arctan(1/2)$. Bound the error with the alternating series error bound.
  + The series of $1/(1 + x^2)$ diverges at $x = 1$, but the arctangent series converges there. Does this break the rule in the box at the start of this lesson that the radius stays the same? Explain.
  + Find a power series for $display(integral_0^x 1/(1 - t^2) dif t)$ and its interval of convergence. How is it different from the arctangent series?
]

== Sigma notation: the starting index and the constant

On the AP exam a series is often given in sigma notation, and you must write its derivative or integral the same way. Work on the general term, and then fix the starting index.

#example("10.6", [A series centered at $2$])[
  Let $f(x) = sum_(n = 0)^oo (x - 2)^n/(n + 1)$. It has radius $R = 1$ (ratio test: $abs(x - 2) (n + 1)/(n + 2) -> abs(x - 2)$).
  \
  (a) Find the interval of convergence of $f$.
  \
  (b) Write $f'(x)$ as a series. Find its interval of convergence.
  \
  (c) Write $G(x) = integral_2^x f(t) dif t$ as a series. Find its interval of convergence.

  #sol[ (a) At $x = 3$: $sum 1/(n + 1) = 1 + 1/2 + 1/3 + dots.c$, the harmonic series, which diverges ($p = 1$). At $x = 1$: $sum (-1)^n/(n + 1)$, which converges by the AST ($1/(n + 1)$ is positive, decreasing, with limit $0$). The interval is $[1, 3)$.

  (b) The $n = 0$ term is the constant $1$, whose derivative is $0$, so the new series starts at $n = 1$:
  $ f'(x) = sum_(n = 1)^oo (n (x - 2)^(n - 1))/(n + 1) = 1/2 + 2/3 (x - 2) + 3/4 (x - 2)^2 + dots.c $
  At $x = 3$ the terms are $n/(n + 1) -> 1$, and at $x = 1$ they are $(-1)^(n - 1) n/(n + 1)$, which also do not go to $0$. Both diverge by the $n$th term test. The interval is $(1, 3)$: $f'$ *lost* the endpoint $x = 1$.

  (c) Integrate each term from $2$ to $x$: $integral_2^x (t - 2)^n dif t = (x - 2)^(n + 1)/(n + 1)$. So
  $ G(x) = sum_(n = 0)^oo (x - 2)^(n + 1)/(n + 1)^2 = (x - 2) + (x - 2)^2/4 + (x - 2)^3/9 + dots.c $
  The constant is $0$, because $G(2) = 0$. At $x = 3$: $sum 1/(n + 1)^2$ converges by the $p$-series test ($p = 2$). At $x = 1$: the absolute values are the same $1/(n + 1)^2$, so it converges absolutely. The interval is $[1, 3]$: $G$ *gained* the endpoint $x = 3$.]
]

#tipbox(title: "Checking the starting index")[
  #set par(justify: false)
  After you write a new series in sigma notation, write out its first term from the formula and compare it with the first term you get by hand. For $f'(x)$ above, $n = 1$ gives $1/2$, which is the derivative of the term $(x - 2)/2$. If you started at $n = 0$ you would get a term $0 dot (x - 2)^(-1)$, which makes no sense.
]

#check("10.4")[
  + Let $f(x) = sum_(n = 0)^oo x^n/(n + 4)$. Write $f'(x)$ in sigma notation, and give its first three terms.
  + For the same $f$, write $integral_0^x f(t) dif t$ in sigma notation, and give its first three terms.
  + A function $F$ has $F'(x) = 1/(1 + x^3)$ and $F(0) = 2$. Find the first four nonzero terms and the general term of the Maclaurin series for $F$. What is its radius?
  + Let $f(x) = sum_(n = 1)^oo (x + 3)^n/n^2$. (a) Find the interval of convergence of $f$. (b) Write $f'(x)$ as a series and find its interval of convergence. Which endpoint is lost?
]

#warnbox[
  #set par(justify: false)
  - *Forgetting the constant of integration.* $ln(2 + x)$ is not just the integrated series: at the center $x = 0$ it equals $ln 2$, so $C = ln 2$. Always put in the center to find $C$.
  - *Keeping the old starting index after differentiating.* The constant term disappears, so a series that started at $n = 0$ usually starts at $n = 1$ after differentiating.
  - *Dividing by the wrong number.* $(x - a)^n$ integrates to $(x - a)^(n + 1)/(n + 1)$, not $(x - a)^(n + 1)/n$.
  - *Assuming the endpoints stay the same.* The radius stays the same, but the endpoints must be tested again. $1/(1 + x^2)$ has interval $(-1, 1)$, while $arctan x$ has $[-1, 1]$.
  - *Using a series outside its interval.* The series of $ln(1 + x)$ works only on $(-1, 1]$. Putting in $x = 2$ does not give $ln 3$.
]

#practice(10)[
  + Differentiate the series $display(1/(1 - x^2) = sum_(n = 0)^oo x^(2n))$ term by term to find a power series for $(2x)/(1 - x^2)^2$.
  + Integrate the series of $e^x$ term by term from $0$ to $x$. Show that you get the series of $e^x - 1$.
  + Integrate the series of $cos x$ term by term from $0$ to $x$. Show that you get the series of $sin x$.
  + Find the sum $sum_(n = 1)^oo n/10^n$.
  + Use your series for $1/(1 + x)^2$ from Check 10.1 to find $sum_(n = 1)^oo ((-1)^(n - 1) n)/2^(n - 1)$.
  + Find a power series for $ln(1 - x^2)$ by integrating a series for its derivative $-(2x)/(1 - x^2)$. Find its interval of convergence.
  + Find a power series for $ln(5 - x)$ centered at $0$. Find the constant and the interval of convergence.
  + Use the first two nonzero terms of the arctangent series to estimate $arctan(0.2)$. Bound the error, and tell whether the estimate is too big or too small.
  + Write $display(integral_0^x arctan t dif t)$ as a power series. Give the first three nonzero terms, the general term, and the radius.
  + Differentiate $display(x/(1 - x)^2 = sum_(n = 1)^oo n x^n)$ to find the function whose series is $sum_(n = 1)^oo n^2 x^(n - 1)$, and use it to find $sum_(n = 1)^oo n^2/2^n$.
  + #block(breakable: false)[*AP style.* The power series $sum_(n = 0)^oo a_n x^n$ has radius of convergence $4$. What is the radius of convergence of $sum_(n = 1)^oo n a_n x^(n - 1)$?
    #choices([$1$], [$2$], [$4$], [$16$])]
  + *AP style.* Let $f(x) = sum_(n = 1)^oo (x + 2)^n/(n dot 6^n)$.
    (a) Find the interval of convergence of the series. Justify your answer. \
    (b) Write the first three terms and the general term of the series for $f'(x)$. Find the sum of this series as a function of $x$. \
    (c) Use $f(-2) = 0$ to write $f(x)$ without a series.
  + *AP style.* Let $f(x) = sum_(n = 0)^oo ((-1)^n x^(2n + 1))/(3^n (2n + 1))$.
    (a) Write the series for $f'(x)$ and find its sum as a function of $x$. \
    (b) Find the interval of convergence of the series for $f$. Justify your answer. \
    (c) Use the first two nonzero terms of the series to estimate $f(1)$. Show that this estimate differs from $f(1)$ by less than $1/40$.
]
