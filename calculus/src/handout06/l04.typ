#import "tpl.typ": *

#lesson(4, [Riemann Sums, Summation Notation, and Definite Integral Notation], [Goal: write Riemann sums with sigma notation, define the definite integral as the limit of Riemann sums, and find definite integrals with geometry.], newpage: false)

== Summation notation

Riemann sums can have many terms. Writing every term is slow, so mathematicians use a short form. The Greek capital letter $sum$ (sigma, "S" for sum) means "add up".

#defbox(title: "Sigma notation")[
  $ sum_(i = 1)^n a_i = a_1 + a_2 + a_3 + dots.c + a_n $
  - $i$ is the *index*. It counts the terms. It starts at the number under the $sum$ and goes up by $1$.
  - The number on top, $n$, is the last value of $i$.
  - $a_i$ is the rule for each term. Put $i = 1$, then $i = 2$, and so on, and add the results.
]

Two rules follow from ordinary addition. A constant factor can come out: $sum c a_i = c sum a_i$. And a sum of two parts can be split: $sum (a_i + b_i) = sum a_i + sum b_i$.

#example("4.1", [Reading and writing sigma notation])[
  Expand and evaluate: (a) $sum_(i = 1)^4 i^2$ #h(1.5em) (b) $sum_(k = 0)^3 (2k + 1)$ #h(1.5em) (c) $sum_(i = 1)^5 3$ \
  (d) Write $2 + 4 + 6 + dots.c + 20$ in sigma notation.

  #sol[ (a) $1^2 + 2^2 + 3^2 + 4^2 = 1 + 4 + 9 + 16 = 30$.
  \
  (b) The index starts at $0$: $1 + 3 + 5 + 7 = 16$. (The letter of the index does not matter.)
  \
  (c) The term $3$ has no $i$, so $3$ is added five times: $3 + 3 + 3 + 3 + 3 = 15$.
  \
  (d) The terms are $2i$ for $i = 1$ to $10$: $sum_(i = 1)^(10) 2i$. Other forms also work, such as $sum_(i = 0)^9 (2i + 2)$.]
]

#check("4.1")[
  #grid(columns: (1fr, 1fr), column-gutter: 16pt,
  [
  + Evaluate $sum_(i = 1)^5 i$.
  + Evaluate $sum_(k = 1)^4 (3k - 1)$.
  ],
  [
  #set enum(start: 3)
  + Evaluate $sum_(i = 0)^3 2^i$.
  + Write $5 + 8 + 11 + 14 + 17$ with $sum$.
  ])
]

== Riemann sums in sigma form

In Lesson 2 you added rectangles by hand. Now we write the same sums with $sum$. Split $[a, b]$ into $n$ pieces of equal width.

#keybox(title: "Width and points of an equal partition")[
  $ Delta x = (b - a)/n, quad quad x_i = a + i Delta x quad (i = 0, 1, 2, dots, n). $
  So $x_0 = a$ and $x_n = b$. The $i$-th piece is $[x_(i - 1), x_i]$.
  - *Right Riemann sum:* each piece uses its right end $x_i$: #h(0.5em) $R_n = sum_(i = 1)^n f(x_i) Delta x$.
  - *Left Riemann sum:* each piece uses its left end $x_(i - 1)$: #h(0.5em) $L_n = sum_(i = 1)^n f(x_(i - 1)) Delta x = sum_(i = 0)^(n - 1) f(x_i) Delta x$.
  A *Riemann sum* is any sum of the form (height) $times$ (width) added over the pieces.
]

#example("4.2", [A Riemann sum written with $sum$])[
  Let $f(x) = x^2$ on $[1, 3]$ with $n = 4$. Write the right Riemann sum in sigma form and evaluate it. Then find the left sum.

  #grid(columns: (1fr, 36%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  #sol[ $Delta x = display((3 - 1)/4 = 1/2)$ and $x_i = 1 + display(i/2)$. The right sum is
  $ R_4 = sum_(i = 1)^4 (1 + i/2)^2 dot 1/2. $
  The heights are $f(1.5) = 2.25$, $f(2) = 4$, $f(2.5) = 6.25$, and $f(3) = 9$, so
  $R_4 = display(1/2)(2.25 + 4 + 6.25 + 9) = 10.75$.
  \
  The left sum uses $x_0$ to $x_3$: $L_4 = display(1/2)(1 + 2.25 + 4 + 6.25) = 6.75$.]
  ], fig("n04_rsum", width: 100%, caption: [The right sum $R_4$. Each dot is the right end used for the height.]))
]

A sum can also be read backward. The factor that looks like $display(("length")/n)$ is $Delta x$. What is inside $f$ is $x_i$.

#example("4.3", [Which function and which interval?])[
  The sum $sum_(i = 1)^5 sqrt(1 + (2i)/5) dot 2/5$ is a right Riemann sum. Find a function and an interval.

  #sol[ The width is $Delta x = display(2/5)$ and there are $n = 5$ pieces, so the interval has length $5 dot display(2/5) = 2$.
  \
  If we take $x_i = 1 + display((2i)/5)$, then $a = 1$, $b = 1 + 2 = 3$, and $f(x) = sqrt(x)$: the sum is $R_5$ for $sqrt(x)$ on $[1, 3]$.
  \
  If we take $x_i = display((2i)/5)$ instead, then $a = 0$, $b = 2$, and $f(x) = sqrt(1 + x)$ on $[0, 2]$. Both answers are correct.]
]

#check("4.2")[
  + Split $[0, 6]$ into $n = 3$ equal pieces. Find $Delta x$ and $x_0, x_1, x_2, x_3$.
  + Split $[2, 5]$ into $n = 6$ equal pieces. Find $Delta x$, a formula for $x_i$, and $x_1$.
  + Write the right Riemann sum for $f(x) = x^3$ on $[0, 2]$ with $n = 4$ in sigma form, and evaluate it.
  + Write the left Riemann sum for $f(x) = display(1/x)$ on $[1, 2]$ with $n = 4$ in sigma form, and evaluate it to three decimal places.
]

== The definite integral

When $n$ grows, the rectangles get thinner and the Riemann sum gets closer to the exact area. The limit of the sums is the main new object of this handout.

#defbox(title: "The definite integral")[
  Let $f$ be continuous on $[a, b]$, $Delta x = display((b - a)/n)$, and $x_i = a + i Delta x$. The *definite integral* of $f$ from $a$ to $b$ is
  $ integral_a^b f(x) dif x = lim_(n -> oo) sum_(i = 1)^n f(x_i) Delta x. $
  For a continuous $f$ this limit always exists, and left or midpoint sums give the same limit.
]

#keybox(title: "Parts of the notation")[
  In $display(integral_a^b f(x) dif x)$:
  - $integral$ is the *integral sign*, a long "S" for sum.
  - $a$ is the *lower limit* and $b$ is the *upper limit* of integration. (Here "limit" just means "end".)
  - $f(x)$ is the *integrand*, the function whose heights we add.
  - $dif x$ names the variable and stands for the tiny width that replaced $Delta x$. Never leave it out.
]

The answer is a *number*, not a function of $x$. So $display(integral_0^3 x^2 dif x = integral_0^3 t^2 dif t)$: the letter does not matter. To turn a limit of a sum into an integral, find three things: $Delta x$ (it gives $b - a$), the expression $x_i$ (it gives $a$), and the function $f$ applied to $x_i$.

#example("4.4", [From a limit of sums to an integral])[
  Write $lim_(n -> oo) sum_(i = 1)^n (1 + (3i)/n)^2 dot 3/n$ as a definite integral, in two ways.

  #sol[ $Delta x = display(3/n)$, so $b - a = 3$.
  \
  Way 1: $x_i = 1 + display((3i)/n)$, so $a = 1$, $b = 4$, and $f(x) = x^2$. The limit is $display(integral_1^4 x^2 dif x)$.
  \
  Way 2: $x_i = display((3i)/n)$, so $a = 0$, $b = 3$, and $f(x) = (1 + x)^2$. The limit is $display(integral_0^3 (1 + x)^2 dif x)$.
  \
  Both are correct. The second graph is the first one moved $1$ unit left, so the areas are equal.]
]

#example("4.5", [From an integral to a limit of sums])[
  Write $display(integral_2^5 sqrt(x) dif x)$ as a limit of right Riemann sums.

  #sol[ $Delta x = display((5 - 2)/n = 3/n)$ and $x_i = 2 + display((3i)/n)$. So
  $ integral_2^5 sqrt(x) dif x = lim_(n -> oo) sum_(i = 1)^n sqrt(2 + (3i)/n) dot 3/n. $]
]

#example("4.6", [AP multiple choice])[
  Which of the following are equal to $lim_(n -> oo) sum_(i = 1)^n pi/n sin((pi i)/n)$?
  #block(above: 8pt)[#box(width: 33%)[I. $display(integral_0^pi sin x dif x)$]#box(width: 33%)[II. $display(pi integral_0^1 sin(pi x) dif x)$]#box(width: 33%)[III. $display(integral_0^1 sin(pi x) dif x)$]]
  #choices[I only][II only][I and II only][I, II, and III]

  #sol[ Read $Delta x = display(pi/n)$ and $x_i = display((pi i)/n)$: then $a = 0$, $b = pi$, $f(x) = sin x$. This gives I.
  \
  Or pull out the factor $pi$ and read $Delta x = display(1/n)$, $x_i = display(i/n)$ on $[0, 1]$, with $f(x) = sin(pi x)$. This gives $pi display(integral_0^1 sin(pi x) dif x)$, which is II.
  \
  III is missing the factor $pi$, so it is not equal. The answer is *(C)*.]
]

#check("4.3")[
  + In $display(integral_2^7 (x^3 - 1) dif x)$, name the integrand, the lower limit, the upper limit, and the variable.
  + Write $lim_(n -> oo) sum_(i = 1)^n sqrt((4i)/n) dot 4/n$ as a definite integral.
  + Write $lim_(n -> oo) sum_(i = 1)^n (2 + (5i)/n)^4 dot 5/n$ as a definite integral.
  + Write $lim_(n -> oo) sum_(i = 1)^n (1 + (3i)/n)^(-1) dot 3/n$ as a definite integral in two different ways.
]

== Definite integrals as signed area

#grid(columns: (1fr, 31%), column-gutter: 16pt, align: horizon, [
The limit of the sums counts each height with its sign. Where $f > 0$ the rectangles add area; where $f < 0$ they subtract it. This is the signed area of Lesson 1.
#keybox(title: "The integral as signed area")[
  $ integral_a^b f(x) dif x = A_"above" - A_"below", $
  where $A_"above"$ and $A_"below"$ are the areas between the graph of $f$ and the $x$-axis from $x = a$ to $x = b$ ($a < b$), above and below the axis. For triangles, rectangles, trapezoids, or parts of circles, use their area formulas.
]
], fig("n04_signed", width: 100%, caption: [Example 4.7: blue counts as plus, red as minus.]))

#example("4.7", [A line that crosses the axis])[
  Evaluate $display(integral_0^3 (2x - 2) dif x)$.

  #sol[ The line $y = 2x - 2$ crosses the axis at $x = 1$. On $[0, 1]$ the region is a triangle *below* the axis with base $1$ and height $2$: area $display(1/2) dot 1 dot 2 = 1$. On $[1, 3]$ it is a triangle *above* the axis with base $2$ and height $4$: area $display(1/2) dot 2 dot 4 = 4$. So $display(integral_0^3 (2x - 2) dif x) = 4 - 1 = 3$.]
]

#grid(columns: (1fr, 30%), column-gutter: 16pt, align: horizon, [
#example("4.8", [Circles and rectangles])[
  #set par(justify: false)
  Evaluate (a) $display(integral_(-3)^3 sqrt(9 - x^2) dif x)$ #h(1em) (b) $display(integral_0^2 (2 + sqrt(4 - x^2)) dif x)$.

  #sol[ (a) $y = sqrt(9 - x^2)$ is the top half of the circle $x^2 + y^2 = 9$, radius $3$. The region is a half disk: \ $display(1/2) pi (3)^2 = display((9 pi)/2)$.
  \
  (b) The region is a $2$ by $2$ rectangle (area $4$) with a quarter of a circle of radius $2$ on top (area $display(1/4) pi (2)^2 = pi$). The integral is $4 + pi$.]
]
], fig("n04_quarter", width: 100%, caption: [The region for Example 4.8(b).]))

#check("4.4")[
  #grid(columns: (1fr, 1fr), column-gutter: 16pt,
  [
  + Evaluate $display(integral_0^5 3 dif x)$.
  + Evaluate $display(integral_0^6 x/2 dif x)$.
  + Evaluate $display(integral_(-2)^2 sqrt(4 - x^2) dif x)$.
  ],
  [
  #set enum(start: 4)
  + Evaluate $display(integral_0^5 (x - 3) dif x)$.
  + Evaluate $display(integral_(-4)^0 (2 + sqrt(16 - x^2)) dif x)$.
  ])
]

#warnbox[
  - *Wrong width.* $Delta x = display((b - a)/n)$, not $display(b/n)$, unless $a = 0$.
  - *Wrong upper limit.* If $x_i = 2 + display((3i)/n)$, then $a = 2$ and $b = 2 + 3 = 5$, not $3$. The upper limit is $a$ plus the length.
  - *Dropping $Delta x$ or $dif x$.* A Riemann sum is height times width. The factor $Delta x$ in the sum becomes $dif x$ in the integral.
  - *Mixing up left and right.* A right sum uses $x_1$ to $x_n$; a left sum uses $x_0$ to $x_(n - 1)$.
  - *Counting area below the axis as positive.* In $integral_a^b f(x) dif x$, area below the $x$-axis is subtracted.
]

#practice(4)[
  + Evaluate $sum_(i = 1)^6 (2i - 1)$.
  + Evaluate $sum_(k = 2)^5 k^2$.
  + Write $2 + 5 + 10 + 17 + 26$ in sigma notation.
  + Write the right Riemann sum for $f(x) = 2x + 1$ on $[0, 4]$ with $n = 4$ in sigma form, and evaluate it.
  + Write the left Riemann sum for $f(x) = x^2$ on $[0, 3]$ with $n = 6$ in sigma form, and evaluate it.
  + Write $lim_(n -> oo) sum_(i = 1)^n (1 + (2i)/n)^3 dot 2/n$ as a definite integral with lower limit $1$.
  + Write the limit in Problem 6 as a definite integral with lower limit $0$.
  + Write $lim_(n -> oo) sum_(i = 1)^n e^(i/n) dot 1/n$ as a definite integral.
  + Write $display(integral_0^pi sin x dif x)$ as a limit of right Riemann sums.
  + Evaluate $display(integral_(-1)^3 (2 - x) dif x)$ with geometry.
  + Evaluate $display(integral_0^3 (-sqrt(9 - x^2)) dif x)$ with geometry.
  + Evaluate $display(integral_(-2)^2 (1 + sqrt(4 - x^2)) dif x)$ with geometry.
  + #block(breakable: false)[*AP style.* Which of the following is equal to $lim_(n -> oo) sum_(i = 1)^n 2/n ln(1 + (2i)/n)$?
    #choices2[$display(integral_0^2 ln(1 + x) dif x)$][$display(integral_1^3 ln(1 + x) dif x)$][$display(integral_0^1 ln(1 + 2x) dif x)$][$display(2 integral_0^2 ln(1 + x) dif x)$]]
  + #block(breakable: false)[*AP style.* Which of the following are equal to $display(integral_0^4 x^2 dif x)$?
    #block(above: 8pt)[#box(width: 33%)[I. $lim_(n -> oo) sum_(i = 1)^n ((4i)/n)^2 dot 4/n$]#box(width: 36%)[II. $lim_(n -> oo) sum_(i = 1)^n ((4(i - 1))/n)^2 dot 4/n$]#box(width: 31%)[III. $lim_(n -> oo) sum_(i = 1)^n ((4i)/n)^2 dot 1/n$]]
    #choices[I only][III only][I and II only][I, II, and III]]
]
