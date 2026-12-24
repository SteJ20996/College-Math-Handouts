#import "tpl.typ": *

#lesson(7, [The Squeeze Theorem and Trigonometric Limits], [Goal: find a limit by trapping a function between two others, prove the special limit of $(sin x)/x$, and use it to evaluate trigonometric limits.])

== The squeeze theorem

Some functions are hard to handle directly, but they are stuck between two simpler functions. If the two simpler functions approach the same number, the trapped function has no choice: it approaches that number too.

#defbox(title: "Squeeze Theorem")[
  Suppose $g(x) <= f(x) <= h(x)$ for all $x$ near $c$ (except possibly at $c$ itself), and
  $ lim_(x -> c) g(x) = lim_(x -> c) h(x) = L. $
  Then $lim_(x -> c) f(x) = L$.
]

#fig("f09_squeeze", width: 58%, caption: [The function $f$ is trapped between $g$ and $h$, which meet at height $L$.])

#example("7.1", [A wild function], breakable: true)[
  Find $lim_(x -> 0) x^2 sin(1/x)$.

  #sol[ We cannot use the product law, because $lim_(x -> 0) sin(1/x)$ does not exist. But sine is always between $-1$ and $1$:
  $ -1 <= sin(1/x) <= 1. $
  Multiply by $x^2$, which is positive for $x != 0$, so the inequalities keep their direction:
  $ -x^2 <= x^2 sin(1/x) <= x^2. $
  Since $lim_(x -> 0) (-x^2) = 0$ and $lim_(x -> 0) x^2 = 0$, the Squeeze Theorem gives $lim_(x -> 0) x^2 sin(1/x) = 0$.
  #fig("f10_x2sin", width: 62%)]
]

#check("7.1")[
  + Suppose $cos x <= f(x) <= 1$ for all $x$ near $0$. Find $lim_(x -> 0) f(x)$.
  + Use the Squeeze Theorem to find $lim_(x -> 0) x^2 cos(1/x^2)$.
  + Use the Squeeze Theorem to find $lim_(x -> 0) x^4 sin(1/x)$.
]

== The special limit $lim_(x -> 0) (sin x)/x = 1$

We estimated this limit with a table in Lesson 4. Here is why it is exactly $1$. Take $0 < x < pi/2$ and look at the unit circle.

#grid(columns: (1.1fr, 1fr), column-gutter: 14pt, align: horizon,
[
Compare three areas:
- the green triangle $O A P$ has area $display(1/2 sin x)$;
- the sector $O A P$ (green plus blue) has area $display(1/2 x)$;
- the big triangle $O A T$ has area $display(1/2 tan x)$.
Each region contains the one before, so
$ 1/2 sin x <= 1/2 x <= 1/2 tan x. $
],
fig("f11_unitcircle", width: 95%))

Multiply by $display(2/(sin x))$ (positive) and then flip all three parts (taking reciprocals reverses the inequalities):
$ 1 <= x/(sin x) <= 1/(cos x) quad ==> quad cos x <= (sin x)/x <= 1. $
As $x -> 0$, $cos x -> 1$. By the Squeeze Theorem, $lim_(x -> 0^(+)) (sin x)/x = 1$. Because $(sin x)/x$ has the same value at $x$ and $-x$, the left-hand limit is also $1$.

#fig("f12_sinx_x", width: 66%)

#keybox(title: "Two special trigonometric limits (x in radians)")[
  $ lim_(x -> 0) (sin x)/x = 1 quad quad quad lim_(x -> 0) (1 - cos x)/x = 0 $
  The second one follows from the first:
  $ (1 - cos x)/x = ((1 - cos x)(1 + cos x))/(x (1 + cos x)) = (sin^2 x)/(x (1 + cos x)) = (sin x)/x dot (sin x)/(1 + cos x) -> 1 dot 0/2 = 0. $
]

== Using the special limit

The pattern is: *the angle inside sine must match the denominator.* If you see $sin(5x)$, you want $5x$ underneath.

#example("7.2", [Matching the angle])[
  Find $lim_(x -> 0) display((sin 5x)/x)$.

  #sol[ Multiply and divide by $5$:
  $ lim_(x -> 0) (sin 5x)/x = lim_(x -> 0) 5 dot (sin 5x)/(5x) = 5 dot 1 = 5. $
  (As $x -> 0$, also $5x -> 0$, so $(sin 5x)/(5x) -> 1$.)]
]

#example("7.3", [Sine over sine])[
  Find $lim_(x -> 0) display((sin 3x)/(sin 7x))$.

  #sol[ Divide top and bottom by $x$ and match each angle:
  $ lim_(x -> 0) ((sin 3x)/x)/((sin 7x)/x) = lim_(x -> 0) (3 dot (sin 3x)/(3x))/(7 dot (sin 7x)/(7x)) = (3 dot 1)/(7 dot 1) = 3/7. $]
]

#example("7.4", [Tangent])[
  Find $lim_(x -> 0) display((tan x)/x)$.

  #sol[ Write $tan x = (sin x)/(cos x)$:
  $ lim_(x -> 0) (sin x)/x dot 1/(cos x) = 1 dot 1 = 1. $]
]

#check("7.2")[
  #grid(columns: (1fr, 1fr, 1fr, 1fr), column-gutter: 10pt,
  [+ $lim_(x -> 0) display((sin 3x)/x)$],
  [#set enum(start: 2)
   + $lim_(x -> 0) display((sin x)/(4x))$],
  [#set enum(start: 3)
   + $lim_(x -> 0) display((sin 2x)/(sin 5x))$],
  [#set enum(start: 4)
   + $lim_(x -> 0) display((1 - cos x)/(3x))$])
]

#example("7.5", [Squeeze at infinity])[
  Find $lim_(x -> oo) display((sin x)/x)$.

  #sol[ For $x > 0$, $display(-1/x <= (sin x)/x <= 1/x)$. Both $-1/x$ and $1/x$ approach $0$ as $x -> oo$, so the limit is $0$. (Notice: this is a different limit from the one at $x -> 0$.)]
]

#warnbox[
  - Writing $display((sin 5x)/x) = sin 5$. You cannot "cancel" the $x$ inside sine.
  - Using $(sin x)/x -> 1$ when $x$ does *not* approach $0$. For example, $lim_(x -> oo) (sin x)/x = 0$.
  - Using degrees. The special limit is $1$ only in radians.
  - In the Squeeze Theorem, forgetting to show that the *two outer* limits are equal.
]

#practice(7)[
  #grid(columns: (1fr, 1fr), column-gutter: 16pt,
  [
  + $lim_(x -> 0) display((sin 4x)/x)$
  + $lim_(x -> 0) display((sin 2x)/(3x))$
  + $lim_(x -> 0) display(x/(sin 6x))$
  + $lim_(x -> 0) display((tan 3x)/x)$
  ],
  [
  #set enum(start: 5)
  + $lim_(x -> 0) display((sin 5x)/(sin 2x))$
  + $lim_(x -> 0) display((1 - cos x)/(sin x))$
  + $lim_(x -> 0) display((sin^2 x)/x)$
  + $lim_(x -> 0) x cos(1/x)$ (use the Squeeze Theorem)
  ])
  #set enum(start: 9)
  + If $3 - x^2 <= f(x) <= 3 + x^2$ for all $x$, find $lim_(x -> 0) f(x)$.
  + If $4x - 9 <= f(x) <= x^2 - 4x + 7$ for all $x >= 0$, find $lim_(x -> 4) f(x)$.
  + Find $lim_(x -> pi) display((sin x)/(x - pi))$. _Hint:_ let $u = x - pi$, and use $sin(u + pi) = -sin u$.
  + *Challenge.* Find $lim_(x -> 0) display((1 - cos x)/x^2)$. _Hint:_ multiply by $(1 + cos x)/(1 + cos x)$.
]
