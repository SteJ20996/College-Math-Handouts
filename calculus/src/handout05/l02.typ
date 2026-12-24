#import "tpl.typ": *

#lesson(2, [Extreme Values and Critical Points], [Goal: tell absolute extrema from relative extrema, know when the Extreme Value Theorem promises them, and find critical points.], newpage: false)

== Absolute and relative extrema

A *maximum* is a highest value and a *minimum* is a lowest value. Either one is called an *extremum* (plural *extrema*). There are two kinds.

#defbox(title: "Absolute and relative extrema")[
  - $f(c)$ is the *absolute maximum* value of $f$ on an interval if $f(c) >= f(x)$ for every $x$ in the interval. The *absolute minimum* is defined the same way with $f(c) <= f(x)$. "Absolute" is also called "global".
  - $f(c)$ is a *relative maximum* value of $f$ if $f(c) >= f(x)$ for every $x$ near $c$, on both sides of $c$. The *relative minimum* is defined the same way. "Relative" is also called "local".
]

#grid(columns: (1fr, 36%), column-gutter: 16pt, align: horizon, [
A relative maximum is a hilltop: it is the highest point *nearby*, not necessarily the highest point overall. In this course a relative extremum can only happen at an *interior* point, where the function is defined on both sides. An endpoint can give an absolute extremum, but not a relative one.

*Value and location are different answers.* In the graph, the highest point is $(7, 6)$. The absolute maximum *value* is $6$ (a $y$-value). It *occurs at* $x = 7$ (an $x$-value). Read each question carefully: "What is the maximum?" asks for the value. "Where is the maximum?" asks for the $x$-value.
], fig("m02_extrema", width: 100%, caption: [The graph of $f$ on $[0, 7]$.]))

#example("2.1", [Reading extrema from a graph])[
  The graph of $f$ on the closed interval $[0, 7]$ is shown above. Find (a) the absolute maximum, (b) the absolute minimum, (c) every relative extremum. Give each value and where it occurs.

  #sol[ (a) The highest point is $(7, 6)$. The absolute maximum value is $6$, at $x = 7$. It is not a relative maximum, because $x = 7$ is an endpoint.
  \
  (b) The lowest point is $(4, 1)$. The absolute minimum value is $1$, at $x = 4$.
  \
  (c) $f$ has a relative maximum value $4$ at $x = 2$ (a hilltop), and a relative minimum value $1$ at $x = 4$ (a valley). So $x = 4$ gives both a relative and the absolute minimum. The value $f(0) = 2$ is neither: $x = 0$ is an endpoint, and $2$ is not the lowest value.]
]

#check("2.1")[
  + Sketch $f(x) = x^2 - 4x + 7 = (x - 2)^2 + 3$ on $[0, 5]$. Find the absolute maximum and minimum values and where they occur.
  + Sketch $f(x) = cos x$ on $[0, 2pi]$. Find the absolute maximum and minimum values, where they occur, and every relative extremum.
  + Sketch $f(x) = 5 - |x - 3|$ on $[0, 4]$. Find the absolute maximum and minimum values and where they occur.
  + True or false? Give a reason. (a) If $f$ has its absolute maximum at an interior point $c$, then $f$ has a relative maximum at $c$. (b) A function can have its absolute minimum at an endpoint.
]

== The Extreme Value Theorem

Must a function have a highest and a lowest value? Not always. The next theorem says when it must.

#defbox(title: "The Extreme Value Theorem (EVT)")[
  If $f$ is *continuous* on a *closed* interval $[a, b]$, then $f$ has both an absolute maximum value and an absolute minimum value on $[a, b]$.
]

#fig("m02_evt", width: 82%, caption: [Two ways the EVT can fail: an open interval, and a jump.])

The two hypotheses matter.
- *Open interval.* In (a), $f(x) = x^2$ on $(0, 2)$ gets close to $4$ and close to $0$, but $x = 2$ and $x = 0$ are left out. So there is no absolute maximum and no absolute minimum.
- *Not continuous.* In (b), $f(x) = x$ for $0 <= x < 1$ and $f(x) = x - 2$ for $1 <= x <= 2$. The values get close to $1$ but never reach it, so there is no absolute maximum. (The absolute minimum is $-1$, at $x = 1$.)

The EVT gives a guarantee. When it does not apply, the function *may still* have extrema. It is just not promised.

#example("2.2", [Does the EVT apply?])[
  Does the EVT guarantee an absolute maximum and an absolute minimum? #h(0.4em) (a) $f(x) = x^3 - 3x$ on $[-2, 2]$ #h(0.8em) (b) $g(x) = display(1/x)$ on $(0, 1]$ #h(0.8em) (c) $h(x) = tan x$ on $[0, pi]$

  #sol[ (a) Yes. $f$ is a polynomial, so it is continuous, and $[-2, 2]$ is closed.
  \
  (b) No. The interval $(0, 1]$ is not closed. Here $g$ has an absolute minimum value $1$ at $x = 1$, but no absolute maximum, because $display(1/x)$ grows without bound as $x -> 0^+$.
  \
  (c) No. $tan x$ is not continuous at $x = display(pi/2)$. Near $display(pi/2)$ it goes to $oo$ on one side and to $-oo$ on the other, so it has no absolute maximum and no absolute minimum.]
]

#check("2.2")[
  + Does the EVT apply to $f(x) = x^2$ on $[-3, 1]$? Find the absolute maximum and minimum values.
  + Does the EVT apply to $f(x) = x^2$ on $(-3, 1)$? Does $f$ have an absolute maximum? An absolute minimum?
  + Does the EVT apply to $f(x) = display(1/(x - 2))$ on $[0, 3]$? Does $f$ have an absolute maximum or minimum there?
  + Does the EVT apply to $f(x) = sin x$ on $(0, 2pi)$? Does $f$ have an absolute maximum and minimum anyway?
]

== Critical points

At a smooth hilltop or valley the tangent line is horizontal, so $f' = 0$. At a sharp point, like the bottom of $|x|$, the derivative does not exist. These are the only two places where a relative extremum can happen.

#defbox(title: "Critical point")[
  A *critical point* of $f$ is a number $c$ *in the domain of $f$* where $f'(c) = 0$ or $f'(c)$ does not exist.
]

#keybox(title: "Where relative extrema can be")[
  If $f$ has a relative maximum or a relative minimum at $x = c$, then $c$ is a critical point of $f$.
]

So to find relative extrema, you first find the critical points. They are the only candidates. To find them, compute $f'$, then solve $f'(x) = 0$, and find where $f'$ is undefined. Keep only the numbers that are in the domain of $f$.

#example("2.3", [A polynomial])[
  Find the critical points of $f(x) = 2x^3 - 3x^2 - 12x + 5$.

  #sol[ $f'(x) = 6x^2 - 6x - 12 = 6(x^2 - x - 2) = 6(x - 2)(x + 1)$. This is defined for all $x$, and it is $0$ at $x = -1$ and $x = 2$. The critical points are $x = -1$ and $x = 2$. The points on the graph are $(-1, 12)$ and $(2, -15)$.]
]

#example("2.4", [A fractional power])[
  Find the critical points of $f(x) = x^(2/3) (x - 5)$.

  #sol[ Multiply out first: $f(x) = x^(5/3) - 5x^(2/3)$. Then
  $ f'(x) = 5/3 x^(2/3) - 10/3 x^(-1/3) = 5/3 x^(-1/3) (x - 2) = (5(x - 2))/(3 x^(1/3)). $
  The numerator is $0$ at $x = 2$. The denominator is $0$ at $x = 0$, so $f'(0)$ does not exist. Both numbers are in the domain of $f$ (all real numbers). The critical points are $x = 0$ and $x = 2$.]
]

#example("2.5", [A rational function and a trig function])[
  (a) Find the critical points of $h(x) = display(x^2/(x - 1))$. #h(0.6em) (b) Find the critical points of $k(x) = x + 2 cos x$ in $(0, 2pi)$.

  #sol[ (a) By the Quotient Rule,
  $ h'(x) = (2x(x - 1) - x^2)/(x - 1)^2 = (x^2 - 2x)/(x - 1)^2 = (x(x - 2))/(x - 1)^2. $
  $h'(x) = 0$ at $x = 0$ and $x = 2$. $h'(1)$ does not exist, but $x = 1$ is *not* in the domain of $h$, so it is not a critical point. The critical points are $x = 0$ and $x = 2$.
  \
  (b) $k'(x) = 1 - 2 sin x$, which is defined everywhere. $k'(x) = 0$ when $sin x = display(1/2)$. In $(0, 2pi)$ this gives $x = display(pi/6)$ and $x = display((5pi)/6)$.]
]

#check("2.3")[
  + Find the critical points of $f(x) = x^2 - 8x + 3$.
  + Find the critical points of $f(x) = x^3 - 12x$.
  + Find the critical points of $f(x) = x^4 - 4x^3$.
  + Find the critical points of $f(x) = (x - 1)^(2/3)$.
  + Find the critical points of $f(x) = sin x + cos x$ in $(0, 2pi)$.
]

== A critical point is not always an extremum

Every relative extremum is at a critical point, but the reverse is false. Look at $f(x) = x^3$. Here $f'(x) = 3x^2$, so $f'(0) = 0$ and $x = 0$ is a critical point. But $x^3 < 0$ for $x < 0$ and $x^3 > 0$ for $x > 0$. The graph keeps rising through the origin, with a flat spot there. So $f(0) = 0$ is neither a relative maximum nor a relative minimum.

#keybox(title: "Candidates, not answers")[
  Critical points are only *candidates* for relative extrema. Lessons 4 and 7 give tests that decide whether a critical point is a maximum, a minimum, or neither.
]

#check("2.4")[
  + Find the critical point of $f(x) = (x - 2)^3 + 1$. Is it a relative extremum? (Hint: the graph is the graph of $x^3$ moved.)
  + Find the critical point of $f(x) = |x + 1|$. Is it a relative extremum?
  + For $f(x) = display(1/x)$, the derivative $f'(x) = display(-1/x^2)$ does not exist at $x = 0$. Is $x = 0$ a critical point? Explain.
]

#warnbox[
  - *Value or location?* "The maximum is $6$" gives the value. "The maximum occurs at $x = 7$" gives the location. Answer the question that was asked.
  - *Calling an endpoint a relative extremum.* An endpoint can be an absolute extremum, but in this course it is never a relative one.
  - *Forgetting where $f'$ does not exist.* For $x^(2/3)$, $f'$ is never $0$, but $x = 0$ is still a critical point because $f'(0)$ does not exist.
  - *Listing a number outside the domain.* In Example 2.5(a), $h'(1)$ does not exist, but $x = 1$ is not in the domain, so it is not a critical point.
  - *Missing a trig solution.* $sin x = display(1/2)$ has two solutions in $(0, 2pi)$, not one.
  - *Thinking $f'(c) = 0$ means an extremum.* For $x^3$, $f'(0) = 0$, but there is no extremum at $0$.
]

#practice(2)[
  #block(breakable: false)[In Problems 1 to 11, find every critical point.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
  + $f(x) = 3x^2 - 12x + 1$
  + $f(x) = x^3 - 3x^2 - 9x + 2$
  + $f(x) = 2x^3 + 3x^2 - 36x$
  + $f(x) = x^4 - 8x^2$
  + $f(x) = x e^(-x)$
  + $f(x) = ln(x^2 + 1)$
  ],
  [
  #set enum(start: 7)
  + $f(x) = display((x^2 + 9)/x)$
  + $f(x) = 2 sin x - x$ in $(0, 2pi)$
  + $f(x) = sin^2 x$ in $(0, 2pi)$
  + $f(x) = x^(1/3) (x + 4)$
  + $f(x) = x - 3 x^(1/3)$
  ])]
  #set enum(start: 12)
  + The function $f$ is differentiable for all $x$ and has a relative maximum at $x = 3$. What is $f'(3)$? Explain.
  + Does the EVT guarantee an absolute maximum and minimum? (a) $f(x) = x^2 + display(1/x)$ on $[1, 3]$ #h(0.5em) (b) the same $f$ on $[-1, 1]$ #h(0.5em) (c) $g(x) = sqrt(x)$ on $(0, 4]$. For (c), say whether $g$ has an absolute maximum and an absolute minimum.
  + *AP style.* Let $f(x) = |x^2 - 4|$ on $[-3, 3]$. (a) Find every critical point, and say whether $f'$ is $0$ or does not exist there. (b) Sketch the graph and give the absolute maximum, the absolute minimum, and every relative extremum, with values and locations.
]
