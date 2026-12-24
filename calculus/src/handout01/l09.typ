#import "tpl.typ": *

#lesson(9, [Continuity], [Goal: define continuity at a point with limits, classify discontinuities, find where common functions are continuous, and choose constants that make a function continuous.])

== Continuity at a point

Informally, a function is continuous if you can draw its graph without lifting your pencil. Calculus needs a precise version, and limits give it to us.

#defbox(title: "Definition: continuity at a point")[
  A function $f$ is *continuous at $x = c$* if all three conditions hold:
  + $f(c)$ is defined;
  + $lim_(x -> c) f(x)$ exists;
  + $lim_(x -> c) f(x) = f(c)$.
  If any one of them fails, $f$ is *discontinuous* at $c$.
]

On the AP exam, a continuity justification must address all three conditions, usually in one line, for example: "$lim_(x -> 2) f(x) = 5 = f(2)$, so $f$ is continuous at $x = 2$."

#example("9.1", [Checking the three conditions])[
  Is $f(x) = x^2 - 3$ continuous at $x = 2$? Is $g(x) = display((x^2 - 4)/(x - 2))$ continuous at $x = 2$?

  #sol[ For $f$: (1) $f(2) = 1$ is defined; (2) $lim_(x -> 2) (x^2 - 3) = 1$ exists; (3) the limit equals $f(2)$. So $f$ is continuous at $x = 2$.

  For $g$: $g(2)$ would be $0/0$, so $g(2)$ is not defined. Condition 1 fails, and $g$ is not continuous at $x = 2$, even though $lim_(x -> 2) g(x) = lim_(x -> 2) (x + 2) = 4$ exists.]
]

#check("9.1")[
  + Use Graph A from Lesson 3. Is $f$ continuous at $x = -2$? At $x = 1$? At $x = 2$? For each "no", say which condition fails.
  + Is $f(x) = 3x - 1$ continuous at $x = 2$? Check all three conditions.
]

== Types of discontinuity

#fig("f16_disc_types", width: 96%)

#align(center, table(
  columns: (auto, 1fr, auto),
  align: (left + horizon, left + horizon, left + horizon),
  inset: (x: 8pt, y: 7pt),
  stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if y == 0 { accent-light } else { none },
  [*Type*], [*What happens*], [*Typical example*],
  [Removable], [The two-sided limit exists, but $f(c)$ is undefined or not equal to it. The graph has a hole (and perhaps a point moved away).], [$display((x^2 - 1)/(x - 1))$ at $x = 1$],
  [Jump], [Both one-sided limits exist but are different.], [$display((|x|)/x)$ at $x = 0$],
  [Infinite], [At least one one-sided limit is $oo$ or $-oo$ (vertical asymptote).], [$display(1/x)$ at $x = 0$],
))

A removable discontinuity is called "removable" because we can fix it by redefining one value: set $f(c)$ equal to the limit.

#example("9.2", [Removing a discontinuity])[
  Let $f(x) = display((x^2 - 9)/(x - 3))$. Is $f$ continuous at $x = 3$? If not, how can it be made continuous?

  #sol[ $f(3)$ is undefined, so $f$ is not continuous at $3$. But $lim_(x -> 3) f(x) = lim_(x -> 3) (x + 3) = 6$ exists, so the discontinuity is removable. Defining $f(3) = 6$ makes $f$ continuous at $3$.]
]

#check("9.2")[
  Classify each discontinuity as removable, jump, or infinite. If it is removable, say how to remove it.
  + $f(x) = display(1/(x - 4))$ at $x = 4$
  + $f(x) = display((x^2 - 16)/(x - 4))$ at $x = 4$
  + $display(f(x) = cases(x & "if" x < 0, x + 2 & "if" x >= 0))$ at $x = 0$
]

== Where functions are continuous

#keybox(title: "Continuity of common functions")[
  - *Polynomials* are continuous everywhere.
  - *Rational functions* are continuous everywhere except where the denominator is $0$.
  - *Root functions*, *trigonometric functions*, *exponential functions*, and *logarithms* are continuous at every point of their domains.
  - Sums, differences, products, quotients (where the bottom is not $0$), and compositions of continuous functions are continuous.
]

A function is *continuous on an interval* if it is continuous at every point of the interval. At an endpoint of a closed interval we only need the one-sided limit from inside the interval. For example, $sqrt(x)$ is continuous on $[0, oo)$.

#example("9.3", [Finding where a function is continuous])[
  Where is $g(x) = display(sqrt(x + 1)/(x - 4))$ continuous?

  #sol[ We need $x + 1 >= 0$ (so $x >= -1$) and $x - 4 != 0$. So $g$ is continuous on $[-1, 4) union (4, oo)$.]
]

#check("9.3")[
  Where is each function continuous? Use interval notation.
  #grid(columns: (1fr, 1fr, 1fr, 1fr), column-gutter: 10pt,
  [+ $x^3 - 2x + 7$],
  [#set enum(start: 2)
   + $display(1/(x^2 - 9))$],
  [#set enum(start: 3)
   + $sqrt(5 - x)$],
  [#set enum(start: 4)
   + $ln(x - 1)$])
]

== Piecewise functions and constants

At the "seam" of a piecewise function, check that the left piece and the right piece arrive at the same height, and that this height is the function value.

#example("9.4", [One unknown])[
  Find $k$ so that $display(f(x) = cases(k x + 1 & "if" x <= 2, x^2 - k & "if" x > 2))$ is continuous at $x = 2$.

  #sol[ Left: $lim_(x -> 2^(-)) (k x + 1) = 2k + 1 = f(2)$. Right: $lim_(x -> 2^(+)) (x^2 - k) = 4 - k$. Set them equal:
  $ 2k + 1 = 4 - k quad ==> quad 3k = 3 quad ==> quad k = 1. $
  #fig("f17_piecewise_k", width: 88%)]
]

#example("9.5", [Two unknowns])[
  Find $a$ and $b$ so that $display(f(x) = cases(x + 1 & "if" x < 1, a x + b & "if" 1 <= x < 3, 3x & "if" x >= 3))$ is continuous everywhere.

  #sol[ Each piece is a polynomial, so we only need to check the seams.
  At $x = 1$: $1 + 1 = a + b$, so $a + b = 2$. At $x = 3$: $3a + b = 9$.
  Subtract the first equation from the second: $2a = 7$, so $a = 7/2$ and $b = 2 - 7/2 = -3/2$.]
]

#check("9.4")[
  + Find $k$ so that $display(f(x) = cases(x + k & "if" x < 1, 2x^2 & "if" x >= 1))$ is continuous at $x = 1$.
]

#warnbox[
  - Checking only "$lim f(x)$ exists" and forgetting to compare with $f(c)$.
  - Saying a function is discontinuous at a point that is not in its domain *and* not near it. For example, $sqrt(x)$ is not "discontinuous at $x = -5$"; it simply is not defined there.
  - For piecewise functions, plugging into the wrong piece. Check which piece contains $x = c$ itself.
  - Writing "the limit is continuous." Functions are continuous; limits exist or do not exist.
]

#practice(9)[
  + Use Graph B from Lesson 3. At which values of $c$ in $(-3, 4)$ is $f$ discontinuous? Classify each discontinuity as removable, jump, or infinite.
  + Is $f(x) = display((x^2 - 4)/(x - 2))$ continuous at $x = 2$? If not, classify the discontinuity and say how to remove it if possible.
  + Find and classify all discontinuities of $g(x) = display((x + 1)/(x^2 - 1))$.
  + Let $display(h(x) = cases(x^2 & "if" x < 1, 2 & "if" x = 1, 2x - 1 & "if" x > 1))$. Is $h$ continuous at $x = 1$? Classify any discontinuity.
  + Where is $f(x) = display(sqrt(x - 2)/(x - 5))$ continuous? Give your answer in interval notation.
  + Find $k$ so that $display(f(x) = cases(k x^2 & "if" x <= 3, 2x + k & "if" x > 3))$ is continuous at $x = 3$.
  + Find $a$ and $b$ so that $display(f(x) = cases(2 & "if" x <= -1, a x + b & "if" -1 < x < 3, -2 & "if" x >= 3))$ is continuous everywhere.
  + Is $display(f(x) = cases((sin x)/x & "if" x != 0, 1 & "if" x = 0))$ continuous at $x = 0$? Justify with the three conditions.
  + Let $f(x) = display((x^2 - 2x - 3)/(x - 3))$ for $x != 3$, and $f(3) = k$. Find $k$ so that $f$ is continuous at $x = 3$.
  + What type of discontinuity does $tan x$ have at $x = pi/2$? Explain.
  + True or false? Explain each. (a) If $f$ is continuous at $c$, then $lim_(x -> c) f(x) = f(c)$. (b) If $lim_(x -> c) f(x)$ exists, then $f$ is continuous at $c$.
  + Classify the discontinuity of $f(x) = display((|x - 1|)/(x - 1))$ at $x = 1$. Can it be removed by redefining $f(1)$? Why or why not?
]
