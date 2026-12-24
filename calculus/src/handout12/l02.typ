#import "tpl.typ": *

#lesson(2, [Taylor Polynomials Centered at $x = a$], [Goal: build the polynomial that matches a function and its derivatives at any point $x = a$, read derivatives back from a Taylor polynomial, and use its coefficients to describe the function near $a$.], newpage: false)

== Moving the center

A Maclaurin polynomial is built at $x = 0$, so it is good only near $0$. Sometimes $0$ is a bad place to start. The function $ln x$ is not even defined at $0$. And to estimate $sqrt(4.4)$ we would rather start at $4$, where $sqrt(4) = 2$ is easy, than at $0$.

So we build the polynomial around another point $x = a$, called the *center*. Instead of powers of $x$ we use powers of $(x - a)$, which are $0$ at $x = a$. The reason the formula works is the same as in Lesson 1: the $k$th derivative of $(x - a)^k$ is $k!$, and at $x = a$ the $k$th derivative of every other power of $(x - a)$ is $0$.

#defbox(title: "Taylor polynomial")[
  #set par(justify: false)
  The *Taylor polynomial of degree $n$ for $f$ centered at $x = a$* is
  $ P_n (x) = f(a) + f'(a) (x - a) + (f''(a))/(2!) (x - a)^2 + dots.c + (f^((n)) (a))/(n!) (x - a)^n = sum_(k = 0)^n (f^((k)) (a))/(k!) (x - a)^k. $
  It matches $f(a), f'(a), dots, f^((n)) (a)$. The coefficient of $(x - a)^k$ is $c_k = display((f^((k)) (a))/(k!))$. A Maclaurin polynomial is a Taylor polynomial with center $a = 0$.
]

Keep the powers of $(x - a)$ as they are. Do not multiply them out: the form with $(x - a)$ shows the derivatives at a glance, and it is the form the AP exam expects. The derivative table of Lesson 1 works the same way, with the derivatives evaluated at $a$ instead of $0$.

#example("2.1", [$ln x$ centered at $1$])[
  (a) Find $P_3(x)$ for $f(x) = ln x$ centered at $x = 1$. #h(0.5em) (b) Use it to estimate $ln 1.2$.

  #sol[ (a)
  #vtable(
    ([$k$], [$0$], [$1$], [$2$], [$3$]),
    ([$f^((k)) (x)$], [$ln x$], [$display(1/x)$], [$-display(1/x^2)$], [$display(2/x^3)$]),
    ([$f^((k)) (1)$], [$0$], [$1$], [$-1$], [$2$]),
    ([coefficient], [$0$], [$1$], [$-display(1/2)$], [$display(2/(3!)) = display(1/3)$]),
  )
  $ P_3(x) = (x - 1) - (x - 1)^2/2 + (x - 1)^3/3. $
  (b) Here $x - 1 = 0.2$:
  $ ln 1.2 approx 0.2 - 0.04/2 + 0.008/3 = 0.2 - 0.02 + 0.00267 approx 0.18267. $
  A calculator gives $ln 1.2 approx 0.18232$, so the error is about $0.0003$.]
]

#grid(columns: (1fr, 46%), column-gutter: 14pt, align: horizon, [
#set par(justify: false)
The figure shows $ln x$ with $P_1$, $P_2$, and $P_3$ centered at $1$. All three pass through the point $(1, 0)$ and have slope $1$ there. They hug the curve near $x = 1$ and drift away from it toward $x = 0$ and $x = 3$.
], fig("t02_ln", width: 100%, caption: [$y = ln x$ (thick) and its Taylor polynomials $P_1$, $P_2$, $P_3$ centered at $1$.]))

#example("2.2", [$sqrt(x)$ centered at $4$])[
  (a) Find $P_2(x)$ for $f(x) = sqrt(x)$ centered at $x = 4$. #h(0.5em) (b) Use it to estimate $sqrt(4.4)$.

  #sol[ (a) $f(x) = x^(1/2)$, $f'(x) = display(1/2) x^(-1/2)$, and $f''(x) = -display(1/4) x^(-3/2)$. At $x = 4$: $f(4) = 2$, $f'(4) = display(1/(2 dot 2) = 1/4)$, and $f''(4) = -display(1/(4 dot 8) = -1/32)$. The coefficient of $(x - 4)^2$ is $display((-1 \/ 32)/2 = -1/64)$:
  $ P_2(x) = 2 + (x - 4)/4 - (x - 4)^2/64. $
  (b) Here $x - 4 = 0.4$: $sqrt(4.4) approx 2 + 0.1 - display(0.16/64) = 2.1 - 0.0025 = 2.0975$. The calculator value is $2.09762$.]
]

#check("2.1")[
  + Find $P_3(x)$ for $f(x) = x^3$ centered at $x = 2$. Multiply it out. What do you get?
  + Find $P_3(x)$ for $f(x) = display(1/x^2)$ centered at $x = 1$.
  + Find $P_2(x)$ for $f(x) = root(3, x)$ centered at $x = 8$.
  + #calc Use your answer to item 3 to estimate $root(3, 8.3)$. Compare with the calculator value.
]

== Three more centers

#example("2.3", [Three Taylor polynomials])[
  Find each Taylor polynomial.
  \
  (a) $P_3(x)$ for $f(x) = display(1/x)$ at $a = 2$.
  \
  (b) $P_2(x)$ for $f(x) = cos x$ at $a = display(pi/3)$.
  \
  (c) $P_3(x)$ for $f(x) = e^x$ at $a = 1$.

  #sol[ (a) $f(x) = x^(-1)$, $f'(x) = -x^(-2)$, $f''(x) = 2x^(-3)$, $f'''(x) = -6x^(-4)$. At $x = 2$: $f(2) = display(1/2)$, #h(0.3em) $f'(2) = -display(1/4)$, #h(0.3em) $f''(2) = display(2/8 = 1/4)$, #h(0.3em) $f'''(2) = -display(6/16 = -3/8)$. Divide by $0!, 1!, 2!, 3!$:
  $ P_3(x) = 1/2 - (x - 2)/4 + (x - 2)^2/8 - (x - 2)^3/16. $
  (b) $f(display(pi/3)) = cos display(pi/3) = display(1/2)$, #h(0.3em) $f'(display(pi/3)) = -sin display(pi/3) = -display(sqrt(3)/2)$, #h(0.3em) $f''(display(pi/3)) = -cos display(pi/3) = -display(1/2)$. The coefficient of the square is $-display(1/4)$:
  $ P_2(x) = 1/2 - sqrt(3)/2 (x - pi/3) - 1/4 (x - pi/3)^2. $
  (c) Every derivative of $e^x$ at $1$ is $e^1 = e$. So every coefficient is $display(e/(k!))$:
  $ P_3(x) = e + e (x - 1) + e/2 (x - 1)^2 + e/6 (x - 1)^3 = e [1 + (x - 1) + (x - 1)^2/2 + (x - 1)^3/6]. $]
]

#check("2.2")[
  + Find $P_2(x)$ for $f(x) = sin x$ centered at $x = display(pi/6)$.
  + Find $P_2(x)$ for $f(x) = tan x$ centered at $x = display(pi/4)$.
  + Find $P_2(x)$ for $f(x) = 2^x$ centered at $x = 1$. (Recall $display(dif/(dif x)) 2^x = 2^x ln 2$.)
  + Find $P_3(x)$ for $f(x) = x^3 - 2x$ centered at $x = 1$.
]

== Taylor polynomials from a table, and back again

On the AP exam the function is often unknown. You are given only a table of its derivatives at the center. That is all the formula needs.

#example("2.4", [From a table of values])[
  A function $f$ has derivatives of all orders. Some values at $x = 2$ are shown.
  #vtable(
    ([$f(2)$], [$f'(2)$], [$f''(2)$], [$f'''(2)$]),
    ([$3$], [$-1$], [$4$], [$-6$]),
  )
  (a) Write the Taylor polynomial of degree $3$ for $f$ about $x = 2$. #h(0.5em) (b) Use it to estimate $f(2.1)$.

  #sol[ (a) The coefficients are $3$, $display((-1)/(1!)) = -1$, $display(4/(2!)) = 2$, and $display((-6)/(3!)) = -1$:
  $ P_3(x) = 3 - (x - 2) + 2 (x - 2)^2 - (x - 2)^3. $
  (b) Here $x - 2 = 0.1$: $f(2.1) approx 3 - 0.1 + 2(0.01) - 0.001 = 2.919$.]
]

*Reading derivatives back.* Since $c_k = display((f^((k)) (a))/(k!))$, we can go the other way:
$ f^((k)) (a) = k! dot c_k = k! dot ("coefficient of" (x - a)^k). $

#example("2.5", [Derivatives from a Taylor polynomial])[
  The Taylor polynomial of degree $4$ for $f$ about $x = 2$ is
  $ P_4(x) = 5 - 3 (x - 2) + 4 (x - 2)^2 + 1/2 (x - 2)^3 - 1/4 (x - 2)^4. $
  Find $f(2)$, $f'(2)$, $f''(2)$, $f'''(2)$, and $f^((4)) (2)$.

  #sol[ Multiply each coefficient by $k!$:
  $ f(2) = 5, quad f'(2) = -3, quad f''(2) = 2! dot 4 = 8, quad f'''(2) = 3! dot 1/2 = 3, quad f^((4)) (2) = 4! dot (-1/4) = -6. $
  A common slip is to give $f''(2) = 4$. The coefficient $4$ is $display((f''(2))/2)$, not $f''(2)$.]
]

#check("2.3")[
  + A function $f$ has $f(-1) = 4$, $f'(-1) = 2$, $f''(-1) = -3$, and $f'''(-1) = 12$. Write $P_3(x)$ about $x = -1$, and use it to estimate $f(-0.9)$.
  + #block(breakable: false)[The Taylor polynomial of degree $3$ for $g$ about $x = 3$ is
    $ P_3(x) = 7 + 2(x - 3) - 5(x - 3)^2 + 1/3 (x - 3)^3. $
    Find $g'(3)$, $g''(3)$, and $g'''(3)$.]
  + In the Taylor polynomial for $h$ about $x = 5$, the coefficient of $(x - 5)^4$ is $display(1/8)$. Find $h^((4)) (5)$.
  + A student writes $P_2(x) = f(2) + f'(2) x + display((f''(2))/2) x^2$ for the Taylor polynomial of $f$ about $x = 2$. What is wrong? Fix it.
]

== What the coefficients tell us

The first coefficients of a Taylor polynomial are $f(a)$, $f'(a)$, and $display((f''(a))/2)$. So they carry the facts of Handouts 4 and 5 about the graph near $x = a$.

#keybox(title: "Reading the graph from the coefficients")[
  #set par(justify: false)
  - The *tangent line* at $a$ is $P_1(x) = f(a) + f'(a) (x - a)$.
  - If the coefficient of $(x - a)$ is $0$, then $f'(a) = 0$: $a$ is a critical point.
  - The coefficient of $(x - a)^2$ has the sign of $f''(a)$. Positive: the graph is *concave up* at $a$. Negative: *concave down*.
  - Second derivative test (Handout 5): if $f'(a) = 0$ and $f''(a) > 0$, $f$ has a *local minimum* at $a$; if $f'(a) = 0$ and $f''(a) < 0$, a *local maximum*.
  - Tangent line estimates (Handout 4): where the graph is concave up, it lies above its tangent line, so the tangent line estimate is *too small* (an underestimate). Where it is concave down, the estimate is *too big* (an overestimate). The concavity must hold on the whole interval between $a$ and $x$.
]

#example("2.6", [A local extreme value, and a tangent line estimate])[
  (a) The Taylor polynomial of degree $3$ for $g$ about $x = 3$ is $P_3(x) = 2 + 5(x - 3)^2 - (x - 3)^3$. Does $g$ have a local maximum, a local minimum, or neither at $x = 3$?
  \
  (b) Use the tangent line of $f(x) = sqrt(x)$ at $x = 4$ (from Example 2.2) to estimate $sqrt(4.4)$. Is the estimate too big or too small?

  #sol[ (a) There is no $(x - 3)$ term, so $g'(3) = 0$. The coefficient of $(x - 3)^2$ is $5$, so $g''(3) = 2! dot 5 = 10 > 0$. By the second derivative test, $g$ has a *local minimum* at $x = 3$. (The $(x - 3)^3$ term does not change this.)
  \
  (b) The tangent line is $P_1(x) = 2 + display((x - 4)/4)$, so $sqrt(4.4) approx 2 + 0.1 = 2.1$. Since $f''(x) = -display(1/4) x^(-3/2) < 0$ for all $x > 0$, the graph is concave down on $[4, 4.4]$. It lies below its tangent line, so $2.1$ is *too big*. Indeed $sqrt(4.4) approx 2.0976 < 2.1$.]
]

== Derivatives and integrals of Taylor polynomials

Differentiate $P_n (x)$ term by term. The term $display((f^((k)) (a))/(k!)) (x - a)^k$ becomes
$ k dot (f^((k)) (a))/(k!) (x - a)^(k - 1) = (f^((k)) (a))/((k - 1)!) (x - a)^(k - 1). $
Since $f^((k))$ is the $(k - 1)$st derivative of $f'$, this is exactly the term of the Taylor polynomial for $f'$. So *the derivative of the Taylor polynomial of $f$ is the Taylor polynomial of $f'$*, one degree lower.

The same idea runs backward. Let $g(x) = integral_a^x f(t) dif t$. Then $g(a) = 0$ and $g'(x) = f(x)$. So the Taylor polynomial of $g$ is found by integrating the Taylor polynomial of $f$ from $a$ to $x$, one degree higher.

#example("2.7", [A derivative and an antiderivative])[
  The Taylor polynomial of degree $3$ for $f$ about $x = 1$ is
  $ P_3(x) = 2 - 3(x - 1) + 4(x - 1)^2 + 5(x - 1)^3. $
  (a) Find the Taylor polynomial of degree $2$ for $f'$ about $x = 1$.
  \
  (b) Let $g(x) = integral_1^x f(t) dif t$. Find the Taylor polynomial of degree $4$ for $g$ about $x = 1$.

  #sol[ (a) Differentiate term by term: $-3 + 8(x - 1) + 15(x - 1)^2$.
  \
  (b) Integrate each term from $1$ to $x$. For example, $integral_1^x (t - 1)^2 dif t = display((x - 1)^3/3)$. So
  $ 2(x - 1) - 3/2 (x - 1)^2 + 4/3 (x - 1)^3 + 5/4 (x - 1)^4. $
  There is no constant term, because $g(1) = integral_1^1 f(t) dif t = 0$.]
]

#check("2.4")[
  + The Taylor polynomial of degree $2$ for $f$ about $x = -2$ is $5 - 3(x + 2)^2$. Does $f$ have a local maximum, a local minimum, or neither at $x = -2$? Explain.
  + #block(breakable: false)[The Taylor polynomial of degree $3$ for $f$ about $x = 2$ is
    $ P_3(x) = 1 + 4(x - 2) - 2(x - 2)^2 + (x - 2)^3. $
    Does $f$ have a critical point at $x = 2$? Is the graph of $f$ concave up or concave down at $x = 2$?]
  + #calc Use the tangent line of $cos x$ at $x = display(pi/3)$ (from Example 2.3) to estimate $cos 1.1$. Is the estimate too big or too small? Explain.
  + Differentiate $P_3(x)$ for $ln x$ from Example 2.1. Which function has this as its Taylor polynomial about $x = 1$? Check by building that polynomial from its derivatives.
  + #block(breakable: false)[The Taylor polynomial of degree $3$ for $h$ about $x = 4$ is
    $ P_3(x) = 3 + 2(x - 4) - (x - 4)^2 + 6(x - 4)^3. $
    Find the Taylor polynomial of degree $2$ for $h'$, and of degree $4$ for $k(x) = integral_4^x h(t) dif t$, both about $x = 4$.]
]

#warnbox[
  - *Using $x$ instead of $(x - a)$.* About $x = 2$ the terms are $(x - 2)^k$, not $x^k$.
  - *Evaluating at $0$ instead of at the center.* Every derivative is evaluated at $x = a$.
  - *Reading a coefficient as a derivative.* $f^((k)) (a) = k! dot c_k$. If the coefficient of $(x - 2)^3$ is $display(1/2)$, then $f'''(2) = 3$, not $display(1/2)$.
  - *Sign slips with a negative center.* About $x = -1$ the terms are $(x - (-1))^k = (x + 1)^k$.
  - *Claiming an extreme value when $f'(a) != 0$.* A local maximum or minimum at $a$ needs the $(x - a)$ coefficient to be $0$ first.
]

#practice(2)[
  + Find $P_3(x)$ for $f(x) = e^x$ centered at $x = ln 2$.
  + Find $P_3(x)$ for $f(x) = sin x$ centered at $x = pi$.
  + A function $f$ has $f(3) = 1$, $f'(3) = -2$, $f''(3) = 6$, and $f'''(3) = 12$. Write $P_3(x)$ about $x = 3$, and use it to estimate $f(2.9)$.
  + #block(breakable: false)[The Taylor polynomial of degree $3$ for $f$ about $x = -1$ is
    $ P_3(x) = 4 + 5(x + 1) - 1/2 (x + 1)^2 + 1/6 (x + 1)^3. $
    Find $f(-1)$, $f'(-1)$, $f''(-1)$, and $f'''(-1)$.]
  + Find $P_2(x)$ for $f(x) = x^(3/2)$ centered at $x = 4$.
  + #calc Use your answer to item 5 to estimate $4.1^(3/2)$. Compare with the calculator value.
  + Use the tangent line of $x^(3/2)$ at $x = 4$ to estimate $4.1^(3/2)$. Is the estimate too big or too small? Explain.
  + The Taylor polynomial of degree $3$ for $f$ about $x = 1$ is $P_3(x) = 6 - 2(x - 1)^2 + (x - 1)^3$.
    \
    (a) Does $f$ have a critical point at $x = 1$? (b) Is it a local maximum or a local minimum? (c) Estimate $f(1.2)$.
  + #block(breakable: false)[The Taylor polynomial of degree $4$ for $f$ about $x = 2$ is
    $ P_4(x) = 1 - (x - 2) + 3(x - 2)^2 + 2(x - 2)^3 - (x - 2)^4. $
    Find the Taylor polynomial of degree $3$ for $f'$ about $x = 2$, and find $f'''(2)$.]
  + The Taylor polynomial of degree $2$ for $f$ about $x = -2$ is $P_2(x) = 3 + (x + 2) - 4(x + 2)^2$. Let $g(x) = integral_(-2)^x f(t) dif t$. Find the Taylor polynomial of degree $3$ for $g$ about $x = -2$, and use it to estimate $g(-1.9)$.
  + #block(breakable: false)[*AP style.* A function $f$ has $f(3) = 2$, $f'(3) = -4$, $f''(3) = 10$, and $f'''(3) = -12$. Which is the third-degree Taylor polynomial for $f$ about $x = 3$?
    #choices2([$2 - 4(x - 3) + 10(x - 3)^2 - 12(x - 3)^3$], [$2 - 4x + 5x^2 - 2x^3$], [$2 - 4(x - 3) + 5(x - 3)^2 - 2(x - 3)^3$], [$2 - 4(x - 3) + 5(x - 3)^2 - 4(x - 3)^3$])]
  + #block(breakable: false)[*AP style.* The Taylor polynomial of degree $4$ for $f$ about $x = 1$ is
    $ P_4(x) = 7 - 2(x - 1) + 1/3 (x - 1)^2 + 4(x - 1)^3 - (x - 1)^4. $
    What is $f'''(1)$?
    #choices([$4$], [$display(2/3)$], [$12$], [$24$])]
  + *AP style.* A function $f$ has derivatives of all orders, with $f(2) = -3$, $f'(2) = 5$, $f''(2) = -2$, and $f'''(2) = 9$.
    \
    (a) Write the Taylor polynomial of degree $3$ for $f$ about $x = 2$, and use it to estimate $f(1.9)$.
    \
    (b) Write the Taylor polynomial of degree $2$ for $f'$ about $x = 2$, and use it to estimate $f'(1.9)$.
    \
    (c) It is known that $f''(x) < 0$ for $1.9 <= x <= 2$. Is the tangent line estimate of $f(1.9)$ too big or too small? Explain.
]
