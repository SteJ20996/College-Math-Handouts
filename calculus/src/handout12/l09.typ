#import "tpl.typ": *

#lesson(9, [Representing Functions as Power Series], [Goal: write functions such as $1/(1 + x)$ and $4/(2 - x)$ as geometric power series, find the interval where the series equals the function, and read coefficients and derivatives from the series.], newpage: false)

== A geometric series is a formula for a function

Lesson 6 showed that the geometric power series $sum_(n = 0)^oo x^n$ converges when $abs(x) < 1$, and that its sum is $1/(1 - x)$. Now read that fact from right to left:
$ 1/(1 - x) = 1 + x + x^2 + x^3 + dots.c = sum_(n = 0)^oo x^n quad "for" -1 < x < 1. $
The left side is a function. The right side is a power series. For every $x$ in $(-1, 1)$ they give the same number. We say that the power series *represents* the function $1/(1 - x)$ on the interval $(-1, 1)$. A power series is like a polynomial that never ends, so it is easy to work with: in Lesson 10 we will differentiate and integrate it term by term, and that will give series for $ln(1 + x)$ and $arctan x$.

#grid(columns: (1fr, 47%), column-gutter: 14pt, align: horizon, [
#set par(justify: false)
The figure shows $y = 1/(1 - x)$ (thick blue) and three partial sums $S_2 = 1 + x + x^2$, $S_5$ and $S_10$. Inside $(-1, 1)$ (shaded) the partial sums move closer to the function as the degree grows. Outside, they run away from it. At $x = -1.5$, for example, the function equals $0.4$, but the partial sums jump up and down by larger and larger amounts. The series and the function agree *only* on the interval of convergence.
], fig("t09_geom", width: 100%, caption: [$y = 1/(1 - x)$ and partial sums of $sum x^n$. They agree only on $(-1, 1)$.]))

The same idea works whenever a function can be put in the form $a/(1 - r)$. Replace $r$ by any expression in $x$:

#keybox(title: "The geometric pattern")[
  #set par(justify: false)
  $ a/(1 - r) = a + a r + a r^2 + a r^3 + dots.c = sum_(n = 0)^oo a r^n quad "when" abs(r) < 1. $
  + Write the function as $display(a/(1 - "something"))$. That "something" is $r$.
  + The series is $sum a r^n$. Simplify the general term.
  + The series equals the function exactly when $abs(r) < 1$. Solve this for $x$ to get the interval.
  + At the endpoints $abs(r) = 1$, so the series diverges by the geometric series test (its terms do not go to $0$). The interval of a geometric series is always *open*.
]

#example("9.1", [Three quick ones])[
  Find a power series for each function, and give the interval where it represents the function.

  (a) $1/(1 + x)$ #h(2em) (b) $1/(1 - 3x)$ #h(2em) (c) $1/(1 + x^2)$

  #sol[ (a) Write the bottom as $1$ minus something: $1 + x = 1 - (-x)$. So $a = 1$ and $r = -x$:
  $ 1/(1 + x) = sum_(n = 0)^oo (-x)^n = sum_(n = 0)^oo (-1)^n x^n = 1 - x + x^2 - x^3 + dots.c $
  It is valid when $abs(-x) < 1$, that is $abs(x) < 1$. The interval is $(-1, 1)$. At $x = plus.minus 1$ we have $abs(r) = 1$, so the series diverges there. A quick test: at $x = 0.1$ the series gives $1 - 0.1 + 0.01 - 0.001 + dots.c = 0.90909 dots$, and $1/1.1 = 0.90909 dots$ too.

  (b) Here $a = 1$ and $r = 3x$:
  $ 1/(1 - 3x) = sum_(n = 0)^oo (3x)^n = sum_(n = 0)^oo 3^n x^n = 1 + 3x + 9x^2 + 27x^3 + dots.c $
  It is valid when $abs(3x) < 1$, that is $abs(x) < 1/3$. The interval is $(-1/3, 1/3)$, and the *radius of convergence* is $R = 1/3$. Notice that the interval comes from $abs(r) < 1$, not from $abs(x) < 1$.

  (c) Here $r = -x^2$:
  $ 1/(1 + x^2) = sum_(n = 0)^oo (-x^2)^n = sum_(n = 0)^oo (-1)^n x^(2n) = 1 - x^2 + x^4 - x^6 + dots.c $
  It is valid when $abs(-x^2) < 1$, that is $x^2 < 1$, so the interval is $(-1, 1)$. Only even powers appear. The function $1/(1 + x^2)$ is defined for *every* $x$, but its series works only on $(-1, 1)$. At $x = 2$ the function is $1/5$, while the series $1 - 4 + 16 - 64 + dots.c$ diverges. Lesson 10 integrates this series to get the series for $arctan x$.]
]

#check("9.1")[
  For items 1 to 3, write the first four terms and the general term of a power series for the function, and give the interval where the series represents it.
  #grid(columns: (1fr, 1fr, 1fr), column-gutter: 12pt, row-gutter: 2pt,
  [
    + $1/(1 + x \/ 2)$
  ],
  [
    #set enum(start: 2)
    + $1/(1 - 5x)$
  ],
  [
    #set enum(start: 3)
    + $1/(1 + x^3)$
  ])
  #set enum(start: 4)
  + At $x = 1/2$ the function $1/(1 - 5x)$ equals $-2/3$. What does its series from item 2 do at $x = 1/2$? Explain.
]

== Rewrite first: make the bottom start with $1$

Most functions do not come with a $1$ in front of the bottom. Factor out the number in front so that the bottom reads $1 - r$. If there is an extra power of $x$ on top, keep it outside and multiply it in at the end.

#example("9.2", [Factor out the constant])[
  Find a power series for each function and its interval.

  (a) $4/(2 - x)$ #h(2em) (b) $1/(5 + x)$

  #sol[ (a) Factor $2$ out of the bottom: $2 - x = 2(1 - x/2)$. So
  $ 4/(2 - x) = 4/(2 (1 - x \/ 2)) = 2/(1 - x \/ 2), quad a = 2, quad r = x/2. $
  $ 4/(2 - x) = sum_(n = 0)^oo 2 (x/2)^n = sum_(n = 0)^oo x^n/2^(n - 1) = 2 + x + x^2/2 + x^3/4 + dots.c $
  It is valid when $abs(x/2) < 1$, that is $abs(x) < 2$. The interval is $(-2, 2)$, with $R = 2$.

  (b) Factor $5$ out: $5 + x = 5(1 + x/5) = 5(1 - (-x/5))$. So $a = 1/5$ and $r = -x/5$:
  $ 1/(5 + x) = sum_(n = 0)^oo 1/5 (-x/5)^n = sum_(n = 0)^oo ((-1)^n x^n)/5^(n + 1) = 1/5 - x/25 + x^2/125 - dots.c $
  It is valid when $abs(x/5) < 1$, so the interval is $(-5, 5)$. Keep the $1/5$ in front: forgetting it is the most common mistake here.]
]

#example("9.3", [An extra power of $x$])[
  Find a power series for $x^3/(1 + 2x)$ and its interval.

  #sol[ First find the series of $1/(1 + 2x)$: here $a = 1$ and $r = -2x$, so
  $ 1/(1 + 2x) = sum_(n = 0)^oo (-2x)^n = sum_(n = 0)^oo (-2)^n x^n = 1 - 2x + 4x^2 - 8x^3 + dots.c, quad abs(x) < 1/2. $
  Then multiply every term by $x^3$. The powers go up by $3$:
  $ x^3/(1 + 2x) = sum_(n = 0)^oo (-2)^n x^(n + 3) = x^3 - 2x^4 + 4x^5 - 8x^6 + dots.c $
  Multiplying by $x^3$ does not change where the series converges, so the interval is still $(-1/2, 1/2)$.]
]

#check("9.2")[
  Find a power series (first four terms and the general term) for each function, and give its interval.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $6/(3 - x)$
    + $x/(1 - x^2)$
  ],
  [
    #set enum(start: 3)
    + $2/(3 + x^2)$
    + $x^2/(3 - 2x)$
  ])
]

== A center other than $0$

A power series centered at $a$ uses powers of $(x - a)$ (Lesson 6). To get one from the geometric pattern, write the bottom in terms of $(x - a)$ first. Then make it start with $1$, as before. Keep $(x - a)$ as one block: do not multiply it out.

#example("9.4", [Two series centered at $x = 1$])[
  (a) Find a power series for $1/x$ centered at $a = 1$, and its interval.
  \
  (b) Find a power series for $1/(4 - x)$ centered at $a = 1$, and its interval.

  #sol[ (a) Write $x$ with the block $(x - 1)$ in it: $x = 1 + (x - 1) = 1 - (-(x - 1))$. So $a = 1$ and $r = -(x - 1)$:
  $ 1/x = sum_(n = 0)^oo (-1)^n (x - 1)^n = 1 - (x - 1) + (x - 1)^2 - (x - 1)^3 + dots.c $
  It is valid when $abs(x - 1) < 1$, that is $0 < x < 2$. The interval is $(0, 2)$: center $1$, radius $1$. The function $1/x$ is defined at $x = 3$, but the series is not: at $x = 3$ it is $1 - 2 + 4 - 8 + dots.c$, which diverges.

  (b) Write $4 - x = 3 - (x - 1) = 3 (1 - (x - 1)/3)$. So $a = 1/3$ and $r = (x - 1)/3$:
  $ 1/(4 - x) = sum_(n = 0)^oo 1/3 ((x - 1)/3)^n = sum_(n = 0)^oo (x - 1)^n/3^(n + 1) = 1/3 + (x - 1)/9 + (x - 1)^2/27 + dots.c $
  It is valid when $abs(x - 1) < 3$, that is $-2 < x < 4$. Lesson 4 of Handout 11 found that $sum ((x - 1)/3)^n$ converges on this interval with sum $3/(4 - x)$. Here we used the same fact the other way round, to turn a function into a series.]
]

#grid(columns: (1fr, 42%), column-gutter: 14pt, align: horizon, [
#set par(justify: false)
The figure shows $y = 1/x$ with two partial sums of its series centered at $1$ from Example 9.4(a). They hug the curve on $(0, 2)$ and leave it outside. The function goes on past $x = 2$, but the series does not.
], fig("t09_center1", width: 100%, caption: [$y = 1/x$ with $S_2$ and $S_7$ of the series centered at $1$.]))

#tipbox(title: "Center and radius from the bottom")[
  #set par(justify: false)
  For $1/(c - x)$ centered at $a$, the radius is the distance from $a$ to the point where the bottom is $0$. In Example 9.4(b) the bottom is $0$ at $x = 4$, and the distance from $1$ to $4$ is $3$. This is a good way to check your answer.
]

#check("9.3")[
  Find a power series centered at the given point, and give its interval.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $1/(2 - x)$, #h(0.3em) $a = 1$
    + $1/(x + 3)$, #h(0.3em) $a = 1$
  ],
  [
    #set enum(start: 3)
    + $1/(5 - x)$, #h(0.3em) $a = 3$
    + $2/x$, #h(0.3em) $a = -1$
  ])
]

== Splitting a fraction, and reading off derivatives

When the bottom is a product, partial fractions (Handout 9) split the function into two geometric pieces. Each piece has its own interval. The sum of the two series converges where *both* do.

#example("9.5", [Partial fractions first])[
  Find a power series for $f(x) = 1/((1 - x)(1 - 2x))$ and its interval.

  #sol[ Split the fraction into two simpler ones:
  $ 1/((1 - x)(1 - 2x)) = A/(1 - x) + B/(1 - 2x). $
  Multiply both sides by $(1 - x)(1 - 2x)$: #h(0.3em) $1 = A(1 - 2x) + B(1 - x)$.
  \
  At $x = 1$: $1 = -A$, so $A = -1$. #h(1em) At $x = 1/2$: $1 = B/2$, so $B = 2$. So
  $ f(x) = 2/(1 - 2x) - 1/(1 - x) = sum_(n = 0)^oo 2 (2x)^n - sum_(n = 0)^oo x^n = sum_(n = 0)^oo (2^(n + 1) - 1) x^n. $
  The first terms are $1 + 3x + 7x^2 + 15x^3 + dots.c$. The first series needs $abs(2x) < 1$ and the second needs $abs(x) < 1$. Both hold when $abs(x) < 1/2$, so the interval is $(-1/2, 1/2)$.]
]

*Derivatives from the series.* In Lesson 4 we saw that if $f(x) = sum c_n x^n$, then $c_n = (f^((n)) (0))/(n!)$. So
$ f^((n)) (0) = n! dot c_n. $
Once we have the series, every derivative at the center can be read off without differentiating at all.

#example("9.6", [A fifth derivative with no work])[
  Let $f(x) = 1/(1 + 2x)$ and $g(x) = x^3/(1 + 2x)$. Use the series from Example 9.3 to find $f^((5)) (0)$ and $g^((5)) (0)$.

  #sol[ $f(x) = sum (-2)^n x^n$, so the coefficient of $x^5$ is $c_5 = (-2)^5 = -32$. Then
  $ f^((5)) (0) = 5! dot (-32) = 120 dot (-32) = -3840. $
  $g(x) = x^3 - 2x^4 + 4x^5 - dots.c$, so the coefficient of $x^5$ is $4$, and $g^((5)) (0) = 5! dot 4 = 480$. Finding these by differentiating five times would take a long time.]
]

#check("9.4")[
  + Let $f(x) = 1/(1 - x \/ 3)$. Find $f^((4)) (0)$.
  + Let $f(x) = x^2/(1 - x)$. Find $f^((6)) (0)$.
  + Use the series from Example 9.1(c), now with a new question: for $f(x) = 1/(1 + x^2)$, find $f^((5)) (0)$ and $f^((6)) (0)$.
  + Use partial fractions to find a power series for $display(3/((1 + x)(1 - 2x)))$, and give its interval.
]

#warnbox[
  #set par(justify: false)
  - *Not making the bottom start with $1$.* $1/(2 - x)$ is not $sum (x/2)^n$. Factor first: $display(1/(2 - x) = (1 \/ 2)/(1 - x \/ 2))$, so the series is $sum x^n/2^(n + 1)$.
  - *Losing the sign of $r$.* For $1/(1 + x)$ the ratio is $r = -x$, so the signs alternate: $1 - x + x^2 - dots.c$
  - *Taking the interval from $abs(x) < 1$.* The condition is $abs(r) < 1$. For $1/(1 - 3x)$ it gives $abs(x) < 1/3$.
  - *Thinking the series works wherever the function does.* $1/(1 + x^2)$ is defined for all $x$, but its series converges only on $(-1, 1)$.
  - *Putting endpoints in the interval.* At an endpoint of a geometric series $abs(r) = 1$, so it always diverges there.
]

#practice(9)[
  + Write the first four terms and the general term of a power series for $1/(1 + 6x)$, and give its interval.
  + Find a power series for $1/(1 + x^4)$ and its interval.
  + Find a power series for $10/(5 - x)$ and its interval.
  + Find a power series for $1/(2 + 3x)$ and its interval.
  + Find a power series for $x/(4 + x^2)$ and its interval.
  + Find a power series for $x^2/(1 + 4x)$ and its interval.
  + Find a power series for $1/(3 - x)$ centered at $a = 2$, and its interval.
  + Find a power series for $1/(x + 2)$ centered at $a = 3$, and its interval.
  + For which $x$ does $sum_(n = 0)^oo ((-1)^n x^(3n))/8^n$ converge? For those $x$, which function does it equal?
  + Use partial fractions to find a power series for $display(4/((1 + x)(1 - 3x)))$. Give its interval.
  + Let $f(x) = x^3/(1 - x^2)$. Find $f^((7)) (0)$ and $f^((8)) (0)$.
  + Use the first three terms of your series from item 1 to estimate $display(1/1.06)$. Use the alternating series error bound to bound the error, and tell whether the estimate is too big or too small.
  + #block(breakable: false)[*AP style.* Which of the following is a power series for $x/(2 + x)$ when $abs(x) < 2$?
    #choices2([$sum_(n = 0)^oo ((-1)^n x^(n + 1))/2^n$], [$sum_(n = 0)^oo ((-1)^n x^(n + 1))/2^(n + 1)$], [$sum_(n = 0)^oo x^(n + 1)/2^(n + 1)$], [$sum_(n = 0)^oo ((-1)^n x^n)/2^(n + 1)$])]
  + *AP style.* Let $f(x) = 1/(5 - 2x)$.
    (a) Write the first four terms and the general term of the Maclaurin series for $f$. \
    (b) Find the interval of convergence of the series. Justify your answer. \
    (c) Find $f^((4)) (0)$. \
    (d) The function is defined at $x = 3$, with $f(3) = -1$. Explain why the series cannot be used to find $f(3)$.
]
