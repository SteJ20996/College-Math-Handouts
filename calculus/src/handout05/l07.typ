#import "tpl.typ": *

#lesson(7, [The Second Derivative Test], [Goal: use the sign of $f''$ at a critical point to decide whether $f$ has a local maximum or a local minimum there, and know what to do when the test gives no answer.])

== Concavity at a critical point

In Lesson 4 you classified a critical point with the First Derivative Test: you checked the sign of $f'$ on both sides. There is a second way that uses only one number, the value of $f''$ at the point.

Suppose $f'(c) = 0$. Then the tangent line at $c$ is horizontal. Now look at the concavity (Lesson 6):

#grid(columns: (1fr, 46%), column-gutter: 14pt, align: horizon, [
- If $f''(c) > 0$, the graph is *concave up* near $c$. It bends up like a cup, so it sits above the flat tangent line. The point at $c$ is the bottom of the cup: a *local minimum*.
- If $f''(c) < 0$, the graph is *concave down* near $c$. It bends down like a cap, so it sits below the flat tangent line. The point at $c$ is the top of the cap: a *local maximum*.
], fig("m07_cupcap", width: 100%, caption: [A flat tangent (dashed) with a cup gives a minimum; with a cap, a maximum.]))

#defbox(title: "The Second Derivative Test")[
  Suppose $f'(c) = 0$ and $f''$ exists on an open interval that contains $c$.
  - If $f''(c) > 0$, then $f$ has a *local minimum* at $x = c$.
  - If $f''(c) < 0$, then $f$ has a *local maximum* at $x = c$.
  - If $f''(c) = 0$, the test gives *no conclusion*. Use the First Derivative Test instead.
]

To remember the signs: $f'' > 0$ is a cup, and water in a cup sits at the bottom, the minimum.

#example("7.1", [A cubic])[
  Use the Second Derivative Test to find the local extrema of $f(x) = x^3 - 3x^2 - 9x + 5$.

  #sol[ $f'(x) = 3x^2 - 6x - 9 = 3(x - 3)(x + 1)$ is zero at $x = -1$ and $x = 3$, and $f''(x) = 6x - 6$.
  \
  At $x = -1$: $f''(-1) = -12 < 0$, so $f$ has a local maximum, $f(-1) = 10$.
  \
  At $x = 3$: $f''(3) = 12 > 0$, so $f$ has a local minimum, $f(3) = -22$.
  \
  *Justification.* "$f$ has a local maximum at $x = -1$ because $f'(-1) = 0$ and $f''(-1) < 0$. $f$ has a local minimum at $x = 3$ because $f'(3) = 0$ and $f''(3) > 0$."]
]

#example("7.2", [A trigonometric function])[
  Find and classify the critical points of $f(x) = x - 2 sin x$ on the open interval $(0, 2pi)$.

  #sol[ $f'(x) = 1 - 2 cos x = 0$ gives $cos x = display(1/2)$, so $x = display(pi/3)$ or $x = display((5pi)/3)$.
  \
  $f''(x) = 2 sin x$.
  \
  At $x = display(pi/3)$: $f''(display(pi/3)) = 2 dot display(sqrt(3)/2) = sqrt(3) > 0$, so $f$ has a local minimum at $x = display(pi/3)$.
  \
  At $x = display((5pi)/3)$: $f''(display((5pi)/3)) = -sqrt(3) < 0$, so $f$ has a local maximum at $x = display((5pi)/3)$.
  \
  You only need the *sign* of $f''$ at each point, not a whole sign chart.]
]

#check("7.1")[
  + Use the Second Derivative Test to classify the critical point of $f(x) = x^2 - 6x + 1$.
  + Find and classify the critical points of $f(x) = 2x^3 + 3x^2 - 12x$.
  + Find and classify the critical points of $f(x) = x + display(4/x)$.
  + Find and classify the critical points of $f(x) = sin x + cos x$ on $(0, 2pi)$.
]

== When the test fails

The functions $y = x^3$, $y = x^4$, and $y = -x^4$ all have $f'(0) = 0$ and $f''(0) = 0$. Yet they behave in three different ways at $x = 0$:

#fig("m07_fail", width: 74%, caption: [Three functions with $f'(0) = 0$ and $f''(0) = 0$. Each one does something different at $x = 0$.])

So $f''(c) = 0$ tells you *nothing* about a critical point. It does not mean "neither", and it does not mean "inflection point". When the test fails, go back to the First Derivative Test and check the sign of $f'$ on each side.

The test also needs $f'(c) = 0$. At a critical point where $f'(c)$ does *not exist*, such as the corner of $y = |x|$ or the cusp of $y = x^(2/3)$, there is no $f''(c)$ either. Use the First Derivative Test there too.

#keybox(title: "Which test to use")[
  - $f'(c) = 0$ and $f''(c) != 0$: the Second Derivative Test is quick.
  - $f'(c) = 0$ and $f''(c) = 0$: the Second Derivative Test fails. Use the First Derivative Test.
  - $f'(c)$ does not exist: use the First Derivative Test.
]

#example("7.3", [The test fails at one point])[
  Find and classify the critical points of $f(x) = x^4 - 4x^3$.

  #sol[ $f'(x) = 4x^2(x - 3)$, so the critical points are $x = 0$ and $x = 3$. Also $f''(x) = 12x^2 - 24x$.
  \
  At $x = 3$: $f''(3) = 36 > 0$, so $f$ has a local minimum, $f(3) = -27$.
  \
  At $x = 0$: $f''(0) = 0$, so the test fails. Use the sign of $f'(x) = 4x^2(x - 3)$. The factor $4x^2$ is positive on both sides of $0$, and $x - 3 < 0$ near $0$. So $f' < 0$ on both sides.
  #vtable(([Interval], [$x < 0$], [$0 < x < 3$], [$x > 3$]), ([Sign of $f'(x)$], [$-$], [$-$], [$+$]))
  $f'$ does not change sign at $x = 0$, so $f$ has *neither* a maximum nor a minimum there. (The graph has a flat spot at $x = 0$ and keeps falling.)]
]

#check("7.2")[
  + For $f(x) = x^5$, what does the Second Derivative Test say at $x = 0$? Then classify $x = 0$.
  + Classify the critical point of $f(x) = (x - 2)^4 + 1$.
  + Find and classify the critical points of $f(x) = x^4 + 4x^3$.
  + Find and classify the critical points of $f(x) = 3x^5 - 5x^3$.
  + Why does the Second Derivative Test not apply to $f(x) = x^(2/3)$ at $x = 0$? Classify $x = 0$.
]

== One critical point gives an absolute extremum

A local minimum is only the lowest point *nearby*. An open interval such as $(0, oo)$ has no endpoints for the Candidates Test of Lesson 5. To find the lowest point on the whole interval, use this rule.

#keybox(title: "The one-critical-point rule")[
  Suppose $f$ is continuous on an interval and has *only one* critical point $c$ in that interval.
  - If $f$ has a local minimum at $c$, then $f(c)$ is the *absolute minimum* of $f$ on the interval.
  - If $f$ has a local maximum at $c$, then $f(c)$ is the *absolute maximum* of $f$ on the interval.
]

Why? Say $f$ has a local minimum at $c$ and $f$ were lower at some other point $d$. Going from $c$ to $d$, the graph first rises, then must turn around to come back down. At the turn there would be a second critical point. But $c$ is the only one.

#example("7.4", [An absolute minimum on an open interval])[
  Find the absolute minimum value of $f(x) = x + display(9/x)$ on $(0, oo)$. Justify your answer.

  #sol[ $f'(x) = 1 - display(9/x^2) = 0$ gives $x = 3$, the only solution in $(0, oo)$.
  \
  $f''(x) = display(18/x^3)$, so $f''(3) > 0$: a local minimum.
  \
  *Justification.* "$x = 3$ is the only critical point of $f$ on $(0, oo)$, and $f$ has a local minimum there because $f'(3) = 0$ and $f''(3) > 0$. So $f(3) = 3 + 3 = 6$ is the absolute minimum of $f$ on $(0, oo)$."]
]

#check("7.3")[
  + Find the absolute minimum value of $f(x) = x^2 + display(16/x)$ on $(0, oo)$.
  + Find the absolute minimum value of $g(x) = x ln x$ on $(0, oo)$.
  + Find the absolute maximum value of $h(x) = 4x - e^(2x)$ on $(-oo, oo)$.
  + An average cost is $A(x) = 2x + display(50/x)$ dollars per item, for $x > 0$ hundred items. Find the smallest average cost. Justify.
]

== The test with a table

AP questions often give a table of values of $f'$ and $f''$ instead of a formula. The Second Derivative Test works the same way: at a point where $f' = 0$, read the sign of $f''$.

#example("7.5", [Reading a table])[
  #grid(columns: (1fr, auto), column-gutter: 14pt, align: horizon, [
  The function $f$ is twice differentiable for all $x$. The table gives some values of $f'$ and $f''$. At which of these $x$-values does $f$ have a local maximum or a local minimum? Justify.
  ], vtable(([$x$], [$-2$], [$0$], [$1$], [$3$]), ([$f'(x)$], [$0$], [$0$], [$2$], [$0$]), ([$f''(x)$], [$5$], [$0$], [$-1$], [$-4$])))

  #sol[ Look only where $f'(x) = 0$: at $x = -2$, $0$, and $3$.
  - $x = -2$: $f'(-2) = 0$ and $f''(-2) = 5 > 0$, so $f$ has a local minimum at $x = -2$.
  - $x = 3$: $f'(3) = 0$ and $f''(3) = -4 < 0$, so $f$ has a local maximum at $x = 3$.
  - $x = 0$: $f'(0) = 0$ but $f''(0) = 0$. The test gives no conclusion, and the table does not show the sign of $f'$ near $0$. We cannot tell.
  - $x = 1$: $f'(1) = 2 != 0$, so $x = 1$ is not a critical point. No extremum there.]
]

#check("7.4")[
  The function $f$ is twice differentiable for all $x$. Use the table for Problems 1 to 5.
  #vtable(([$x$], [$1$], [$2$], [$4$], [$5$]), ([$f'(x)$], [$0$], [$0$], [$-3$], [$0$]), ([$f''(x)$], [$-2$], [$0$], [$1$], [$3$]))
  + Does $f$ have a local maximum, a local minimum, or neither at $x = 1$? Justify.
  + Same question at $x = 5$.
  + What does the Second Derivative Test tell you at $x = 2$?
  + Can $f$ have a local extremum at $x = 4$? Explain.
  + Suppose you also learn that $f'(x) < 0$ for all $x$ in $(1, 5)$ except $x = 2$. Classify $x = 2$.
]

#warnbox[
  - *Using the test where $f' != 0$.* $f''(c) > 0$ alone only says the graph is concave up at $c$. It is a minimum only if also $f'(c) = 0$.
  - *Reading $f''(c) = 0$ as an answer.* It is not "neither" and not "inflection point". The test simply fails. Use the First Derivative Test.
  - *Mixing up the signs.* $f'' > 0$ means a cup, so a *minimum*. $f'' < 0$ means a cap, so a *maximum*.
  - *Forgetting corners and cusps.* If $f'(c)$ does not exist, $f''(c)$ does not either. Use the First Derivative Test.
  - *Calling a local extremum absolute with no reason.* Use the one-critical-point rule or the Candidates Test (Lesson 5), and say which one you used.
]

#practice(7)[
  + Use the Second Derivative Test to classify the critical point of $f(x) = x^2 - 8x + 3$, and give the extreme value.
  + Find and classify the critical points of $f(x) = -x^3 + 12x$. Give the values.
  + Find and classify the critical points of $f(x) = x^3 - 6x^2 + 9x + 1$. Give the values.
  + Find and classify the critical points of $f(x) = x^4 - 8x^2$.
  + Find and classify the critical point of $f(x) = x e^x$.
  + Find and classify the critical points of $f(x) = display(x/(x^2 + 1))$.
  + Find and classify the critical points of $f(x) = x^4 + x^3$. Where the test fails, use the First Derivative Test.
  + Find and classify the critical points of $f(x) = 6x^5 - 15x^4 + 10x^3$.
  + Find the absolute minimum value of $f(x) = x^2 - 2 ln x$ on $(0, oo)$. Justify.
  + A company's average cost is $A(x) = 0.04x + 9 + display(100/x)$ dollars per unit, where $x > 0$ is the number of units. How many units give the smallest average cost? What is that cost? Justify that it is the smallest.
  + The function $g$ is twice differentiable for all $x$. Use the table.
    #vtable(([$x$], [$-3$], [$-1$], [$1$], [$4$]), ([$g'(x)$], [$0$], [$4$], [$0$], [$0$]), ([$g''(x)$], [$2$], [$0$], [$-3$], [$0$]))
    At which of these $x$-values does $g$ have a local maximum or minimum? Justify. Where can you not tell?
  + Find and classify the critical points of $f(x) = 2 sin x + sin(2x)$ on $(0, 2pi)$.
  + *AP style.* The derivative of a function $f$ is $f'(x) = (x^2 - 3) e^x$. Use the Second Derivative Test to find the $x$-values of all local maxima and minima of $f$. Justify.
  + *AP style.* The derivative of a function $f$ is $f'(x) = (x - 1)^2 (x + 2)$. (a) Find the critical points of $f$. (b) Use the Second Derivative Test where it works. (c) Classify the remaining critical point.
]
