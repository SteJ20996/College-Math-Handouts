#import "tpl.typ": *

#lesson(4, [Estimating Limits from Tables], [Goal: use tables of values to estimate a limit, and know when a table can fool you.])

== The method

To estimate $lim_(x -> c) f(x)$ with a table:
+ Choose $x$-values that get closer and closer to $c$ *from the left*, for example $c - 0.1$, $c - 0.01$, $c - 0.001$.
+ Choose $x$-values that get closer to $c$ *from the right*: $c + 0.1$, $c + 0.01$, $c + 0.001$.
+ Look at the pattern of $f(x)$ on each side. If both sides settle on the same number $L$, estimate the limit as $L$.

A table gives an *estimate*, not a proof. Algebra (Lessons 5 to 7) gives exact answers.

#example("4.1", [A famous limit])[ #calc
  Estimate $lim_(x -> 0) display((sin x)/x)$ ($x$ in radians).

  #sol[ The function is even, so $f(-x) = f(x)$ and the left side matches the right side.
  #vtable(
    ([$x$], [$plus.minus 0.1$], [$plus.minus 0.01$], [$plus.minus 0.001$]),
    ([$display((sin x)/x)$], [$0.9983342$], [$0.9999833$], [$0.9999998$]),
  )
  The values approach $1$, so we estimate $lim_(x -> 0) (sin x)/x = 1$. Lesson 7 proves this exactly.]
]

#example("4.2", [Reading both sides])[ #calc
  Estimate $lim_(x -> 0) display((e^x - 1)/x)$.

  #sol[
  #vtable(
    ([$x$], [$-0.1$], [$-0.01$], [$-0.001$], [$0.001$], [$0.01$], [$0.1$]),
    ([$f(x)$], [$0.951626$], [$0.995017$], [$0.999500$], [$1.000500$], [$1.005017$], [$1.051709$]),
  )
  From the left the values rise toward $1$; from the right they fall toward $1$. Estimate: the limit is $1$.]
]

#check("4.1")[
  + Use the table to estimate $lim_(x -> 3) p(x)$.
    #vtable(
      ([$x$], [$2.9$], [$2.99$], [$2.999$], [$3.001$], [$3.01$], [$3.1$]),
      ([$p(x)$], [$7.41$], [$7.94$], [$7.994$], [$8.006$], [$8.06$], [$8.61$]),
    )
  + #calc Complete the table for $display((x^3 - 8)/(x - 2))$ and estimate the limit as $x -> 2$.
    #vtable(([$x$], [$1.9$], [$1.99$], [$2.01$], [$2.1$]), ([$display((x^3 - 8)/(x - 2))$], [], [], [], []))
  + #calc Make a table of $display((tan x)/x)$ for $x = plus.minus 0.1$ and $x = plus.minus 0.01$ (radians). Estimate the limit as $x -> 0$.
]

== When a table can fool you

#example("4.3", [A misleading table])[
  A student wants $lim_(x -> 0^(+)) sin(pi/x)$ and uses $x = 0.1$, $0.01$, $0.001$:
  $ sin(pi/0.1) = sin(10 pi) = 0, quad sin(100 pi) = 0, quad sin(1000 pi) = 0. $
  The student concludes the limit is $0$. *This is wrong.*

  #sol[ The chosen inputs all happen to land on zeros of the function. Near $0$, the graph swings between $-1$ and $1$ infinitely often (see the figure), so the limit does not exist.
  #fig("f07_trap", width: 66%)]
]

#tipbox(title: "Good habits with tables")[
  - Always check *both* sides of $c$.
  - Use inputs that are not all "nice" numbers, and go at least three steps closer.
  - Look at a graph as well, if you can. If the table and the graph disagree, investigate.
  - Very close to $c$, a calculator can lose accuracy because of rounding. If values suddenly jump around at $x = c plus.minus 0.0000001$, stop at a reasonable distance.
]

#check("4.2")[
  + A student uses only $x = 1$, $0.1$, $0.01$ to estimate $lim_(x -> 0) display((|x|)/x)$ and gets $1$ each time. What went wrong, and what is the correct conclusion?
  + Find $cos(2 pi \/ x)$ at $x = 0.1$, $0.01$, and $0.001$. Then find it at $x = 2/201$. Does the first table prove that $lim_(x -> 0^(+)) cos(2 pi \/ x) = 1$?
]

#warnbox[
  - Using inputs from one side only and calling it the two-sided limit.
  - Treating a table answer as exact. Write "the limit appears to be" or "estimate".
  - Using degree mode for trigonometric functions. Calculus always uses radians.
]

#practice(4)[
  + Use the table to estimate $lim_(x -> 2) g(x)$.
    #vtable(
      ([$x$], [$1.9$], [$1.99$], [$1.999$], [$2.001$], [$2.01$], [$2.1$]),
      ([$g(x)$], [$4.71$], [$4.97$], [$4.997$], [$5.003$], [$5.03$], [$5.31$]),
    )
  + Use the table to estimate $lim_(x -> 1^(-)) k(x)$, $lim_(x -> 1^(+)) k(x)$, and $lim_(x -> 1) k(x)$.
    #vtable(
      ([$x$], [$0.9$], [$0.99$], [$0.999$], [$1.001$], [$1.01$], [$1.1$]),
      ([$k(x)$], [$1.81$], [$1.98$], [$1.998$], [$-0.997$], [$-0.97$], [$-0.7$]),
    )
  + Complete the table for $f(x) = display((x^2 - 4)/(x - 2))$ and estimate $lim_(x -> 2) f(x)$.
    #vtable(
      ([$x$], [$1.9$], [$1.99$], [$1.999$], [$2.001$], [$2.01$], [$2.1$]),
      ([$f(x)$], [], [], [], [], [], []),
    )
  + #calc Complete the table for $f(x) = display((sqrt(x) - 3)/(x - 9))$ (round to 6 decimal places) and estimate $lim_(x -> 9) f(x)$ as a fraction.
    #vtable(
      ([$x$], [$8.9$], [$8.99$], [$9.01$], [$9.1$]),
      ([$f(x)$], [], [], [], []),
    )
  + #calc Make a table of $display((1 - cos x)/x^2)$ for $x = plus.minus 0.1$ and $x = plus.minus 0.01$. Estimate the limit as $x -> 0$.
  + #calc Make a table of $display(1/(x - 1)^2)$ for $x = 0.9$, $0.99$, $1.01$, $1.1$. What happens to the values? Does $lim_(x -> 1) 1/(x - 1)^2$ exist?
  + Look back at Example 4.3. Find the exact values of $sin(pi/x)$ at $x = 2/21$ and at $x = 2/201$. Both inputs are very close to $0$. Explain how your results show that $lim_(x -> 0^(+)) sin(pi/x)$ is not $0$.
]
