#import "tpl.typ": *

#lesson(8, [Sketching Graphs of Functions and Their Derivatives], [Goal: use $f'$ and $f''$ to sketch the graph of $f$ by hand, sketch $f$ from sign information, and sketch the graph of $f'$ from the graph of $f$.], newpage: false)

== The curve-sketching checklist

A graphing calculator draws a picture, but it can hide a maximum, an asymptote, or a change in bending. Calculus finds every important point *exactly*. Lessons 3 to 7 gave you all the tools. This lesson puts them together.

#keybox(title: "Curve-sketching checklist")[
  + *Domain.* Where is $f$ defined? Look for division by zero, even roots, and logarithms.
  + *Intercepts.* The $y$-intercept is $f(0)$. The $x$-intercepts solve $f(x) = 0$ (when this is easy).
  + *Asymptotes.* Vertical asymptotes where $f$ blows up. Horizontal asymptotes from $display(lim_(x -> plus.minus oo) f(x))$ (Handout 1).
  + *Sign chart of $f'$.* Where $f$ is increasing or decreasing, and its local maxima and minima.
  + *Sign chart of $f''$.* Where $f$ is concave up or concave down, and its inflection points.
  + *Plot and join.* Compute $f$ at each key point, plot the points, and join them with the right shape on each interval.
]

On each interval, the signs of $f'$ and $f''$ together fix the shape of the graph. There are four shapes:

#fig("m08_shapes", width: 82%, caption: [The four shapes. The sign of $f'$ says up or down; the sign of $f''$ says which way the curve bends.])

#example("8.1", [A cubic])[
  Sketch the graph of $f(x) = x^3 - 3x + 2$.

  #sol[ *Domain:* all real numbers. No asymptotes (a polynomial). *Intercepts:* $f(0) = 2$. Since $f(x) = (x - 1)^2 (x + 2)$, the $x$-intercepts are $x = -2$ and $x = 1$.
  \
  *Derivatives:* $f'(x) = 3x^2 - 3 = 3(x + 1)(x - 1)$ is zero at $x = plus.minus 1$, and $f''(x) = 6x$ is zero at $x = 0$.
  #grid(columns: (auto, auto), column-gutter: 12pt, align: horizon,
  vtable(([Interval], [$x < -1$], [$-1 < x < 1$], [$x > 1$]), ([Sign of $f'$], [$+$], [$-$], [$+$]), ([$f$], [increasing], [decreasing], [increasing])),
  vtable(([Interval], [$x < 0$], [$x > 0$]), ([Sign of $f''$], [$-$], [$+$]), ([$f$], [concave down], [concave up])))
  So $f$ has a local max at $(-1, 4)$ and a local min at $(1, 0)$, because $f'$ changes from $+$ to $-$ at $x = -1$ and from $-$ to $+$ at $x = 1$. Since $f''$ changes sign at $x = 0$, the point $(0, 2)$ is an inflection point.]
]

#grid(columns: (1fr, 45%), column-gutter: 16pt, align: horizon, [
#set par(justify: false)
*Putting it together (Example 8.1).* Plot $(-2, 0)$, $(-1, 4)$, $(0, 2)$, and $(1, 0)$. Coming from the left, the graph rises and bends down to the peak at $(-1, 4)$. It falls, still bending down, to $(0, 2)$, where it starts to bend up. It keeps falling to the low point $(1, 0)$, which touches the $x$-axis, and then rises and bends up forever.

Check the shape against the end behavior: $f(x) -> -oo$ as $x -> -oo$ and $f(x) -> oo$ as $x -> oo$, as for any cubic with a positive leading coefficient.
], fig("m08_poly", width: 100%, caption: [$y = x^3 - 3x + 2$ with its key points.]))

#check("8.1")[
  For each function, find where it is increasing and decreasing, its local extrema, its concavity, and its inflection points. Then sketch the graph.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, [
  + $f(x) = -x^3 + 3x^2$
  + $f(x) = x^3 - 12x$
  ], [
  #set enum(start: 3)
  + $f(x) = x^4 - 2x^2$
  + $f(x) = 3x^4 - 4x^3$
  ])
]

== Asymptotes, exponentials, and logarithms

A rational function can have vertical and horizontal asymptotes. Two warnings:
- A sign chart must include the points where $f$ is *undefined*, because $f'$ and $f''$ can change sign there.
- Concavity can change at a vertical asymptote, but that point is *not* an inflection point, because $f$ has no value there.

#example("8.2", [A rational function])[
  Sketch the graph of $f(x) = display(x^2/(x^2 - 4))$.

  #sol[ *Domain:* $x != plus.minus 2$. *Intercept:* $(0, 0)$ is the only one.
  \
  *Asymptotes:* vertical at $x = plus.minus 2$. Horizontal: $y = 1$, because $f(x) -> 1$ as $x -> plus.minus oo$ (the leading terms are $x^2$ over $x^2$).
  \
  *First derivative:* $display(f'(x) = (2x(x^2 - 4) - x^2 dot 2x)/(x^2 - 4)^2 = (-8x)/(x^2 - 4)^2)$ has the sign of $-8x$.
  #vtable(([Interval], [$x < -2$], [$-2 < x < 0$], [$0 < x < 2$], [$x > 2$]), ([Sign of $f'$], [$+$], [$+$], [$-$], [$-$]), ([$f$], [increasing], [increasing], [decreasing], [decreasing]))
  Local max at $(0, 0)$, where $f'$ changes from $+$ to $-$.
  \
  *Second derivative:* $display(f''(x) = (8(3x^2 + 4))/(x^2 - 4)^3)$ has the sign of $(x^2 - 4)^3$, since $3x^2 + 4 > 0$.
  #vtable(([Interval], [$x < -2$], [$-2 < x < 2$], [$x > 2$]), ([Sign of $f''$], [$+$], [$-$], [$+$]), ([$f$], [concave up], [concave down], [concave up]))
  Concavity changes only at $x = plus.minus 2$, where $f$ is undefined. So there are *no* inflection points.]
]

#grid(columns: (1fr, 48%), column-gutter: 16pt, align: horizon, [
#set par(justify: false)
*Behavior near the asymptotes (Example 8.2).* As $x -> 2^+$, the top is near $4$ and the bottom is a small positive number, so $f(x) -> oo$. As $x -> 2^-$, the bottom is a small negative number, so $f(x) -> -oo$. By symmetry ($f(-x) = f(x)$) the same happens at $x = -2$ in mirror image.

The middle piece is a cap with its top at $(0, 0)$. The outer pieces come down from $+oo$ near the asymptotes and level off toward $y = 1$, bending up.
], fig("m08_rational", width: 100%, caption: [$y = display(x^2/(x^2 - 4))$. Dashed lines are asymptotes; the dot is the local max $(0, 0)$.]))

#example("8.3", [A product with $e^(-x)$])[
  Sketch the graph of $f(x) = x e^(-x)$.

  #sol[ *Domain:* all real numbers. *Intercept:* $(0, 0)$ only, since $e^(-x) > 0$.
  \
  *End behavior:* as $x -> -oo$, $f(x) -> -oo$. As $x -> oo$, $f(x) = display(x/e^x) -> 0$ by L'Hôpital's Rule (Handout 4). So $y = 0$ is a horizontal asymptote on the right.
  \
  *First derivative:* $f'(x) = e^(-x) - x e^(-x) = (1 - x)e^(-x)$. Since $e^(-x) > 0$, the sign is the sign of $1 - x$: $f$ increases for $x < 1$ and decreases for $x > 1$. Local (and absolute) max at $(1, display(1/e)) approx (1, 0.37)$.
  \
  *Second derivative:* $f''(x) = -e^(-x) - (1 - x)e^(-x) = (x - 2)e^(-x)$. Concave down for $x < 2$, concave up for $x > 2$. Inflection point at $(2, display(2/e^2)) approx (2, 0.27)$.]
]

#fig("m08_xex", width: 53%, caption: [$y = x e^(-x)$: one peak, one inflection point, and the $x$-axis as a horizontal asymptote on the right.])

#check("8.2")[
  For each function, give the domain, asymptotes, intervals of increase and decrease, local extrema, concavity, and inflection points. Then sketch.
  + $f(x) = display((x + 1)/(x - 2))$
  + $f(x) = display(1/(x^2 + 1))$
  + $f(x) = ln(x^2 + 1)$
  + $f(x) = x - ln x$
]

== Sketching $f$ from sign information

Sometimes you get no formula at all, only a few values of $f$ and the signs of $f'$ and $f''$. That is enough for a good sketch: plot the given points, then use the four shapes on each interval.

#example("8.4", [A sketch with no formula])[
  The function $f$ is twice differentiable for all $x$, with $f(0) = 3$, $f(3) = -2$, $f'(0) = 0$, and $f'(3) = 0$. The signs of $f'$ and $f''$ are:
  #vtable(([Interval], [$x < 0$], [$0 < x < 2$], [$2 < x < 3$], [$x > 3$]), ([Sign of $f'$], [$-$], [$-$], [$-$], [$+$]), ([Sign of $f''$], [$+$], [$-$], [$+$], [$+$]))
  Describe the graph and sketch it.

  #grid(columns: (1fr, 46%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  #sol[ *Up and down.* $f$ decreases on $(-oo, 0)$ and $(0, 3)$, and increases on $(3, oo)$. At $x = 0$ the tangent is flat but $f'$ does not change sign: *no* extremum. At $x = 3$, $f'$ changes from $-$ to $+$: local min at $(3, -2)$.
  \
  *Bending.* $f''$ changes sign at $x = 0$ and at $x = 2$: both are inflection points. So $(0, 3)$ is an inflection point with a *horizontal* tangent.
  \
  *Shapes.* $x < 0$: falling, bends up. $0 < x < 2$: falling, bends down. $2 < x < 3$: falling, bends up. $x > 3$: rising, bends up.]
  ], fig("m08_signs", width: 100%, caption: [One graph that fits the information. The inflection points are at $x = 0$ and $x = 2$.]))
]

#check("8.3")[
  Describe the graph of $f$ in words and sketch it.
  + $f(0) = 2$, and $f'(x) > 0$ and $f''(x) < 0$ for all $x$. Can $f(5) = 1$? Explain.
  + $f(1) = 5$, $f'(1) = 0$, and $f''(x) < 0$ for all $x$. Can $f(3) = 6$? Explain.
  + $f$ is continuous, $f(-2) = 0$, $f(0) = 4$, $f(2) = 0$. $f'(x) > 0$ for $x < 0$, $f'(x) < 0$ for $x > 0$, and $f'(0)$ does not exist. $f''(x) > 0$ for all $x != 0$.
  + $f(2) = 1$, $f'(2) = 0$, $f'(x) < 0$ for all $x != 2$, $f''(x) > 0$ for $x < 2$, and $f''(x) < 0$ for $x > 2$.
]

== Sketching $f'$ from the graph of $f$

Now go the other way. The *height* of the graph of $f'$ at $x$ is the *slope* of the graph of $f$ at $x$. So read slopes from the graph of $f$:

#keybox(title: [From the graph of $f$ to the graph of $f'$])[
  - Where $f$ has a horizontal tangent, $f' = 0$: the graph of $f'$ meets the $x$-axis.
  - Where $f$ is increasing, the graph of $f'$ is above the $x$-axis. Where $f$ is decreasing, it is below.
  - Where $f$ is concave up, $f'$ is increasing. Where $f$ is concave down, $f'$ is decreasing.
  - At an inflection point of $f$, the graph of $f'$ has a local max or a local min.
  - At a corner of $f$, $f'$ does not exist (it jumps).
]

#example("8.5", [Reading slopes])[
  The top graph shows $f(x) = display(1/3) x^3 - x^2 - 3x + 2$. Sketch the graph of $f'$ without using the formula. Then check with the formula.

  #grid(columns: (1fr, 46%), column-gutter: 14pt, align: top, [
  #set par(justify: false)
  #sol[ *Zeros of $f'$.* The graph of $f$ is flat at its peak $x = -1$ and its valley $x = 3$. So $f'(-1) = 0$ and $f'(3) = 0$.
  \
  *Sign.* $f$ rises for $x < -1$ and $x > 3$, so $f' > 0$ there. It falls for $-1 < x < 3$, so $f' < 0$ there.
  \
  *Turning point.* $f$ is concave down for $x < 1$ and concave up for $x > 1$, so $f'$ decreases until $x = 1$ and then increases. The lowest point of $f'$ is at $x = 1$. This is where $f$ falls fastest.
  \
  *Check.* $f'(x) = x^2 - 2x - 3 = (x + 1)(x - 3)$. Its vertex is at $x = 1$, with $f'(1) = -4$. This matches.]
  ], fig("m08_ffp", width: 100%, caption: [Top: $y = f(x)$. Bottom: $y = f'(x)$. Dotted lines line up the key $x$-values.]))
]

#grid(columns: (1fr, 42%), column-gutter: 16pt, align: top, [
#check("8.4")[
  Use the graph of $g$ at the right. The red dots are the inflection points, at $x approx plus.minus 1.15$.
  + At which $x$-values is $g'(x) = 0$?
  + On which intervals in $(-3, 3)$ is $g'(x) > 0$?
  + On which intervals is $g'$ increasing?
  + Sketch the graph of $g'$ on $(-3, 3)$.
]
], fig("m08_g", width: 100%, caption: [The graph of $y = g(x)$.]))

#warnbox[
  - *Calling an asymptote an inflection point.* In Example 8.2 the concavity changes at $x = plus.minus 2$, but $f$ is not defined there. No inflection point.
  - *A peak where there is only a flat spot.* $f'(c) = 0$ without a sign change (Example 8.4 at $x = 0$) gives a flat step, not a peak or a valley.
  - *Copying heights instead of slopes.* When you sketch $f'$, a high point of $f$ becomes a *zero* of $f'$, not a high point of $f'$.
  - *Using only $f'' = 0$.* A zero of $f''$ is only a candidate. Check that $f''$ changes sign.
  - *Forgetting to plot real values.* Compute $f$ at every key point, so the peaks and valleys sit at the right heights.
]

#practice(8)[
  #block(breakable: false)[In Problems 1 to 7, find the intervals of increase and decrease, local extrema, concavity, inflection points, and any asymptotes. Then sketch the graph.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
  + $f(x) = x^3 - 3x^2$
  + $f(x) = x^4 - 6x^2$
  + $f(x) = x^3 + 3x^2 + 3x$
  + $f(x) = display((2x)/(x - 3))$
  ],
  [
  #set enum(start: 5)
  + $f(x) = display(1/(x^2 - 1))$
  + $f(x) = e^(-x^2)$
  + $f(x) = display((ln x)/x)$
  ])]
  #set enum(start: 8)
  + Sketch a twice-differentiable function $f$ with $f(-1) = 4$, $f(1) = 2$, $f(3) = 0$, $f'(-1) = f'(3) = 0$; $f' > 0$ for $x < -1$ and $x > 3$, $f' < 0$ on $(-1, 3)$; $f'' < 0$ for $x < 1$ and $f'' > 0$ for $x > 1$.
  + Sketch a function $f$, defined for $x != 0$, with $display(lim_(x -> 0) f(x) = oo)$, $display(lim_(x -> plus.minus oo) f(x) = 0)$, $f' > 0$ for $x < 0$, $f' < 0$ for $x > 0$, and $f'' > 0$ for all $x != 0$.
  + The graph of $f$ is a line with slope $2$ for $x < 1$ and a line with slope $-1$ for $x > 1$. The two pieces meet at $x = 1$. Sketch the graph of $f'$.
  + Without differentiating, sketch the graph of the derivative of $f(x) = sin x$ on $[0, 2pi]$ from the slopes of the sine curve. Which function do you get?
  + *AP style.* Let $f(x) = x^(2/3)(x - 5)$. Then $f'(x) = display((5(x - 2))/(3 x^(1/3)))$ and $f''(x) = display((10(x + 1))/(9 x^(4/3)))$. Find the local extrema and inflection points of $f$, and sketch its graph.
  + *AP style.* Let $f(x) = x + 2 cos x$ on $[0, 2pi]$. Find where $f$ is increasing and decreasing, its local extrema, its concavity, and its inflection points. Then sketch the graph.
]
