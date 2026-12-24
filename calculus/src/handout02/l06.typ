#import "tpl.typ": *

#lesson(6, [Differentiability and Continuity], [Goal: know when a derivative fails to exist, and test whether a piecewise function is differentiable where its pieces meet.])

== Differentiable means continuous

A function is *differentiable at $a$* if $f'(a)$ exists. It is differentiable *on an open interval* if it is differentiable at every point of the interval.

#keybox(title: "Theorem")[
  If $f$ is differentiable at $x = a$, then $f$ is continuous at $x = a$.
]

Why? If $f'(a)$ exists, then as $h -> 0$,
$ f(a + h) - f(a) = (f(a + h) - f(a))/h dot h -> f'(a) dot 0 = 0, $
so $f(a + h) -> f(a)$, which is exactly continuity at $a$.

Read the theorem carefully in both directions:
- *Not continuous at $a$* $=>$ *not differentiable at $a$.* (This follows from the theorem.)
- *Continuous at $a$* does *not* guarantee differentiable at $a$. (The example $|x|$ below shows this.)

== Four ways a derivative can fail to exist

#fig("g07_nondiff", width: 96%, caption: [Each graph is not differentiable at $x = 0$. Graphs (a), (b), and (c) are continuous there; graph (d) is not.])

- *Corner:* the slopes from the left and the right approach two different numbers.
- *Cusp:* the slopes approach $oo$ on one side and $-oo$ on the other; the graph comes to a sharp point.
- *Vertical tangent:* the tangent line is vertical, so its slope is undefined (the slopes approach $oo$, or $-oo$, from both sides).
- *Discontinuity:* a hole, jump, or asymptote. No continuity means no derivative.

#example("6.1", [A corner, using the definition])[
  Show that $f(x) = |x|$ is not differentiable at $x = 0$.

  #sol[ $display((f(0 + h) - f(0))/h = (|h|)/h)$. For $h > 0$ this equals $1$; for $h < 0$ it equals $-1$. So
  $ lim_(h -> 0^(+)) (|h|)/h = 1 quad "and" quad lim_(h -> 0^(-)) (|h|)/h = -1. $
  The one-sided limits differ, so the limit does not exist and $f'(0)$ does not exist. Yet $|x|$ is continuous at $0$.]
]

#example("6.2", [A vertical tangent])[
  Show that $f(x) = root(3, x)$ is not differentiable at $x = 0$.

  #sol[ $display((root(3, h) - 0)/h = 1/root(3, h^2))$. As $h -> 0$ from either side, $root(3, h^2)$ is a tiny positive number, so the quotient grows without bound: the limit is $oo$. The tangent line at the origin is the vertical line $x = 0$, and $f'(0)$ does not exist.]
]

#check("6.1")[
  Use the graph of $f$ below.
  #fig("g08_graphD", width: 54%)
  + At which values of $x$ in $(-4, 5)$ is $f$ not continuous?
  + At which values of $x$ in $(-4, 5)$ is $f$ not differentiable? Name the reason at each one.
  + Find $f'(-3)$, $f'(-1)$, and $f'(4.5)$.
]

== Piecewise functions

Where two pieces of a function meet at $x = a$, test differentiability in two steps.

#keybox(title: [Is a piecewise function differentiable at the break point $a$?])[
  + *Continuity:* do the pieces meet? Check that the left limit, the right limit, and $f(a)$ are all equal. If not, stop: $f$ is not differentiable at $a$.
  + *Matching slopes:* differentiate each piece and substitute $x = a$ into each derivative. If the two slopes are equal, $f$ is differentiable at $a$. If they differ, the graph has a corner.
]

#example("6.3", [Do the pieces join smoothly?])[
  Let $f(x) = cases(x^2 & "if" x <= 1, 2x - 1 & "if" x > 1)$. Is $f$ differentiable at $x = 1$?

  #sol[ *Continuity:* the left piece gives $1^2 = 1$ and the right piece gives $2(1) - 1 = 1$. They meet, and $f(1) = 1$.
  *Slopes:* the left piece has derivative $2x$, which is $2$ at $x = 1$. The right piece has slope $2$. The slopes match, so $f$ is differentiable at $x = 1$ and $f'(1) = 2$.]
]

#example("6.4", [Finding constants])[
  Find $a$ and $b$ so that $f(x) = cases(a x^2 + 1 & "if" x <= 1, b x - 2 & "if" x > 1)$ is differentiable at $x = 1$.

  #sol[ *Continuity:* $a + 1 = b - 2$.
  *Slopes:* the derivative of $a x^2 + 1$ is $2a x$ (as in Check 4.1, Problem 1), which is $2a$ at $x = 1$. The right piece has slope $b$. So $2a = b$.
  Substitute: #box[$a + 1 = 2a - 2$], so $a = 3$ and $b = 6$.]
]

#check("6.2")[
  Decide whether each function is continuous at $x = a$ and whether it is differentiable there.
  + $f(x) = cases(x^2 & "if" x <= 0, x & "if" x > 0)$, #h(4pt) $a = 0$
  + $f(x) = cases(2x + 1 & "if" x < 1, x^2 + 2 & "if" x >= 1)$, #h(4pt) $a = 1$
  + $f(x) = cases(x^2 & "if" x < 1, 2x & "if" x >= 1)$, #h(4pt) $a = 1$
]

#warnbox[
  - Thinking "continuous" means "differentiable". The function $|x|$ is continuous everywhere but has no derivative at $0$.
  - Checking only that the slopes match. If the pieces do not meet, the function is not differentiable, even if the slopes are equal.
  - Calling a vertical tangent a slope of "infinity". The derivative simply does not exist there.
]

#practice(6)[
  + True or false? Explain each answer. \
    (a) If $f$ is differentiable at $a$, then $f$ is continuous at $a$. \
    (b) If $f$ is continuous at $a$, then $f$ is differentiable at $a$. \
    (c) If $f$ is not continuous at $a$, then $f$ is not differentiable at $a$. \
    (d) If $f$ is not differentiable at $a$, then $f$ is not continuous at $a$.
  + For each function, decide whether it is continuous at $x = 0$ and whether it is differentiable at $x = 0$. \
    (a) $y = |x|$ #h(1.5em) (b) $y = x^(2/3)$ #h(1.5em) (c) $y = x|x|$ #h(1.5em) (d) $y = display((|x|)/x)$
  + Use the definition to show that $f(x) = |x - 3|$ is not differentiable at $x = 3$.
  + Let $f(x) = cases(x^2 + 1 & "if" x <= 2, 4x - 3 & "if" x > 2)$. Is $f$ differentiable at $x = 2$? If so, find $f'(2)$.
  + Let $f(x) = cases(3x & "if" x <= 1, x^2 + 2 & "if" x > 1)$. Is $f$ differentiable at $x = 1$? Explain.
  + Find $a$ and $b$ so that $f(x) = cases(x^2 & "if" x <= 3, a x + b & "if" x > 3)$ is differentiable at $x = 3$.
  + Let $f(x) = cases(k x^2 & "if" x <= 2, 3x + 1 & "if" x > 2)$. \
    (a) Find $k$ so that $f$ is continuous at $x = 2$. #h(1em) (b) With this $k$, is $f$ differentiable at $x = 2$?
  + Give a formula for a function that is continuous at $x = 1$ but not differentiable there.
]
