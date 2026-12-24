#import "tpl.typ": *

#lesson(1, [The Mean Value Theorem], [Goal: use the Mean Value Theorem to show that a function has a given instantaneous rate of change somewhere, and find where.])

== Average rate and instantaneous rate

#grid(columns: (1fr, 34%), column-gutter: 16pt, align: horizon, [
Two kinds of rate came up in Handouts 2 and 4.

- The *average rate of change* of $f$ on $[a, b]$ is $display((f(b) - f(a))/(b - a))$. It is the slope of the *secant line* through $A = (a, f(a))$ and $B = (b, f(b))$.
- The *instantaneous rate of change* at $x = c$ is $f'(c)$. It is the slope of the *tangent line* at $x = c$.

In the picture, the tangent line at $c$ is parallel to the secant line. Parallel lines have the same slope, so at this point the instantaneous rate equals the average rate. The Mean Value Theorem says that for a smooth curve such a point always exists.
], fig("m01_mvt", width: 100%, caption: [The tangent line at $c$ is parallel to the secant line $A B$.]))

#defbox(title: "The Mean Value Theorem (MVT)")[
  If $f$ is *continuous* on the closed interval $[a, b]$ and *differentiable* on the open interval $(a, b)$, then there is at least one number $c$ with $a < c < b$ such that
  $ f'(c) = (f(b) - f(a))/(b - a). $
]

The theorem has two *hypotheses* (the "if" part) and one *conclusion* (the "then" part). The number $c$ must be strictly between $a$ and $b$. There may be more than one such $c$. To find $c$, compute the average rate, set $f'(c)$ equal to it, solve, and keep only the solutions inside $(a, b)$.

#example("1.1", [Finding the number $c$])[
  Find every $c$ that the MVT promises. #h(0.6em) (a) $f(x) = x^2$ on $[1, 3]$ #h(1em) (b) $f(x) = x^3 - 3x$ on $[0, 3]$

  #sol[ Both functions are polynomials, so the MVT applies. (a) The average rate is $display((f(3) - f(1))/(3 - 1) = (9 - 1)/2 = 4)$. Since $f'(x) = 2x$, solve $2c = 4$: $c = 2$, which is in $(1, 3)$.
  \
  (b) The average rate is $display((f(3) - f(0))/(3 - 0) = (18 - 0)/3 = 6)$. Since $f'(x) = 3x^2 - 3$, solve $3c^2 - 3 = 6$: $c^2 = 3$, so $c = plus.minus sqrt(3)$. Only $c = sqrt(3) approx 1.732$ is in $(0, 3)$, so $c = sqrt(3)$.]
]

#check("1.1")[
  + Find every $c$ promised by the MVT for $f(x) = x^2 + 2x$ on $[0, 4]$.
  + Find every $c$ promised by the MVT for $f(x) = sqrt(x)$ on $[1, 9]$.
  + Find every $c$ promised by the MVT for $f(x) = x^3$ on $[-1, 2]$.
  + Find every $c$ promised by the MVT for $f(x) = ln x$ on $[1, e]$.
]

== Rolle's Theorem

When $f(a) = f(b)$, the secant line is horizontal and the average rate is $0$. The MVT then promises a point with a horizontal tangent. This special case has its own name.

#defbox(title: "Rolle's Theorem")[
  If $f$ is continuous on $[a, b]$, differentiable on $(a, b)$, and $f(a) = f(b)$, then there is at least one number $c$ in $(a, b)$ with $f'(c) = 0$.
]

Think of a ball thrown up that lands back at the same height. Somewhere along the way it is at the top, where its height stops going up and starts going down. There the slope is $0$.

#example("1.2", [Using Rolle's Theorem])[
  Show that Rolle's Theorem applies, then find every $c$ it promises. #h(0.4em) (a) $f(x) = x^2 - 4x + 1$ on $[0, 4]$ #h(1em) (b) $g(x) = sin x$ on $[0, pi]$

  #sol[ (a) $f$ is a polynomial, so it is continuous and differentiable. Also $f(0) = 1$ and $f(4) = 16 - 16 + 1 = 1$, so $f(0) = f(4)$. Solve $f'(c) = 2c - 4 = 0$: $c = 2$, which is in $(0, 4)$.
  \
  (b) $sin x$ is continuous and differentiable everywhere, and $g(0) = 0 = g(pi)$. Solve $g'(c) = cos c = 0$ with $0 < c < pi$: $c = display(pi/2)$.]
]

#check("1.2")[
  + Find every $c$ promised by Rolle's Theorem for $f(x) = x^2 - 6x$ on $[0, 6]$.
  + Find every $c$ promised by Rolle's Theorem for $f(x) = cos x$ on $[0, 2pi]$.
  + Find every $c$ promised by Rolle's Theorem for $f(x) = x^3 - 9x$ on $[-3, 3]$.
  + Check that $f(x) = x^4 - 2x^2$ has $f(-2) = f(2)$, then find every $c$ in $(-2, 2)$ with $f'(c) = 0$.
]

== When a hypothesis fails

The MVT only works when *both* hypotheses hold. If one fails, the conclusion may be false. Recall from Handout 2 that a function that is differentiable at a point is also continuous there, but not the other way around.

#fig("m01_fail", width: 68%, caption: [(a) A corner: no tangent line has the secant slope. (b) A jump: $f(0) = f(1)$, but no tangent line is horizontal.])

- In (a), $f(x) = |x|$ on $[-1, 2]$. The average rate is $display((2 - 1)/(2 - (-1)) = 1/3)$. But $f'(x)$ is only ever $-1$ or $1$. The MVT fails because $|x|$ is not differentiable at $x = 0$ (a corner).
- In (b), $f(x) = x$ for $0 <= x < 1$ and $f(1) = 0$. Then $f(0) = f(1) = 0$, but $f'(x) = 1$ for every $x$ in $(0, 1)$. Rolle's Theorem fails because $f$ is not continuous at $x = 1$.

#tipbox(title: "A point at an endpoint does not matter")[
  Differentiability is only needed on the *open* interval $(a, b)$. For example, $f(x) = sqrt(x)$ is not differentiable at $0$, but the MVT still applies to it on $[0, 4]$.
]

#example("1.3", [Checking the hypotheses first])[
  Does the MVT apply to $f(x) = x^(2/3)$ on $[-1, 8]$? If not, which hypothesis fails? Is there a $c$ anyway?

  #sol[ $f$ is continuous on $[-1, 8]$. But $f'(x) = display(2/(3 x^(1/3)))$ does not exist at $x = 0$, which is inside $(-1, 8)$. The MVT does not apply. The average rate is $display((4 - 1)/(8 - (-1)) = 1/3)$. Solving $display(2/(3 c^(1/3)) = 1/3)$ gives $c^(1/3) = 2$, so $c = 8$. That is not in the open interval $(-1, 8)$, so no $c$ works.]
]

#check("1.3")[
  + Does the MVT apply to $f(x) = |x - 2|$ on $[0, 3]$? If not, which hypothesis fails?
  + Does the MVT apply to $f(x) = display(1/(x - 2))$ on $[0, 4]$? If not, which hypothesis fails?
  + Does the MVT apply to $f(x) = display(1/(x - 2))$ on $[3, 5]$? If it does, find $c$.
  + Does the MVT apply to $f(x) = x^(1/3)$ on $[0, 8]$? If it does, find $c$.
  + Let $g(x) = x^2$ for $x <= 1$ and $g(x) = 2x - 1$ for $x > 1$. Show that $g$ is continuous and differentiable at $x = 1$, then find the $c$ that the MVT promises on $[0, 2]$.
]

== The MVT with tables and in context

On the AP exam the MVT is often used with a table of values, or with a story about motion. You do not need a formula. You need the hypotheses and one average rate.

#keybox(title: "How to write an MVT answer")[
  Name the hypotheses, give the average rate, and state the conclusion. For example: "$f$ is differentiable, so it is continuous on $[2, 5]$ and differentiable on $(2, 5)$. Since $display((f(5) - f(2))/(5 - 2) = -2)$, the Mean Value Theorem gives a $c$ in $(2, 5)$ with $f'(c) = -2$."
]

#example("1.4", [A speed camera])[
  A car passes one speed camera at 1:00 p.m. and a second camera $15$~miles farther along the highway at 1:12 p.m. The speed limit is $65$~mph. Explain why the car must have been going exactly $75$~mph at some moment.

  #sol[ Let $s(t)$ be the car's position in miles, $t$ hours after 1:00 p.m. A car moves smoothly, so $s$ is differentiable, and therefore continuous. $12$ minutes is $0.2$~hours, so the average velocity is
  $ (s(0.2) - s(0))/(0.2 - 0) = 15/0.2 = 75 "mph". $
  By the Mean Value Theorem there is a time $c$ with $0 < c < 0.2$ when $s'(c) = 75$. At that moment the car was going $75$~mph, which is over the limit.]
]

#example("1.5", [Using a table])[
  The function $f$ is differentiable for all $x$. Some values are shown. Must there be a number $c$ in $(2, 5)$ with $f'(c) = -2$? Must there be a number $c$ in $(0, 7)$ with $f'(c) = display(1/7)$?
  #vtable(([$x$], [$0$], [$2$], [$5$], [$7$]), ([$f(x)$], [$3$], [$7$], [$1$], [$4$]))

  #sol[ $f$ is differentiable, so it is continuous on every closed interval and differentiable on every open interval.
  \
  On $[2, 5]$: $display((f(5) - f(2))/(5 - 2) = (1 - 7)/3 = -2)$. By the MVT, yes, there is such a $c$ in $(2, 5)$.
  \
  On $[0, 7]$: $display((f(7) - f(0))/(7 - 0) = (4 - 3)/7 = 1/7)$. By the MVT, yes, there is such a $c$ in $(0, 7)$.]
]

#check("1.4")[
  Problems 1 and 2 use the table. $T(t)$ is the temperature, in degrees Fahrenheit, of a room $t$ minutes after a heater is turned on, and $T$ is differentiable.
  #vtable(([$t$ (minutes)], [$0$], [$4$], [$10$], [$12$]), ([$T(t)$ ($degree$F)], [$70$], [$82$], [$79$], [$85$]))
  + Must there be a time $t$ in $(4, 10)$ when $T'(t) = display(-1/2)$~#box[$degree$F per minute]? Explain.
  + Explain why there must be a time in $(0, 12)$ when the temperature is rising at $display(5/4)$~#box[$degree$F per minute].
  + A runner finishes a $10$~km race in $50$ minutes. Explain why at some moment the runner was moving at exactly $12$~#box[km/h].
  + A function $k$ is continuous on $[1, 8]$, but you are not told that it is differentiable. Can you use the MVT with $k(1)$ and $k(8)$? Explain.
]

#warnbox[
  - *Skipping the hypotheses.* Always check "continuous on $[a, b]$" and "differentiable on $(a, b)$" before you use the theorem. On the AP exam the justification is part of the answer.
  - *Keeping a $c$ outside the interval.* In Example 1.1(b), $c = -sqrt(3)$ solves the equation but is not in $(0, 3)$. Throw it away.
  - *Thinking the MVT finds $c$.* The theorem only says that $c$ exists. To find $c$ you still solve $f'(c) = $ average rate.
  - *Mixing up the MVT and the Intermediate Value Theorem.* The IVT (Handout 1) is about the values of $f$. The MVT is about the values of $f'$, the slopes.
  - *Using only continuity.* Continuity alone is not enough for the MVT. You also need differentiability on $(a, b)$.
]

#practice(1)[
  #block(breakable: false)[In Problems 1 to 6, the MVT applies. Find every $c$ that it promises.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
  + $f(x) = x^2 - 3x$ on $[1, 4]$
  + $f(x) = 2x^3$ on $[0, 2]$
  + $f(x) = sqrt(x + 1)$ on $[0, 3]$
  ],
  [
  #set enum(start: 4)
  + $f(x) = e^x$ on $[0, 1]$
  + $f(x) = x + display(4/x)$ on $[1, 4]$
  + $f(x) = sin x$ on $[0, display(pi/2)]$ #calc
  ])]
  #set enum(start: 7)
  + Show that Rolle's Theorem applies to $f(x) = x^3 - x$ on $[0, 1]$, and find $c$.
  + Does the MVT apply to $f(x) = x^(2/3)$ on $[0, 1]$? If it does, find $c$.
  + The function $f(x) = tan x$ has $f(0) = f(pi) = 0$. Does Rolle's Theorem promise a $c$ in $(0, pi)$ with $f'(c) = 0$? Explain.
  + Let $f(x) = 1 - x^(2/3)$. Show that $f(-1) = f(1)$, but $f'(c) = 0$ for no $c$ in $(-1, 1)$. Why does this not break Rolle's Theorem?
  + A plane flies $1200$~miles in $2.5$~hours. Explain why at some moment its ground speed was exactly $480$~mph.
  + #block(breakable: false)[*AP style.* The amount of water $W(t)$, in gallons, in a tank is differentiable, with $t$ in hours. Some values are shown.
    #vtable(([$t$ (hours)], [$0$], [$2$], [$5$], [$6$], [$8$]), ([$W(t)$ (gallons)], [$50$], [$62$], [$44$], [$47$], [$60$]))
    (a) Must there be a time $t$ in $(2, 5)$ when $W'(t) = -6$? Justify. #h(0.5em) (b) Must there be a time $t$ in $(0, 8)$ when $W'(t) = 1.25$? Justify.]
  + *AP style.* The function $f$ is differentiable for all $x$, with $f(2) = 5$ and $f'(x) <= 3$ for every $x$. What is the largest possible value of $f(6)$? Use the MVT to explain.
]
