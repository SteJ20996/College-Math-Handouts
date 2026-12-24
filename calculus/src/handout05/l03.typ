#import "tpl.typ": *

#lesson(3, [Increasing and Decreasing Functions], [Goal: use the sign of $f'$ to find where $f$ is increasing or decreasing, from a formula, a table, or a graph of $f'$, and justify the answer.], newpage: false)

== The sign of the derivative

A function is *increasing* on an interval if its graph rises from left to right there: whenever $x_1 < x_2$ in the interval, $f(x_1) < f(x_2)$. It is *decreasing* if its graph falls: whenever $x_1 < x_2$, $f(x_1) > f(x_2)$.

The derivative is the slope of the tangent line. Positive slopes go uphill and negative slopes go downhill. That gives the main test of this lesson.

#keybox(title: "Increasing / decreasing test")[
  Let $f$ be differentiable on an open interval.
  - If $f'(x) > 0$ for every $x$ in the interval, then $f$ is *increasing* on the interval.
  - If $f'(x) < 0$ for every $x$ in the interval, then $f$ is *decreasing* on the interval.
  - If $f'(x) = 0$ for every $x$ in the interval, then $f$ is *constant* on the interval.
]

*Why it works.* This follows from the Mean Value Theorem (Lesson 1). Take $x_1 < x_2$ in the interval. The MVT gives a $c$ between them with $f(x_2) - f(x_1) = f'(c) (x_2 - x_1)$. If $f'(c) > 0$, the right side is positive, so $f(x_2) > f(x_1)$. The same argument with $f'(c) < 0$ shows that $f$ decreases.

#example("3.1", [A first example])[
  Where is $f(x) = x^2 - 6x$ increasing, and where is it decreasing?

  #sol[ $f'(x) = 2x - 6 = 2(x - 3)$. For $x < 3$, $f'(x) < 0$; for $x > 3$, $f'(x) > 0$. So $f$ is decreasing on $(-oo, 3)$ and increasing on $(3, oo)$. This matches the graph: a parabola opening up with its vertex at $x = 3$.]
]

A single point where $f' = 0$ does not stop a function from increasing. For $f(x) = x^3$, $f'(x) = 3x^2 > 0$ for every $x != 0$, and the graph rises through the origin. So $x^3$ is increasing on $(-oo, oo)$. Writing "increasing on $(-oo, 0)$ and $(0, oo)$" is also correct.

#check("3.1")[
  + Where is $f(x) = 5 - 2x$ increasing or decreasing?
  + Where is $f(x) = x^2 + 4x$ increasing or decreasing?
  + Show that $f(x) = e^x + x$ is increasing for all $x$.
  + Where is $f(x) = 1 - x^3$ increasing or decreasing?
]

== The sign chart method

For most functions $f'$ changes sign at a few points. A *sign chart* keeps track of the sign of $f'$ between those points.

#keybox(title: [Sign chart for $f'$])[
  + Find $f'(x)$ and factor it.
  + Find the critical points, and the numbers where $f$ is not defined. Mark them all on a number line.
  + These numbers split the line into intervals. In each interval $f'$ keeps one sign, so pick one *test value* and find the sign of $f'$ there.
  + $f' > 0$: $f$ is increasing. $f' < 0$: $f$ is decreasing.
]

#example("3.2", [A cubic])[
  Find the intervals on which $f(x) = x^3 - 3x^2 - 9x + 4$ is increasing or decreasing. Justify your answer.

  #sol[ $f'(x) = 3x^2 - 6x - 9 = 3(x + 1)(x - 3)$. The critical points are $x = -1$ and $x = 3$.
  #vtable(([Interval], [$x < -1$], [$-1 < x < 3$], [$x > 3$]), ([Test value], [$x = -2$], [$x = 0$], [$x = 4$]), ([$f'(x)$], [$15 > 0$], [$-9 < 0$], [$15 > 0$]), ([$f$], [increasing], [decreasing], [increasing]))
  $f$ is increasing on $(-oo, -1)$ and $(3, oo)$ because $f'(x) > 0$ there. $f$ is decreasing on $(-1, 3)$ because $f'(x) < 0$ there.]
]

#example("3.3", [A repeated factor])[
  Find the intervals on which $f(x) = x^4 - 4x^3$ is increasing or decreasing.

  #sol[ $f'(x) = 4x^3 - 12x^2 = 4x^2 (x - 3)$. The critical points are $x = 0$ and $x = 3$.
  #vtable(([Interval], [$x < 0$], [$0 < x < 3$], [$x > 3$]), ([Test value], [$x = -1$], [$x = 1$], [$x = 4$]), ([$f'(x)$], [$-16 < 0$], [$-8 < 0$], [$64 > 0$]), ([$f$], [decreasing], [decreasing], [increasing]))
  The factor $x^2$ is never negative, so $f'$ does *not* change sign at $x = 0$. $f$ is decreasing on $(-oo, 0)$ and $(0, 3)$, so on all of $(-oo, 3)$, because $f'(x) < 0$ there except at the single point $x = 0$. $f$ is increasing on $(3, oo)$ because $f'(x) > 0$ there.]
]

#tipbox(title: "How to write the answer")[
  - Always give the reason with the derivative: "$f$ is increasing on $(3, oo)$ because $f'(x) > 0$ there." The sentence "because the graph goes up" is not enough on the AP exam.
  - Put "and" between two intervals. In this handout the answers use open intervals. The AP exam also accepts closed endpoints, such as $[3, oo)$, when $f$ is defined there.
]

#check("3.2")[
  + Find where $f(x) = 2x^3 - 6x$ is increasing or decreasing.
  + Find where $f(x) = x^3 + 3x^2 - 24x$ is increasing or decreasing. Justify.
  + Find where $f(x) = x e^x$ is increasing or decreasing.
  + Find where $f(x) = x^(2/3)$ is increasing or decreasing.
]

#example("3.4", [A point outside the domain])[
  Find the intervals on which $h(x) = display(x^2/(x - 1))$ is increasing or decreasing.

  #sol[ From Example 2.5, $h'(x) = display((x(x - 2))/(x - 1)^2)$. The critical points are $0$ and $2$. Also mark $x = 1$, where $h$ is not defined.
  #vtable(([Interval], [$x < 0$], [$0 < x < 1$], [$1 < x < 2$], [$x > 2$]), ([Test value], [$-1$], [$display(1/2)$], [$display(3/2)$], [$3$]), ([$h'(x)$], [$display(3/4) > 0$], [$-3 < 0$], [$-3 < 0$], [$display(3/4) > 0$]), ([$h$], [increasing], [decreasing], [decreasing], [increasing]))
  $h$ is increasing on $(-oo, 0)$ and $(2, oo)$, and decreasing on $(0, 1)$ and $(1, 2)$. Do *not* join the last two into $(0, 2)$: $h$ is not defined at $1$, and in fact $h(display(1/2)) = display(-1/2)$ is less than $h(display(3/2)) = display(9/2)$.]
]

#check("3.3")[
  + Find where $f(x) = (x - 2)^2 (x + 1)$ is increasing or decreasing.
  + Find where $f(x) = x + display(4/x)$ is increasing or decreasing.
  + Find where $f(x) = sin x + cos x$ is increasing or decreasing on $(0, 2pi)$.
  + Find where $f(x) = display((ln x)/x)$ is increasing or decreasing.
]

== Reading the graph of $f'$

#grid(columns: (1fr, 42%), column-gutter: 16pt, align: horizon, [
On the AP exam you are often given the *graph of $f'$*, not the graph of $f$. Then the sign of $f'$ is easy to see:
- where the graph of $f'$ is *above* the $x$-axis, $f' > 0$ and $f$ is increasing;
- where it is *below* the $x$-axis, $f' < 0$ and $f$ is decreasing.

Whether the graph of $f'$ goes up or down does *not* tell you whether $f$ increases. Only its sign does.
], fig("m03_fprime", width: 100%, caption: [The graph of $f'$, the *derivative* of $f$, on $[-2.5, 4.5]$.]))

#example("3.5", [Using the graph of $f'$])[
  The graph of $f'$ is shown above. It meets the $x$-axis only at $x = -2$, $1$, and $4$. (a) On which intervals is $f$ increasing? Justify. (b) On which intervals is $f$ decreasing? (c) Which is larger, $f(-1)$ or $f(3)$? (d) The graph of $f'$ falls on $(-1, 1)$. Is $f$ decreasing there?

  #sol[ (a) The graph of $f'$ is above the axis on $(-2, 1)$ and $(1, 4)$. It only touches the axis at $x = 1$. So $f$ is increasing on $(-2, 4)$, because $f'(x) > 0$ there except at the single point $x = 1$.
  \
  (b) $f'(x) < 0$ on $(-2.5, -2)$ and $(4, 4.5)$, so $f$ is decreasing on those intervals.
  \
  (c) $f$ is increasing on $(-2, 4)$ and $-1 < 3$, so $f(-1) < f(3)$. $f(3)$ is larger.
  \
  (d) No. On $(-1, 1)$ the values of $f'$ get smaller, but they are still positive. So $f$ is still increasing there, just less steeply.]
]

*Tables.* The sign of $f'$ can also be given in a table. Read it the same way: "positive" on an interval means $f$ is increasing there, and "negative" means $f$ is decreasing.

#block(breakable: false)[In the table below, $f$ is increasing on $(-oo, -1)$. It is decreasing on $(-1, 4)$ and $(4, oo)$, so on all of $(-1, oo)$, because $f'(x) < 0$ there except at the single point $x = 4$.
#vtable(([$x$], [$x < -1$], [$-1$], [$-1 < x < 4$], [$4$], [$x > 4$]), ([$f'(x)$], [positive], [$0$], [negative], [$0$], [negative]))]

#check("3.4")[
  #grid(columns: (1fr, 40%), column-gutter: 14pt, align: horizon, [
  The graph of $g'$, the derivative of $g$, is shown on $[-4, 4]$. It is made of line segments and crosses the $x$-axis at $x = -3$, $x = 1$, and $x = display(7/2)$.
  + On which intervals is $g$ increasing? Justify.
  + On which intervals is $g$ decreasing?
  + The graph of $g'$ falls on $(-4, -1)$. Is $g$ decreasing on all of $(-4, -1)$? Explain.
  + Which is larger, $g(-1)$ or $g(0)$? Explain.
  ], fig("m03_gprime", width: 100%, caption: [The graph of $g'$.]))
  #set enum(start: 5)
  + A function $h$ is continuous for all $x$. The table gives the sign of $h'$. On which intervals is $h$ increasing or decreasing?
    #vtable(([$x$], [$x < 0$], [$0$], [$0 < x < 3$], [$3$], [$x > 3$]), ([$h'(x)$], [negative], [undefined], [positive], [$0$], [positive]))
]

#warnbox[
  - *Reading the graph of $f'$ as the graph of $f$.* Where the graph of $f'$ falls, $f$ can still be increasing. Look only at whether $f'$ is above or below the axis.
  - *Forgetting where $f$ is not defined.* Mark those numbers on the sign chart too, and never join two intervals across them (Example 3.4).
  - *Testing the sign of $f$ instead of $f'$.* The sign chart is for $f'$. Whether $f$ itself is positive or negative says nothing about increasing.
  - *No reason given.* Write "because $f'(x) > 0$ on that interval", not "because it goes up".
  - *Losing a sign with a squared factor.* $(x - 1)^2$ is never negative, so $f'$ keeps its sign across $x = 1$.
]

#practice(3)[
  #block(breakable: false)[In Problems 1 to 11, find the intervals on which $f$ is increasing and the intervals on which $f$ is decreasing.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
  + $f(x) = 7 - 3x + x^2$
  + $f(x) = x^3 - 27x$
  + $f(x) = -2x^3 + 3x^2 + 12x$
  + $f(x) = x^4 - 2x^2$
  + $f(x) = x^5 - 5x$
  + $f(x) = x e^(-x)$
  ],
  [
  #set enum(start: 7)
  + $f(x) = x - ln x$
  + $f(x) = display(x/(x + 2))$
  + $f(x) = (x^2 - 3) e^x$
  + $f(x) = x + 2 sin x$ on $(0, 2pi)$
  + $f(x) = x^(1/3) (x - 4)$
  ])]
  #set enum(start: 12)
  + #block(breakable: false)[*AP style.* The function $f$ is continuous on $[0, 7]$ and differentiable on $(0, 7)$. The sign of $f'$ is shown.
    #vtable(([$x$], [$0 < x < 2$], [$2$], [$2 < x < 5$], [$5$], [$5 < x < 7$]), ([$f'(x)$], [negative], [$0$], [positive], [$0$], [positive]))
    (a) On which intervals is $f$ increasing? Decreasing? Justify. #h(0.5em) (b) Which is larger, $f(3)$ or $f(6)$? Explain.]
  + *AP style.* A function $h$ has derivative $h'(x) = (x - 2)^2 (x + 1) e^(-x)$. On which intervals is $h$ increasing? Decreasing? Justify your answer.
  + *AP style.* Let $f(x) = x^3 + x - 1$. (a) Use the Intermediate Value Theorem to show that $f$ has a zero in $(0, 1)$. (b) Use $f'$ to show that $f$ has *exactly one* real zero.
]
