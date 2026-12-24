#import "tpl.typ": *

#lesson(3, [The Lagrange Error Bound], [Goal: find a number that the error of a Taylor polynomial estimate is sure to be below, choose the bound $M$ for the next derivative, and use the bound in AP-style "show that" questions.], newpage: false)

== The error of an estimate

In Lessons 1 and 2 we used Taylor polynomials to estimate values such as $e^(0.1)$, $ln(1.2)$ and $sqrt(4.4)$. Each time we compared the estimate with a calculator value. But a calculator is not always allowed, and sometimes we do not know a formula for $f$ at all. We need a way to say how good an estimate is *without* knowing the true value.

#defbox(title: "Error (remainder)")[
  #set par(justify: false)
  Let $P_n (x)$ be a Taylor polynomial for $f$ centered at $a$. The *error*, also called the *remainder*, is
  $ R_n (x) = f(x) - P_n (x). $
  Its size $abs(R_n (x))$ is how far the estimate $P_n (x)$ is from the true value $f(x)$. An *error bound* is a number that $abs(R_n (x))$ is sure to be less than or equal to.
]

If $R_n (x) > 0$, the estimate $P_n (x)$ is too small (an *underestimate*). If $R_n (x) < 0$, it is too big (an *overestimate*).

#grid(columns: (1fr, 40%), column-gutter: 14pt, align: horizon, [
#set par(justify: false)
The figure shows the error $R_2(1)$ for $f(x) = e^x$ and its Maclaurin polynomial $P_2(x) = 1 + x + display(x^2/2)$. It is the gap between the two graphs at $x = 1$. Near the center the two graphs are almost the same, so the gap is tiny. As $x$ moves away from the center, the gap grows. Example 3.1 measures some of these gaps.
], fig("t03_gap", width: 100%, caption: [The error $R_2(1)$ is the gap between $e^x$ and $P_2$ at $x = 1$.]))

#example("3.1", [Looking at the error])[
  #calc Let $f(x) = e^x$. Its Maclaurin polynomials of degree $1$ and $2$ are $P_1(x) = 1 + x$ and $P_2(x) = 1 + x + display(x^2/2)$ (Lesson 1). Find $R_1$ and $R_2$ at $x = 0.2$ and at $x = 1$.

  #sol[ A calculator gives $e^(0.2) approx 1.221403$ and $e approx 2.718282$. Subtract each estimate from the true value.
  #align(center, table(
    columns: 5, align: center + horizon, inset: (x: 8pt, y: 5pt), stroke: 0.5pt + rgb("#9aa7b4"),
    fill: (x, y) => if y == 0 { accent-light } else { none },
    [$x$], [$P_1(x)$], [$P_2(x)$], [$R_1(x)$], [$R_2(x)$],
    [$0.2$], [$1.2$], [$1.22$], [$approx 0.0214$], [$approx 0.0014$],
    [$1$], [$2$], [$2.5$], [$approx 0.718$], [$approx 0.218$],
  ))
  All four errors are positive, so all four estimates are too small. Two patterns show. A higher degree gives a smaller error. And the error is much smaller at $x = 0.2$, close to the center $0$, than at $x = 1$.]
]

We usually cannot find $R_n (x)$ exactly: to do that we would need the true value $f(x)$, which is the number we are trying to estimate. So we look for a *bound* on the error instead.

#check("3.1")[
  + Let $f(1.1) = 3.000$ and $P_2(1.1) = 3.004$. Find $R_2(1.1)$. Is $P_2(1.1)$ too big or too small?
  + Explain why we usually cannot find the error $R_n (x)$ exactly.
  + #calc Let $f(x) = cos x$ and $P_2(x) = 1 - display(x^2/2)$. Find $P_2(0.3)$ and the error $R_2(0.3)$.
  + #calc Let $f(x) = e^x$ and $P_3(x) = 1 + x + display(x^2/2 + x^3/6)$. Find $R_3(0.6)$ and $R_3(-0.6)$. Which estimate is closer to the true value?
]

== The Lagrange error bound

The next fact gives a bound on the error. It uses the *next* derivative, the one of order $n + 1$, which the polynomial $P_n$ does not use.

#keybox(title: "The Lagrange error bound")[
  #set par(justify: false)
  Let $P_n (x)$ be the Taylor polynomial of degree $n$ for $f$ centered at $a$. Suppose $M$ is a number with
  $ abs(f^((n + 1)) (z)) <= M quad "for every" z "between" a "and" x. $
  Then
  $ abs(f(x) - P_n (x)) <= M/((n + 1)!) abs(x - a)^(n + 1). $
]

*How to remember it.* The next term of the Taylor polynomial would be $display((f^((n + 1)) (a))/((n + 1)!)) (x - a)^(n + 1)$. The bound has the same shape. We only replace $f^((n + 1)) (a)$ by $M$, the largest size of $f^((n + 1))$ on the interval from $a$ to $x$, and we take absolute values.

"Between $a$ and $x$" means every number of the interval with ends $a$ and $x$, the two ends included. $M$ does not have to be the exact largest value. Any larger number also works, but it gives a bigger (weaker) bound. On a non-calculator question we often replace the exact largest value by a simple number above it.

#example("3.2", [Bounding the error of $e^(0.2)$])[
  Use the Lagrange error bound to bound the error of the estimate $e^(0.2) approx P_2(0.2) = 1.22$.

  #sol[ Here $n = 2$, $a = 0$ and $x = 0.2$, so we need the third derivative. Every derivative of $e^x$ is $e^x$, so $f'''(z) = e^z$.
  \
  *Find $M$.* On the interval $[0, 0.2]$, $e^z$ is increasing, so its largest value is $e^(0.2)$. We do not know $e^(0.2)$ (it is the number we are estimating), so we use a simple number above it. Since $e < 3$, we have $e^(0.2) < 3^(0.2)$, and $3^(0.2) < 2$ because $2^5 = 32 > 3$. So $M = 2$ works.
  \
  *The bound.*
  $ abs(e^(0.2) - P_2(0.2)) <= 2/(3!) (0.2)^3 = (2 dot 0.008)/6 = 1/375 approx 0.0027. $
  So $e^(0.2)$ is within $0.0027$ of $1.22$. (Example 3.1 found the true error, about $0.0014$, which is indeed less than the bound.)]
]

#grid(columns: (1fr, 42%), column-gutter: 14pt, align: horizon, [
#set par(justify: false)
The same work holds for every $x$ in $[0, 0.5]$. There $e^z <= e^(0.5) < 3^(1/2) < 2$, so $M = 2$ works and
$ abs(e^x - P_2(x)) <= 2/(3!) x^3. $
The figure shows the true error under this bound. At $x = 0.5$ the bound is $display(2/6 dot 1/8 = 1/24)$.
], fig("t03_errbound", width: 100%, caption: [The error $e^x - P_2(x)$ stays below the Lagrange bound on $[0, 0.5]$.]))

#example("3.3", [Cosine needs $M = 1$])[
  Estimate $cos(0.5)$ with $P_2(x) = 1 - display(x^2/2)$, and bound the error.

  #sol[ $P_2(0.5) = 1 - display(0.25/2) = 0.875$.
  \
  The third derivative of $cos x$ is $sin x$. Every derivative of $cos x$ is $plus.minus sin x$ or $plus.minus cos x$, and these are never bigger than $1$ in size. So $M = 1$, and
  $ abs(cos(0.5) - P_2(0.5)) <= 1/(3!) (0.5)^3 = 0.125/6 = 1/48 approx 0.021. $]
]

#tipbox(title: "A sharper bound for sine and cosine")[
  #set par(justify: false)
  The Maclaurin polynomial of $cos x$ has only even powers, so the $x^3$ term is $0$ and $P_2 = P_3$. We may treat $1 - display(x^2/2)$ as $P_3$ and use $n = 3$ (fourth derivative, $M = 1$ again):
  $ abs(cos(0.5) - P_3(0.5)) <= 1/(4!) (0.5)^4 = 0.0625/24 = 1/384 approx 0.0026. $
  This bound is about eight times smaller. (A calculator gives $cos(0.5) approx 0.877583$, so the true error is about $0.00258$, just under this bound.) The same trick works for $sin x$, which has only odd powers, so $P_1 = P_2$, $P_3 = P_4$, and so on.
]

#keybox(title: "Choosing M")[
  #set par(justify: false)
  - *$sin x$ and $cos x$:* every derivative is $plus.minus sin x$ or $plus.minus cos x$, so $M = 1$ always works.
  - *$e^x$:* $e^z$ is increasing, so on the interval from $a$ to $x$ it is largest at the *right* end. For $x > 0$ (center $0$), $M = e^x$; replace it by a simple number above it (use $e < 3$). For $x < 0$ the interval is $[x, 0]$, so $M = e^0 = 1$.
  - *$ln x$, $display(1/x)$, $sqrt(x)$ (for $x > 0$):* the size of each higher derivative gets *smaller* as $z$ grows. So it is largest at the end of the interval nearest $0$ (the left end). See the next section.
  - *A given bound:* if the problem says "$abs(f^((4)) (x)) <= 9$ for all $x$ in $[1, 3]$", use $M = 9$.
]

#check("3.2")[
  + Explain why $M = 1$ works for every derivative of $sin x$.
  + A function $f$ has $abs(f'''(x)) <= 4$ for $0 <= x <= 0.5$. Let $P_2$ be its Maclaurin polynomial of degree $2$. Find a bound for $abs(f(0.5) - P_2(0.5))$.
  + Estimate $e^(-0.2)$ with $P_2(x) = 1 + x + display(x^2/2)$, and use the Lagrange error bound to bound the error. (Which end of $[-0.2, 0]$ gives $M$?)
  + In Lesson 1 we estimated $e^(0.1)$ with $P_3(0.1)$. Use the Lagrange error bound with $M = 2$ to bound the error.
  + Let $P_3(x) = x - display(x^3/6)$ for $sin x$. (a) Bound $abs(sin(0.3) - P_3(0.3))$ using $n = 3$. (b) Since $P_3 = P_4$ for $sin x$, find the sharper bound with $n = 4$.
]

== When the derivatives shrink as $x$ grows

For $ln x$, $display(1/x)$ and $sqrt(x)$, each higher derivative is a number times a negative power of $x$, such as $display(-6/x^4)$ or $display(3/8) x^(-5/2)$. For $x > 0$ the size of such a power gets smaller as $x$ grows. So on an interval of positive numbers, the size of the derivative is largest at the *left end*, the end nearest $0$. That end may be the center $a$ or the point $x$, so look at the interval first.

#example("3.4", [The error of $ln(1.5)$])[
  The Taylor polynomial of degree $3$ for $ln x$ centered at $1$ is $P_3(x) = (x - 1) - display((x - 1)^2/2 + (x - 1)^3/3)$ (Lesson 2). Estimate $ln(1.5)$ with it, and bound the error.

  #sol[ $P_3(1.5) = 0.5 - display(0.25/2 + 0.125/3 = 1/2 - 1/8 + 1/24 = 5/12) approx 0.4167$.
  \
  We need the fourth derivative. From $f'(x) = display(1/x)$: $f''(x) = -display(1/x^2)$, $f'''(x) = display(2/x^3)$, $f^((4)) (x) = -display(6/x^4)$.
  \
  *Find $M$.* On $[1, 1.5]$, $abs(f^((4)) (z)) = display(6/z^4)$ is largest at the left end $z = 1$: $M = 6$.
  \
  *The bound.*
  $ abs(ln(1.5) - P_3(1.5)) <= 6/(4!) (0.5)^4 = 6/24 dot 1/16 = 1/64 approx 0.0156. $
  So $ln(1.5)$ is within $0.0156$ of $display(5/12)$. (In fact $ln(1.5) approx 0.4055$, and the true error is about $0.0112$.)]
]

#example("3.5", [How good was the estimate of $sqrt(4.4)$?])[
  In Lesson 2 we estimated $sqrt(4.4)$ with the Taylor polynomial of degree $2$ for $sqrt(x)$ centered at $4$,
  $ P_2(x) = 2 + (x - 4)/4 - (x - 4)^2/64, quad P_2(4.4) = 2 + 0.1 - 0.0025 = 2.0975. $
  Show that this estimate is within $0.0002$ of $sqrt(4.4)$.

  #sol[ $f(x) = x^(1/2)$, $f'(x) = display(1/2) x^(-1/2)$, $f''(x) = -display(1/4) x^(-3/2)$, $f'''(x) = display(3/8) x^(-5/2)$.
  \
  *Find $M$.* On $[4, 4.4]$, $f'''(z) = display(3/8) z^(-5/2)$ is positive and largest at the left end $z = 4$. Since $4^(5/2) = (sqrt(4))^5 = 32$,
  $ M = 3/8 dot 1/32 = 3/256. $
  *The bound.*
  $ abs(sqrt(4.4) - P_2(4.4)) <= (3 \/ 256)/(3!) (0.4)^3 = 3/256 dot 1/6 dot 0.064 = 1/8000 = 0.000125. $
  Since $0.000125 < 0.0002$, the estimate $2.0975$ is within $0.0002$ of $sqrt(4.4)$.]
]

#check("3.3")[
  + For Example 3.4, a student takes $M = abs(f^((4)) (1.5)) = display(6/1.5^4) approx 1.19$. Explain the mistake.
  + Estimate $ln(0.9)$ with $P_2(x) = (x - 1) - display((x - 1)^2/2)$. Bound the error. (On $[0.9, 1]$, where is $abs(f'''(z)) = display(2/z^3)$ largest? Use $0.9^3 = 0.729$.)
  + Use the tangent line of $sqrt(x)$ at $x = 9$ to estimate $sqrt(9.3)$. Use the Lagrange error bound with $n = 1$ to bound the error.
  + In Lesson 1 we estimated $sqrt(1.1)$ with $P_2(x) = 1 + display(x/2 - x^2/8)$, the Maclaurin polynomial of $sqrt(1 + x)$. Its third derivative is $display(3/8) (1 + x)^(-5/2)$. Bound the error of $P_2(0.1)$.
]

== Given bounds and "show that" questions

On the AP exam the function is often unknown. The problem gives a few derivative values at the center and a bound for the next derivative. Then the Lagrange error bound is the only tool we can use.

#example("3.6", [AP style: a function known only by a table])[
  A function $f$ has derivatives of all orders. Its values at $x = 1$ are $f(1) = 4$, $f'(1) = -2$, $f''(1) = 6$ and $f'''(1) = -12$, and $abs(f^((4)) (x)) <= 9$ for $1 <= x <= 2$.
  \
  (a) Write the Taylor polynomial $P_3(x)$ for $f$ centered at $x = 1$, and use it to estimate $f(1.2)$.
  \
  (b) Use the Lagrange error bound to show that this estimate differs from $f(1.2)$ by less than $display(1/1000)$.
  \
  (c) Give an interval that must contain $f(1.2)$.

  #sol[ (a) The coefficients are $f(1) = 4$, $f'(1) = -2$, $display((f''(1))/(2!) = 6/2 = 3)$ and $display((f'''(1))/(3!) = -12/6 = -2)$:
  $ P_3(x) = 4 - 2(x - 1) + 3(x - 1)^2 - 2(x - 1)^3. $
  $P_3(1.2) = 4 - 0.4 + 0.12 - 0.016 = 3.704$.
  \
  (b) $1.2$ is in $[1, 2]$, so $M = 9$ works for every $z$ between $1$ and $1.2$:
  $ abs(f(1.2) - P_3(1.2)) <= 9/(4!) (0.2)^4 = 9/24 dot 0.0016 = 0.0006 < 1/1000. $
  (c) $f(1.2)$ is within $0.0006$ of $3.704$: #h(0.3em) $3.7034 <= f(1.2) <= 3.7046$.]
]

#warnbox(title: "The bound tells the size, not the sign")[
  #set par(justify: false)
  The Lagrange error bound controls $abs(f(x) - P_n (x))$. It does *not* say whether $P_n (x)$ is too big or too small. In Example 3.6 we cannot tell whether $3.704$ is above or below $f(1.2)$; we only know the interval in part (c). (Lesson 12 shows a way to find the sign when we know the sign of the next derivative.)
]

*Why the bound gets small.* Take $e^(0.5)$ with $M = 2$ (as in the figure above). The bound for $P_n (0.5)$ is $display(2/((n + 1)!)) (0.5)^(n + 1)$. The table shows how fast it shrinks.
#vtable(
  ([$n$], [$1$], [$2$], [$3$], [$4$], [$5$]),
  ([$(n + 1)!$], [$2$], [$6$], [$24$], [$120$], [$720$]),
  ([$(0.5)^(n + 1)$], [$0.25$], [$0.125$], [$0.0625$], [$0.03125$], [$0.015625$]),
  ([bound], [$0.25$], [$0.0417$], [$0.0052$], [$0.00052$], [$0.000043$]),
)
Each step multiplies the power by $0.5$, but it divides by the next factorial factor ($3$, $4$, $5$, $6$, ...), which keeps growing. Factorials grow much faster than powers (Lesson 2 of Handout 11), so the bound goes down quickly. For example, $P_4(0.5)$ is within $display(1/1920) approx 0.00052$ of $e^(0.5) = sqrt(e)$, which is less than $display(1/1000)$.

#check("3.4")[
  + A function $g$ has $abs(g'''(x)) <= 5$ for $2 <= x <= 3$. Let $P_2$ be its Taylor polynomial of degree $2$ centered at $2$. Find a bound for the error of $P_2(2.3)$.
  + Show that $P_3(0.5) = 0.5 - display(0.5^3/6)$ approximates $sin(0.5)$ with error less than $display(1/1000)$. (Hint: $P_3 = P_4$ for $sin x$.)
  + The Lagrange error bound shows that $abs(f(0.4) - P_2(0.4)) <= 0.003$, and $P_2(0.4) = 1.472$. Give an interval that must contain $f(0.4)$. Can you tell whether $1.472$ is too big or too small?
  + The Lagrange bound for $P_3(0.5)$ as an estimate of $e^(0.5)$ (with $M = 2$) is about $0.0052$. A student says: "So the true error of $P_3(0.5)$ is more than $0.004$." Is the student right? Explain.
]

#warnbox[
  - *Using the wrong derivative.* The bound for $P_n$ uses the derivative of order $n + 1$, with $(n + 1)!$ and the power $n + 1$. Do not use $f^((n))$ or $n!$.
  - *Taking $M$ at one point only.* $M$ must be at least as big as $abs(f^((n + 1)) (z))$ for *every* $z$ between $a$ and $x$. The value at the center alone is usually not enough.
  - *Choosing the wrong end.* For $e^x$ the largest value is at the right end. For $ln x$, $display(1/x)$ and $sqrt(x)$ it is at the left end, nearest $0$.
  - *Saying the error equals the bound.* The error is *at most* the bound. The true error is usually smaller.
  - *Reading a sign from the bound.* The bound says nothing about whether the estimate is too big or too small.
]

#practice(3)[
  + A function $f$ has $abs(f^((5)) (x)) <= 10$ for $0 <= x <= 1$. Let $P_4$ be its Maclaurin polynomial of degree $4$. Find a bound for $abs(f(0.5) - P_4(0.5))$.
  + A function $f$ has $abs(f'''(x)) <= 2$ for $3 <= x <= 4$. Let $P_2$ be its Taylor polynomial of degree $2$ centered at $3$. Find a bound for the error of $P_2(3.5)$.
  + Estimate $e^(0.4)$ with $P_2(x) = 1 + x + display(x^2/2)$, and bound the error with $M = 2$. Explain why $M = 2$ works.
  + Near $0$ we often use $sin x approx x$. Show that $sin(0.1) approx 0.1$ has error less than $0.0002$. (Hint: $P_1 = P_2$ for $sin x$.)
  + For $cos(0.2) approx P_2(0.2)$ with $P_2(x) = 1 - display(x^2/2)$: find the estimate, the Lagrange bound with $n = 2$, and the bound with $n = 3$. Which bound is better?
  + In Lesson 2 we found the Taylor polynomial of degree $3$ for $display(1/x)$ centered at $2$: $ P_3(x) = 1/2 - (x - 2)/4 + (x - 2)^2/8 - (x - 2)^3/16. $ Estimate $display(1/2.2)$ with it and bound the error. (The fourth derivative of $display(1/x)$ is $display(24/x^5)$.)
  + Use the tangent line of $root(3, x)$ at $x = 8$ to estimate $root(3, 8.3)$. The second derivative is $-display(2/9) x^(-5/3)$. Bound the error.
  + #calc The Taylor polynomial of degree $1$ for $sin x$ centered at $pi$ is $P_1(x) = -(x - pi)$, and $P_1 = P_2$. Estimate $sin 3$ with it, use the Lagrange error bound with $n = 2$ to bound the error, and compare with the true error.
  + Let $P_5(x) = 1 + x + display(x^2/(2!) + x^3/(3!) + x^4/(4!) + x^5/(5!))$. Find $P_5(1)$ as a fraction and show that it approximates $e$ with error less than $display(1/100)$. (Use $e < 3$.)
  + #calc A student bounds the error of $e^(0.5) approx P_2(0.5) = 1.625$ with $M = f'''(0) = 1$ and gets $display(1/48)$. Find the true error, and show that the student's "bound" is wrong. What $M$ should be used, and what bound does it give?
  + Use the tangent line of $sqrt(x)$ at $x = 25$ to estimate $sqrt(24)$. On $[24, 25]$ we have $z^(3/2) >= 24^(3/2) > 16^(3/2) = 64$. Use this to choose $M$, and bound the error.
  + #block(breakable: false)[*AP style.* A function $f$ has $abs(f^((4)) (x)) <= 8$ for $1 <= x <= 2$. Let $P_3$ be its Taylor polynomial of degree $3$ centered at $1$. Which of the following is the smallest bound that the Lagrange error bound guarantees for $abs(f(1.5) - P_3(1.5))$?
    #choices([$display(1/384)$], [$display(1/48)$], [$display(1/24)$], [$display(1/6)$])]
  + *AP style.* A function $f$ has derivatives of all orders, with $f(0) = 2$, $f'(0) = -1$, $f''(0) = 3$, $f'''(0) = -6$, and $abs(f^((4)) (x)) <= 6$ for $0 <= x <= 0.5$.
    (a)~Write the Maclaurin polynomial $P_3(x)$ for $f$.
    (b)~Use $P_3$ to estimate $f(0.4)$.
    (c)~Show that $abs(f(0.4) - P_3(0.4)) < 0.01$.
    (d)~Can $f(0.4)$ be equal to $1.79$? Explain.
]
