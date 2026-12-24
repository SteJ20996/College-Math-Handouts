#import "tpl.typ": *

#lesson(12, [Putting It All Together: AP Taylor and Power Series Questions], [Goal: work through full AP free-response questions on Taylor polynomials and power series, and write the reasons the exam expects for each part.], newpage: false)

== A plan for the whole question

Almost every AP Calculus BC exam has one free-response question about Taylor polynomials or power series. It has three or four parts, and each part uses a tool from this handout. This lesson brings no new theory (only one short "Going further" box). It shows how the tools fit together, and what to write so that each part earns its points.

#let stratbox(body) = colorbox("Strategy for an AP Taylor or power series question", body, green-c, green-light, breakable: true)
#stratbox[
  #set par(justify: false)
  + *A Taylor polynomial from derivatives.* Make the derivative table and use $c_k = display((f^((k)) (a))/(k!))$. Keep $(x - a)$ unexpanded. The degree $n$ polynomial stops at $(x - a)^n$ (Lessons 1 and 2).
  + *The general term.* Look at the signs, the powers, and the coefficients, and write the $n$th term with $n$ in it. Test it with $n = 0, 1, 2$ (Lesson 4).
  + *The radius of convergence.* Use the ratio test on the whole term (with the $x$): $L = lim_(n -> oo) abs((a_(n + 1))/(a_n))$, then solve $L < 1$ (Lesson 7).
  + *The interval of convergence.* Plug in each endpoint. Name the test you use there and check its conditions ($p$-series test, AST, $n$th term test). Write the interval with $($ $)$ or $[$ $]$ (Lesson 8).
  + *A series for $f'$ or for an integral of $f$.* Work term by term. The radius stays the same. For $integral_a^x f(t) dif t$ the constant is $0$ (Lesson 10).
  + *An error.* If the value comes from an alternating series whose terms decrease to $0$, use the alternating series error bound: name the first unused term, and its sign tells over or under. Otherwise use the Lagrange error bound: state $M$ and compute $display(M/((n + 1)!)) abs(x - a)^(n + 1)$ (Lessons 3 and 5).
  + *A known series.* Compare with the six series of Lesson 11.
]

A full answer always shows the work that leads to a number. In a "justify" or "show that" part, a bare number earns nothing: name the test or the bound, and write the inequality.

== A function given by its derivatives

#example("12.1", [Derivatives at $x = 1$])[
  The function $f$ has derivatives of all orders, and $f^((n)) (1) = display(((n + 1)!)/3^n)$ for $n = 0, 1, 2, dots$
  \
  (a) Write the third-degree Taylor polynomial for $f$ about $x = 1$.
  \
  (b) Write the general term of the Taylor series for $f$ about $x = 1$.
  \
  (c) Find the interval of convergence of the Taylor series. Justify your answer.
  \
  (d) Write the second-degree Taylor polynomial for $f'$ about $x = 1$.

  #sol[ (a) The coefficients are
  $ c_n = (f^((n)) (1))/(n!) = ((n + 1)!)/(3^n n!) = (n + 1)/3^n, $
  because $(n + 1)! = (n + 1) dot n!$. So $c_0 = 1$, $c_1 = display(2/3)$, $c_2 = display(3/9 = 1/3)$, $c_3 = display(4/27)$, and
  $ P_3(x) = 1 + 2/3 (x - 1) + 1/3 (x - 1)^2 + 4/27 (x - 1)^3. $
  (b) The general term is $display(((n + 1)(x - 1)^n)/3^n)$. (Check: $n = 1$ gives $display(2/3) (x - 1)$.)
  \
  (c) *Radius.* With $a_n = display(((n + 1)(x - 1)^n)/3^n)$,
  $ abs((a_(n + 1))/(a_n)) = (n + 2)/(n + 1) dot abs(x - 1)/3 -> abs(x - 1)/3 = L. $
  The series converges when $L < 1$, that is, $abs(x - 1) < 3$, or $-2 < x < 4$. The radius is $R = 3$.
  \
  *Endpoints.* At $x = 4$, $(x - 1)^n = 3^n$, and the series is $sum_(n = 0)^oo (n + 1)$. Its terms go to $oo$, not $0$, so it diverges by the $n$th term test. At $x = -2$, $(x - 1)^n = (-3)^n$, and the series is $sum_(n = 0)^oo (-1)^n (n + 1)$. Its terms do not go to $0$ either ($abs(a_n) = n + 1$), so it diverges by the $n$th term test.
  \
  The interval of convergence is $(-2, 4)$.
  \
  (d) Differentiate $P_3$ term by term:
  $ 2/3 + 2/3 (x - 1) + 4/9 (x - 1)^2. $
  This is the second-degree Taylor polynomial for $f'$. (Check: its constant term is $f'(1) = display((2!)/3) = display(2/3)$.)]
]

== A function given by its series

#example("12.2", [A Maclaurin series with factorials])[
  Let $f(x) = display(sum_(n = 0)^oo ((-1)^n x^(2n))/((n + 1)!))$ for all $x$ where the series converges.
  \
  (a) Find the radius of convergence.
  \
  (b) Write the first three nonzero terms and the general term of the Maclaurin series for $f'$.
  \
  (c) Write the first four nonzero terms and the general term of the Maclaurin series for $display(integral_0^x f(t) dif t)$.
  \
  (d) Use the first two nonzero terms of the series in (c) to estimate $display(integral_0^1 f(t) dif t)$. Show that the estimate differs from the true value by less than $display(1/25)$. Is the estimate too big or too small?
  \
  (e) Find $f''(0)$. Does $f$ have a relative maximum, a relative minimum, or neither at $x = 0$? Justify your answer.

  #sol[ Write out the first terms: $f(x) = 1 - display(x^2/2 + x^4/6 - x^6/24) + dots.c$
  \
  (a) With $a_n = display(((-1)^n x^(2n))/((n + 1)!))$, and $(n + 2)! = (n + 2)(n + 1)!$,
  $ abs((a_(n + 1))/(a_n)) = x^(2n + 2)/((n + 2)!) dot ((n + 1)!)/x^(2n) = x^2/(n + 2) -> 0 quad "for every" x. $
  Since $L = 0 < 1$ for every $x$, the series converges for all $x$: $R = oo$.
  \
  (b) Differentiate term by term. The $n = 0$ term is the constant $1$, so the new series starts at $n = 1$:
  $ f'(x) = -x + 2/3 x^3 - 1/4 x^5 + dots.c = sum_(n = 1)^oo ((-1)^n 2n x^(2n - 1))/((n + 1)!). $
  (c) Integrate term by term from $0$ to $x$ (the constant is $0$):
  $ integral_0^x f(t) dif t = x - x^3/6 + x^5/30 - x^7/168 + dots.c = sum_(n = 0)^oo ((-1)^n x^(2n + 1))/((2n + 1)(n + 1)!). $
  (d) At $x = 1$ the series is $1 - display(1/6 + 1/30 - 1/168) + dots.c$, and the estimate is $1 - display(1/6 = 5/6)$. The series alternates, and its terms $display(1/((2n + 1)(n + 1)!))$ are positive and decreasing (both factors of the bottom grow), with limit $0$. So the alternating series error bound applies. The first unused term is $display(1/30)$:
  $ abs(integral_0^1 f(t) dif t - 5/6) <= 1/30 < 1/25. $
  The first unused term is positive, so $display(5/6)$ is *too small*.
  \
  (e) The coefficient of $x^2$ is $-display(1/2)$, so $f''(0) = 2! dot (-display(1/2)) = -1$. The series has no $x$ term, so $f'(0) = 0$. Since $f'(0) = 0$ and $f''(0) = -1 < 0$, $f$ has a *relative maximum* at $x = 0$ by the second derivative test (Handout 5).
  \
  (In fact, put $u = -x^2$ into the $e^u$ series to see that $f(x) = display((1 - e^(-x^2))/x^2)$ for $x != 0$.)]
]

#check("12.1")[
  + The function $f$ has $f^((n)) (0) = display((n!)/((n + 1)^2 2^n))$ for $n = 0, 1, 2, dots$ (a) Write the first four terms and the general term of the Maclaurin series for $f$. (b) Find its interval of convergence, and justify the endpoints.
  + Let $f$ be the function of Example 12.1, and let $g(x) = display(integral_1^x f(t) dif t)$. Write the first four nonzero terms and the general term of the Taylor series for $g$ about $x = 1$.
  + Let $f(x) = display(sum_(n = 0)^oo ((-1)^n x^(2n + 1))/((2n + 1) n!))$. Write the series for $f'(x)$ and name the function it equals. Then find $f'''(0)$.
  + The Maclaurin series for $f$ begins $2 - 3x^2 + 5x^4 - dots.c$ Does $f$ have a relative maximum, a relative minimum, or neither at $x = 0$? Justify your answer.
]

== A table of values and the Lagrange error bound

When the question gives only a few derivative values and a bound on a higher derivative, use the Lagrange error bound. Sometimes it also tells the *sign* of a higher derivative. Then the next box tells whether the estimate is too big or too small.

#tipbox(title: "Going further: the Lagrange form of the remainder")[
  #set par(justify: false)
  The Lagrange error bound comes from an exact formula. If $f$ has $n + 1$ derivatives on an interval that contains $a$ and $x$, then
  $ f(x) - P_n (x) = (f^((n + 1)) (z))/((n + 1)!) (x - a)^(n + 1) quad "for some number" z "between" a "and" x. $
  We do not know $z$. Replacing $abs(f^((n + 1)) (z))$ by its largest size $M$ gives the Lagrange error bound. But if we know the *sign* of $f^((n + 1))$ on the interval, the formula gives the sign of the error. For example, if $f^((4)) > 0$ on the interval, then $f(x) - P_3(x) = display((f^((4)) (z))/(4!)) (x - a)^4 > 0$ for $x != a$, so $P_3(x)$ is too small.
]

#example("12.3", [A table, a bound, and a sign])[
  The function $f$ has derivatives of all orders. The table gives values at $x = 2$.
  #align(center, table(
    columns: 5, align: center + horizon, inset: (x: 9pt, y: 6pt), stroke: 0.5pt + rgb("#9aa7b4"),
    fill: (x, y) => if y == 0 { accent-light } else { none },
    [$x$], [$f(x)$], [$f'(x)$], [$f''(x)$], [$f'''(x)$],
    [$2$], [$-1$], [$4$], [$-3$], [$6$],
  ))
  (a) Write the third-degree Taylor polynomial $P_3(x)$ for $f$ about $x = 2$, and use it to estimate $f(2.5)$.
  \
  (b) It is known that $abs(f^((4)) (x)) <= 12$ for $2 <= x <= 2.5$. Use the Lagrange error bound to show that $abs(f(2.5) - P_3(2.5)) <= display(1/32)$.
  \
  (c) It is also known that $f^((4)) (x) > 0$ for $2 <= x <= 2.5$. Is $P_3(2.5)$ greater than or less than $f(2.5)$? Explain.
  \
  (d) Can $f(2.5)$ equal $0.8$? Explain.

  #sol[ (a) $c_0 = -1$, $c_1 = 4$, $c_2 = display((-3)/(2!) = -3/2)$, $c_3 = display(6/(3!)) = 1$, so
  $ P_3(x) = -1 + 4(x - 2) - 3/2 (x - 2)^2 + (x - 2)^3. $
  With $x - 2 = display(1/2)$: $P_3(2.5) = -1 + 2 - display(3/8 + 1/8 = 3/4)$. So $f(2.5) approx display(3/4)$.
  \
  (b) Here $n = 3$, $M = 12$, and $abs(x - a) = display(1/2)$:
  $ abs(f(2.5) - P_3(2.5)) <= 12/(4!) (1/2)^4 = 12/24 dot 1/16 = 1/32. $
  (c) By the Lagrange form of the remainder, $f(2.5) - P_3(2.5) = display((f^((4)) (z))/(4!)) (display(1/2))^4$ for some $z$ between $2$ and $2.5$. Since $f^((4)) (z) > 0$, this is positive. So $f(2.5) > P_3(2.5)$: $P_3(2.5)$ is *less than* $f(2.5)$.
  \
  (d) From (b) and (c), $display(3/4) < f(2.5) <= display(3/4 + 1/32 = 25/32) = 0.78125$. Since $0.8 > 0.78125$, $f(2.5)$ cannot equal $0.8$.]
]

#check("12.2")[
  + The function $f$ has $f(0) = 2$, $f'(0) = -1$, $f''(0) = 6$, and $f'''(0) = 12$. Write $P_3(x)$ about $x = 0$ and use it to estimate $f(0.2)$.
  + For the function in Problem 1, $abs(f^((4)) (x)) <= 30$ for $0 <= x <= 0.2$. Find the Lagrange error bound for the estimate of $f(0.2)$.
  + For the same function, $f^((4)) (x) < 0$ for $0 <= x <= 0.2$. Is the estimate of $f(0.2)$ too big or too small? Give an interval that must contain $f(0.2)$.
  + The second-degree Taylor polynomial for $g$ about $x = 1$ is $4 + 3(x - 1) - (x - 1)^2$, and $abs(g'''(x)) <= 2$ for all $x$. Use the Lagrange error bound to show that $g(1.3)$ cannot equal $4.8$.
]

== Taylor polynomials from a differential equation

Sometimes we do not have a formula for $f$ at all, only a differential equation and one point. We can still find the Taylor polynomial: the equation gives $y'$, and differentiating the equation (with implicit differentiation, Handout 3) gives $y''$, $y'''$, and so on. Then plug in the point.

#example("12.4", [A Taylor polynomial for a solution])[
  Let $y = f(x)$ be the solution of $display((dif y)/(dif x)) = x + y^2$ with $f(0) = 1$.
  \
  (a) Find $f'(0)$, $f''(0)$, and $f'''(0)$.
  \
  (b) Write the third-degree Taylor polynomial for $f$ about $x = 0$, and use it to estimate $f(0.1)$.

  #sol[ (a) At $x = 0$, $y = 1$: $f'(0) = 0 + 1^2 = 1$.
  \
  Differentiate $y' = x + y^2$ with respect to $x$. By the chain rule, the derivative of $y^2$ is $2y y'$:
  $ y'' = 1 + 2 y y', quad "so" quad f''(0) = 1 + 2(1)(1) = 3. $
  Differentiate again, with the product rule on $2 y y'$:
  $ y''' = 2 y' y' + 2 y y'' = 2(y')^2 + 2 y y'', quad "so" quad f'''(0) = 2(1)^2 + 2(1)(3) = 8. $]

  #grid(columns: (1fr, 40%), column-gutter: 12pt, align: horizon, [
  #set par(justify: false)
  (b) The coefficients are $1$, $1$, $display(3/(2!) = 3/2)$, and $display(8/(3!) = 4/3)$:
  $ P_3(x) = 1 + x + 3/2 x^2 + 4/3 x^3. $
  So $f(0.1) approx 1 + 0.1 + 0.015 + 0.00133 approx 1.116$.
  \
  The figure shows the solution and $P_3$. They are very close near $x = 0$, but the solution grows much faster for larger $x$.
  ], fig("t12_desol", width: 100%, caption: [The solution of $y' = x + y^2$ through $(0, 1)$ (blue) and $P_3$ (dashed).]))
]

== Which known series is it?

Many AP questions end with a series that is one of the six series of Lesson 11 in disguise. Look at three things: the power of $x$ (is it $n$, $2n$, or $2n + 1$?), the bottom ($n!$, $(2n)!$, $(2n + 1)!$, $n$, or $2n + 1$), and the signs.

#example("12.5", [Name the function])[
  Each series is a known function. Name it.
  \
  (a) $sum_(n = 0)^oo ((-1)^n x^(2n))/(4^n (2n)!)$ #h(1.2em) (b) $sum_(n = 1)^oo ((-1)^(n + 1) x^(4n))/n$ #h(1.2em) (c) $sum_(n = 0)^oo x^(n + 1)/(n!)$
  \
  (d) $sum_(n = 0)^oo ((-1)^n x^(2n + 2))/((2n + 1)!)$ #h(1.2em) (e) $sum_(n = 0)^oo ((-1)^n pi^(2n + 1))/(6^(2n + 1) (2n + 1)!)$ (a number)

  #sol[ (a) Even powers, $(2n)!$, and alternating signs: a cosine. Since $4^n = 2^(2n)$, the term is $display((-1)^n/((2n)!) (x/2)^(2n))$. So the sum is $cos(display(x/2))$.
  \
  (b) Bottom $n$, alternating, starting at $n = 1$: the $ln(1 + u)$ series with $u = x^4$. The sum is $ln(1 + x^4)$ for $-1 < x^4 <= 1$, that is, on $[-1, 1]$.
  \
  (c) Take out one $x$: $x sum display(x^n/(n!)) = x e^x$.
  \
  (d) Take out one $x$: $x sum display(((-1)^n x^(2n + 1))/((2n + 1)!)) = x sin x$.
  \
  (e) The term is $display((-1)^n/((2n + 1)!) (pi/6)^(2n + 1))$: the sine series at $x = display(pi/6)$. The sum is $sin display(pi/6) = display(1/2)$.]
]

#check("12.3")[
  + Let $y = f(x)$ solve $display((dif y)/(dif x)) = 2y - x$ with $f(0) = 1$. Find $f'(0)$, $f''(0)$, and $f'''(0)$. Write $P_3(x)$ about $x = 0$ and estimate $f(0.1)$.
  + Let $y = f(x)$ solve $display((dif y)/(dif x)) = 3 - x y$ with $f(0) = 0$. Write the third-degree Taylor polynomial for $f$ about $x = 0$.
  + Name the function: $display(sum_(n = 0)^oo ((-1)^n x^(2n))/(3^n n!))$.
  + Name the function: $display(sum_(n = 0)^oo ((-1)^n (2x)^(2n))/((2n + 1)!))$ (for $x != 0$).
  + Find the sum of the number series $display(sum_(n = 1)^oo (-1)^(n + 1)/(n e^n))$.
]

#warnbox[
  - *Leaving out the factorial.* The coefficient of $(x - a)^n$ is $display((f^((n)) (a))/(n!))$, not $f^((n)) (a)$. In a table question, divide $f''$ by $2$ and $f'''$ by $6$.
  - *Skipping the endpoints.* The ratio test gives only the open interval. Each endpoint needs its own test, named, with its conditions checked.
  - *Mixing up the two error bounds.* The alternating series error bound needs an alternating series with terms that decrease to $0$. The Lagrange error bound needs $M$, a bound on the next derivative, and uses $(n + 1)!$ and $abs(x - a)^(n + 1)$.
  - *A bare number in a "show that" part.* Write the bound you use, the value you plug in, and the inequality, for example "$display(12/(4!) (1/2)^4 = 1/32)$".
  - *Wrong starting index after differentiating.* The constant term of a series becomes $0$, so the series for $f'$ often starts at $n = 1$.
]

#practice(12)[
  + #block(breakable: false)[*AP style.* The second-degree Taylor polynomial for $f$ about $x = 2$ is $7 - 3(x - 2) + 5(x - 2)^2$. What is $f''(2)$?
    #choices([$display(5/2)$], [$5$], [$10$], [$-3$])]
  + #block(breakable: false)[*AP style.* Which series is the Maclaurin series for $x^2 sin x$?
    #choices2([$sum_(n = 0)^oo ((-1)^n x^(2n + 3))/((2n + 1)!)$], [$sum_(n = 0)^oo ((-1)^n x^(2n + 1))/((2n + 3)!)$], [$sum_(n = 0)^oo ((-1)^n x^(2n + 3))/((2n + 3)!)$], [$sum_(n = 0)^oo x^(2n + 3)/((2n + 1)!)$])]
  + #block(breakable: false)[*AP style.* What is $display(lim_(x -> 0) (e^(x^2) - 1 - x^2)/x^4)$?
    #choices([$0$], [$display(1/24)$], [$display(1/2)$], [$1$])]
  + #block(breakable: false)[*AP style.* What is the radius of convergence of $display(sum_(n = 1)^oo (3x + 2)^n/(n^2 dot 4^n))$?
    #choices([$display(3/4)$], [$display(4/3)$], [$4$], [$12$])]
  + #block(breakable: false)[*AP style.* A function $f$ has $abs(f^((5)) (x)) <= 40$ for $0 <= x <= 1$. The fourth-degree Maclaurin polynomial for $f$ is used to estimate $f(display(1/2))$. What is the Lagrange error bound for this estimate?
    #choices([$display(1/192)$], [$display(1/96)$], [$display(1/48)$], [$display(1/3)$])]
  + #block(breakable: false)[*AP style.* What is the sum of $display(sum_(n = 0)^oo (-1)^n/((2n)!) (pi/2)^(2n))$?
    #choices([$-1$], [$0$], [$1$], [$display(pi/2)$])]
  + Name the function, or find the sum.
    \
    (a) $display(sum_(n = 1)^oo ((-1)^(n + 1) x^(n + 1))/n)$ #h(1.2em) (b) $display(sum_(n = 0)^oo x^n/(3^n n!))$ #h(1.2em) (c) $display(sum_(n = 0)^oo ((-1)^n x^(6n + 3))/((2n + 1)!))$ #h(1.2em) (d) $display(sum_(n = 0)^oo (ln 3)^n/(n!))$
  + The fourth-degree Maclaurin polynomial for a function $g$ is $P_4(x) = 3 - 2x^2 + display(1/4) x^4$.
    \
    (a) Find $g''(0)$ and $g^((4)) (0)$.
    \
    (b) Does $g$ have a relative maximum, a relative minimum, or neither at $x = 0$? Justify your answer.
    \
    (c) Write the fourth-degree Maclaurin polynomial for $h(x) = g(2x)$.
    \
    (d) Write the third-degree Maclaurin polynomial for $g'$ and the fifth-degree Maclaurin polynomial for $display(integral_0^x g(t) dif t)$.
  + The function $f$ has $f(-1) = 2$, $f'(-1) = 0$, $f''(-1) = -6$, and $f'''(-1) = 9$, and $abs(f^((4)) (x)) <= 18$ for $-1 <= x <= -0.8$.
    \
    (a) Write the third-degree Taylor polynomial for $f$ about $x = -1$, and use it to estimate $f(-0.8)$.
    \
    (b) Use the Lagrange error bound to bound the error of the estimate.
    \
    (c) Does $f$ have a relative maximum, a relative minimum, or neither at $x = -1$? Justify your answer.
  + Let $y = f(x)$ solve $display((dif y)/(dif x)) = x - y$ with $f(0) = 2$.
    \
    (a) Find $f'(0)$, $f''(0)$, and $f'''(0)$, and write the third-degree Taylor polynomial for $f$ about $x = 0$.
    \
    (b) Use it to estimate $f(0.2)$.
    \
    (c) The solution is $f(x) = x - 1 + 3e^(-x)$. Use the series for $e^(-x)$ to find the terms up to $x^3$ of its Maclaurin series, and compare with (a).
  + Let $f(x) = display(sum_(n = 0)^oo ((n + 2) x^n)/(n!))$.
    \
    (a) Find the radius of convergence.
    \
    (b) Find $f'(0)$ and $f''(0)$.
    \
    (c) Show that $f(x) = (x + 2) e^x$ by writing out the series for $2 e^x + x e^x$.
    \
    (d) Integrate the series term by term to find the exact value of $display(integral_0^1 f(x) dif x)$. (Hint: $display((n + 2)/((n + 1)!) = 1/(n!) + 1/((n + 1)!))$.)
  + *AP style.* The function $f$ has derivatives of all orders, and $f^((n)) (3) = display(((-1)^n n!)/((n + 1) 4^n))$ for $n = 0, 1, 2, dots$
    \
    (a) Write the third-degree Taylor polynomial for $f$ about $x = 3$.
    \
    (b) Write the general term of the Taylor series for $f$ about $x = 3$.
    \
    (c) Find the interval of convergence of the series. Justify your answer.
    \
    (d) Let $g(x) = display(integral_3^x f(t) dif t)$. Write the first three nonzero terms of the Taylor series for $g$ about $x = 3$.
  + *AP style.* Let $f(x) = display(sum_(n = 0)^oo ((-1)^n x^(2n + 1))/(16^n (2n + 1)))$.
    \
    (a) Find the interval of convergence. Justify your answer.
    \
    (b) Write the general term of the series for $f'(x)$, and find a closed form for $f'(x)$. (Hint: it is geometric.)
    \
    (c) Find $f'''(0)$.
    \
    (d) Use the first two nonzero terms to estimate $f(1)$. Bound the error, and tell whether the estimate is too big or too small.
]
