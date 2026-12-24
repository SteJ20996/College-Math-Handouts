#import "tpl.typ": *

#lesson(5, [Error Bounds for Taylor Approximations: How Many Terms?], [Goal: choose between the Lagrange error bound and the alternating series error bound, tell whether an estimate is too big or too small, and find how many terms (or what degree) give a required accuracy.], newpage: false)

== Two tools for one question

When we estimate a value such as $sin(0.4)$ or $e^(0.3)$ with a Taylor polynomial, we want to know how good the estimate is. The *error* is the distance between the true value and the estimate. An *error bound* is a number that the error is sure not to pass. We now have two ways to find one.

#keybox(title: "Two error bounds")[
  #set par(justify: false)
  + *The Lagrange error bound* (Lesson 3). If $abs(f^((n + 1)) (z)) <= M$ for every $z$ between $a$ and $x$, then
    $ abs(f(x) - P_n (x)) <= M/((n + 1)!) abs(x - a)^(n + 1). $
    It works for any Taylor polynomial, but it does not tell the sign of the error.
  + *The alternating series error bound* (Lesson 12 of Handout 11). If the value comes from a series whose terms switch sign, get smaller in size, and go to $0$, then the error of a partial sum is at most the size of the *first unused term*. The sign of that term tells the sign of the error: a positive first unused term means the estimate is too small (an *underestimate*); a negative one means it is too big (an *overestimate*).
]

To use the second tool, write out the Taylor series at the number $x$. For example, the Maclaurin series of $sin x$ from Lesson 4 at $x = 0.4$ is the number series
$ sin(0.4) = 0.4 - 0.4^3/(3!) + 0.4^5/(5!) - 0.4^7/(7!) + dots.c $

#example("5.1", [$sin(0.4)$ with two nonzero terms])[
  Estimate $sin(0.4)$ with the first two nonzero terms of the Maclaurin series of $sin x$. Bound the error, and tell whether the estimate is too big or too small.

  #sol[ The estimate is $0.4 - display(0.4^3/(3!) = 0.4 - 0.064/6) approx 0.4 - 0.010667 = 0.389333$.
  \
  The series for $sin(0.4)$ alternates. Each term is the one before times $display(0.4^2/((2n + 2)(2n + 3)))$, which is less than $1$, so the sizes decrease, and they go to $0$. So the alternating series error bound applies. The first unused term is
  $ + 0.4^5/(5!) = 0.01024/120 approx 0.0000853. $
  So the error is at most $0.0000853$. The first unused term is positive, so the estimate is an *underestimate*.
  \
  *Check.* A calculator gives $sin(0.4) approx 0.389418$. The true error is about $0.000085$, below the bound, and the estimate is below the true value.]
]

#tipbox(title: "Which bound should I use?")[
  #set par(justify: false)
  - If the series at your $x$ *alternates* and its terms decrease to $0$ (for example $sin x$ and $cos x$ at a small number, or $e^x$ at a negative number), the alternating series error bound is the easier one, and it also tells over or under.
  - If all terms are positive (like $e^x$ at a positive number), or the problem gives a bound on a derivative, or you do not know the series, use the Lagrange error bound.
  - For $sin x$ and $cos x$ with $M = 1$, the two bounds often give the same number. In Example 5.1 the estimate is $P_3 (0.4)$, but it is also $P_4 (0.4)$, because $sin x$ has no $x^4$ term. The Lagrange error bound with $n = 4$ is $display(1/(5!) dot 0.4^5)$, the same number as the first unused term.
]

#example("5.2", [$e^(-1/2)$ with four terms])[
  Use the first four terms of the Maclaurin series of $e^x$ to estimate $e^(-1/2)$. Is the estimate too big or too small? Give an interval that must contain $e^(-1/2)$.

  #sol[ Put $x = -display(1/2)$ into $e^x = 1 + x + display(x^2/(2!) + x^3/(3!)) + dots.c$:
  $ e^(-1/2) = 1 - 1/2 + 1/8 - 1/48 + 1/384 - dots.c $
  The first four terms give $display(1 - 1/2 + 1/8 - 1/48 = (48 - 24 + 6 - 1)/48 = 29/48) approx 0.6042$.
  \
  The signs alternate. The sizes are $display((1 \/ 2)^n/(n!))$, and each is the one before times $display((1 \/ 2)/(n + 1)) < 1$, so they decrease, and they go to $0$. The first unused term is $+display(1/384) approx 0.0026$. It is positive, so $display(29/48)$ is an *underestimate*, and
  $ 29/48 < e^(-1/2) < 29/48 + 1/384 = 233/384 approx 0.6068. $
  A calculator gives $e^(-1/2) approx 0.6065$, inside this interval.]
]

#grid(columns: (1fr, 47%), column-gutter: 14pt, align: horizon, [
#set par(justify: false)
The figure shows the partial sums of the series in Example 5.2. They jump above and below $e^(-1/2)$, and each jump is smaller than the one before. The true value is always caught between two partial sums next to each other. That is why the first unused term bounds the error, and why its sign tells over or under.
], fig("t05_zigzag", width: 100%, caption: [Partial sums of $1 - display(1/2 + 1/8 - 1/48) + dots.c$ zigzag around $e^(-1/2)$.]))

#check("5.1")[
  + Estimate $cos(0.3)$ with $1 - display(x^2/2)$. Bound the error with the alternating series error bound, and tell whether the estimate is too big or too small.
  + Estimate $e^(-0.2)$ with the first three terms of the series for $e^x$. Bound the error and tell over or under.
  + Estimate $sin(0.1)$ with its first nonzero term only. Bound the error and tell over or under.
  + Explain why the alternating series error bound cannot be used for the estimate $1 + 0.7 + display(0.7^2/2)$ of $e^(0.7)$. Which bound can be used?
]

== How many terms? The alternating series way

Now the question is turned around: we are given the accuracy we need, and we must find how many terms to use. With the alternating series error bound, keep adding terms until the *next* term is smaller than the required accuracy. Then stop, and do not add that next term.

#example("5.3", [$cos 1$ to within $0.001$])[
  How many nonzero terms of the Maclaurin series of $cos x$ are needed to estimate $cos 1$ with error less than $0.001$? Find the estimate. What is the degree of the Taylor polynomial you used?

  #sol[ At $x = 1$ the series is
  $ cos 1 = 1 - 1/(2!) + 1/(4!) - 1/(6!) + 1/(8!) - dots.c = 1 - 1/2 + 1/24 - 1/720 + 1/40320 - dots.c $
  (Lesson 12 of Handout 11 met this number series. Now we know it comes from the series of $cos x$.) It alternates, and the sizes $display(1/((2n)!))$ decrease to $0$.
  \
  We need the first unused term to be less than $0.001$. With three terms, the first unused term is $display(1/720) approx 0.00139$: too big. With four terms, it is $display(1/40320) approx 0.000025$: small enough. So we need *four* nonzero terms:
  $ 1 - 1/2 + 1/24 - 1/720 = (720 - 360 + 30 - 1)/720 = 389/720 approx 0.54028. $
  The last term used has $x^6$, so this is $P_6 (1)$, a polynomial of degree $6$. (A calculator gives $cos 1 approx 0.54030$.)]
]

#warnbox(title: "Terms are not the same as degree")[
  #set par(justify: false)
  Four nonzero terms of the series for $cos x$ reach the power $x^6$, so they form $P_6 (x)$. Four nonzero terms of the series for $sin x$ reach $x^7$: they form $P_7 (x)$. Four terms of the series for $e^x$ reach $x^3$: they form $P_3 (x)$. Always say which one the question asks for: the *number of terms* or the *degree*.
]

#check("5.2")[
  + How many nonzero terms of the series for $sin x$ are needed to estimate $sin(0.7)$ with error less than $10^(-4)$? What degree is that?
  + How many terms of the series for $e^x$ are needed to estimate $e^(-0.4)$ with error less than $0.001$? Find the estimate.
  + How many nonzero terms of the series for $cos x$ are needed to estimate $cos(0.2)$ with error less than $10^(-6)$?
  + A student estimates $sin(0.3)$ with $P_5 (0.3)$. Which terms are added? What is the first unused term? Bound the error and tell over or under.
]

== How many terms? The Lagrange way

When the terms do not alternate, use the Lagrange error bound. Find $M$ first. Then try $n = 1, 2, 3, dots$ until the bound $display(M/((n + 1)!)) abs(x - a)^(n + 1)$ is less than the required accuracy. The bound shrinks fast because $(n + 1)!$ grows fast. Always show that the $n$ you pick works and that $n - 1$ does not.

#example("5.4", [$e^(0.3)$ to within $10^(-4)$])[
  Find the smallest $n$ for which the Lagrange error bound guarantees that $P_n (0.3)$, the Maclaurin polynomial of $e^x$, is within $10^(-4)$ of $e^(0.3)$. Then find the estimate.

  #sol[ Every term of $e^(0.3) = 1 + 0.3 + display(0.3^2/(2!)) + dots.c$ is positive, so the alternating series error bound cannot be used.
  \
  Every derivative of $e^x$ is $e^x$. For $z$ between $0$ and $0.3$, $e^z <= e^(0.3)$, and $e^(0.3) < 3^(0.3) < 3^(1/2) = sqrt(3) < 2$. So we may take $M = 2$, and the bound is $display(2/((n + 1)!)) (0.3)^(n + 1)$.
  #vtable(
    ([$n$], [$2$], [$3$], [$4$]),
    ([bound], [$display(2 dot 0.3^3/(3!)) = 0.009$], [$display(2 dot 0.3^4/(4!)) = 0.000675$], [$display(2 dot 0.3^5/(5!)) = 0.0000405$]),
  )
  For $n = 3$ the bound is more than $10^(-4)$. For $n = 4$ it is less. So the smallest $n$ is $4$, and
  $ P_4 (0.3) = 1 + 0.3 + 0.045 + 0.0045 + 0.0003375 = 1.3498375 approx 1.34984. $
  (A calculator gives $e^(0.3) approx 1.34986$, so the true error is about $0.00002$.)]
]

#example("5.5", [$sin 1$ to within $10^(-5)$])[
  Find the smallest $n$ for which the Lagrange error bound guarantees $abs(sin 1 - P_n (1)) < 10^(-5)$, where $P_n (x)$ is the Maclaurin polynomial of $sin x$.

  #sol[ Every derivative of $sin x$ is $sin x$, $cos x$, $-sin x$ or $-cos x$, so its size is at most $1$. Take $M = 1$. With $abs(x - a) = 1$ the bound is $display(1/((n + 1)!))$. We need $(n + 1)! > 100000$. Since $8! = 40320$ is too small and $9! = 362880$ is big enough, $n + 1 = 9$, so the smallest $n$ is $8$. (For $n = 7$ the bound is $display(1/40320) approx 0.000025 > 10^(-5)$.)
  \
  *A closer look.* $sin x$ has no $x^8$ term, so $P_8 (x) = P_7 (x) = x - display(x^3/(3!) + x^5/(5!) - x^7/(7!))$, which has four nonzero terms. The estimate is
  $ 1 - 1/6 + 1/120 - 1/5040 = 4241/5040 approx 0.841468. $
  The alternating series error bound gives the same four terms: the first unused term is $display(1/(9!)) approx 0.0000028$.]
]

#check("5.3")[
  + Find the smallest $n$ for which the Lagrange error bound guarantees that $P_n (0.1)$ for $e^x$ is within $10^(-6)$ of $e^(0.1)$. Use $M = 2$.
  + Find the smallest $n$ for which the Lagrange error bound (with $M = 1$) guarantees that $P_n (0.4)$ for $cos x$ is within $10^(-4)$ of $cos(0.4)$.
  + Let $f(x) = cos(2x)$. Explain why $abs(f^((n + 1)) (z)) <= 2^(n + 1)$ for all $z$. Then find the smallest $n$ for which the Lagrange error bound guarantees that the Maclaurin polynomial $P_n (0.1)$ is within $10^(-5)$ of $f(0.1)$.
  + A function $f$ has $abs(f^((n)) (x)) <= 3$ for all $n$ and all $x$ in $[0, 1]$. Find the smallest $n$ for which the Lagrange error bound guarantees that the Maclaurin polynomial $P_n (1)$ is within $0.01$ of $f(1)$.
]

== For which $x$? And what to write on the AP exam

A third kind of question fixes the polynomial and the accuracy, and asks for which $x$ the estimate is good enough. Write the bound as an expression in $x$ and solve the inequality.

#example("5.6", [Where is $1 - x^2/2$ good enough for $cos x$?])[
  For which $x$ in $[0, 1]$ does the alternating series error bound guarantee
  $ abs(cos x - (1 - x^2/2)) < 0.01 ? $

  #sol[ For $0 <= x <= 1$ the series $cos x = 1 - display(x^2/(2!) + x^4/(4!) - x^6/(6!)) + dots.c$ alternates, and each term is the one before times $display(x^2/((2n + 1)(2n + 2))) <= display(1/2)$, so the sizes decrease to $0$. The first unused term is $display(x^4/24)$. So
  $ abs(cos x - (1 - x^2/2)) <= x^4/24, $
  and it is enough to have $display(x^4/24) < 0.01$, that is, $x^4 < 0.24$, or $x < root(4, 0.24)$. Since $0.7^4 = 0.2401$ is just above $0.24$, the number $root(4, 0.24)$ is just below $0.7$ (about $0.6999$). So the bound guarantees an error less than $0.01$ for
  $ 0 <= x < root(4, 0.24) approx 0.6999. $
  Since $cos x$ and $1 - display(x^2/2)$ are both even, the same holds for $-0.6999 < x <= 0$.]
]

#floatfig("t05_window", width: 50%, caption: [Example 5.6: the bound $display(x^4/24)$ is below $0.01$ for $0 <= x < 0.6999$ (green). The true error (dashed) lies just under the bound.])

The figure for Example 5.6 shows the bound $display(x^4/24)$ in orange. It crosses the line $y = 0.01$ at $x approx 0.6999$. To the left of that point the bound, and so the true error, is below $0.01$. The true error lies just under the bound, because the next term $display(x^6/720)$ is tiny here.

#keybox(title: "A complete answer on the AP exam")[
  #set par(justify: false)
  A bare number is never a full answer to an error question. Write three things.
  - *Name the bound.* "By the alternating series error bound ..." or "By the Lagrange error bound ...".
  - *Give its ingredient.* For the alternating bound: say that the series alternates with terms decreasing to $0$, and name the first unused term. For Lagrange: state $M$ and why $abs(f^((n + 1)) (z)) <= M$ between $a$ and $x$.
  - *Write the inequality* with numbers: for example $abs(sin(0.4) - 0.389333) <= display(0.4^5/(5!)) approx 0.0000853 < 0.0001$.
]

#check("5.4")[
  + For which $x$ in $[0, 1]$ does the alternating series error bound guarantee $abs(e^(-x) - (1 - x)) < 0.005$?
  + Show that $abs(sin x - (x - display(x^3/(3!) + x^5/(5!)))) < 2 times 10^(-4)$ for $abs(x) <= 1$. Name the bound you use.
  + #calc For which $x$ in $[0, 1]$ is $abs(sin x - x) < 0.001$ guaranteed by the alternating series error bound?
  + A function has Maclaurin series $f(x) = display(sum_(n = 0)^oo (-1)^n x^n/(n + 1)^2)$. Estimate $f(display(1/2))$ with the first three terms, and write a complete answer that shows the error is less than $0.01$. Is the estimate too big or too small?
]

#warnbox[
  - *Counting terms as degree.* Three nonzero terms of the series for $cos x$ form $P_4 (x)$, not $P_3 (x)$. Read the question: number of terms or degree?
  - *Using the alternating series error bound when the terms do not alternate.* $e^(0.3) = 1 + 0.3 + 0.045 + dots.c$ has only positive terms. Use the Lagrange error bound there.
  - *Using the last term used instead of the first unused term.* The error is bounded by the next term, the one you did *not* add.
  - *Taking $M$ at one point only.* $M$ must bound $abs(f^((n + 1)) (z))$ for *every* $z$ between $a$ and $x$. For $e^x$ on $[0, 0.3]$, $M = e^0 = 1$ is wrong; the largest value is at $z = 0.3$.
  - *Saying "too big" or "too small" from the Lagrange error bound.* That bound has no sign. Over or under comes from the sign of the first unused term of an alternating series, or from other facts about the function.
]

#practice(5)[
  + Estimate $sin(0.6)$ with the first two nonzero terms of the series for $sin x$. Bound the error and tell whether the estimate is too big or too small.
  + Estimate $cos(0.8)$ with the first three nonzero terms of the series for $cos x$. Bound the error and tell over or under.
  + Estimate $e^(-0.1)$ with the first three terms of the series for $e^x$. Bound the error, tell over or under, and give an interval that must contain $e^(-0.1)$.
  + How many terms of the series for $e^x$ are needed to estimate $e^(-0.3)$ with error less than $10^(-3)$? Find the estimate.
  + How many nonzero terms of the series for $cos x$ are needed to estimate $cos(0.5)$ with error less than $10^(-5)$? What is the degree of that Taylor polynomial?
  + The estimate $0.2 - display(0.2^3/(3!))$ of $sin(0.2)$ is $P_3 (0.2)$ and also $P_4 (0.2)$. Find three error bounds: the alternating series error bound, the Lagrange error bound with $n = 3$ and $M = 1$, and the Lagrange error bound with $n = 4$ and $M = 1$. Which is the smallest?
  + Example 5.4 estimated $e^(0.3)$ with $P_4 (0.3)$. Explain why the Lagrange error bound alone does not tell whether $P_4 (0.3)$ is too big or too small. Then decide, using the series.
  + Find the smallest $n$ for which the Lagrange error bound guarantees that $P_n (0.4)$ for $e^x$ is within $10^(-3)$ of $e^(0.4)$. Use $e^(0.4) < 2$.
  + A function $f$ has $abs(f^((n)) (x)) <= 2^n$ for all $n$ and all $x$ in $[0, display(1/2)]$. Find the smallest $n$ for which the Lagrange error bound guarantees that the Maclaurin polynomial $P_n (display(1/2))$ is within $0.001$ of $f(display(1/2))$.
  + #calc For which $x$ in $[0, 1]$ does the alternating series error bound guarantee
    $ abs(cos x - (1 - x^2/2 + x^4/24)) < 10^(-4) ? $
  + #calc Find the smallest $n$ for which the Lagrange error bound with $M = 3$ guarantees that $P_n (0.8)$ for $e^x$ is within $0.001$ of $e^(0.8)$. Find $P_n (0.8)$ and compare it with $e^(0.8)$.
  + #block(breakable: false)[*AP style.* What is the smallest number of nonzero terms of the Maclaurin series of $sin x$ that guarantees, by the alternating series error bound, an estimate of $sin(display(1/2))$ with error less than $10^(-6)$?
    #choices([$2$], [$3$], [$4$], [$5$])]
  + #block(breakable: false)[*AP style.* Let $f(x) = display(3/(x + 1))$. Then $abs(f^((n)) (x)) <= display((n!)/3^n)$ for all $x$ in $[2, 2.5]$. What is the smallest $n$ for which the Lagrange error bound guarantees that the Taylor polynomial $P_n (x)$ of $f$ at $x = 2$ gives $f(2.5)$ with error less than $0.001$?
    #choices([$2$], [$3$], [$4$], [$5$])]
  + *AP style.* The Taylor series of a function $f$ at $x = 1$ is $display(sum_(n = 0)^oo (-1)^n (x - 1)^n/((n + 2)!))$.
    (a) Write $P_2 (x)$, the second-degree Taylor polynomial of $f$ at $x = 1$.
    (b) Use $P_2 (x)$ to estimate $f(1.5)$.
    (c) Show that $abs(f(1.5) - P_2 (1.5)) < display(1/500)$. Is $P_2 (1.5)$ greater than or less than $f(1.5)$? Explain.
    (d) Find $f'''(1)$.
]
