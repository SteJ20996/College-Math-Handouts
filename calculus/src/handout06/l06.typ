#import "tpl.typ": *

#lesson(6, [Interpreting the Behavior of Accumulation Functions Involving Area], [Goal: use the graph of $f$ to find values, increasing intervals, extrema, and concavity of $g(x) = integral_a^x f(t) dif t$, and justify each answer.], newpage: false)

== Values of $g$, also to the left of $a$

This is one of the most common AP free-response settings. You get the *graph of $f$*, made of line segments and parts of circles, and a function $g(x) = integral_a^x f(t) dif t$. You never get a formula for $g$. Two facts do all the work:
- *Values* of $g$ are signed areas under the graph of $f$, starting at $t = a$.
- *Slopes* of $g$ are heights of $f$: $g'(x) = f(x)$ (Lesson 5).

#grid(columns: (1fr, 40%), column-gutter: 14pt, align: horizon, [
#set par(justify: false)
For $x > a$ we add areas from left to right. For $x < a$ the integral runs *backward*, from $a$ down to $x$, so the sign flips:
$ g(x) = - integral_x^a f(t) dif t quad "when" x < a. $
So area *below* the axis to the left of $a$ makes $g$ *positive*.
], fig("n06_main", width: 100%, caption: [The graph of $y = f(t)$ for Examples 6.1 to 6.4. The numbers are the areas of the pieces.]))

#example("6.1", [Values of $g$])[
  The graph of $f$ on $[-4, 6]$ above is a half circle below the axis and two line segments. Let $g(x) = integral_0^x f(t) dif t$. Find $g(2)$, $g(4)$, $g(6)$, $g(-2)$, and $g(-4)$.

  #sol[ To the right of $0$: two triangles of area $display(1/2) dot 2 dot 4 = 4$ above the axis, then one of area $4$ below it. So $g(2) = 4$, $g(4) = 8$, and $g(6) = 8 - 4 = 4$.
  \
  To the left of $0$: the half disk on $[-4, 0]$ has radius $2$ and area $display(1/2) pi (2)^2 = 2 pi$. It lies below the axis, so the integral from $-4$ to $0$ is $-2 pi$. Going backward flips the sign: $g(-4) = -(-2 pi) = 2 pi$. Half of the region lies on $[-2, 0]$, so $g(-2) = -(-pi) = pi$.]
]

#grid(columns: (1fr, 42%), column-gutter: 14pt, align: horizon, [
#check("6.1")[
  #set par(justify: false)
  For Checks 6.1 to 6.4, $f$ is the function graphed at the right: a segment, a half circle above the axis, and a segment. Let $g(x) = integral_(-1)^x f(t) dif t$.
  + Find $g(-1)$ and $g(1)$.
  + Find $g(3)$ and $g(4)$.
  + Find $g(5)$.
  + Find $g(-3)$. Explain why it is positive even though $f < 0$ on $(-3, -1)$.
]
], fig("n06_chk", width: 100%, caption: [The graph of $y = f(t)$ for Checks 6.1 to 6.4.]))

== Increasing, decreasing, and relative extrema

Since $g' = f$, everything you learned in Handout 5 about reading the graph of a derivative applies, with $f$ playing the role of $g'$.

#keybox(title: [Reading $g$ from the graph of $f$ (with $g' = f$)])[
  - $f > 0$ (graph above the axis) $=>$ $g$ is *increasing*. #h(1em) $f < 0$ $=>$ $g$ is *decreasing*.
  - $f$ changes from positive to negative at $c$ $=>$ $g$ has a *relative maximum* at $c$.
  - $f$ changes from negative to positive at $c$ $=>$ $g$ has a *relative minimum* at $c$.
  Look for the zeros of $f$ (where the graph crosses the axis), not the peaks of $f$.
]

#example("6.2", [Increasing, decreasing, and relative extrema])[
  For $g(x) = integral_0^x f(t) dif t$ from Example 6.1, on $-4 < x < 6$: (a) where is $g$ increasing? Decreasing? (b) Find the $x$-coordinates of the relative extrema of $g$. Justify.

  #sol[ (a) $g$ is increasing on $(0, 4)$ because $g'(x) = f(x) > 0$ there. $g$ is decreasing on $(-4, 0)$ and $(4, 6)$ because $g'(x) = f(x) < 0$ there.
  \
  (b) $g$ has a relative minimum at $x = 0$ because $g' = f$ changes from negative to positive there. $g$ has a relative maximum at $x = 4$ because $g' = f$ changes from positive to negative there.
  \
  Note: $f$ has its peak at $x = 2$, but that is *not* an extremum of $g$. At $x = 2$, $g$ is still increasing; it is rising fastest there.]
]

#tipbox(title: "AP justification sentences")[
  Name the reason in terms of $f$, since $f = g'$:
  - "$g$ is decreasing on $(4, 6)$ because $g'(x) = f(x) < 0$ on $(4, 6)$."
  - "$g$ has a relative maximum at $x = 4$ because $g' = f$ changes from positive to negative at $x = 4$."
  Not enough: "because the graph goes down", or "because $g$ changes from increasing to decreasing" without saying why.
]

#check("6.2")[
  Use $f$ and $g$ from Check 6.1.
  + Find $g'(-2)$, $g'(1)$, and $g'(4)$.
  + On $-3 < x < 5$, where is $g$ increasing? Where is it decreasing? Justify.
  + Find the $x$-coordinates of the relative extrema of $g$, and say which kind each is. Justify.
  + Where on $[-3, 5]$ is $g$ increasing the fastest? Explain.
]

== Concavity and points of inflection

Differentiate once more: $g''(x) = f'(x)$. So the concavity of $g$ is read from the *direction* of the graph of $f$, not from its sign.

#keybox(title: [Concavity of $g$ (with $g'' = f'$)])[
  - The graph of $f$ is *rising* ($f$ increasing) $=>$ $g$ is *concave up*.
  - The graph of $f$ is *falling* ($f$ decreasing) $=>$ $g$ is *concave down*.
  - $f$ changes direction at $c$ (a peak or valley of $f$) $=>$ $g$ has a *point of inflection* at $c$.
  On a line segment, $g''$ is the slope of the segment.
]

#example("6.3", [Concavity and inflection points of $g$])[
  For $g$ from Example 6.1, on $-4 < x < 6$: (a) find $g''(1)$ and $g''(4)$; (b) where is the graph of $g$ concave up? Concave down? (c) Find the $x$-coordinates of the points of inflection of $g$. Justify.

  #sol[ (a) $g''(1) = f'(1) = 2$, the slope of the segment from $(0, 0)$ to $(2, 4)$. $g''(4) = f'(4) = -2$, the slope of the segment from $(2, 4)$ to $(6, -4)$.
  \
  (b) $f$ is increasing on $(-2, 2)$ (the right half of the half circle, then the rising segment). So $g$ is concave up on $(-2, 2)$ because $g' = f$ is increasing there. $f$ is decreasing on $(-4, -2)$ and $(2, 6)$, so $g$ is concave down there because $g' = f$ is decreasing.
  \
  (c) The graph of $g$ has points of inflection at $x = -2$ and $x = 2$ because $g' = f$ changes from decreasing to increasing at $x = -2$ and from increasing to decreasing at $x = 2$.
  \
  At $x = 0$ there is a corner in the graph of $f$, but $f$ is increasing on both sides, so there is no inflection point there.]
]

#check("6.3")[
  Use $f$ and $g$ from Check 6.1.
  + Find $g''(-2)$ and $g''(4)$.
  + On $-3 < x < 5$, where is the graph of $g$ concave up? Concave down? Justify.
  + Find the $x$-coordinates of the points of inflection of the graph of $g$. Justify.
  + At $x = 2$, is $g$ increasing or decreasing? Is its graph concave up or concave down? Give a reason for each.
]

== Absolute extrema and a function given by a formula

On a closed interval, use the Candidates Test from Handout 5: list the critical points (where $g' = f$ is $0$ or does not exist) and the two endpoints, find $g$ at each one with areas, and compare.

#example("6.4", [Absolute extrema with the Candidates Test])[
  For $g$ from Example 6.1, find the absolute maximum and minimum values of $g$ on $[-4, 6]$. Justify.

  #sol[ Inside the interval, $g'(x) = f(x) = 0$ at $x = 0$ and $x = 4$. Check these and the endpoints:
  #vtable(([$x$], [$-4$], [$0$], [$4$], [$6$]), ([$g(x)$], [$2 pi approx 6.28$], [$0$], [$8$], [$4$]))
  The absolute maximum value is $g(4) = 8$ and the absolute minimum value is $g(0) = 0$. (The endpoint value $2 pi$ comes close to $8$ but is smaller, so always compute every candidate.)]
]

The same ideas work when $f$ is a formula you cannot integrate yet. You never need $g$ itself to find where it rises, falls, or bends.

#example("6.5", [When $f$ is given by a formula])[
  Let $h(x) = integral_0^x (t^2 - 4t + 3) dif t$. Find the $x$-coordinates of the relative extrema of $h$, and where its graph is concave up. Justify.

  #sol[ $h'(x) = x^2 - 4x + 3 = (x - 1)(x - 3)$. The signs of $h'$ are $+$, $-$, $+$ around $x = 1$ and $x = 3$.
  \
  $h$ has a relative maximum at $x = 1$ because $h'$ changes from positive to negative there, and a relative minimum at $x = 3$ because $h'$ changes from negative to positive there.
  \
  $h''(x) = 2x - 4$, which is positive for $x > 2$. The graph of $h$ is concave up on $(2, oo)$ and concave down on $(-oo, 2)$, with a point of inflection at $x = 2$ because $h''$ changes sign there.]
]

#check("6.4")[
  + Use $g$ from Check 6.1. Find the absolute maximum and minimum values of $g$ on $[-3, 5]$. Justify.
  + Use the same $g$. Find the absolute maximum and minimum values of $g$ on $[-3, 1]$.
  + Let $h(x) = integral_0^x (t^2 - 9) dif t$. Find the $x$-coordinates of the relative extrema of $h$. Justify.
  + For $h$ in Problem 3, where is the graph of $h$ concave up? Where is its point of inflection?
]

#warnbox[
  - *Using the peaks of $f$ as extrema of $g$.* Extrema of $g$ happen where $f$ *changes sign* (crosses the axis). Peaks and valleys of $f$ give *inflection points* of $g$.
  - *Losing the minus sign to the left of $a$.* If $x < a$, then $g(x) = -integral_x^a f(t) dif t$. Area below the axis there makes $g(x)$ positive.
  - *Reasons in terms of the wrong function.* "Because $g$ is positive" says nothing about increasing. Say "because $g'(x) = f(x) > 0$".
  - *Forgetting the endpoints.* An absolute extremum on a closed interval can be at an endpoint, so test both ends.
  - *Wrong circle areas.* A half disk of radius $r$ has area $display(1/2) pi r^2$; a quarter disk has $display(1/4) pi r^2$.
]

#practice(6)[
  #set enum(numbering: n => box(width: 1.3em, align(right)[#n.]))
  #block(sticky: true)[For Problems 1 to 10, 13, and 14, the graph of $f$ on $[-4, 5]$ is shown at the right: a half circle above the axis and two line segments. Let $g(x) = integral_(-2)^x f(t) dif t$.]
  #grid(columns: (1fr, 42%), column-gutter: 14pt, align: horizon, [
  + Find $g(-2)$, $g(0)$, and $g(2)$.
  + Find $g(4)$ and $g(5)$.
  + Find $g(-4)$. Explain the sign.
  + Find $g'(-3)$ and $g'(1)$.
  ], fig("n06_prac", width: 100%, caption: [The graph of $y = f(t)$ for Practice 6.]))
  #set enum(start: 5)
  + On $-4 < x < 5$, where is $g$ increasing? Decreasing? Justify.
  + Find the $x$-coordinates of the relative extrema of $g$ and classify them. Justify.
  + Find $g''(1)$ and $g''(3)$.
  + Where is the graph of $g$ concave up? Concave down? Find the $x$-coordinates of its points of inflection. Justify.
  + Find the absolute maximum and minimum values of $g$ on $[-4, 5]$. Justify.
  + Write an equation of the tangent line to the graph of $g$ at $x = 2$.
  + Let $m(x) = integral_0^x sin t dif t$ for $0 < x < 3 pi$. Find the $x$-coordinates of the relative extrema of $m$. Justify.
  + Let $h(x) = integral_1^x (t - 2) e^t dif t$. Find the $x$-coordinate of each relative extremum of $h$ and each point of inflection of its graph. Justify.
  + *AP style.* On what open interval is $g$ both decreasing and concave up? Explain.
  + *AP style.* With $f$ as above, let $k(x) = 2x + integral_0^x f(t) dif t$. (a) Find $k(4)$ and $k'(-2)$. (b) Is $k$ increasing on $(-4, 5)$? Justify.
]
