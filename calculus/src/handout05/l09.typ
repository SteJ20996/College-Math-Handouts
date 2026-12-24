#import "tpl.typ": *

#lesson(9, [Connecting $f$, $f'$, and $f''$], [Goal: answer questions about $f$ from the graph of $f'$ or $f''$, from tables, and from sets of graphs, and justify each answer with the right derivative.], newpage: false)

== Reading the graph of $f'$

On the AP exam you are often given the graph of the *derivative* $f'$, not of $f$. Do not read it as if it were $f$. Each feature of it tells you something about $f$.

#keybox(title: [What the graph of $f'$ says about $f$])[
  #align(center, table(columns: 2, align: left + horizon, inset: (x: 8pt, y: 4pt), stroke: 0.5pt + rgb("#9aa7b4"),
    [*On the graph of $y = f'(x)$*], [*What it says about $f$*],
    [above the $x$-axis ($f' > 0$)], [$f$ is increasing],
    [below the $x$-axis ($f' < 0$)], [$f$ is decreasing],
    [crosses the axis from above to below], [$f$ has a local maximum],
    [crosses the axis from below to above], [$f$ has a local minimum],
    [touches the axis without crossing], [no extremum of $f$],
    [rising ($f'$ increasing)], [$f$ is concave up],
    [falling ($f'$ decreasing)], [$f$ is concave down],
    [has a peak or a valley], [$f$ has an inflection point]))
]

Rows 1 to 5 read the *sign* of $f'$. Rows 6 to 8 read its *direction*, which is the sign of $f''$.

#grid(columns: (1fr, 46%), column-gutter: 16pt, align: horizon, [
#example("9.1", [Increasing and extrema])[
  #set par(justify: false)
  The graph of $f'$ is shown at the right for $-3 <= x <= 4$. (a) Where is $f$ increasing? (b) Find the $x$-values of the local extrema of $f$. Justify.

  #sol[ (a) $f' > 0$ on $(-2, 1)$ and $(1, 3)$, so $f$ is increasing on $(-2, 3)$. The single point $x = 1$ where $f' = 0$ does not stop it from increasing.
  \
  (b) *Local min at $x = -2$*, because $f'$ changes from negative to positive there. *Local max at $x = 3$*, because $f'$ changes from positive to negative there. At $x = 1$, $f' = 0$ but $f'$ does not change sign: no extremum.]
]
], fig("m09_fp1", width: 100%, caption: [The graph of $y = f'(x)$ for Examples 9.1 and 9.2.]))

#example("9.2", [Concavity and inflection points])[
  Use the same graph of $f'$. (a) Where is $f$ concave up? Concave down? (b) Find the $x$-values of the inflection points of $f$. Justify.

  #sol[ (a) The graph of $f'$ rises on $(-3, 0)$ and $(1, 2)$, so $f$ is *concave up* there. It falls on $(0, 1)$ and $(2, 4)$, so $f$ is *concave down* there.
  \
  (b) $f$ has inflection points at $x = 0$, $x = 1$, and $x = 2$, because $f'$ changes from increasing to decreasing, or from decreasing to increasing, at each of these. (Equivalently, $f''$ changes sign there.)
  \
  Notice that $x = 1$ is a zero of $f'$ *and* an inflection point of $f$. The graph of $f$ is flat there for an instant while it changes from concave down to concave up.]
]

#tipbox(title: "AP justification sentences")[
  Always name the derivative and what it does. Good sentences:
  - "$f$ has a relative maximum at $x = 3$ because $f'$ changes from positive to negative at $x = 3$."
  - "The graph of $f$ is concave down on $(0, 1)$ because $f'$ is decreasing there."
  - "The graph of $f$ has a point of inflection at $x = 2$ because $f'$ changes from increasing to decreasing there."
  Not enough: "because $f' = 0$", "because the graph turns", or "because it is a peak" (a peak of what?).
]

#grid(columns: (1fr, 46%), column-gutter: 16pt, align: horizon, [
#check("9.1")[
  #set par(justify: false)
  The graph of $f'$ is shown at the right for $-4 <= x <= 4$.
  + On which intervals is $f$ increasing?
  + Find the $x$-values of the local maximum and local minimum of $f$. Justify.
  + On which intervals is $f$ concave up? Concave down?
  + Find the $x$-values of the inflection points of $f$. Justify.
  + Is $f''(0)$ positive, negative, or zero? Explain.
]
], fig("m09_fp2", width: 100%, caption: [The graph of $y = f'(x)$ for Check 9.1.]))

== Reading the graph of $f''$

The graph of $f''$ tells you about *concavity* only. Where $f'' > 0$, $f$ is concave up; where $f'' < 0$, concave down; inflection points are where $f''$ *changes sign*. It does not tell you where $f$ is increasing. For that you need $f'$. But if you also know a point where $f' = 0$, you can use the Second Derivative Test (Lesson 7).

#example("9.3", [The graph of $f''$])[
  The graph of $f''$ is shown for $-2 <= x <= 5$. (a) Where is $f$ concave up? (b) Find the $x$-values of the inflection points of $f$. (c) Also $f'(0) = 0$. Does $f$ have a local max or a local min at $x = 0$?

  #grid(columns: (1fr, 41%), column-gutter: 14pt, align: top,
  [#sol[ (a) $f'' > 0$ on $(-2, -1)$, $(2, 4)$, and $(4, 5)$, so $f$ is concave up there. It is concave down on $(-1, 2)$.
  \
  (b) Inflection points at $x = -1$ and $x = 2$, because $f''$ changes sign there. *Not* at $x = 4$: $f''(4) = 0$, but $f''$ is positive on both sides.
  \
  (c) $f'(0) = 0$ and $f''(0) < 0$ (the graph is below the axis at $x = 0$). By the Second Derivative Test, $f$ has a *local maximum* at $x = 0$.]],
  [#fig("m09_fpp", width: 100%, caption: [The graph of $y = f''(x)$.])])
]

#check("9.2")[
  + $f''(x) = x^2(x - 3)$. Where is $f$ concave up, and where are its inflection points?
  + $f''(x) = (x - 2)e^x$. Find the inflection point of $f$.
  + $f'(5) = 0$ and $f''(x) = x^2 - 9$. Does $f$ have a local max or a local min at $x = 5$? Justify.
  + Use the graph of $f''$ in Example 9.3. Suppose instead that $f'(4) = 0$. The Second Derivative Test fails at $x = 4$. Explain why $f$ still has a local minimum there.
]

== Tables of $f$, $f'$, and $f''$

AP free-response questions often give a table. A value at a point is a number; an entry under an interval such as "$0 < x < 1$" gives only a *sign*: $+$ means positive and $-$ means negative. Read each row with the same rules as a sign chart.

#example("9.4", [An AP-style table])[
  The function $f$ is twice differentiable on $[0, 4]$, with $f(0) = 1$ and $f(4) = 5$. Values and signs are given below.
  #vtable(
    ([$x$], [$0 < x < 1$], [$1$], [$1 < x < 2$], [$2$], [$2 < x < 3$], [$3$], [$3 < x < 4$]),
    ([$f(x)$], [$+$], [$5$], [$+$], [$3$], [$+$], [$1$], [$+$]),
    ([$f'(x)$], [$+$], [$0$], [$-$], [$-3$], [$-$], [$0$], [$+$]),
    ([$f''(x)$], [$-$], [$-6$], [$-$], [$0$], [$+$], [$6$], [$+$]))
  (a) Find the $x$-values of the relative extrema of $f$ in $(0, 4)$. Justify. (b) Find the $x$-values of the inflection points. Justify. (c) Is the tangent line at $x = 2.5$ above or below the graph near $x = 2.5$?

  #sol[ (a) Relative max at $x = 1$, because $f'$ changes from positive to negative there. Relative min at $x = 3$, because $f'$ changes from negative to positive there. (The Second Derivative Test agrees: $f''(1) = -6 < 0$ and $f''(3) = 6 > 0$.)
  \
  (b) Inflection point at $x = 2$, because $f''$ changes from negative to positive there.
  \
  (c) $f'' > 0$ on $(2, 3)$, so the graph is concave up there and lies *above* its tangent line. The tangent line is below the graph.]
]

#check("9.3")[
  The function $g$ is twice differentiable. Use the table.
  #vtable(
    ([$x$], [$-1 < x < 0$], [$0$], [$0 < x < 2$], [$2$], [$2 < x < 3$], [$3$], [$3 < x < 4$]),
    ([$g'(x)$], [$-$], [$0$], [$-$], [$-4$], [$-$], [$0$], [$+$]),
    ([$g''(x)$], [$+$], [$0$], [$-$], [$0$], [$+$], [$9$], [$+$]))
  + On which intervals in $(-1, 4)$ is $g$ increasing? Decreasing?
  + Does $g$ have a local max, a local min, or neither at $x = 0$? At $x = 3$? Justify.
  + Find the $x$-values of the inflection points of $g$. Justify.
  + Is $g'$ increasing or decreasing at $x = 1$? Explain.
]

== Matching $f$, $f'$, and $f''$

Sometimes three graphs are given, and you must decide which is $f$, which is $f'$, and which is $f''$. Use this test on pairs of graphs:

#keybox(title: "Is graph Q the derivative of graph P?")[
  - Every peak and valley of P must line up with a zero of Q.
  - Where P rises, Q must be above the axis; where P falls, Q must be below it.
  Start with the graph whose turning points match zeros of another graph. The derivative is always "one step later" in the chain $f -> f' -> f''$.
]

#example("9.5", [Three graphs])[
  The graphs A, B, and C are the graphs of $f$, $f'$, and $f''$ in some order. Which is which?

  #fig("m09_match", width: 62%, caption: [Graphs A, B, and C for Example 9.5.])

  #sol[ C has a peak at $x = -1$ and a valley at $x = 1$. A crosses the axis exactly there, is above the axis where C rises, and is below where C falls. So *A is the derivative of C*.
  \
  A has a valley at $x = 0$. B crosses the axis there, is below where A falls, and is above where A rises. So *B is the derivative of A*. Answer: C is $f$, A is $f'$, and B is $f''$.]
]

#check("9.4")[
  The graphs I, II, and III are the graphs of $f$, $f'$, and $f''$ in some order.
  #grid(columns: (64%, 1fr), column-gutter: 14pt, align: horizon,
    fig("m09_matchc", width: 100%, caption: [Graphs I, II, and III.]), [
    #set par(justify: false)
    + Which graph is $f$?
    + Which graph is $f'$?
    + Which graph is $f''$?
    + Give one reason why Graph II cannot be $f$.
  ])
]

#warnbox[
  - *Reading $f'$ as $f$.* A peak on the graph of $f'$ is not a maximum of $f$. It is an inflection point of $f$.
  - *"$f'$ is decreasing, so $f$ is decreasing."* No. $f$ is decreasing when $f'$ is *negative*. When $f'$ is decreasing, $f$ is *concave down*.
  - *Extremum where $f'$ only touches zero.* In Example 9.1, $f'(1) = 0$ but $f$ keeps increasing.
  - *Inflection point where $f''$ only touches zero.* In Example 9.3, $f''(4) = 0$ but there is no inflection point at $x = 4$.
  - *Weak justifications.* Name the derivative and its sign change: "because $f'$ changes from negative to positive at $x = -2$."
]

#practice(9)[
  #grid(columns: (1fr, 50%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  The graph of $f'$ is shown at the right for $-4 <= x <= 5$. Use it for Problems 1 to 5.
  + On which intervals is $f$ increasing? Decreasing?
  + Find the $x$-values of all relative extrema of $f$. Justify.
  + On which intervals is $f$ concave up? Concave down?
  + Find the $x$-values of all inflection points of $f$. Justify.
  + Is $f''(1)$ positive, negative, or zero? Explain.
  ], fig("m09_pfp", width: 100%, caption: [The graph of $y = f'(x)$ for Problems 1 to 5.]))
  #set enum(start: 6)
  + The derivative of $f$ is $f'(x) = (x - 1)(x - 4)^2$. Find where $f$ is increasing and decreasing, its relative extrema, its concavity, and its inflection points.
  + The second derivative of $g$ is $g''(x) = (x + 3)(x - 1)^2$. Find the $x$-values of the inflection points of $g$. Explain why $x = 1$ is not one.
  + The derivative of $f$ is $f'(x) = x^2 e^(-x)$. (a) Where is $f$ increasing? Does $f$ have any relative extrema? (b) Find the $x$-values of the inflection points of $f$.
  + #grid(columns: (1fr, auto), column-gutter: 14pt, align: horizon, [
    #set par(justify: false)
    The function $h$ is twice differentiable. Use the table. (a) At which $x$-values in the table does $h$ have a local max or min? Justify. (b) Does $h$ have an inflection point at $x = 2$? (c) Explain why there must be a value $c$ in $(0, 1)$ with $h''(c) = -3$.
    ], vtable(([$x$], [$0$], [$1$], [$2$], [$3$], [$4$]), ([$h'(x)$], [$3$], [$0$], [$-2$], [$0$], [$4$]), ([$h''(x)$], [$-4$], [$-3$], [$0$], [$5$], [$2$])))
  + The graphs P, Q, and R are the graphs of $f$, $f'$, and $f''$ in some order. Which is which? Explain.
    #fig("m09_pmatch", width: 70%, caption: [Graphs P, Q, and R on $[0, 2pi]$.])
  + Use the graph of $f''$ in Example 9.3. Suppose instead that $f'(-1) = 0$. Does $f$ have a local max, a local min, or neither at $x = -1$? Explain.
  + True or false? Give a reason or an example. (a) If $f''(c) = 0$, then $f$ has an inflection point at $x = c$. (b) If $f$ is differentiable and has a local max at $x = c$, then $f'(c) = 0$. (c) If $f'$ is decreasing on an interval, then $f$ is decreasing on that interval.
  + *AP style.* The function $f$ is twice differentiable with $f(1) = 4$, $f'(1) = -2$, $f'(2) = 1$, and $f''(x) > 0$ for $0 < x < 3$. (a) Use the tangent line at $x = 1$ to estimate $f(1.2)$. Is the estimate too big or too small? Explain. (b) Explain why there is a value $c$ in $(1, 2)$ with $f'(c) = 0$. (c) Does $f$ have a local max or a local min at that $c$? Justify.
]
