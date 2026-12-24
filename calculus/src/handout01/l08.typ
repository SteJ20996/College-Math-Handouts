#import "tpl.typ": *

#lesson(8, [Limits Involving Infinity and Asymptotes], [Goal: describe unbounded behavior near a point (vertical asymptotes) and the behavior of a function far to the left and right (horizontal asymptotes), and compare how fast functions grow.])

== Part A. Infinite limits and vertical asymptotes

When the values of $f(x)$ grow without bound as $x$ approaches $c$, we write
$ lim_(x -> c) f(x) = oo quad "or" quad lim_(x -> c) f(x) = -oo. $
Remember: the limit *does not exist* as a number. The symbol tells us *how* it fails.

#defbox(title: "Vertical asymptote")[
  The line $x = c$ is a *vertical asymptote* of the graph of $f$ if at least one of the one-sided limits $lim_(x -> c^(-)) f(x)$ or $lim_(x -> c^(+)) f(x)$ is $oo$ or $-oo$.
]

*How to find the sign.* When substitution gives $display("nonzero"/0)$, decide the sign of the top and the sign of the (tiny) bottom on each side:
$ ("positive")/("tiny positive") -> oo, quad ("positive")/("tiny negative") -> -oo, quad ("negative")/("tiny positive") -> -oo, quad ("negative")/("tiny negative") -> oo. $

#example("8.1", [One-sided infinite limits])[
  Find $lim_(x -> 2^(+)) display((x + 1)/(x - 2))$ and $lim_(x -> 2^(-)) display((x + 1)/(x - 2))$.

  #sol[ The top approaches $3$ (positive). If $x > 2$, the bottom $x - 2$ is a tiny positive number, so the quotient goes to $oo$. If $x < 2$, the bottom is tiny and negative, so the quotient goes to $-oo$. The line $x = 2$ is a vertical asymptote (left graph below).]
]

#example("8.2", [Hole or asymptote?])[
  Find the vertical asymptotes and holes of $f(x) = display((x^2 - 4)/(x^2 - x - 2))$.

  #sol[ Factor: $display(((x - 2)(x + 2))/((x - 2)(x + 1)))$. The factor $x - 2$ cancels, so $x = 2$ gives a *hole*, at height $lim_(x -> 2) display((x + 2)/(x + 1)) = 4/3$. The factor $x + 1$ stays in the bottom (and the top is not $0$ there), so $x = -1$ is a *vertical asymptote*.]
]

#fig("f13_va", width: 96%)

#keybox(title: "Rational functions: hole or vertical asymptote?")[
  Factor top and bottom and cancel common factors. A zero of the bottom that *cancels* gives a hole. A zero of the bottom that *remains* after canceling gives a vertical asymptote.
]

Other vertical asymptotes to know: $display(lim_(x -> 0^(+)) ln x = -oo)$, and $display(lim_(x -> (pi/2)^(-)) tan x = oo)$, $display(lim_(x -> (pi/2)^(+)) tan x = -oo)$.

#check("8.1")[
  + Find $lim_(x -> 1^(+)) display((x + 2)/(x - 1))$ and $lim_(x -> 1^(-)) display((x + 2)/(x - 1))$.
  + Find $lim_(x -> 0^(-)) display(1/x)$.
  + Find $lim_(x -> 4^(+)) display((3 - x)/(x - 4))$.
  + Find the vertical asymptotes and holes of $f(x) = display((x^2 - 9)/(x^2 - x - 6))$.
]

== Part B. Limits at infinity and horizontal asymptotes

Now we let $x$ itself grow without bound: $x -> oo$ (to the right) or $x -> -oo$ (to the left).

#defbox(title: "Horizontal asymptote")[
  The line $y = L$ is a *horizontal asymptote* of the graph of $f$ if $lim_(x -> oo) f(x) = L$ or $lim_(x -> -oo) f(x) = L$.
]

The basic fact: for any positive power $n$,
$ lim_(x -> oo) 1/x^n = 0 quad "and" quad lim_(x -> -oo) 1/x^n = 0. $

*Method for rational functions:* divide every term by the highest power of $x$ in the *denominator*, then use $1/x^n -> 0$.

#example("8.3", [Equal degrees])[
  Find $lim_(x -> oo) display((3x^2 - x + 5)/(x^2 + 4))$.

  #sol[ Divide every term by $x^2$:
  $ lim_(x -> oo) (3 - 1/x + 5/x^2)/(1 + 4/x^2) = (3 - 0 + 0)/(1 + 0) = 3. $
  The graph has the horizontal asymptote $y = 3$.]
]

#keybox(title: "Shortcut for rational functions as x goes to plus or minus infinity")[
  Compare the degree of the top ($n$) with the degree of the bottom ($m$).
  - $n < m$: the limit is $0$. Horizontal asymptote $y = 0$.
  - $n = m$: the limit is the ratio of the leading coefficients.
  - $n > m$: the limit is $oo$ or $-oo$; there is no horizontal asymptote. Find the sign from the leading terms.
]

#check("8.2")[
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 4pt,
  [
  + $lim_(x -> oo) display((2x + 1)/(5x - 3))$
  + $lim_(x -> oo) display((x + 4)/(x^2 + 1))$
  ],
  [
  #set enum(start: 3)
  + $lim_(x -> -oo) display((x^2 - 1)/(3x + 2))$
  + The horizontal asymptote of $y = display((4x^2 - x)/(2x^2 + 1))$
  ])
]

#fig("f14_ha", width: 96%, caption: [Left: one horizontal asymptote. Right: different horizontal asymptotes on the two sides.])

#example("8.4", [Square roots: watch the sign])[
  Find $lim_(x -> oo) display(sqrt(4x^2 + 1)/(x + 3))$ and $lim_(x -> -oo) display(sqrt(4x^2 + 1)/(x + 3))$.

  #sol[ Divide top and bottom by $|x| = sqrt(x^2)$.
  For $x -> oo$, $|x| = x$: $display(sqrt(4 + 1/x^2)/(1 + 3/x) -> sqrt(4)/1 = 2)$.

  For $x -> -oo$, $|x| = -x$, so dividing the bottom by $|x|$ gives $display((x + 3)/(-x) = -1 - 3/x)$:
  $ sqrt(4 + 1/x^2)/(-1 - 3/x) -> 2/(-1) = -2. $
  So there are two horizontal asymptotes, $y = 2$ and $y = -2$.
  #fig("f20_sqrt", width: 64%)]
]

#example("8.5", [Exponentials])[
  Find the horizontal asymptotes of $f(x) = 5 - 2e^(-x)$.

  #sol[ As $x -> oo$, $e^(-x) = 1/e^x -> 0$, so $f(x) -> 5$. As $x -> -oo$, $e^(-x) -> oo$, so $f(x) -> -oo$. The only horizontal asymptote is $y = 5$.]
]

#check("8.3")[
  + Find $lim_(x -> oo) display(sqrt(x^2 + 5)/(3x))$ and $lim_(x -> -oo) display(sqrt(x^2 + 5)/(3x))$.
  + Find $lim_(x -> oo) (1 + 4e^(-x))$ and $lim_(x -> -oo) (1 + 4e^(-x))$. What horizontal asymptote does $y = 1 + 4e^(-x)$ have?
]

== Part C. Comparing growth

As $x -> oo$, the functions $ln x$, $sqrt(x)$, $x^2$, and $e^x$ all go to infinity, but at very different speeds.

#grid(columns: (1fr, 1fr), column-gutter: 14pt, align: horizon,
fig("f15_growth", width: 100%),
[
#keybox(title: "Growth order as x goes to infinity")[
  $ ln x quad << quad x^p quad << quad b^x $
  (logarithms, then powers with $p > 0$, then exponentials with $b > 1$). Larger powers beat smaller powers.
]
If $f$ grows much faster than $g$, then $display(lim_(x -> oo) (g(x))/(f(x)) = 0)$. For example, $display(lim_(x -> oo) x^3/e^x = 0)$.
])

#example("8.6", [Divide by the fastest-growing term])[
  Find $lim_(x -> oo) display((x^2 + 3e^x)/(e^x + 5x))$.

  #sol[ The fastest-growing term is $e^x$. Divide every term by $e^x$:
  $ lim_(x -> oo) (x^2 \/ e^x + 3)/(1 + 5x \/ e^x) = (0 + 3)/(1 + 0) = 3, $
  because $x^2 \/ e^x -> 0$ and $5x \/ e^x -> 0$ (exponentials beat powers).]
]

#check("8.4")[
  + $lim_(x -> oo) display((ln x)/x)$
  + $lim_(x -> oo) display(e^x/x^2)$
  + $lim_(x -> oo) display((x^2 + e^x)/e^x)$
]

#warnbox[
  - Calling a hole a vertical asymptote. Always cancel common factors first.
  - Using the rational shortcut for $x -> -oo$ with square roots without thinking: $sqrt(x^2) = |x| = -x$ when $x < 0$.
  - Thinking a graph can never cross a horizontal asymptote. It can (look at $(sin x)/x$ in Lesson 7). The asymptote only describes the far-left or far-right behavior.
  - Getting the sign of an infinite limit wrong. Check the sign of the top and of the tiny bottom separately.
]

#practice(8)[
  #grid(columns: (1fr, 1fr), column-gutter: 16pt,
  [
  + $lim_(x -> 3^(+)) display(1/(x - 3))$ and $lim_(x -> 3^(-)) display(1/(x - 3))$
  + $lim_(x -> 0) display(1/x^2)$
  + $lim_(x -> -2^(-)) display((x - 1)/(x + 2))$
  ],
  [
  #set enum(start: 4)
  + $lim_(x -> oo) display((5x - 2)/(3x + 7))$
  + $lim_(x -> oo) display((4x^2 + 1)/(x^3 - 2x))$
  + $lim_(x -> -oo) display((x^3 + 1)/(2x^2 - 5))$
  ])
  #set enum(start: 7)
  + $lim_(x -> oo) display((6x^3 - x)/(1 - 2x^3))$
  + Find the vertical asymptotes and holes of $f(x) = display((x^2 - 1)/(x^2 + x - 2))$.
  + Find $lim_(x -> oo) (3e^(-x) + 2)$. What horizontal asymptote does $y = 3e^(-x) + 2$ have?
  + Find $lim_(x -> oo) display(sqrt(9x^2 + 1)/(2x - 1))$ and $lim_(x -> -oo) display(sqrt(9x^2 + 1)/(2x - 1))$.
  + Find all vertical asymptotes, horizontal asymptotes, and holes of $g(x) = display((2x^2 - 8)/(x^2 - 3x - 10))$.
  + Put in order from slowest-growing to fastest-growing as $x -> oo$: $ln x$, $x^5$, $2^x$, $sqrt(x)$. Then find $lim_(x -> oo) display(x^5/2^x)$.
  + *Challenge.* Find $lim_(x -> oo) (sqrt(x^2 + x) - x)$. _Hint:_ multiply by the conjugate over itself.
]
