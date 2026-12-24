#import "tpl.typ": *

#lesson(4, [Geometric Series], [Goal: recognize a geometric series, find its first term and common ratio, decide whether it converges, find its sum, and use it for repeating decimals and bouncing balls.], newpage: false)

== The first term and the common ratio

In Lesson 3 we found $sum_(n = 1)^oo 1/2^n = display(1/2 + 1/4 + 1/8 + dots.c) = 1$. Each term of that series is the one before times $display(1/2)$. Series built this way are the most important series in this handout, because we can always decide whether they converge, and find their sums.

#defbox(title: "Geometric series")[
  #set par(justify: false)
  A *geometric series* is a series in which each term is the term before times the same number $r$:
  $ a + a r + a r^2 + a r^3 + dots.c = sum_(n = 0)^oo a r^n = sum_(n = 1)^oo a r^(n - 1), quad a != 0. $
  The number $a$ is the *first term*. The number $r$ is the *common ratio*: each term divided by the term before it,
  $ r = "(any term)"/"(the term before it)". $
]

The two sigma forms are the same series. The first starts at $n = 0$ with $a r^0 = a$. The second starts at $n = 1$ with $a r^(1 - 1) = a$. To test whether a series is geometric, divide each term by the one before. If you always get the same number, the series is geometric.

*The partial sums.* There is a neat formula for the sum of the first $n$ terms. Write $S_n$ and $r S_n$ one above the other:
$ S_n &= a + a r + a r^2 + dots.c + a r^(n - 1), \
  r S_n &= #h(2.15em) a r + a r^2 + dots.c + a r^(n - 1) + a r^n. $
Subtract. Everything cancels except the first term of $S_n$ and the last term of $r S_n$:
$ S_n - r S_n = a - a r^n, quad "so" quad S_n = (a(1 - r^n))/(1 - r) quad (r != 1). $
Here $n$ is the *number of terms*, whatever the starting index is.

#example("4.1", [The ratio, and a partial sum])[
  Decide whether each series is geometric. If it is, give $a$ and $r$, and find the partial sum asked for.

  (a) $3 + 6 + 12 + 24 + dots.c$, #h(0.3em) $S_10$ #h(1.2em) (b) $display(1 - 1/3 + 1/9 - 1/27 + dots.c)$, #h(0.3em) $S_6$ #h(1.2em) (c) $display(1 + 1/2 + 1/3 + 1/4 + dots.c)$

  #sol[ (a) $display(6/3 = 12/6 = 24/12 = 2)$, so the series is geometric with $a = 3$ and $r = 2$. Then
  $ S_10 = (3(1 - 2^10))/(1 - 2) = (3(1 - 1024))/(-1) = 3 dot 1023 = 3069. $
  (b) $display((-1 \/ 3)/1 = (1 \/ 9)/(-1 \/ 3) = -1/3)$, so $a = 1$ and $r = -display(1/3)$. Then
  $ S_6 = (1 - (-1 \/ 3)^6)/(1 - (-1 \/ 3)) = (1 - 1 \/ 729)/(4 \/ 3) = 728/729 dot 3/4 = 182/243. $
  (c) $display((1 \/ 2)/1 = 1/2)$ but $display((1 \/ 3)/(1 \/ 2) = 2/3)$. The ratios are different, so the series is not geometric.]
]

#check("4.1")[
  + Find $a$ and $r$ for $2 - 6 + 18 - 54 + dots.c$.
  + Is $1 + 4 + 9 + 16 + dots.c$ geometric? Explain.
  + Find the sum of the first $8$ terms of $5 + 10 + 20 + 40 + dots.c$.
  + Find $S_5$ for $display(4 + 2 + 1 + 1/2 + dots.c)$.
]

== The geometric series test

What happens to $S_n = display((a(1 - r^n))/(1 - r))$ as $n -> oo$? Only the piece $r^n$ changes with $n$, and Lesson 2 told us what $r^n$ does: it goes to $0$ when $abs(r) < 1$, and it has no finite limit when $r > 1$ or $r <= -1$.

- If $abs(r) < 1$: $r^n -> 0$, so $S_n -> display((a(1 - 0))/(1 - r) = a/(1 - r))$.
- If $r = 1$: every term is $a$, so $S_n = n a$, which goes to $oo$ or $-oo$. The series diverges.
- If $r = -1$: the series is $a - a + a - a + dots.c$, and $S_n$ bounces between $a$ and $0$. The series diverges.
- If $abs(r) > 1$: $abs(r^n)$ grows without bound, so $S_n$ has no finite limit. The series diverges.

#keybox(title: "The geometric series test")[
  #set par(justify: false)
  A geometric series with first term $a != 0$ and common ratio $r$
  - *converges* if $abs(r) < 1$, and then its sum is $ a/(1 - r) = "first term"/(1 - "common ratio"), $
  - *diverges* if $abs(r) >= 1$.
]

#fig("q04_psums", width: 86%, caption: [Partial sums of $1 + r + r^2 + dots.c$. Left: $r = display(1/2)$, the sums climb to $2$. Right: $r = -display(1/2)$, the sums jump above and below $display(2/3)$ (dots joined to guide the eye).])

When $r > 0$ the partial sums climb steadily toward the sum. When $r < 0$ the terms switch sign, so the partial sums go up, down, up, down, and close in on the sum from both sides.

#example("4.2", [Using the test])[
  Decide whether each series converges. If it does, find its sum.

  (a) $sum_(n = 0)^oo 5 (2/3)^n$ #h(1.2em) (b) $sum_(n = 1)^oo 6 (-1/2)^(n - 1)$ #h(1.2em) (c) $sum_(n = 0)^oo (5/4)^n$ #h(1.2em) (d) $sum_(n = 1)^oo 2 (-1)^n$

  #sol[ (a) $a = 5$ (the term for $n = 0$) and $r = display(2/3)$. Since $abs(r) = display(2/3) < 1$, the series converges by the geometric series test, and
  $ sum_(n = 0)^oo 5 (2/3)^n = 5/(1 - 2 \/ 3) = 5/(1 \/ 3) = 15. $
  (b) $a = 6$ and $r = -display(1/2)$. Since $abs(r) = display(1/2) < 1$, it converges, and the sum is $display(6/(1 - (-1 \/ 2)) = 6/(3 \/ 2) = 4)$.

  (c) $r = display(5/4)$. Since $abs(r) >= 1$, the series diverges by the geometric series test.

  (d) The terms are $-2, 2, -2, 2, dots$, so $r = -1$. Since $abs(r) = 1$, the series diverges by the geometric series test. (The partial sums bounce: $-2, 0, -2, 0, dots$.)]
]

#check("4.2")[
  + Find the sum of $sum_(n = 0)^oo (3/4)^n$.
  + Find the sum of $sum_(n = 1)^oo 10 (-2/3)^(n - 1)$.
  + Does $sum_(n = 0)^oo (pi/3)^n$ converge? Explain.
  + Does $sum_(n = 1)^oo (e/3)^n$ converge? If it does, find its sum.
]

== Rewrite first, then read off $a$ and $r$

Many geometric series do not come in the form $a r^n$. The safest way to find $a$ and $r$ is the same every time:

#keybox(title: "Finding a and r")[
  #set par(justify: false)
  + Write out the first two terms that are *actually added* (use the starting index of the sum).
  + $a$ is the first of them. $r$ is the second divided by the first.
  + If $abs(r) < 1$, the sum is $display(a/(1 - r))$.
]

#example("4.3", [Four series that need rewriting])[
  Find the sum of each series, or explain why it diverges.

  (a) $sum_(n = 1)^oo 3^(n + 1)/5^n$ #h(1.2em) (b) $sum_(n = 1)^oo (-2)^n/3^(n - 1)$ #h(1.2em) (c) $sum_(n = 1)^oo 4/(-3)^n$ #h(1.2em) (d) $sum_(n = 2)^oo 5/4^n$

  #sol[ (a) $n = 1$ gives $display(3^2/5 = 9/5)$, and $n = 2$ gives $display(3^3/5^2 = 27/25)$. So $a = display(9/5)$ and $r = display(27/25 dot 5/9 = 3/5)$. (Or rewrite: $display(3^(n + 1)/5^n = 3 (3/5)^n)$.) Since $abs(r) < 1$,
  $ sum_(n = 1)^oo 3^(n + 1)/5^n = (9 \/ 5)/(1 - 3 \/ 5) = (9 \/ 5)/(2 \/ 5) = 9/2. $
  (b) $n = 1$ gives $display((-2)/1 = -2)$, and $n = 2$ gives $display(4/3)$. So $a = -2$ and $r = display((4 \/ 3)/(-2) = -2/3)$. Since $abs(r) < 1$, the sum is
  $ (-2)/(1 - (-2 \/ 3)) = (-2)/(5 \/ 3) = -6/5. $
  (c) $n = 1$ gives $-display(4/3)$, and $n = 2$ gives $display(4/9)$. So $a = -display(4/3)$ and $r = -display(1/3)$. The sum is
  $ (-4 \/ 3)/(1 - (-1 \/ 3)) = (-4 \/ 3)/(4 \/ 3) = -1. $

  (d) The series starts at $n = 2$, so the first term actually added is $display(5/4^2 = 5/16)$. The next is $display(5/64)$, so $r = display(1/4)$. The sum is
  $ (5 \/ 16)/(1 - 1 \/ 4) = 5/16 dot 4/3 = 5/12. $
  Using $a = 5$ (the value for $n = 0$) would be wrong: the terms for $n = 0$ and $n = 1$ are not in this series.]
]

*Sums and differences.* By the rules of Lesson 3, a sum or difference of two convergent geometric series can be split, and each piece added on its own. If one piece converges and the other diverges, the whole series diverges.

#example("4.4", [Two geometric series at once])[
  Find the sum, or explain why the series diverges.

  (a) $sum_(n = 0)^oo (2^n + 3^n)/6^n$ #h(1.5em) (b) $sum_(n = 1)^oo (4^n - 3^n)/5^n$ #h(1.5em) (c) $sum_(n = 0)^oo (1 + 2^n)/2^n$

  #sol[ (a) Split the fraction: $display((2^n + 3^n)/6^n = (1/3)^n + (1/2)^n)$. Both series converge ($r = display(1/3)$ and $r = display(1/2)$, both starting at $n = 0$ with $a = 1$), so
  $ sum_(n = 0)^oo (2^n + 3^n)/6^n = 1/(1 - 1 \/ 3) + 1/(1 - 1 \/ 2) = 3/2 + 2 = 7/2. $
  (b) $display((4^n - 3^n)/5^n = (4/5)^n - (3/5)^n)$. Starting at $n = 1$, the first terms are $display(4/5)$ and $display(3/5)$:
  $ sum_(n = 1)^oo (4^n - 3^n)/5^n = (4 \/ 5)/(1 - 4 \/ 5) - (3 \/ 5)/(1 - 3 \/ 5) = 4 - 3/2 = 5/2. $
  (c) $display((1 + 2^n)/2^n = (1/2)^n + 1)$. The series $sum (display(1/2))^n$ converges, but $sum 1$ diverges ($r = 1$). Convergent plus divergent is divergent, so the series diverges.]
]

#check("4.3")[
  + Find the sum of $sum_(n = 1)^oo (-3)^(n - 1)/4^n$.
  + Find the sum of $sum_(n = 3)^oo (2/5)^n$.
  + Does $sum_(n = 0)^oo 5^n/2^(2n + 1)$ converge? Explain. (Hint: $2^(2n) = 4^n$.)
  + Find the sum of $sum_(n = 1)^oo (2^n + 5^n)/10^n$.
]

== Repeating decimals and a bouncing ball

A repeating decimal is a geometric series in disguise. For example, $0.overline(7) = 0.777 dots$ means $display(7/10 + 7/100 + 7/1000 + dots.c)$.

#example("4.5", [Repeating decimals as fractions])[
  Write each number as a fraction.

  (a) $0.overline(7) = 0.777 dots$ #h(1.5em) (b) $0.overline(36) = 0.363636 dots$ #h(1.5em) (c) $1.2 overline(45) = 1.2454545 dots$

  #sol[ (a) $a = display(7/10)$ and $r = display(1/10)$: #h(0.3em) $display((7 \/ 10)/(1 - 1 \/ 10) = (7 \/ 10)/(9 \/ 10) = 7/9)$.

  (b) The block $36$ repeats every *two* places: $display(36/100 + 36/10000 + dots.c)$. So $a = display(36/100)$ and $r = display(1/100)$:
  $ (36 \/ 100)/(1 - 1 \/ 100) = (36 \/ 100)/(99 \/ 100) = 36/99 = 4/11. $
  (c) Split off the part that does not repeat:
  $ 1.2 overline(45) = 1.2 + 0.0454545 dots quad "and" quad 0.0454545 dots = 45/1000 + 45/100000 + dots.c $
  This is geometric with $a = display(45/1000)$ and $r = display(1/100)$:
  $ (45 \/ 1000)/(99 \/ 100) = 45/990 = 1/22, quad "so" quad 1.2 overline(45) = 6/5 + 1/22 = (132 + 5)/110 = 137/110. $]
]

#example("4.6", [A bouncing ball])[
  A ball is dropped from a height of $10$~#box[ft]. Each time it hits the ground, it bounces back up to $display(3/4)$ of the height it fell from. Assume it keeps bouncing forever. Find the total vertical distance the ball travels.

  #sol[ The first fall is $10$~#box[ft]. After that, every bounce is traveled *twice*: once up and once down.
  #grid(columns: (1fr, 44%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  The bounce heights are
  $ 10 (3/4) = 7.5, quad 10 (3/4)^2 = 5.625, quad dots $
  a geometric series with $a = 7.5$ and $r = display(3/4)$.
  ], fig("q04_ball", width: 100%, caption: [The ball falls $10$, then rises and falls $7.5$, then $5.625$, ...]))
  The sum of the bounce heights is $display(7.5/(1 - 3 \/ 4) = 7.5/(1 \/ 4)) = 30$. So the total distance is
  $ 10 + 2 (30) = 70 "ft". $
  A real ball stops after a finite number of bounces, but this model gives a very good estimate.]
]

== A first look at a series with $x$ in it

The ratio of a geometric series can contain a variable. Then the geometric series test tells us for which values of the variable the series converges. Handout 12 builds on this idea (power series).

#example("4.7", [For which $x$ does it converge?])[
  For which values of $x$ does $sum_(n = 0)^oo ((x - 1)/3)^n$ converge? For those $x$, find its sum in terms of $x$.

  #sol[ This is a geometric series with $a = 1$ and $r = display((x - 1)/3)$. It converges exactly when
  $ abs((x - 1)/3) < 1 quad <==> quad abs(x - 1) < 3 quad <==> quad -2 < x < 4. $
  For $-2 < x < 4$, the sum is
  $ 1/(1 - (x - 1) \/ 3) = 3/(3 - (x - 1)) = 3/(4 - x). $
  For example, $x = 2$ gives $sum (display(1/3))^n = display(3/2)$, and the formula gives $display(3/(4 - 2) = 3/2)$. For $x <= -2$ or $x >= 4$, $abs(r) >= 1$ and the series diverges.]
]

#check("4.4")[
  + Write $0.overline(81) = 0.818181 dots$ as a fraction.
  + Write $2.overline(15) = 2.151515 dots$ as a fraction.
  + Write $0.1 overline(6) = 0.1666 dots$ as a fraction.
  + A ball is dropped from a height of $6$~#box[m]. Each bounce reaches $display(2/3)$ of the height of the fall before it. Find the total vertical distance the ball travels.
  + For which values of $x$ does $sum_(n = 0)^oo (2x)^n$ converge? Find its sum in terms of $x$.
]

#warnbox[
  - *Using $display(a/(1 - r))$ when $abs(r) >= 1$.* For $sum_(n = 0)^oo 2^n$ the formula would give $display(1/(1 - 2)) = -1$, which is nonsense: the series diverges. Always check $abs(r) < 1$ first.
  - *Taking the wrong first term.* $a$ is the first term *actually added*. For $sum_(n = 1)^oo (display(1/3))^n$ it is $display(1/3)$, not $1$, so the sum is $display((1 \/ 3)/(2 \/ 3) = 1/2)$.
  - *Losing the sign of $r$.* For $display(4/(-3)^n)$ the ratio is $-display(1/3)$, not $display(1/3)$. Divide the second term by the first, signs included.
  - *The wrong ratio for a repeating decimal.* A block of two digits repeats every two places, so $r = display(1/100)$, not $display(1/10)$.
  - *Counting each bounce once.* After the first fall, a ball travels every bounce height twice, up and down.
]

#practice(4)[
  + Find $a$ and $r$ for $display(7 + 7/3 + 7/9 + 7/27 + dots.c)$, and find its sum.
  + Find the sum of $sum_(n = 0)^oo 4 (-1/3)^n$.
  + Does $sum_(n = 1)^oo (5/3)^n$ converge? Explain.
  + Does $sum_(n = 0)^oo 7 (-1)^n$ converge? Explain.
  + Find the sum of $sum_(n = 1)^oo 6^n/7^(n + 1)$.
  + Find the sum of $sum_(n = 2)^oo 3/2^n$.
  + Find the sum of $sum_(n = 1)^oo (-4)^n/9^n$.
  + Find the sum of $sum_(n = 0)^oo (3^n + 2^(n + 1))/5^n$.
  + Find the sum of $sum_(n = 1)^oo e^(-2n)$.
  + Write as fractions: (a) $0.overline(123)$, #h(0.4em) (b) $3.2 overline(7) = 3.2777 dots$.
  + For $sum_(n = 1)^oo display(1/3^n)$, find a formula for $S_n$ and the sum $S$. How many terms are needed so that $S - S_n < 0.001$?
  + A patient takes $100$~#box[mg] of a drug every day. By the time of the next dose, $display(1/4)$ of the amount in the body is left. (a) How much drug is in the body right after the third dose? (b) In the long run, how much drug is in the body right after a dose?
  + #block(breakable: false)[*AP style.* What is the sum of $sum_(n = 1)^oo (-1)^n display(3^(n + 1)/4^n)$?
    #choices([$display(12/7)$], [$-display(9/7)$], [$display(9/7)$], [The series diverges.])]
  + #calc *AP style.* A geometric series $sum_(n = 0)^oo a r^n$ has first term $4$ and sum $12$. (a) Find $r$. (b) Find the sum $sum_(n = 0)^oo a r^(2n)$ of the terms with even $n$. (c) Find the smallest number of terms $n$ for which the partial sum $S_n$ is greater than $11$.
]
