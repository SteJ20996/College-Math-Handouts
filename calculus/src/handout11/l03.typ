#import "tpl.typ": *

#lesson(3, [Infinite Series and Partial Sums], [Goal: understand what it means to add infinitely many numbers, find partial sums, decide from the partial sums whether a series converges, add up telescoping series, and use the rules for sums of series.], newpage: false)

== Adding infinitely many numbers

#grid(columns: (1fr, 27%), column-gutter: 14pt, align: horizon, [
#set par(justify: false)
Take a square of area $1$. Color half of it. Then color half of what is left, which is $display(1/4)$ of the square. Then color half of what is still left, which is $display(1/8)$, and so on, without end. The colored pieces have areas
$ 1/2 + 1/4 + 1/8 + 1/16 + dots.c $
Every step colors half of the white part, so the white part shrinks toward nothing. It seems right to say that this endless sum is $1$. This lesson makes that idea exact.
], fig("q03_square", width: 100%, caption: [Each piece is half of what was left.]))

A *sequence* (Lesson 1) is an endless list of numbers $a_1, a_2, a_3, dots$. A *series* is what we get when we try to add all the terms of a sequence.

#defbox(title: "Infinite series")[
  #set par(justify: false)
  An *infinite series* (or just *series*) is an expression of the form
  $ a_1 + a_2 + a_3 + dots.c + a_n + dots.c = sum_(n = 1)^oo a_n. $
  The numbers $a_1, a_2, a_3, dots$ are the *terms* of the series, and $a_n$ is the *#box[$n$th] term*. The sigma notation (Handout 6, Lesson 4, and the Toolkit) now has $oo$ on top: the index $n$ runs through $1, 2, 3, dots$ without stopping.
]

The index does not have to start at $1$. For example, $sum_(n = 0)^oo a_n = a_0 + a_1 + a_2 + dots.c$. To read a series, put $n = 1, 2, 3, dots$ (or whatever the starting value is) into the formula for $a_n$, one at a time.

#example("3.1", [Reading and writing sigma notation])[
  (a) Write out the first four terms of $sum_(n = 1)^oo (n + 1)/n^2$.

  (b) Write $display(1/3 + 1/5 + 1/7 + 1/9 + dots.c)$ in sigma notation, starting at $n = 1$.

  (c) Write $display(1/2 + 1/6 + 1/12 + 1/20 + dots.c)$ in sigma notation, starting at $n = 1$.

  #sol[ (a) Put $n = 1, 2, 3, 4$ into $display((n + 1)/n^2)$:
  $ 2/1 + 3/4 + 4/9 + 5/16 + dots.c $
  (b) The bottoms $3, 5, 7, 9, dots$ are the odd numbers starting at $3$. With $n = 1$ the bottom must be $3$, so it is $2n + 1$. The series is $sum_(n = 1)^oo 1/(2n + 1)$. Check: $n = 4$ gives $display(1/9)$.

  (c) The bottoms are $2 = 1 dot 2$, $6 = 2 dot 3$, $12 = 3 dot 4$, $20 = 4 dot 5$. Each is a whole number times the next one, $n(n + 1)$. The series is $sum_(n = 1)^oo 1/(n(n + 1))$. We will find its sum in Example 3.3.]
]

== Partial sums

We cannot add infinitely many numbers one by one. Instead, we add the first few terms, then a few more, and watch what happens.

#defbox(title: "Partial sums")[
  #set par(justify: false)
  The *#box[$n$th] partial sum* of $sum_(n = 1)^oo a_n$ is the sum of its first $n$ terms:
  $ S_n = a_1 + a_2 + dots.c + a_n = sum_(k = 1)^n a_k. $
  So $S_1 = a_1$, $S_2 = a_1 + a_2$, $S_3 = a_1 + a_2 + a_3$, and so on. The partial sums form a new sequence $S_1, S_2, S_3, dots$, the *sequence of partial sums*. A new letter $k$ is used inside the sum because $n$ is already the number of terms.
]

Each partial sum is the one before plus one more term: $S_n = S_(n - 1) + a_n$. If the partial sums settle down at one number, that number is the sum of the series.

#defbox(title: "Convergence of a series")[
  #set par(justify: false)
  The series $sum_(n = 1)^oo a_n$ *converges* to the number $S$ if its partial sums converge to $S$:
  $ lim_(n -> oo) S_n = S. $
  Then $S$ is called the *sum* of the series, and we write $sum_(n = 1)^oo a_n = S$. If the partial sums do not have a finite limit (they grow without bound, or keep bouncing), the series *diverges*. A divergent series has no sum.
]

#example("3.2", [Three first series])[
  Find a formula for $S_n$ and decide whether each series converges.

  (a) $sum_(n = 1)^oo 1 = 1 + 1 + 1 + dots.c$ #h(1.5em) (b) $sum_(n = 1)^oo (-1)^(n + 1) = 1 - 1 + 1 - 1 + dots.c$ #h(1.5em) (c) $sum_(n = 1)^oo 1/2^n$

  #sol[ (a) The sum of $n$ ones is $S_n = n$. Since $S_n -> oo$, the series diverges.

  (b) The partial sums are $S_1 = 1$, $S_2 = 1 - 1 = 0$, $S_3 = 1$, $S_4 = 0$, and so on: $S_n = 1$ for odd $n$ and $S_n = 0$ for even $n$. They keep bouncing between $1$ and $0$, so they have no limit. The series diverges.

  (c) This is the series of the colored square. The first partial sums are
  #vtable(
    ([$n$], [$1$], [$2$], [$3$], [$4$], [$5$]),
    ([$a_n$], [$display(1/2)$], [$display(1/4)$], [$display(1/8)$], [$display(1/16)$], [$display(1/32)$]),
    ([$S_n$], [$display(1/2)$], [$display(3/4)$], [$display(7/8)$], [$display(15/16)$], [$display(31/32)$]),
  )
  #grid(columns: (1fr, 44%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  Each $S_n$ is $1$ minus the last term: $S_n = 1 - display(1/2^n)$. (In the square, $display(1/2^n)$ is the white part left after $n$ steps.) Since $display(1/2^n) -> 0$,
  $ lim_(n -> oo) S_n = 1 - 0 = 1. $
  The series converges, and its sum is $1$:
  $ sum_(n = 1)^oo 1/2^n = 1. $
  ], fig("q03_psums", width: 100%, caption: [The terms go to $0$. The partial sums climb to $1$.]))]
]

#block(breakable: false)[#warnbox(title: "Two different sequences")[
  #set par(justify: false)
  Every series comes with *two* sequences. Do not mix them up.
  - The *terms* $a_1, a_2, a_3, dots$ are the numbers being added. For $sum 1/2^n$, the terms go to $0$.
  - The *partial sums* $S_1, S_2, S_3, dots$ are the running totals. For $sum 1/2^n$, they go to $1$.
  The sum of the series is the limit of the *partial sums*, not the limit of the terms.
]]

#check("3.1")[
  + For $sum_(n = 1)^oo 3/10^n$, find $S_1$, $S_2$, $S_3$, and $S_4$ as decimals. Guess the sum of the series.
  + For $sum_(n = 1)^oo (2n - 1) = 1 + 3 + 5 + dots.c$, find $S_1$ to $S_4$, guess a formula for $S_n$, and decide whether the series converges.
  + For $sum_(n = 1)^oo (-1)^(n + 1) n = 1 - 2 + 3 - 4 + dots.c$, find $S_1$ to $S_6$. Does the series converge?
  + A student says, "$display(1/2^n) -> 0$, so $sum_(n = 1)^oo display(1/2^n) = 0$." Explain the mistake.
]

== Telescoping series

For most series there is no simple formula for $S_n$. One kind where there is: each term is a *difference*, and the pieces cancel when we add. Such a series is called *telescoping*, because the long sum folds up like a pocket telescope.

#example("3.3", [The terms cancel in pairs])[
  Find the sum of (a) $sum_(n = 1)^oo (1/n - 1/(n + 1))$, #h(0.4em) (b) $sum_(n = 1)^oo 1/(n(n + 1))$, #h(0.4em) (c) $sum_(n = 1)^oo 1/(n^2 + 3n + 2)$.

  #sol[ (a) Write out $S_4$ and look at what cancels:
  $ S_4 = (1 - 1/2) + (1/2 - 1/3) + (1/3 - 1/4) + (1/4 - 1/5) = 1 - 1/5. $
  The $-display(1/2)$ cancels the $+display(1/2)$, and so on. Only the first piece and the last piece survive. In the same way, for every $n$,
  $ S_n = 1 - 1/(n + 1), quad "so" quad lim_(n -> oo) S_n = 1 - 0 = 1. $
  The series converges, and its sum is $1$.

  (b) This is the series of Example 3.1(c). By partial fractions (Handout 9, and the Toolkit), $display(1/(n(n + 1)) = 1/n - 1/(n + 1))$. So it is the series of part (a), and its sum is $1$.

  (c) Factor the bottom: $n^2 + 3n + 2 = (n + 1)(n + 2)$. Partial fractions give
  $ 1/((n + 1)(n + 2)) = 1/(n + 1) - 1/(n + 2). $
  (Check: $display((n + 2) - (n + 1))/((n + 1)(n + 2)) = display(1/((n + 1)(n + 2)))$.) Now
  $ S_n = (1/2 - 1/3) + (1/3 - 1/4) + dots.c + (1/(n + 1) - 1/(n + 2)) = 1/2 - 1/(n + 2). $
  As $n -> oo$, $S_n -> display(1/2)$. The sum is $display(1/2)$, not $1$ as in part (a): this series starts with the piece $display(1/2)$, because $n + 1 = 2$ when $n = 1$.]
]

#keybox(title: "How to add a telescoping series")[
  #set par(justify: false)
  + Write $a_n$ as a difference, often with partial fractions.
  + Write out the first few terms *and* the last one or two terms of $S_n$, and cross out what cancels.
  + Write $S_n$ with only the survivors, then find $lim_(n -> oo) S_n$.
]

When the two pieces are two steps apart, the cancelling also skips a step, and *two* pieces survive at each end.

#example("3.4", [A gap of two, and a telescoping series that diverges])[
  (a) Find the sum of $sum_(n = 1)^oo (1/n - 1/(n + 2))$. #h(1em) (b) Does $sum_(n = 1)^oo ln(n/(n + 1))$ converge?

  #sol[ (a) Write out enough terms to see the pattern:
  $ S_n = (1 - 1/3) + (1/2 - 1/4) + (1/3 - 1/5) + (1/4 - 1/6) + dots.c $
  and the last two pieces are $(display(1/(n - 1) - 1/(n + 1)))$ and $(display(1/n - 1/(n + 2)))$. Each $-display(1/k)$ cancels with the $+display(1/k)$ two terms later. The positive pieces $1$ and $display(1/2)$ have nothing in front to cancel them, and the negative pieces $-display(1/(n + 1))$ and $-display(1/(n + 2))$ have nothing after them. So
  $ S_n = 1 + 1/2 - 1/(n + 1) - 1/(n + 2) -> 1 + 1/2 = 3/2. $
  The series converges to $display(3/2)$.

  (b) By the log rules (Toolkit), $ln display(n/(n + 1)) = ln n - ln(n + 1)$. This telescopes:
  $ S_n = (ln 1 - ln 2) + (ln 2 - ln 3) + dots.c + (ln n - ln(n + 1)) = ln 1 - ln(n + 1) = -ln(n + 1). $
  As $n -> oo$, $-ln(n + 1) -> -oo$. The partial sums have no finite limit, so the series diverges. Notice that the terms $ln display(n/(n + 1))$ go to $ln 1 = 0$, and still the series diverges. Small terms are not enough (Lesson 5 comes back to this).]
]

#check("3.2")[
  + Find the sum of $sum_(n = 1)^oo (1/sqrt(n) - 1/sqrt(n + 1))$.
  + Use $display(1/((2n - 1)(2n + 1)) = 1/2 (1/(2n - 1) - 1/(2n + 1)))$ to find $sum_(n = 1)^oo 1/((2n - 1)(2n + 1))$.
  + Find the sum of $sum_(n = 1)^oo 4/(n^2 + 4n + 3)$. (Factor the bottom first.)
  + Find the sum of $sum_(n = 1)^oo (arctan(n + 1) - arctan n)$.
]

== From a formula for $S_n$ to the sum and the terms

Sometimes a problem gives the partial sums directly. Then the sum is the limit of $S_n$, and each term is the difference of two partial sums. Since $S_n = S_(n - 1) + a_n$,
$ a_1 = S_1 quad "and" quad a_n = S_n - S_(n - 1) quad "for" n >= 2. $

#example("3.5", [Working back from $S_n$])[
  The #box[$n$th] partial sum of a series $sum_(n = 1)^oo a_n$ is $S_n = display((2n)/(n + 3))$. (a) Find the sum of the series. (b) Find $a_1$ and $a_2$. (c) Find a formula for $a_n$.

  #sol[ (a) By the degree rule (Toolkit), $lim_(n -> oo) display((2n)/(n + 3)) = 2$. The series converges, and its sum is $2$.

  (b) $a_1 = S_1 = display(2/4 = 1/2)$. Then $S_2 = display(4/5)$, so $a_2 = S_2 - S_1 = display(4/5 - 1/2 = 3/10)$.

  (c) For $n >= 2$,
  $ a_n &= (2n)/(n + 3) - (2(n - 1))/(n + 2) = (2n(n + 2) - 2(n - 1)(n + 3))/((n + 3)(n + 2)) \
  &= ((2n^2 + 4n) - (2n^2 + 4n - 6))/((n + 2)(n + 3)) = 6/((n + 2)(n + 3)). $
  This formula also gives $a_1 = display(6/(3 dot 4) = 1/2)$, so it works for every $n >= 1$. Check: $a_2 = display(6/(4 dot 5) = 3/10)$.]
]

#check("3.3")[
  + The partial sums of a series satisfy $S_10 = 4.2$ and $S_11 = 4.35$. Find $a_11$.
  + The #box[$n$th] partial sum of a series is $S_n = display((4n)/(2n + 1))$. Find the sum of the series and $a_1$.
  + The #box[$n$th] partial sum of a series is $S_n = n^2 + n$. Does the series converge? Find a formula for $a_n$.
  + The #box[$n$th] partial sum of a series is $S_n = 3 - display(1/2^n)$. Find the sum of the series, $a_1$, and $a_n$ for $n >= 2$. Why is $a_1$ not given by the formula for $a_n$?
]

== Rules for series

Sums of series follow the same rules as finite sums, *as long as the series converge*.

#keybox(title: "Rules for series")[
  #set par(justify: false)
  Suppose $sum a_n = A$ and $sum b_n = B$ both converge, and $c$ is a constant. Then
  $ sum_(n = 1)^oo c a_n = c A quad "and" quad sum_(n = 1)^oo (a_n plus.minus b_n) = A plus.minus B. $
  - *Convergent plus divergent is divergent.* If $sum a_n$ converges and $sum b_n$ diverges, then $sum (a_n + b_n)$ and $sum (a_n - b_n)$ diverge. Also, if $c != 0$ and $sum a_n$ diverges, then $sum c a_n$ diverges.
  - *Finitely many terms do not decide convergence.* Adding, removing, or changing finitely many terms (for example, starting at $n = 3$ instead of $n = 1$) does not change *whether* a series converges. It does change the *sum*.
]

Why the last rule? Removing the first two terms subtracts the fixed number $a_1 + a_2$ from every partial sum $S_n$ with $n >= 2$. A fixed shift does not change whether the partial sums have a limit, but it changes the limit by $a_1 + a_2$.

#example("3.6", [Using the rules])[
  (a) Suppose $sum_(n = 1)^oo a_n = 4$ and $sum_(n = 1)^oo b_n = -1$. Find $sum_(n = 1)^oo (2a_n - 3b_n)$.

  (b) Does $sum_(n = 1)^oo (1/(n(n + 1)) + (-1)^n)$ converge?

  (c) Use $sum_(n = 1)^oo display(1/(n(n + 1))) = 1$ (Example 3.3) to find $sum_(n = 3)^oo display(1/(n(n + 1)))$.

  #sol[ (a) Both series converge, so $sum (2a_n - 3b_n) = 2(4) - 3(-1) = 8 + 3 = 11$.

  (b) $sum display(1/(n(n + 1)))$ converges (Example 3.3). $sum (-1)^n$ diverges: its partial sums are $-1, 0, -1, 0, dots$, which bounce like Example 3.2(b). Convergent plus divergent is divergent, so the series diverges.

  (c) Starting at $n = 3$ removes the terms for $n = 1$ and $n = 2$, which are $display(1/2)$ and $display(1/6)$:
  $ sum_(n = 3)^oo 1/(n(n + 1)) = 1 - 1/2 - 1/6 = 1/3. $
  Check by telescoping from $n = 3$: $S = (display(1/3 - 1/4)) + (display(1/4 - 1/5)) + dots.c$, and only $display(1/3)$ survives.]
]

#check("3.4")[
  + Suppose $sum_(n = 1)^oo a_n = 6$ and $sum_(n = 1)^oo b_n = 2$. Find $sum_(n = 1)^oo (a_n + 4b_n)$ and $sum_(n = 1)^oo display((a_n - b_n)/2)$.
  + Use Example 3.4(a) to find $sum_(n = 1)^oo display(4/(n(n + 2)))$. (First show that $display(4/(n(n + 2)) = 2 (1/n - 1/(n + 2)))$.)
  + Does $sum_(n = 1)^oo (display(1/(n(n + 1))) + display(1/10))$ converge? Explain.
  + Use Example 3.3(c) to find $sum_(n = 4)^oo display(1/(n^2 + 3n + 2))$ in two ways: by removing terms, and by telescoping from $n = 4$.
]

#warnbox[
  - *Using the terms instead of the partial sums.* The sum of a series is $lim S_n$. The limit of $a_n$ is a different number (for $sum 1/2^n$ it is $0$, while the sum is $1$).
  - *Thinking small terms make a convergent series.* In Example 3.4(b) the terms go to $0$, but the series diverges. Lesson 5 shows that terms going to $0$ are needed, but they are not enough.
  - *Cancelling too much in a telescoping series.* When the pieces are two steps apart, two pieces survive at the start and two at the end. Write out the first few terms *and* the last few before you cancel.
  - *Splitting a divergent series.* $sum (a_n + b_n) = sum a_n + sum b_n$ only when both series on the right converge. For example, $sum 1$ and $sum (-1)$ both diverge, but $sum (1 + (-1)) = sum 0 = 0$.
  - *Ignoring the starting index.* $sum_(n = 3)^oo display(1/(n(n + 1)))$ and $sum_(n = 1)^oo display(1/(n(n + 1)))$ both converge, but their sums are different ($display(1/3)$ and $1$).
]

#practice(3)[
  + Write out the first four terms of $sum_(n = 1)^oo display((n - 1)/(n + 1))$, and find $S_4$.
  + Write each series in sigma notation, starting at $n = 1$: \ (a) $display(1/4 + 2/5 + 3/6 + 4/7 + dots.c)$ #h(1.5em) (b) $display(1 - 1/3 + 1/5 - 1/7 + dots.c)$.
  + Find a formula for $S_n$ for $sum_(n = 1)^oo 3$, and decide whether the series converges.
  + Find $S_1$ to $S_4$ for $sum_(n = 1)^oo 3(-1)^n$. Does the series converge?
  + Find the sum of $sum_(n = 1)^oo (display(1/(n + 2) - 1/(n + 3)))$.
  + Show that $sum_(n = 1)^oo (sqrt(n + 1) - sqrt(n))$ diverges by finding $S_n$.
  + Find the sum of $sum_(n = 1)^oo (e^(1/n) - e^(1/(n + 1)))$.
  + The #box[$n$th] partial sum of a series is $S_n = display((5n)/(n + 2))$. Find the sum of the series, $a_1$, $a_2$, and a formula for $a_n$.
  + Find the sum of $sum_(n = 2)^oo display(1/(n^2 - n))$. Then find $sum_(n = 3)^oo display(1/(n^2 - n))$.
  + Find the sum of $sum_(n = 1)^oo display(3/(n(n + 3)))$. (The pieces are three steps apart.)
  + Suppose $sum_(n = 1)^oo a_n = 2$. Decide whether each series converges, and give its sum if it does: (a) $sum_(n = 1)^oo 5a_n$, #h(0.4em) (b) $sum_(n = 1)^oo (a_n + 1)$, #h(0.4em) (c) $sum_(n = 10)^oo a_n$.
  + Find the sum of $sum_(n = 1)^oo ln display((n + 1)^2/(n(n + 2)))$. (Write each term as $[ln(n + 1) - ln n] - [ln(n + 2) - ln(n + 1)]$.)
  + #block(breakable: false)[*AP style.* The #box[$n$th] partial sum of the series $sum_(n = 1)^oo a_n$ is $S_n = display((3n - 1)/(n + 1))$. Which of the following is true?
    #choices2([The series converges to $3$.], [The series diverges, because $lim_(n -> oo) S_n != 0$.], [The series converges to $1$.], [The series converges to $0$.])]
  + *AP style.* Let $a_n = display(1/(n(n + 1)(n + 2)))$. \
    (a) Show that $display(1/(n(n + 1)) - 1/((n + 1)(n + 2)) = 2/(n(n + 1)(n + 2)))$. \
    (b) Use part (a) to find a formula for the #box[$n$th] partial sum $S_n$ of $sum_(n = 1)^oo a_n$. \
    (c) Find the sum of $sum_(n = 1)^oo a_n$. \
    (d) Find the sum of $sum_(n = 2)^oo a_n$.
]
