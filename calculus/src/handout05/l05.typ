#import "tpl.typ": *

#lesson(5, [Absolute Extrema on a Closed Interval], [Goal: find the largest and smallest values of a continuous function on a closed interval by comparing its values at a short list of candidates.])

== The candidates

The Extreme Value Theorem (Lesson 2) says: if $f$ is continuous on a closed interval $[a, b]$, then $f$ has an absolute maximum and an absolute minimum on $[a, b]$. The theorem tells us they exist. This lesson shows how to find them.

#grid(columns: (1fr, 42%), column-gutter: 16pt, align: horizon, [
Where can the absolute maximum be? Either at an endpoint, $a$ or $b$, or at a point inside the interval. If it is inside, it is also a local maximum, and by Lesson 2 a local maximum inside the interval happens at a critical point. The same is true for the absolute minimum. So only a few $x$-values can win. We call them the *candidates*.
], fig("m05_candidates", width: 100%, caption: [The candidates are $a$, $c_1$, $c_2$, and $b$. Here the absolute max is at $c_1$ and the absolute min is at $a$.]))

#defbox(title: "The Candidates Test (Closed Interval Method)")[
  To find the absolute extrema of a function $f$ that is continuous on $[a, b]$:
  + Find the critical points of $f$ that lie *inside* $(a, b)$.
  + Find the value of $f$ at each of these critical points and at both endpoints $a$ and $b$.
  + The *largest* value is the absolute maximum. The *smallest* value is the absolute minimum.
]

No sign chart is needed. You only compare numbers. A small table of $x$ and $f(x)$ keeps the work tidy.

#keybox(title: "Value or location?")[
  The absolute maximum *value* is a $y$-value, $f(c)$. It *occurs at* $x = c$. Read each question carefully: "find the absolute maximum" asks for the value; "where" asks for the $x$-value. When in doubt, give both, as in "the maximum value is $9$, at $x = 3$".
]

#example("5.1", [A polynomial on two intervals])[
  Let $f(x) = x^3 - 3x^2 + 1$. Find the absolute maximum and minimum values of $f$ on (a) $[-1, 4]$, #h(0.5em) (b) $[1, 3]$.

  #sol[ $f'(x) = 3x^2 - 6x = 3x(x - 2)$, so the critical points are $x = 0$ and $x = 2$.
  \
  (a) Both critical points lie in $[-1, 4]$. The candidates are $-1$, $0$, $2$, $4$.
  #vtable(([$x$], [$-1$], [$0$], [$2$], [$4$]), ([$f(x)$], [$-3$], [$1$], [$-3$], [$17$]))
  The absolute maximum value is $17$, at $x = 4$. The absolute minimum value is $-3$, at both $x = -1$ and $x = 2$. (A tie is allowed.)
  \
  (b) Now $x = 0$ is *outside* $[1, 3]$, so drop it. The candidates are $1$, $2$, $3$, with $f(1) = -1$, $f(2) = -3$, $f(3) = 1$. The absolute maximum value is $1$, at $x = 3$. The absolute minimum value is $-3$, at $x = 2$.]
]

#check("5.1")[
  + Find the absolute extrema of $f(x) = x^2 - 4x + 3$ on $[0, 5]$.
  + Find the absolute extrema of $f(x) = 5 - 2x$ on $[-1, 3]$.
  + Find the absolute extrema of $f(x) = x^3 - 3x$ on $[0, 2]$.
  + Find the absolute extrema of $f(x) = x^4 - 8x^2$ on $[-1, 3]$.
  + Find the absolute extrema of $f(x) = 3x - x^3$ on $[-2, 3]$.
]

== Trigonometric, radical, and other functions

The method does not change. Keep only the critical points inside the interval, and include points where $f'$ does not exist. Use decimals to compare values such as $display(pi/6) + sqrt(3)$.

#example("5.2", [A trigonometric function])[
  Find the absolute extrema of $f(x) = x + 2 cos x$ on $[0, pi]$.

  #sol[ $f'(x) = 1 - 2 sin x = 0$ when $sin x = display(1/2)$. In $[0, pi]$ this gives $x = display(pi/6)$ and $x = display((5pi)/6)$.
  #vtable(([$x$], [$0$], [$display(pi/6)$], [$display((5pi)/6)$], [$pi$]), ([$f(x)$], [$2$], [$display(pi/6) + sqrt(3) approx 2.256$], [$display((5pi)/6) - sqrt(3) approx 0.886$], [$pi - 2 approx 1.142$]))
  Absolute max value: $display(pi/6) + sqrt(3)$, at $x = display(pi/6)$. Absolute min value: $display((5pi)/6) - sqrt(3)$, at $x = display((5pi)/6)$.]
]

#example("5.3", [A radical function])[
  Find the absolute extrema of $f(x) = x sqrt(4 - x^2)$ on $[-1, 2]$.

  #sol[ By the Product Rule,
  $ f'(x) = sqrt(4 - x^2) + x dot (-x)/sqrt(4 - x^2) = (4 - x^2 - x^2)/sqrt(4 - x^2) = (4 - 2x^2)/sqrt(4 - x^2). $
  $f'(x) = 0$ when $x^2 = 2$, so $x = plus.minus sqrt(2)$. Only $sqrt(2) approx 1.414$ is in $[-1, 2]$. The derivative does not exist at $x = 2$, but that is an endpoint, which is already a candidate.
  #vtable(([$x$], [$-1$], [$sqrt(2)$], [$2$]), ([$f(x)$], [$-sqrt(3) approx -1.732$], [$sqrt(2) dot sqrt(2) = 2$], [$0$]))
  The absolute maximum value is $2$, at $x = sqrt(2)$. The absolute minimum value is $-sqrt(3)$, at $x = -1$.]
]

#check("5.2")[
  + Find the absolute extrema of $f(x) = sin x + cos x$ on $[0, pi]$.
  + Find the absolute extrema of $f(x) = x^(2/3)$ on $[-1, 8]$.
  + Find the absolute extrema of $f(x) = x e^(-x)$ on $[0, 3]$.
  + Find the absolute extrema of $f(x) = x - 2 ln x$ on $[1, e]$.
  + Find the absolute extrema of $f(x) = 2 sin x - cos(2x)$ on $[0, pi]$.
]

== Problems in context and with tables

In a real problem the interval is often a time span, such as $0 <= t <= 7$ hours. The answer should say what the extreme value means, with units.

#grid(columns: (1fr, 38%), column-gutter: 16pt, align: horizon, [
#example("5.4", [Room temperature])[
  The temperature of a room, in degrees Fahrenheit, $t$ hours after 8 a.m. is
  $ T(t) = 0.5t^3 - 6t^2 + 18t + 60, quad 0 <= t <= 7. $
  When is the room warmest, and when is it coolest?

  #sol[ $T'(t) = 1.5t^2 - 12t + 18 = 1.5(t - 2)(t - 6)$. Critical points: $t = 2$ and $t = 6$. Candidates: $T(0) = 60$, $T(2) = 76$, $T(6) = 60$, $T(7) = 63.5$.
  \
  The room is warmest, $76$°F, at $t = 2$ (10 a.m.). It is coolest, $60$°F, at $t = 0$ and $t = 6$ (8 a.m. and 2 p.m.).]
]
], fig("m05_temp", width: 100%, caption: [The four candidates for Example 5.4.]))

Sometimes you do not have a formula, only some values of $f$ and facts about $f'$. The Candidates Test still works if you know $f$ at every critical point and at both endpoints.

#example("5.5", [Using a table])[
  The function $f$ is continuous on $[0, 6]$ and differentiable on $(0, 6)$. Its only critical points are $x = 2$ and $x = 4$. Some values of $f$ and the sign of $f'$ are given.
  #vtable(([$x$], [$0$], [$2$], [$4$], [$6$]), ([$f(x)$], [$3$], [$7$], [$1$], [$5$]))
  #vtable(([Interval], [$0 < x < 2$], [$2 < x < 4$], [$4 < x < 6$]), ([Sign of $f'(x)$], [$+$], [$-$], [$+$]))
  Find the absolute maximum and minimum values of $f$ on $[0, 6]$. Justify.

  #sol[ The candidates are the endpoints $0$, $6$ and the critical points $2$, $4$, with values $3$, $5$, $7$, $1$. The values agree with the signs of $f'$: $f$ rises from $3$ to $7$, falls to $1$, then rises to $5$.
  \
  By the Candidates Test, the absolute maximum value is $7$, at $x = 2$, and the absolute minimum value is $1$, at $x = 4$, because these are the largest and smallest of $f(0) = 3$, $f(2) = 7$, $f(4) = 1$, and $f(6) = 5$.]
]

#tipbox(title: "Justifying an absolute extremum")[
  On the AP exam, list the values you compared: "Since $f(0) = 3$, $f(2) = 7$, $f(4) = 1$, and $f(6) = 5$, the absolute maximum value of $f$ on $[0, 6]$ is $7$." The Candidates Test only works on a *closed* interval with a *continuous* function. For other intervals, see Lesson 7.
]

#check("5.3")[
  + A company's profit is $P(x) = -2x^2 + 120x - 1000$ dollars when it makes $x$ items, $0 <= x <= 40$. Find the largest and smallest profit.
  + The water level in a tank is $h(t) = t^3 - 12t + 20$ feet at time $t$ hours, $0 <= t <= 3$. Find the highest and lowest levels and when they happen.
  + The function $g$ is continuous on $[-2, 5]$, and its only critical points are $x = 0$ and $x = 3$. Also $g(-2) = 4$, $g(0) = 9$, $g(3) = -2$, and $g(5) = 6$. Find the absolute maximum and minimum values of $g$.
  + The amount of a drug in the blood is $C(t) = 5t e^(-t/2)$ mg/L at time $t$ hours, $0 <= t <= 6$. When is it largest, and what is the largest amount?
]

#block(breakable: false)[#warnbox[
  - *Forgetting the endpoints.* On a closed interval the endpoints are always candidates. In Example 5.1(a) the maximum is at the endpoint $x = 4$.
  - *Keeping a critical point outside the interval.* In Example 5.1(b), $x = 0$ is not in $[1, 3]$, so $f(0)$ must not be used.
  - *Missing points where $f'$ does not exist.* For $x^(2/3)$ on $[-1, 8]$, the minimum is at $x = 0$, where $f'(0)$ does not exist.
  - *Stopping at "local".* A local maximum is not always the absolute maximum. Compare the values.
  - *Mixing up value and location.* "The absolute maximum is $x = 4$" is wrong. Say "the absolute maximum value is $17$, at $x = 4$".
]]

#practice(5)[
  + Find the absolute extrema of $f(x) = x^2 - 6x + 2$ on $[0, 4]$.
  + Find the absolute extrema of $f(x) = 4 - x^2$ on $[-1, 3]$.
  + Find the absolute extrema of $f(x) = x^3 - 27x$ on $[0, 4]$.
  + Find the absolute extrema of $f(x) = 2x^3 + 3x^2 - 12x$ on $[-3, 2]$.
  + Find the absolute extrema of $f(x) = x^4 - 4x^3 + 10$ on $[-1, 4]$.
  + Find the absolute extrema of $f(x) = display(x/(x^2 + 1))$ on $[0, 3]$.
  + Find the absolute extrema of $f(x) = x + display(4/x)$ on $[1, 4]$.
  + Find the absolute extrema of $f(x) = x - 2 sin x$ on $[0, pi]$.
  + Find the absolute extrema of $f(x) = 3x^(2/3) - 2x$ on $[-1, 8]$.
  + Find the absolute extrema of $f(x) = x^2 e^(-x)$ on $[-1, 3]$.
  + Find the absolute extrema of $f(x) = 2 cos x + sin(2x)$ on $[0, pi]$.
  + The depth of water in a harbor is $D(t) = 8 + 3 sin(display((pi t)/6))$ feet, $t$ hours after midnight, $0 <= t <= 12$. When is the water deepest and when is it shallowest? Give the depths.
  + Let $f(x) = x^3 - 3x^2 + k$, where $k$ is a constant. On $[-1, 3]$ the absolute minimum value of $f$ is $-3$. Find $k$ and the absolute maximum value of $f$ on $[-1, 3]$.
  + #block(breakable: false)[*AP style.* $f$ is differentiable on $[-2, 6]$, $f'$ is continuous, and the only zeros of $f'$ are at $x = 0$ and $x = 3$.
    #vtable(([$x$], [$-2$], [$0$], [$1$], [$3$], [$4$], [$6$]), ([$f(x)$], [$1$], [$5$], [$4$], [$-3$], [$-1$], [$7$]), ([$f'(x)$], [$3$], [$0$], [$-2$], [$0$], [$2$], [$5$]))
    (a) Find the absolute maximum and minimum values of $f$ on $[-2, 6]$. Justify. #h(0.5em) (b) Does $f$ have a relative maximum at $x = 0$? Justify.]
]
