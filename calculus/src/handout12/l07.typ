#import "tpl.typ": *

#lesson(7, [Finding the Radius of Convergence], [Goal: use the ratio test to find the radius of convergence of a power series, including series with a center other than $0$, a number inside the power, factorials, or powers that skip.], newpage: false)

== The ratio test with $x$ in the terms

Lesson 6 showed that a power series $display(sum_(n = 0)^oo c_n (x - a)^n)$ converges on an interval centered at $a$. The *radius of convergence* $R$ is the distance from the center to either end of that interval. Now we find $R$.

Pick one number $x$ and keep it fixed. Then the power series is an ordinary series of numbers, with terms $a_n = c_n (x - a)^n$. The ratio test (Lesson 10 of Handout 11) works on such a series, and it is the right tool here, because the terms contain the power $(x - a)^n$. Since $x$ is fixed, the factor $abs(x - a)$ comes out of the limit:
$ L = lim_(n -> oo) abs((a_(n + 1))/(a_n)) = lim_(n -> oo) abs((c_(n + 1) (x - a)^(n + 1))/(c_n (x - a)^n)) = abs(x - a) dot lim_(n -> oo) abs((c_(n + 1))/(c_n)). $
So $L$ is not one number: it depends on $x$. The series converges (absolutely) for the $x$-values with $L < 1$, and diverges for the $x$-values with $L > 1$.

#keybox(title: "Finding the radius of convergence by the ratio test")[
  #set par(justify: false)
  + Write the whole term $a_n$, *including* the power of $(x - a)$, and write $a_(n + 1)$ by replacing every $n$ by $n + 1$.
  + Simplify $abs(display((a_(n + 1))/(a_n)))$. Group the powers of $(x - a)$, the other powers, the factorials, and the polynomials in $n$.
  + Take the limit as $n -> oo$. The number $x$ stays fixed, so $abs(x - a)$ is a constant. This gives $L$ in terms of $x$.
  + Solve $L < 1$ for $x$ and write the answer as $abs(x - a) < R$. The number $R$ is the radius.
]

At the center $x = a$ every term after $c_0$ is $0$, so the series always converges there (Lesson 6). The ratio test is used for the other $x$-values.

#example("7.1", [A first radius])[
  Find the radius of convergence of $display(sum_(n = 1)^oo x^n/n)$. Then use the ratio test to decide whether the series converges at $x = display(1/2)$ and at $x = -3$.

  #sol[ The center is $0$. The whole term is $a_n = display(x^n/n)$, so $a_(n + 1) = display(x^(n + 1)/(n + 1))$. Flip $a_n$ and multiply:
  $ abs((a_(n + 1))/(a_n)) = abs(x^(n + 1)/(n + 1) dot n/x^n) = abs(x) dot n/(n + 1). $
  As $n -> oo$, $display(n/(n + 1)) -> 1$, and $abs(x)$ does not change. So
  $ L = lim_(n -> oo) abs(x) dot n/(n + 1) = abs(x). $
  The series converges when $L = abs(x) < 1$ and diverges when $abs(x) > 1$. So the radius of convergence is $R = 1$.

  At $x = display(1/2)$: $L = display(1/2) < 1$, so the series converges. At $x = -3$: $L = 3 > 1$, so the series diverges.]
]

At $x = 1$ and $x = -1$ the example gives $L = 1$. The ratio test says nothing at the endpoints $x = a plus.minus R$, because $L = 1$ there. Lesson 8 tests the endpoints with other tests.

#check("7.1", breakable: false)[
  For items 1 to 3, write $abs(display((a_(n + 1))/(a_n)))$, find $L$ in terms of $x$, and give the radius of convergence.
  #grid(columns: (1fr, 1fr, 1fr), column-gutter: 12pt, row-gutter: 2pt,
  [
    + $display(sum_(n = 1)^oo x^n/n^3)$
  ],
  [
    #set enum(start: 2)
    + $display(sum_(n = 1)^oo sqrt(n) x^n)$
  ],
  [
    #set enum(start: 3)
    + $display(sum_(n = 0)^oo x^n/(2^n (n + 3)))$
  ])
  #set enum(start: 4)
  + For the series of item 1, find $L$ at $x = display(1/2)$, at $x = -2$, and at $x = -1$. What does the ratio test say at each of these $x$-values?
]

== Three kinds of answers

In Example 7.1 the limit was a number times $abs(x)$. Two other things can happen.

- If $L = 0$ for every $x$, then $L < 1$ for every $x$, and the series converges for all $x$. We write $R = oo$.
- If $L = oo$ for every $x != a$, then the series diverges for every $x$ except the center. It converges only at $x = a$, and $R = 0$.

These match the three cases of the theorem in Lesson 6. Factorials are what usually cause them.

#example("7.2", [$R = oo$ and $R = 0$])[
  Find the radius of convergence of (a) $display(sum_(n = 0)^oo x^n/(n!))$ #h(2em) (b) $display(sum_(n = 0)^oo n! thin x^n)$.

  #sol[ (a) Group the powers of $x$ and the factorials. Since $(n + 1)! = (n + 1) dot n!$,
  $ abs((a_(n + 1))/(a_n)) = abs(x)^(n + 1)/abs(x)^n dot (n!)/((n + 1)!) = abs(x)/(n + 1). $
  For any fixed $x$, the top $abs(x)$ stays the same and the bottom grows, so $L = 0$. Since $0 < 1$ for every $x$, the series converges for all $x$: $R = oo$. This is the Maclaurin series of $e^x$ from Lesson 4. Its radius $R = oo$ agrees with the fact that it equals $e^x$ for every $x$.

  (b) Now the factorial is on top:
  $ abs((a_(n + 1))/(a_n)) = ((n + 1)!)/(n!) dot abs(x)^(n + 1)/abs(x)^n = (n + 1) abs(x). $
  If $x != 0$, this grows without bound, so $L = oo > 1$ and the series diverges. The series converges only at its center $x = 0$: $R = 0$.]
]

#check("7.2", breakable: false)[
  Find the radius of convergence of each series.
  #grid(columns: (1fr, 1fr, 1fr), column-gutter: 12pt, row-gutter: 2pt,
  [
    + $display(sum_(n = 0)^oo x^n/((2n)!))$
  ],
  [
    #set enum(start: 2)
    + $display(sum_(n = 0)^oo (2n)! thin x^n)$
  ],
  [
    #set enum(start: 3)
    + $display(sum_(n = 0)^oo x^n/(3^n n!))$
  ])
  #set enum(start: 4)
  + Which of the two series $display(sum_(n = 0)^oo (n! thin x^n)/100^n)$ and $display(sum_(n = 0)^oo (100^n x^n)/(n!))$ converges at $x = 1000$? Explain with the ratio test.
]

== A center other than $0$, and a number inside the power

When the center is $a$, keep $abs(x - a)$ together as one piece. Do not expand $(x - a)^n$. A factor that is only a polynomial in $n$, such as $n$, $n^2$ or $n^2 + 1$, never changes the radius, because its ratio goes to $1$:
$ (n + 1)/n -> 1, quad quad ((n + 1)/n)^2 -> 1, quad quad ((n + 1)^2 + 1)/(n^2 + 1) -> 1. $
So the radius comes from the powers like $2^n$ and from the factorials.

#example("7.3", [Two centers])[
  #grid(columns: (1fr, 42%), column-gutter: 12pt, align: horizon, [
  #set par(justify: false)
  Find the center and the radius of convergence.
  \
  (a) $display(sum_(n = 1)^oo (x - 3)^n/(n 2^n))$ #h(1.5em) (b) $display(sum_(n = 1)^oo (n^2 (x + 4)^n)/7^n)$

  #sol[ (a) The power is $(x - 3)^n$, so the center is $a = 3$. Keep $abs(x - 3)$ together:
  $ abs((a_(n + 1))/(a_n)) = abs(x - 3)/2 dot n/(n + 1) -> abs(x - 3)/2. $]
  ], fig("t07_vshape", width: 100%, caption: [$L < 1$ exactly when $1 < x < 5$.]))
  So $L = display(abs(x - 3)/2)$. Then $L < 1$ means $abs(x - 3) < 2$, that is, $1 < x < 5$. The radius is $R = 2$. The figure shows $L$ as a function of $x$: it is $1$ at $x = 1$ and $x = 5$, below $1$ between them, and above $1$ outside.

  (b) Write $x + 4 = x - (-4)$: the center is $a = -4$. Group the pieces:
  $ abs((a_(n + 1))/(a_n)) = ((n + 1)/n)^2 dot 7^n/7^(n + 1) dot abs(x + 4) = ((n + 1)/n)^2 abs(x + 4)/7 -> abs(x + 4)/7. $
  $L < 1$ means $abs(x + 4) < 7$, that is, $-11 < x < 3$. The radius is $R = 7$. The factor $n^2$ had no effect, as expected.
]

A number can also sit *inside* the power, as in $(2x + 1)^n$ or $3^n x^n = (3x)^n$. Then factor it out so that the power has the form $(x - a)$.

#example("7.4", [A number inside the power])[
  Find the center and the radius of convergence.
  \
  (a) $display(sum_(n = 0)^oo (3^n x^n)/(n^2 + 1))$ #h(2em) (b) $display(sum_(n = 1)^oo (2x + 1)^n/n^3)$

  #sol[ (a) The center is $0$.
  $ abs((a_(n + 1))/(a_n)) = 3^(n + 1)/3^n dot (n^2 + 1)/((n + 1)^2 + 1) dot abs(x) = 3 abs(x) dot (n^2 + 1)/((n + 1)^2 + 1) -> 3 abs(x). $
  $L = 3 abs(x) < 1$ means $abs(x) < display(1/3)$. The radius is $R = display(1/3)$, not $3$: the bigger the number in front of $x$, the smaller the radius.

  (b) Here the ratio of the powers is $abs(2x + 1)$:
  $ abs((a_(n + 1))/(a_n)) = abs(2x + 1) dot (n/(n + 1))^3 -> abs(2x + 1). $
  The series converges when $abs(2x + 1) < 1$. Factor out the $2$: $2x + 1 = 2 (x + display(1/2))$, so
  $ abs(2x + 1) < 1 quad <==> quad 2 abs(x + 1/2) < 1 quad <==> quad abs(x + 1/2) < 1/2. $
  The center is $a = -display(1/2)$ and the radius is $R = display(1/2)$. In plain numbers, $-1 < x < 0$: an interval of length $1$, so its radius is half of that.]
]

#check("7.3", breakable: false)[
  Find the center and the radius of convergence of each series.
  #grid(columns: (1fr, 1fr, 1fr), column-gutter: 12pt, row-gutter: 2pt,
  [
    + $display(sum_(n = 1)^oo (x - 8)^n/(n 4^n))$
    + $display(sum_(n = 0)^oo (4^n (x + 1)^n)/(n + 2))$
  ],
  [
    #set enum(start: 3)
    + $display(sum_(n = 1)^oo (n (x + 5)^n)/2^n)$
    + $display(sum_(n = 1)^oo (3x - 6)^n/n^2)$
  ],
  [
    #set enum(start: 5)
    + $display(sum_(n = 1)^oo (1 - 2x)^n/n)$
  ])
]

== Powers that skip, and harder ratios

Some power series have only even powers, such as $x^(2n)$, or only odd powers, such as $x^(2n + 1)$. Then the coefficient of $x^(n + 1)$ is not the next coefficient in the list, and the shortcut $lim abs(display((c_(n + 1))/(c_n)))$ gives a wrong radius. Always work with the whole term $a_n$, power included.

#example("7.5", [Only even powers, only odd powers])[
  Find the radius of convergence of
  \
  (a) $display(sum_(n = 1)^oo x^(2n)/(n 5^n))$ #h(2em) (b) the Maclaurin series of $sin x$ (Lesson 4): $display(sum_(n = 0)^oo ((-1)^n x^(2n + 1))/((2n + 1)!))$.

  #sol[ (a) When $n$ goes up by $1$, the power $x^(2n)$ becomes $x^(2n + 2)$: *two* more factors of $x$.
  $ abs((a_(n + 1))/(a_n)) = abs(x)^(2n + 2)/abs(x)^(2n) dot 5^n/5^(n + 1) dot n/(n + 1) = x^2/5 dot n/(n + 1) -> x^2/5. $
  $L = display(x^2/5) < 1$ means $x^2 < 5$, that is, $abs(x) < sqrt(5)$. The radius is $R = sqrt(5) approx 2.236$. (The shortcut with $c_n = display(1/(n 5^n))$ would give $R = 5$, which is wrong.)

  (b) The sign drops out of the absolute value. When $n$ goes up by $1$, $x^(2n + 1)$ becomes $x^(2n + 3)$, and $(2n + 1)!$ becomes $(2n + 3)! = (2n + 3)(2n + 2) dot (2n + 1)!$. So
  $ abs((a_(n + 1))/(a_n)) = abs(x)^(2n + 3)/abs(x)^(2n + 1) dot ((2n + 1)!)/((2n + 3)!) = x^2/((2n + 3)(2n + 2)) -> 0. $
  $L = 0 < 1$ for every $x$, so $R = oo$. This agrees with Lesson 4: the series equals $sin x$ for every $x$.]
]

#example("7.6", [Factorials on top and bottom])[
  Find the radius of convergence of $display(sum_(n = 0)^oo ((n!)^2 x^n)/((2n)!))$.

  #sol[ Group the factorials. Two facts help:
  $ ((n + 1)!)^2 = (n + 1)^2 (n!)^2 quad "and" quad (2n + 2)! = (2n + 2)(2n + 1) dot (2n)!. $
  So
  $ abs((a_(n + 1))/(a_n)) = (n + 1)^2/((2n + 2)(2n + 1)) dot abs(x). $
  Write $2n + 2 = 2(n + 1)$ and cancel one factor $n + 1$:
  $ abs((a_(n + 1))/(a_n)) = (n + 1)/(2(2n + 1)) dot abs(x) = (n + 1)/(4n + 2) dot abs(x) -> abs(x)/4. $
  $L = display(abs(x)/4) < 1$ means $abs(x) < 4$. The radius is $R = 4$.]
]

#tipbox(title: "What to write on the AP exam")[
  #set par(justify: false)
  Show the ratio $abs(display((a_(n + 1))/(a_n)))$ in simplified form, take the limit, write the condition $L < 1$, and solve it as $abs(x - a) < R$. A model answer: "$display(lim_(n -> oo) abs((a_(n + 1))/(a_n)) = lim_(n -> oo) (abs(x - 3))/2 dot n/(n + 1) = (abs(x - 3))/2)$. The series converges when $display(abs(x - 3)/2) < 1$, so the radius of convergence is $R = 2$."
]

#check("7.4", breakable: false)[
  Find the radius of convergence of each series.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $display(sum_(n = 1)^oo (n x^(2n))/2^n)$
    + $display(sum_(n = 0)^oo x^(2n + 1)/(3^n (n + 1)))$
  ],
  [
    #set enum(start: 3)
    + $display(sum_(n = 0)^oo ((-1)^n x^(2n))/((2n)!))$ #h(0.4em) (the series of $cos x$)
    + $display(sum_(n = 0)^oo ((3n)! thin x^n)/(n!)^3)$
  ])
]

#warnbox[
  - *Letting $x$ go to infinity.* In the limit only $n -> oo$. The number $x$ is fixed, so $abs(x - a)$ stays in the answer for $L$.
  - *Dropping the absolute value.* The condition is $abs(x - a) < R$, not $x - a < R$. Without the absolute value you lose the left half of the interval.
  - *Reading the radius from $(2x + 1)^n$ as $1$.* Factor first: $abs(2x + 1) < 1$ means $abs(x + display(1/2)) < display(1/2)$, so $R = display(1/2)$.
  - *Using the coefficient shortcut when powers skip.* For $x^(2n)$ or $x^(2n + 1)$, work with the whole term $a_n$. The ratio then gives $x^2$, not $abs(x)$.
  - *Deciding the endpoints with the ratio test.* At $x = a plus.minus R$ the ratio test gives $L = 1$ and says nothing. The radius alone does not tell you what happens there (Lesson 8).
]

#practice(7)[
  Find the radius of convergence of each series. For items 5 to 8, give the center too.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $display(sum_(n = 1)^oo n^5 x^n)$
    + $display(sum_(n = 1)^oo x^n/(n^2 8^n))$
    + $display(sum_(n = 0)^oo (6^n x^n)/(n + 1))$
    + $display(sum_(n = 0)^oo x^n/((3n)!))$
  ],
  [
    #set enum(start: 5)
    + $display(sum_(n = 0)^oo n! thin (x + 3)^n)$
    + $display(sum_(n = 1)^oo (x - 4)^n/(n^2 5^n))$
    + $display(sum_(n = 0)^oo (2^n (x + 6)^n)/(n + 3))$
    + $display(sum_(n = 1)^oo (4x - 3)^n/n^2)$
  ])
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    #set enum(start: 9)
    + $display(sum_(n = 1)^oo (n x^(3n))/8^n)$
    + $display(sum_(n = 0)^oo ((-1)^n x^(2n))/(4^n (n!)^2))$
  ],
  [
    #set enum(start: 11)
    + $display(sum_(n = 1)^oo (n! thin x^n)/(2n)^n)$ #h(0.5em) (Hint: Lesson 10 of Handout 11.)
  ])
  #set enum(start: 12)
  + The power series $display(sum_(n = 0)^oo c_n x^n)$ has radius of convergence $4$. Find the radius of convergence of (a) $display(sum_(n = 0)^oo c_n (x - 2)^n)$, (b) $display(sum_(n = 0)^oo c_n (3x)^n)$, (c) $display(sum_(n = 0)^oo c_n x^(2n))$.
  + #block(breakable: false)[*AP style.* What is the radius of convergence of $display(sum_(n = 1)^oo (2^n (x + 1)^n)/(n 3^n))$?
    #choices([$display(2/3)$], [$1$], [$display(3/2)$], [$3$])]
  + #block(breakable: false)[*AP style.* The power series $display(sum_(n = 0)^oo a_n (x - 3)^n)$ converges at $x = 7$ and diverges at $x = -2$. Which of the following could be its radius of convergence?
    #choices([$2$], [$3$], [$display(9/2)$], [$6$])]
]
