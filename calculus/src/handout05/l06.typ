#import "tpl.typ": *

#lesson(6, [Concavity and Points of Inflection], [Goal: use the second derivative to tell which way a graph bends, and find the points where the bending changes.], newpage: false)

== Concave up and concave down

Two graphs can both be increasing and still look very different. One can rise faster and faster; the other can rise more and more slowly. The word for this bending is *concavity*.

#fig("m06_concavity", width: 72%, caption: [Left: the tangent slopes $-1.6$, $0$, $1.6$ increase. Right: the slopes $1.6$, $0$, $-1.6$ decrease.])

#defbox(title: "Concavity")[
  Let $f$ be differentiable on an open interval $I$.
  - $f$ is *concave up* on $I$ if $f'$ is *increasing* on $I$. The graph bends upward like a cup, and it lies *above* its tangent lines.
  - $f$ is *concave down* on $I$ if $f'$ is *decreasing* on $I$. The graph bends downward like a cap, and it lies *below* its tangent lines.
]

#example("6.1", [Concavity from the slopes])[
  (a) The slopes of a curve at $x = 1, 2, 3, 4$ are $5, 3, 2, 1.5$. Is the curve concave up or concave down there? \
  (b) Is $f(x) = sqrt(x)$ concave up or concave down for $x > 0$?

  #sol[ (a) The slopes decrease, so $f'$ is decreasing: concave down. (The curve still rises, since the slopes are positive. It just rises more slowly.)
  \
  (b) $f'(x) = display(1/(2 sqrt(x)))$. As $x$ grows, $sqrt(x)$ grows, so $f'(x)$ gets smaller. $f'$ is decreasing, so $f$ is concave down for $x > 0$.]
]

#block(breakable: false)[Concavity is not the same as increasing or decreasing. The sign of $f'$ tells whether $f$ goes up or down. Whether $f'$ itself goes up or down tells the concavity. All four mixes are possible:

#vtable(([], [concave up], [concave down]), ([$f$ increasing], [rises faster and faster], [rises more and more slowly]), ([$f$ decreasing], [falls more and more slowly], [falls faster and faster]))]

#check("6.1")[
  + The slopes of a curve at $x = 1, 2, 3, 4$ are $-3, -1, 2, 6$. Is it concave up or concave down there?
  + $f'(x) = 4 - 2x$. Is $f$ concave up or concave down? Explain.
  + Describe the shape of a graph that is decreasing and concave up. Name a function with this shape for $x > 0$.
  + Is $f(x) = e^x$ concave up or concave down? Explain using $f'$.
]

== Using the second derivative

$f'$ is increasing where its own derivative, $f''$, is positive (Lesson 3, applied to $f'$). This gives a simple test.

#keybox(title: "Concavity test")[
  - If $f''(x) > 0$ for all $x$ in an interval, then $f$ is *concave up* there.
  - If $f''(x) < 0$ for all $x$ in an interval, then $f$ is *concave down* there.
  To find the intervals, make a *sign chart of $f''$*. The cut points are where $f''(x) = 0$ or $f''(x)$ does not exist.
]

#example("6.2", [Sign charts of $f''$])[
  Find where each function is concave up and where it is concave down.
  \
  (a) $f(x) = x^3 - 6x^2 + 5$ #h(2em) (b) $g(x) = x^4 - 6x^2$

  #sol[ (a) $f'(x) = 3x^2 - 12x$ and $f''(x) = 6x - 12 = 6(x - 2)$. $f'' < 0$ for $x < 2$ and $f'' > 0$ for $x > 2$. Concave down on $(-oo, 2)$; concave up on $(2, oo)$.
  \
  (b) $g'(x) = 4x^3 - 12x$ and $g''(x) = 12x^2 - 12 = 12(x - 1)(x + 1)$.
  #vtable(([Interval], [$x < -1$], [$-1 < x < 1$], [$x > 1$]), ([Sign of $g''(x)$], [$+$], [$-$], [$+$]), ([$g$], [concave up], [concave down], [concave up]))
  Concave up on $(-oo, -1)$ and $(1, oo)$; concave down on $(-1, 1)$.]
]

#check("6.2")[
  + Where is $f(x) = x^3 + 3x^2 - 1$ concave up? Concave down?
  + Where is $f(x) = x^4 - 12x^2$ concave up? Concave down?
  + Where is $f(x) = x e^x$ concave up? Concave down?
  + Where is $f(x) = display(1/x)$ concave up? Concave down?
]

== Points of inflection

#grid(columns: (1fr, 40%), column-gutter: 16pt, align: horizon, [
#defbox(title: "Point of inflection")[
  A *point of inflection* is a point $(c, f(c))$ on the graph where $f$ is continuous and the *concavity changes*, from up to down or from down to up.
]
At a point of inflection the graph crosses its tangent line, as the dashed line in the figure shows.
], fig("m06_inflection", width: 100%, caption: [$f(x) = x^3 - 6x^2 + 5$ changes from concave down to concave up at $(2, -11)$.]))

So inflection points can only happen where $f''(x) = 0$ or $f''(x)$ does not exist. But that is not enough: *$f''$ must change sign*, and $f$ must be defined there.

#keybox(title: "Finding points of inflection")[
  + Find $f''(x)$. List the $x$-values where $f''(x) = 0$ or $f''(x)$ does not exist (and $f$ is defined).
  + Make a sign chart of $f''$.
  + An inflection point is where $f''$ *changes sign*. Find the $y$-value with $f$, not with $f''$.
  AP justification: "The graph of $f$ has a point of inflection at $x = 2$ because $f''$ changes sign at $x = 2$."
]

#example("6.3", [Finding inflection points])[
  Find the points of inflection of $f(x) = x^3 - 6x^2 + 5$ and of $g(x) = x^4 - 6x^2$ (from Example 6.2).

  #sol[ For $f$: $f''$ changes from negative to positive at $x = 2$. Since $f(2) = 8 - 24 + 5 = -11$, the point of inflection is $(2, -11)$.
  \
  For $g$: $g''$ changes sign at $x = -1$ and at $x = 1$. Since $g(plus.minus 1) = 1 - 6 = -5$, the inflection points are $(-1, -5)$ and $(1, -5)$.]
]

#example("6.4", [Two special cases])[
  (a) Show that $f(x) = x^4$ has $f''(0) = 0$ but no point of inflection. \
  (b) Show that $g(x) = x^(1/3)$ has a point of inflection at $(0, 0)$ even though $g''(0)$ does not exist.

  #sol[ (a) $f''(x) = 12x^2$, so $f''(0) = 0$. But $12x^2 > 0$ on both sides of $0$: $f$ is concave up on both sides. No sign change, so no inflection point. The graph of $x^4$ is a flat-bottomed cup.
  \
  (b) $g'(x) = display(1/3) x^(-2/3)$ and $g''(x) = display(-2/9) x^(-5/3) = display(-2/(9 x^(5/3)))$. $g''(0)$ does not exist, but $g(0) = 0$ is defined. For $x < 0$ the bottom $9 x^(5/3)$ is negative, so $g'' > 0$: concave up. For $x > 0$, $g'' < 0$: concave down. The concavity changes, so $(0, 0)$ is a point of inflection. (The graph has a vertical tangent there.)]
]

#example("6.5", [A trigonometric function])[
  Find the points of inflection of $f(x) = sin x + cos x$ for $0 < x < 2pi$.

  #sol[ $f'(x) = cos x - sin x$ and $f''(x) = -sin x - cos x$. Then $f'' = 0$ when $sin x = -cos x$, that is, $tan x = -1$: $x = display((3pi)/4)$ or $x = display((7pi)/4)$. Test points: $f''(display(pi/2)) = -1$, $f''(pi) = 1$, $f''(display((15pi)/8)) approx -0.54$.
  #vtable(([Interval], [$(0, display((3pi)/4))$], [$(display((3pi)/4), display((7pi)/4))$], [$(display((7pi)/4), 2pi)$]), ([Sign of $f''(x)$], [$-$], [$+$], [$-$]))
  Both are sign changes. Since $f(display((3pi)/4)) = display(sqrt(2)/2 - sqrt(2)/2) = 0$ and $f(display((7pi)/4)) = 0$, the inflection points are $(display((3pi)/4), 0)$ and $(display((7pi)/4), 0)$.]
]

#check("6.3")[
  + Find the point of inflection of $f(x) = x^3 - 3x^2 + 4$.
  + Find the points of inflection of $f(x) = x^4 - 4x^3$.
  + Does $f(x) = (x - 1)^4 + 2$ have a point of inflection? Explain.
  + Find the point of inflection of $f(x) = x^(5/3)$.
  + Find the point of inflection of $f(x) = x + 2 sin x$ for $0 < x < 2pi$. Where is $f$ concave up?
]

== Concavity from the graph of $f'$

When you are given the graph of $f'$, you do not need $f''$ as a formula. $f''$ is the slope of the graph of $f'$.
- Where the graph of $f'$ is *rising*, $f'' > 0$ and $f$ is *concave up*.
- Where the graph of $f'$ is *falling*, $f'' < 0$ and $f$ is *concave down*.
- Where the graph of $f'$ has a *peak or a valley* (a local max or min of $f'$), $f$ has a *point of inflection*.

Here the sign of $f'$ (above or below the axis) does not matter. Only the direction of the graph of $f'$ does.

#grid(columns: (1fr, 42%), column-gutter: 16pt, align: horizon, [
#example("6.6", [Reading concavity from $f'$])[
  The figure shows the graph of $f'$ for $-2.6 < x < 3.8$. It has a peak at $x = -1$ and a valley at $x = 2$. Find where $f$ is concave up and where it is concave down, and find the $x$-coordinates of the inflection points of $f$. Justify.

  #sol[ The graph of $f'$ rises on $(-2.6, -1)$, falls on $(-1, 2)$, and rises on $(2, 3.8)$. So $f$ is concave up on $(-2.6, -1)$ and $(2, 3.8)$, and concave down on $(-1, 2)$.
  \
  The graph of $f$ has a point of inflection at $x = -1$ because $f'$ changes from increasing to decreasing there. It has one at $x = 2$ because $f'$ changes from decreasing to increasing there.]
]
], fig("m06_fprime", width: 100%, caption: [The graph of $f'$ for Example 6.6.]))

#check("6.4")[
  + $f''(x) = (x - 3)(x + 2)^2$. Where is $f$ concave up and concave down? At which $x$ does the graph of $f$ have a point of inflection?
  + The graph of $f'$ is a straight line with slope $-2$. What can you say about the concavity of $f$?
  + Use the graph in Example 6.6. Is $f$ concave up or concave down at $x = 0$? At $x = 3$?
  + $f''$ is continuous for all $x$, its only zero is at $x = 2$, $f''(0) = -3$, and $f''(5) = 1$. Where is $f$ concave up, and where does the graph of $f$ have an inflection point?
]

#warnbox[
  - *"$f''(c) = 0$, so there is an inflection point."* Not always. For $f(x) = x^4$, $f''(0) = 0$ but $f'' > 0$ on both sides. Check for a sign change.
  - *Missing points where $f''$ does not exist.* $x^(1/3)$ has an inflection point at $x = 0$, where $f''$ is undefined.
  - *A change of concavity where $f$ is not defined.* $f(x) = display(1/x)$ changes from concave down to concave up at $x = 0$, but there is no point there, so there is no inflection point.
  - *Using the sign of $f'$ for concavity.* Concavity comes from whether $f'$ is *increasing or decreasing*, not from whether $f'$ is positive or negative.
  - *Giving the wrong $y$-value.* The inflection point is $(c, f(c))$. Do not plug $c$ into $f''$ or $f'$ to get the $y$-value.
]

#practice(6)[
  + Where is $f(x) = x^2 - 5x$ concave up? Does it have a point of inflection?
  + Find the intervals of concavity and the inflection point of $f(x) = x^3 - 9x^2 + 2$.
  + Find the intervals of concavity and the inflection point of $f(x) = -x^3 + 3x^2 + 1$.
  + Find the intervals of concavity and the inflection points of $f(x) = x^4 + 2x^3 - 12x^2$.
  + Show that $f(x) = x^4 - 4x^3 + 6x^2$ has $f''(1) = 0$ but no point of inflection.
  + Find the intervals of concavity and the inflection points of $f(x) = 3x^5 - 5x^4$.
  + Find the intervals of concavity and the inflection point of $f(x) = x e^(-x)$.
  + Find the intervals of concavity and the inflection points of $f(x) = ln(x^2 + 1)$.
  + Find the intervals of concavity and the inflection points of $f(x) = 2 cos x + x$ for $0 < x < 2pi$.
  + Where is $f(x) = x^(2/3)$ concave up or concave down? Does it have a point of inflection?
  + Find the intervals of concavity and the inflection point of $f(x) = root(3, x - 2)$.
  + Find the intervals of concavity and the inflection points of $f(x) = display(x/(x^2 + 3))$.
  + *AP style.* The derivative of $g$ is $g'(x) = x^2 e^(-x)$. Find the $x$-coordinates of the points of inflection of the graph of $g$, and the intervals where $g$ is concave up. Justify.
  + *AP style.* The function $f$ is twice differentiable, and $f''$ is continuous on $[-3, 5]$. The only zeros of $f''$ are the ones in the table.
    #vtable(([$x$], [$-3$], [$-1$], [$0$], [$2$], [$3$], [$4$], [$5$]), ([$f''(x)$], [$4$], [$0$], [$-2$], [$0$], [$-1$], [$0$], [$3$]))
    On $(-3, 5)$, find where the graph of $f$ is concave up and where it has points of inflection. Justify.
]
