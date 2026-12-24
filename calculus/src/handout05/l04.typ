#import "tpl.typ": *

#lesson(4, [The First Derivative Test], [Goal: decide whether a critical point gives a local maximum, a local minimum, or neither, by looking at how the sign of $f'$ changes there.], newpage: false)

== Why a sign change matters

In Lesson 2 you found critical points: numbers $c$ in the domain of $f$ where $f'(c) = 0$ or $f'(c)$ does not exist. In Lesson 3 you used the sign of $f'$ to see where $f$ rises and where it falls. Now put the two ideas together.

#grid(columns: (1fr, 40%), column-gutter: 16pt, align: horizon, [
Walk along the graph from left to right. At a *local maximum* (also called a *relative maximum*) the graph stops going up and starts going down. So $f'$ is positive just before the point and negative just after it. At a *local minimum* (or *relative minimum*) the graph stops going down and starts going up, so $f'$ goes from negative to positive.

If $f'$ has the same sign on both sides of a critical point, the graph keeps going the same way. Then there is no maximum or minimum there.
], fig("m04_signs", width: 100%, caption: [The tangent slopes change from positive to negative at the local max and from negative to positive at the local min.]))

#defbox(title: "The First Derivative Test")[
  Let $c$ be a critical point of $f$, and let $f$ be continuous at $c$.
  - If $f'$ changes from *positive to negative* at $c$, then $f$ has a *local maximum* at $c$.
  - If $f'$ changes from *negative to positive* at $c$, then $f$ has a *local minimum* at $c$.
  - If $f'$ does *not change sign* at $c$, then $f$ has *no* local extremum at $c$.
]

The steps are always the same: (1) find $f'(x)$; (2) find the critical points; (3) make a sign chart of $f'$ with the critical points as cut points; (4) read off the sign changes; (5) if asked, find the values $f(c)$.

#keybox(title: "How to justify on the AP exam")[
  Name the derivative and the sign change in one sentence:
  - "$f$ has a relative maximum at $x = 2$ because $f'$ changes from positive to negative at $x = 2$."
  - "$f$ has a relative minimum at $x = 5$ because $f'$ changes from negative to positive at $x = 5$."
  - "$f$ has no relative extremum at $x = 0$ because $f'$ does not change sign at $x = 0$."
  "Local" and "relative" mean the same thing. A sentence such as "the graph goes up and then down" is not enough: you must talk about $f'$.
]

#example("4.1", [A cubic])[
  Find and classify the local extrema of $f(x) = x^3 - 3x^2 - 9x + 5$.

  #sol[ $f'(x) = 3x^2 - 6x - 9 = 3(x - 3)(x + 1)$. The critical points are $x = -1$ and $x = 3$. Test one number in each interval, for example $f'(-2) = 15$, $f'(0) = -9$, $f'(4) = 15$.
  #vtable(([Interval], [$x < -1$], [$-1 < x < 3$], [$x > 3$]), ([Sign of $f'(x)$], [$+$], [$-$], [$+$]), ([$f$], [increasing], [decreasing], [increasing]))
  At $x = -1$, $f'$ changes from positive to negative, so $f$ has a local maximum there. Its value is $f(-1) = -1 - 3 + 9 + 5 = 10$.
  \
  At $x = 3$, $f'$ changes from negative to positive, so $f$ has a local minimum there. Its value is $f(3) = 27 - 27 - 27 + 5 = -22$.]
]

#example("4.2", [A critical point that is not an extremum])[
  Find and classify the critical points of $f(x) = x^4 - 4x^3$.

  #sol[ $f'(x) = 4x^3 - 12x^2 = 4x^2 (x - 3)$. The critical points are $x = 0$ and $x = 3$. The factor $4x^2$ is never negative, so the sign of $f'$ is the sign of $x - 3$ (except at $x = 0$, where $f' = 0$).
  #vtable(([Interval], [$x < 0$], [$0 < x < 3$], [$x > 3$]), ([Sign of $f'(x)$], [$-$], [$-$], [$+$]))
  At $x = 0$, $f'$ is negative on both sides. No sign change, so there is *no* extremum at $x = 0$, even though $f'(0) = 0$.
  \
  At $x = 3$, $f'$ changes from negative to positive: local minimum, $f(3) = 81 - 108 = -27$.]
]

#check("4.1")[
  + Find and classify the local extrema of $f(x) = x^2 - 6x + 1$.
  + Find and classify the local extrema of $f(x) = 2x^3 + 3x^2 - 12x$. Give the values too.
  + Show that $f(x) = x^3 + 3x$ has no local extrema.
  + Find and classify the critical points of $f(x) = 3x^4 - 4x^3$. Justify each answer in a sentence.
]

== Reading a factored derivative

Often $f'$ is given already factored, or you can factor it. Then you can find its sign from the factors, without testing numbers.

#keybox(title: "Odd and even powers")[
  - A factor $(x - a)$ to an *odd* power, such as $(x - a)$ or $(x - a)^3$, *changes sign* at $x = a$.
  - A factor $(x - a)$ to an *even* power, such as $(x - a)^2$, is never negative. It does *not* change sign at $x = a$.
  - Factors that are always positive, such as $e^x$ or $x^2 + 1$, never change the sign of $f'$.
]

So a critical point from an even-power factor usually gives *neither* a max nor a min.

#example("4.3", [Derivatives in factored form])[
  Each function $f$ has the derivative shown. Find the $x$-values of all local extrema of $f$.
  \
  (a) $f'(x) = (x - 1)^2 (x + 3)$ #h(2em) (b) $f'(x) = (x + 2)(x - 1)^2 (x - 4)^3$

  #sol[ (a) Critical points: $x = -3$ and $x = 1$. For $x < -3$: $(+)(-)$ is negative. For $-3 < x < 1$ and for $x > 1$: $(+)(+)$ is positive.
  \
  Local minimum at $x = -3$ ($f'$ changes from negative to positive). No extremum at $x = 1$ ($f'$ is positive on both sides; the factor $(x - 1)^2$ has an even power).
  \
  (b) Critical points: $x = -2$, $1$, $4$.
  #vtable(([Interval], [$x < -2$], [$-2 < x < 1$], [$1 < x < 4$], [$x > 4$]), ([$x + 2$], [$-$], [$+$], [$+$], [$+$]), ([$(x - 1)^2$], [$+$], [$+$], [$+$], [$+$]), ([$(x - 4)^3$], [$-$], [$-$], [$-$], [$+$]), ([Sign of $f'(x)$], [$+$], [$-$], [$-$], [$+$]))
  Local maximum at $x = -2$; no extremum at $x = 1$; local minimum at $x = 4$.]
]

#check("4.2")[
  + $f'(x) = (x - 2)(x + 5)$. Find the $x$-values of the local extrema of $f$ and classify them.
  + $f'(x) = (x - 4)^2$. Does $f$ have any local extrema? Explain.
  + $f'(x) = x^3 (x - 6)$. Find and classify the critical points of $f$.
  + $f'(x) = -(x + 1)^2 (x - 3)$. Find and classify the critical points of $f$.
]

== Critical points where $f'$ does not exist

The test works the same way when $f'(c)$ does not exist, as long as $f$ itself is defined and continuous at $c$. Put such points on the sign chart too.

#example("4.4", [A function with a cusp])[
  Find and classify the local extrema of $f(x) = x^(5/3) - 5x^(2/3)$.

  #sol[ $f'(x) = display(5/3) x^(2/3) - display(10/3) x^(-1/3)$. Factor out $display(5/3) x^(-1/3)$:
  $ f'(x) = 5/3 x^(-1/3) (x - 2) = (5(x - 2))/(3 root(3, x)). $
  $f'(2) = 0$, and $f'(0)$ does not exist (the bottom is $0$), but $f(0) = 0$ is defined. So the critical points are $x = 0$ and $x = 2$. The cube root $root(3, x)$ has the same sign as $x$.
  #vtable(([Interval], [$x < 0$], [$0 < x < 2$], [$x > 2$]), ([Top $5(x - 2)$], [$-$], [$-$], [$+$]), ([Bottom $3 root(3, x)$], [$-$], [$+$], [$+$]), ([Sign of $f'(x)$], [$+$], [$-$], [$+$]))
  So $f$ has a local maximum at $x = 0$, with value $f(0) = 0$.
  \
  $f$ has a local minimum at $x = 2$, with value $f(2) = 2^(2/3)(2 - 5) = -3 root(3, 4) approx -4.76$.]
]

One more warning. If $f$ is *not defined* at $c$, then $c$ is not a critical point, and $f$ cannot have an extremum there, even if $f'$ changes sign. For example, $f(x) = display(1/x^2)$ has $f'(x) = display(-2/x^3)$, which changes from positive to negative at $x = 0$. But $f(0)$ does not exist, so there is no maximum at $x = 0$. The graph goes up toward a vertical asymptote instead.

#check("4.3")[
  + Find and classify the local extrema of $f(x) = x^(2/3)$.
  + Find and classify the local extrema of $f(x) = |x - 3| + 1$.
  + Find and classify the critical points of $f(x) = x^(4/3) - 4x^(1/3)$.
  + For $f(x) = display(1/x^2)$, the sign of $f'$ changes at $x = 0$. Does $f$ have a local maximum at $x = 0$? Explain.
]

== Reading the graph of $f'$

On the AP exam you are often given the graph of $f'$, not of $f$. Then:
- $f'$ is *positive* where its graph is *above* the $x$-axis, and *negative* where it is *below*.
- The critical points of $f$ are where the graph of $f'$ *meets* the $x$-axis (or where $f'$ is undefined).
- A local max of $f$ is where the graph of $f'$ *crosses* the axis going *down*. A local min of $f$ is where it crosses going *up*. Where the graph only *touches* the axis and turns back, there is no extremum.

The high and low points of the graph of $f'$ are *not* the extrema of $f$. Look at where the graph of $f'$ meets the $x$-axis.

#grid(columns: (1fr, 44%), column-gutter: 16pt, align: horizon, [
#example("4.5", [Reading the graph of $f'$])[
  The figure shows the graph of $f'$, the derivative of $f$, for $-1.25 < x < 3.25$. Find the $x$-values where $f$ has a local maximum or a local minimum. Justify your answers.

  #sol[ The graph of $f'$ meets the $x$-axis at $x = -1$, $1$, and $3$.
  \
  $f$ has a relative minimum at $x = -1$ because $f'$ changes from negative to positive there.
  \
  $f$ has a relative maximum at $x = 3$ because $f'$ changes from positive to negative there.
  \
  $f$ has no extremum at $x = 1$ because $f' > 0$ on both sides of $x = 1$.]
]
], fig("m04_fp1", width: 100%, caption: [The graph of $f'$ for Example 4.5.]))

#grid(columns: (1fr, 40%), column-gutter: 14pt, align: horizon, [
#check("4.4")[
  + Use the graph of $f'$ at the right, and look only at $0 < x < 7$. At which $x$ does $f$ have a local maximum? Justify.
  + At which $x$ does $f$ have a local minimum? Justify.
  + $f'(6) = 0$. Does $f$ have a local extremum at $x = 6$? Explain.
  + The graph of $f'$ has its lowest point at $x = 2.5$. Does $f$ have a local minimum at $x = 2.5$? Explain.
]
], fig("m04_fp2", width: 100%, caption: [The graph of $f'$, the derivative of $f$, for $0 <= x <= 7$.]))

#warnbox[
  - *"$f'(c) = 0$, so there is a max or a min."* Not always. For $f(x) = x^3$, $f'(0) = 0$ but $f' > 0$ on both sides, so there is no extremum. Always check for a sign change.
  - *Forgetting where $f'$ does not exist.* Points such as $x = 0$ for $x^(2/3)$ are critical points too. Put them on the sign chart.
  - *Using a point outside the domain.* If $f(c)$ is not defined, $c$ is not a critical point and cannot give an extremum.
  - *Using the peaks of the graph of $f'$.* When you read the graph of $f'$, the extrema of $f$ are where the graph of $f'$ crosses the $x$-axis, not at its high and low points.
  - *A weak justification.* Write the reason with $f'$: "because $f'$ changes from positive to negative at $x = 2$".
]

#practice(4)[
  + Find and classify the local extrema of $f(x) = x^2 + 4x - 1$.
  + Find and classify the local extrema of $f(x) = x^3 - 12x$. Give the values.
  + Find and classify the local extrema of $f(x) = x^3 - 6x^2 + 9x + 1$. Give the values.
  + $f'(x) = (x + 1)(x - 2)^2$. Find and classify the critical points of $f$.
  + $f'(x) = (x + 2)^3 (x - 1)^2 (x - 5)$. Find and classify the critical points of $f$.
  + Find and classify the local extrema of $f(x) = x^4 - 2x^2$. Give the values.
  + Find and classify the local extrema of $f(x) = x e^(-x)$.
  + Find and classify the local extrema of $f(x) = x - 2 sin x$ for $0 < x < 2pi$. Give exact values.
  + Find and classify the critical points of $f(x) = x - 3x^(1/3)$.
  + Find and classify the local extrema of $f(x) = display(x^2/(x - 1))$. Explain why the local maximum value is smaller than the local minimum value.
  + Show that $f(x) = ln(x^2 + 1) - x$ has a critical point but no local extrema.
  + *AP style.* A function $f$ has derivative $f'(x) = (x^2 - 4x) e^(-x)$. Find the $x$-coordinate of each relative extremum of $f$, and say whether it is a relative maximum or a relative minimum. Justify your answers.
  + *AP style.* The function $f$ is differentiable on $[-2, 4]$, and $f'$ is continuous. The only zeros of $f'$ are the ones in the table.
    #vtable(([$x$], [$-2$], [$-1$], [$0$], [$1$], [$2$], [$3$], [$4$]), ([$f'(x)$], [$5$], [$0$], [$-3$], [$0$], [$-1$], [$0$], [$2$]))
    Find all $x$ in $-2 < x < 4$ where $f$ has a relative maximum or minimum. Justify your answers.
]
