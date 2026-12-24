#import "tpl.typ": *

#lesson(1, [Sequences], [Goal: read and write sequences, list their terms from a formula, simplify factorials, find a formula from the first few terms, draw a sequence as dots, and decide whether a sequence is increasing or decreasing.])

== What a sequence is

A *sequence* is a list of numbers in a fixed order that goes on forever:
$ a_1, a_2, a_3, a_4, dots $
Each number in the list is a *term*. The small number written low on the right of the letter is the *index*. It tells the position of the term: $a_1$ is the first term, $a_2$ is the second term, and $a_n$ is the #box[$n$th] term. The index runs through the whole numbers $1, 2, 3, dots$ and never stops. We write the whole sequence as ${a_n}$.

Most sequences in this handout are given by an *explicit formula*: a rule $a_n = f(n)$ that gives each term directly from its index. To find a term, put the index into the formula.

#defbox(title: "Sequence")[
  #set par(justify: false)
  A *sequence* ${a_n}$ is an endless ordered list of numbers $a_1, a_2, a_3, dots$. The number $a_n$ is the #box[$n$th] *term*, and $n$ is its *index*. An *explicit formula* $a_n = f(n)$ gives the #box[$n$th] term from $n$.
]

#example("1.1", [Listing terms])[
  List the first four terms of each sequence.

  (a) $a_n = n/(n + 1)$ #h(1.5em) (b) $a_n = 2^n/n$ #h(1.5em) (c) $a_n = 5 - 3n$

  #sol[ Put $n = 1, 2, 3, 4$ into each formula.

  (a) $a_1 = 1/2$, $a_2 = 2/3$, $a_3 = 3/4$, $a_4 = 4/5$. Each term is a little closer to $1$.

  (b) $a_1 = 2/1 = 2$, $a_2 = 4/2 = 2$, $a_3 = 8/3$, $a_4 = 16/4 = 4$. Two terms of a sequence can be equal.

  (c) $a_1 = 2$, $a_2 = -1$, $a_3 = -4$, $a_4 = -7$. Each term is $3$ less than the one before.]
]

*The starting index.* A sequence does not have to start at $n = 1$. Some start at $n = 0$, and some at $n = 2$ or later. The formula alone does not tell you, so the start is written beside it, as in "$a_n = 1/(n + 1)$, $n >= 0$". When no start is written, take $n = 1$.

#example("1.2", [The same list from two formulas])[
  (a) List the first four terms of $a_n = 1/(n + 1)$, $n >= 0$. #h(1em) (b) List the first four terms of $b_n = 1/n$, $n >= 1$.

  (c) What is the #box[$10$th] term of each sequence?

  #sol[ (a) Start at $n = 0$: $a_0 = 1$, $a_1 = 1/2$, $a_2 = 1/3$, $a_3 = 1/4$.

  (b) Start at $n = 1$: $b_1 = 1$, $b_2 = 1/2$, $b_3 = 1/3$, $b_4 = 1/4$.

  The two lists are the same: $1, 1/2, 1/3, 1/4, dots$. Only the labels differ.

  (c) For ${a_n}$ the #box[$10$th] term is $a_9$, because the count starts at $a_0$. So it is $a_9 = 1/10$. For ${b_n}$ the #box[$10$th] term is $b_10 = 1/10$. When the index starts at $0$, the #box[$k$th] term is $a_(k - 1)$.]
]

#check("1.1")[
  + List the first five terms of $a_n = (n + 2)/n$.
  + List the first four terms of $a_n = n^2 - 3n$.
  + List the first four terms of $a_n = 3^n/(n + 1)$, $n >= 0$.
  + The sequence $a_n = 2n + 1$, $n >= 0$, lists the odd numbers $1, 3, 5, dots$. Write a formula $b_n$ with $n >= 1$ that gives the same list.
]

== Factorials

Many sequences in this handout use factorials. For a whole number $n >= 1$, *$n$ factorial*, written $n!$, is the product of the whole numbers from $1$ to $n$:
$ n! = n (n - 1) (n - 2) dots.c 3 dot 2 dot 1. $
So $1! = 1$, $2! = 2$, $3! = 6$, $4! = 24$, $5! = 120$, and $6! = 720$. By agreement, $0! = 1$. Factorials grow very fast: $10! = 3 space 628 space 800$.

The key to every factorial question is that each factorial *contains* the smaller ones:
$ 6! = 6 dot 5! , quad quad (n + 1)! = (n + 1) dot n! , quad quad (n + 2)! = (n + 2)(n + 1) dot n!. $

#keybox(title: "Simplifying a quotient of factorials")[
  #set par(justify: false)
  Write the larger factorial as a product that ends with the smaller one, then cancel. For example,
  $ ((n + 1)!)/(n!) = ((n + 1) dot n!)/(n!) = n + 1, quad quad ((2n + 2)!)/((2n)!) = ((2n + 2)(2n + 1) dot (2n)!)/((2n)!) = (2n + 2)(2n + 1). $
]

The second one needs care. Going from $(2n)!$ up to $(2n + 2)!$ adds *two* new factors, $2n + 1$ and $2n + 2$.

#example("1.3", [Cancelling factorials])[
  Simplify. #h(1em) (a) $(7!)/(5!)$ #h(1.5em) (b) $(n!)/((n - 1)!)$ #h(1.5em) (c) $(n!)/((n + 2)!)$ #h(1.5em) (d) $((2n + 1)!)/((2n - 1)!)$

  #sol[ (a) $7! = 7 dot 6 dot 5!$, so $display((7!)/(5!)) = 7 dot 6 = 42$.

  (b) $n! = n dot (n - 1)!$, so the quotient is $n$.

  (c) The larger factorial is on the bottom: $(n + 2)! = (n + 2)(n + 1) dot n!$. So
  $ (n!)/((n + 2)!) = (n!)/((n + 2)(n + 1) dot n!) = 1/((n + 1)(n + 2)). $
  (d) From $(2n - 1)!$ up to $(2n + 1)!$ there are two new factors, $2n$ and $2n + 1$:
  $ ((2n + 1)!)/((2n - 1)!) = ((2n + 1)(2n) dot (2n - 1)!)/((2n - 1)!) = 2n (2n + 1). $]
]

*$(2n)!$ is not $2 dot n!$.* The factorial acts on the whole number $2n$. For $n = 3$: $(2n)! = 6! = 720$, but $2 dot 3! = 12$.

#check("1.2")[
  + Find $(8!)/(6!)$ and $(10!)/(9! dot 2!)$.
  + Simplify $((n + 3)!)/((n + 1)!)$.
  + Simplify $((n - 1)!)/((n + 1)!)$.
  + Simplify $((2n)!)/((2n + 2)!)$, and find its value when $n = 1$.
]

== Alternating signs

A sequence whose terms switch between positive and negative is called *alternating*. A factor $(-1)^n$ or $(-1)^(n + 1)$ makes the signs switch, because each extra factor $-1$ flips the sign.

- $(-1)^n$ is $-1, 1, -1, 1, dots$ for $n = 1, 2, 3, 4, dots$. It starts with a *minus* sign at $n = 1$.
- $(-1)^(n + 1)$ is $1, -1, 1, -1, dots$. It starts with a *plus* sign at $n = 1$.
- $cos(n pi)$ is the same as $(-1)^n$: $cos pi = -1$, $cos 2 pi = 1$, $cos 3 pi = -1$, and so on.

#floatfig("q01_alt", width: 42%, caption: [The alternating sequence $b_n = display((2(-1)^(n + 1))/n)$ from Example 1.4. The dots switch sides of the $n$-axis.])

If the index starts at $n = 0$, then $(-1)^n$ starts with a plus sign, since $(-1)^0 = 1$.

#example("1.4", [Signs that switch])[
  List the first four terms. #h(1em) (a) $a_n = (-1)^n (n + 1)$ #h(1.5em) (b) $b_n = (2(-1)^(n + 1))/n$ #h(1.5em) (c) $c_n = (cos(n pi))/(n + 3)$

  #sol[ (a) $(-1)(2), (1)(3), (-1)(4), (1)(5)$: the terms are $-2, 3, -4, 5$.

  (b) $2, -1, 2/3, -1/2$. The figure above shows these dots and the next six.

  (c) $cos(n pi) = (-1)^n$, so the terms are $-1/4, 1/5, -1/6, 1/7$.]
]

== Finding a formula from the first few terms

Sometimes you see the first few terms and need a formula. Look for a pattern in the tops, the bottoms, and the signs one at a time. These patterns come up again and again.

#keybox(title: [Common patterns ($n = 1, 2, 3, dots$)])[
  #align(center, table(
    columns: (auto, auto, auto),
    align: (left + horizon, left + horizon, center + horizon),
    inset: (x: 8pt, y: 5pt),
    stroke: 0.5pt + rgb("#9aa7b4"),
    fill: (x, y) => if y == 0 { white } else { none },
    [*Pattern*], [*First terms*], [*Formula $a_n$*],
    [arithmetic: add the same $d$ each time], [$a, a + d, a + 2d, dots$], [$a + (n - 1) d$],
    [geometric: multiply by the same $r$ each time], [$a, a r, a r^2, dots$], [$a r^(n - 1)$],
    [odd numbers], [$1, 3, 5, 7, dots$], [$2n - 1$],
    [even numbers], [$2, 4, 6, 8, dots$], [$2n$],
    [squares], [$1, 4, 9, 16, dots$], [$n^2$],
    [signs that start with $+$], [$+, -, +, -, dots$], [$(-1)^(n + 1)$],
    [signs that start with $-$], [$-, +, -, +, dots$], [$(-1)^n$],
  ))
]

A few terms never fix a sequence for certain: many formulas can start the same way. We look for the *simplest* pattern, and we check it on every term we were given.

#example("1.5", [Find a formula])[
  Find an explicit formula $a_n$, starting at $n = 1$.

  (a) $5, 8, 11, 14, dots$ #h(1.5em) (b) $3, 6, 12, 24, dots$ #h(1.5em) (c) $1/3, 3/9, 5/27, 7/81, dots$ #h(1.5em) (d) $-1/4, 1/9, -1/16, 1/25, dots$

  #sol[ (a) Each term is $3$ more than the one before, so it is arithmetic with $a = 5$, $d = 3$: $a_n = 5 + 3(n - 1) = 3n + 2$.

  (b) Each term is $2$ times the one before, so it is geometric with $a = 3$, $r = 2$: $a_n = 3 dot 2^(n - 1)$.

  (c) The tops $1, 3, 5, 7$ are the odd numbers, $2n - 1$. The bottoms $3, 9, 27, 81$ are $3^n$. So $a_n = (2n - 1)/3^n$. (Do not reduce $3/9$ to $1/3$ when you look for the pattern.)

  (d) The signs go $-, +, -, +$, so use $(-1)^n$. The bottoms $4, 9, 16, 25$ are the squares $2^2, 3^2, 4^2, 5^2$, that is $(n + 1)^2$. So $a_n = ((-1)^n)/(n + 1)^2$. Check $n = 1$: $-1/4$. It works.]
]

*Recursive formulas.* A *recursive formula* gives the first term and a rule that makes each term from the one before it. To find the #box[$5$th] term you must find the first four.

#example("1.6", [A recursive sequence])[
  A sequence has $a_1 = 2$ and $a_(n + 1) = 3a_n - 1$ for $n >= 1$. List its first five terms.

  #sol[ Use the rule with $n = 1, 2, 3, 4$:
  $ a_2 = 3(2) - 1 = 5, quad a_3 = 3(5) - 1 = 14, quad a_4 = 3(14) - 1 = 41, quad a_5 = 3(41) - 1 = 122. $
  The first five terms are $2, 5, 14, 41, 122$.]
]

#check("1.3")[
  + List the first four terms of $a_n = (-1)^(n + 1) n^2$.
  + Find a formula for $2, 6, 10, 14, dots$ and for $5, -10, 20, -40, dots$.
  + Find a formula for $1/2, 2/4, 3/8, 4/16, dots$.
  + Find a formula for $-1/2, 1/4, -1/6, 1/8, dots$.
  + A sequence has $a_1 = 4$ and $a_(n + 1) = a_n/2 + 1$. List its first four terms.
]

== The graph of a sequence

#grid(columns: (1fr, 36%), column-gutter: 14pt, align: horizon, [
#set par(justify: false)
A sequence has a term only at $n = 1, 2, 3, dots$. There is no term at $n = 1.5$. So the graph of a sequence is a set of separate *dots*: one dot at height $a_n$ above each whole number $n$. It is not a curve.

The figure shows the first ten terms of $a_n = display(n/(n + 1))$ from Example 1.1. The dots climb more and more slowly toward the dashed line $y = 1$, but never reach it.
], fig("q01_dots", width: 100%, caption: [#set par(justify: false)
The terms $a_1, dots, a_10$ sit on the light curve $y = display(x/(x + 1))$.]))

The dots of $a_n = f(n)$ sit on the graph of the function $y = f(x)$. The function is defined between the whole numbers, but the sequence is not. This link is useful: in Lesson 2 we will use $f(x)$ to find where the dots are heading. The graph of the alternating sequence in Example 1.4 has dots on both sides of the $n$-axis.

== Increasing and decreasing sequences

A sequence is *increasing* if each term is larger than the one before: $a_1 < a_2 < a_3 < dots.c$, that is, $a_(n + 1) > a_n$ for every $n$. It is *decreasing* if each term is smaller than the one before: $a_(n + 1) < a_n$ for every $n$. A sequence can also be neither. An alternating sequence is neither, because it goes up and down.

Several tests later in this handout need the terms to get smaller, so it is worth knowing three ways to check.

#keybox(title: "Three ways to check increasing or decreasing")[
  #set par(justify: false)
  + *Subtract.* Find $a_(n + 1) - a_n$ and simplify. If it is positive for every $n$, the sequence is increasing; if negative, decreasing.
  + *Divide* (for positive terms). Find $display(a_(n + 1)/a_n)$. If it is greater than $1$, the sequence is increasing; if less than $1$, decreasing. This works well with factorials and powers.
  + *Use the derivative.* If $a_n = f(n)$ and $f'(x) < 0$ for $x >= k$, then the sequence is decreasing from $n = k$ on. If $f'(x) > 0$, it is increasing.
]

A sequence may go up for a while and then go down. If it is decreasing from some index $k$ on, we say it is *eventually decreasing*. For the tests later in this handout, eventually decreasing is enough, because the first few terms do not matter there.

#example("1.7", [Three ways to check])[
  (a) Show that $a_n = n/(n + 1)$ is increasing. #h(1em) (b) Where is $a_n = 4^n/(n!)$ decreasing? \ (c) Where is $a_n = n/(n^2 + 9)$ decreasing?

  #sol[ (a) Subtract, using the common bottom $(n + 1)(n + 2)$:
  $ a_(n + 1) - a_n = (n + 1)/(n + 2) - n/(n + 1) = ((n + 1)^2 - n(n + 2))/((n + 1)(n + 2)) = 1/((n + 1)(n + 2)) > 0. $
  The difference is positive for every $n$, so the sequence is increasing. This matches the climbing dots in the figure above.

  (b) The terms are positive, so divide. Flip the bottom fraction and multiply, then cancel with $4^(n + 1) = 4 dot 4^n$ and $(n + 1)! = (n + 1) dot n!$:
  $ a_(n + 1)/a_n = 4^(n + 1)/((n + 1)!) dot (n!)/4^n = 4/(n + 1). $
  This is less than $1$ when $n + 1 > 4$, that is, when $n >= 4$. So $a_5 < a_4$, $a_6 < a_5$, and so on: the sequence is decreasing from $n = 4$ on. Before that it goes up: $a_1 = 4$, $a_2 = 8$, $a_3 = a_4 = 32/3$, then $a_5 = 128/15$.

  (c) Let $f(x) = x/(x^2 + 9)$. By the quotient rule,
  $ f'(x) = ((x^2 + 9) - x dot 2x)/(x^2 + 9)^2 = (9 - x^2)/(x^2 + 9)^2. $
  The bottom is positive, and the top is negative when $x > 3$. So $f$ is decreasing for $x >= 3$, and the sequence is decreasing from $n = 3$ on. Indeed $a_3 = 1/6$ is larger than $a_4 = 4/25$.]
]

#check("1.4")[
  + Find $a_1, dots, a_5$ for $a_n = (2n + 1)/n$ and plot them as dots. Is the sequence increasing or decreasing? What number do the dots seem to approach?
  + Show that $a_n = (n + 1)/(3n + 1)$ is decreasing by finding $a_(n + 1) - a_n$.
  + Use $display(a_(n + 1)/a_n)$ to find where $a_n = 5^n/(n!)$ is decreasing.
  + Use a derivative to show that $a_n = (ln n)/n^2$ is decreasing for $n >= 2$.
]

#warnbox[
  - *Starting at the wrong index.* If the sequence starts at $n = 0$, the first term is $a_0$, not $a_1$. Read the start before you list terms.
  - *Treating factorials like ordinary products.* $(2n)! != 2 dot n!$ and $(n + 1)! != n! + 1$. Write the larger factorial as a product that ends with the smaller one, then cancel.
  - *Mixing up $(-1)^n$ and $(-1)^(n + 1)$.* Put in $n = 1$ to see the first sign: $(-1)^1 = -1$ and $(-1)^2 = 1$.
  - *Joining the dots.* The graph of a sequence is a set of dots at whole numbers. A curve through them belongs to the function $f(x)$, not to the sequence.
  - *Deciding "decreasing" from a few terms.* The first few terms can mislead (see $4^n/(n!)$ above). Use the difference, the ratio, or the derivative.
]

#practice(1)[
  + List the first five terms of $a_n = (n^2 - 1)/n$.
  + List the first four terms of $a_n = (3(-1)^(n + 1))/(n + 2)$.
  + List the first four terms of $a_n = (n!)/2^n$, $n >= 0$.
  + Simplify $((n + 2)!)/(n!)$.
  + Simplify $((n!)^2)/((n + 1)! (n - 1)!)$.
  + Find a formula for $2, 7, 12, 17, dots$.
  + Find a formula for $4, -2, 1, -1/2, dots$.
  + Find a formula for $1/1, 4/2, 9/6, 16/24, 25/120, dots$. (Hint: look at the bottoms as factorials.)
  + A sequence has $a_1 = 1$ and $a_(n + 1) = 2a_n + 3$. List its first five terms. Then show that the explicit formula $a_n = 2^(n + 1) - 3$ gives the same five terms.
  + Show that $a_n = (3n - 1)/(n + 2)$ is increasing.
  + Find where $a_n = n^2/2^n$ is decreasing. List $a_1, dots, a_5$ to see what happens before that.
  + Use a derivative to find where $a_n = sqrt(n)/(n + 4)$ is decreasing.
  + #block(breakable: false)[*AP style.* Which formula gives the sequence $1, -1/4, 1/7, -1/10, dots$, starting at $n = 1$?
    #choices([$((-1)^n)/(3n - 2)$], [$((-1)^(n + 1))/(3n - 2)$], [$((-1)^(n + 1))/(3n + 1)$], [$((-1)^n)/(3n + 1)$])]
  + *AP style.* A pond has $1000$~#box[fish] at the start of year $1$. Each year, half of the fish are caught, and then $300$ young fish are added. Let $a_n$ be the number of fish at the start of year $n$, so $a_1 = 1000$. \ (a) Write a recursive formula for $a_(n + 1)$. \ (b) Find $a_2$, $a_3$, and $a_4$. \ (c) Show that $a_n = 600 + 400 (1/2)^(n - 1)$ gives the same first four terms. \ (d) Use the formula in (c) to explain why the sequence is decreasing and why every term is greater than $600$.
]
