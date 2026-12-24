#import "tpl.typ": *

#part([Quick Reference: Differential Equations], about: [Everything from Lessons 1 to 9 on two pages.])

#let qr(title, body) = block(width: 100%, stroke: 0.7pt + rgb("#b8c4d0"), radius: 3pt, inset: (x: 9pt, y: 7pt), breakable: false, below: 9pt)[#text(weight: "bold", fill: accent)[#title] #v(2pt) #body]

#set text(size: 10.2pt)
#set par(justify: false, leading: 0.7em)
#show math.equation.where(block: false): it => box(it)

#grid(columns: (1fr, 1fr), column-gutter: 12pt,
[
#qr([Vocabulary])[
  - *Differential equation:* an equation with a derivative of an unknown function, such as $display((d y)/(d x)) = 2y$.
  - *Solution:* a function that makes the equation true for every $x$ in an interval.
  - *General solution:* the family of all solutions, with a constant $C$.
  - *Initial condition:* a given value such as $y(0) = 3$. It picks one *particular solution*.
  - *Equilibrium solution:* a constant solution $y = c$. For $display((d y)/(d t)) = F(y)$ it is where $F(c) = 0$.
]
#qr([Translating words into equations])[
  - Rate of $P$ proportional to $P$: $display((d P)/(d t)) = k P$.
  - Proportional to the square of $y$: $k y^2$. Inversely proportional to $y$: $display(k/y)$. To the square root: $k sqrt(y)$.
  - Proportional to the difference between $T$ and $70$: $k(T - 70)$.
  - Inflow minus outflow: $display((d A)/(d t)) = 5 - 0.2 A$.
  - $k > 0$: growing. $k < 0$: shrinking. Units of $display((d y)/(d t))$: units of $y$ per unit of $t$.
]
#qr([Checking a solution])[
  Substitute $y$ and $y'$ (and $y''$) into the equation and simplify both sides. For an implicit solution, differentiate it implicitly. Then check the initial condition.
]
],
[
#qr([Slope fields])[
  At each grid point $(x, y)$ draw a short segment with slope $F(x, y)$.
  - $F$ depends on $x$ only: every column has equal slopes.
  - $F$ depends on $y$ only: every row has equal slopes.
  - Slope $0$: flat segment. A whole flat row is an equilibrium solution.
  - No segment where $F$ is undefined.
  *Matching tests:* slopes along $y = 0$ and along $x = 0$; are rows or columns constant; where is the slope $0$; the sign in each quadrant.
  *Solution curves* follow the segments. When $F$ and its derivative with respect to $y$ are continuous, they never cross each other or an equilibrium line.
]
#qr([Reading the equation without solving it])[
  - Slope at $(x_0, y_0)$: $F(x_0, y_0)$.
  - Tangent line approximation: \ $y(x_0 + h) approx y_0 + F(x_0, y_0) h$.
  - Second derivative: differentiate $F$ (chain rule on every $y$), then replace $display((d y)/(d x))$ by $F$. \ Example: $display((d y)/(d x)) = x + y$ gives $display((d^2 y)/(d x^2)) = 1 + x + y$.
  - Concave up on the whole interval from $x_0$ to $x_0 + h$: tangent line below the curve, so an *underestimate*. Concave down: an *overestimate*.
  - Where $display((d y)/(d x)) = 0$: if $display((d^2 y)/(d x^2)) > 0$, a relative minimum; if $display((d^2 y)/(d x^2)) < 0$, a relative maximum.
]
])
#pagebreak()
#grid(columns: (1fr, 1fr), column-gutter: 12pt,
[
#qr([Separation of variables])[
  For $display((d y)/(d x)) = g(x) h(y)$:
  + Move all $y$'s to the side with $dif y$, all $x$'s to the side with $dif x$: $display(1/h(y)) dif y = g(x) dif x$.
  + Integrate both sides. Write *one* $+ C$, on the $x$ side.
  + Use the initial condition right away to find $C$.
  + Solve for $y$ when possible.
  - $integral display(1/y) dif y = ln abs(y) + C$: remove the bars with $A = plus.minus e^C$, or with the sign of $y$ at the initial point.
  - Square root: choose the sign from the initial condition.
  - Dividing by $h(y)$ loses the constant solutions where $h(y) = 0$.
  - *Domain:* the largest open interval that contains the initial $x$ on which the formula is defined and differentiable.
  - Not separable: $display((d y)/(d x)) = x + y$. Separable after factoring: $x y + 2x = x(y + 2)$.
]
#qr([Top mistakes])[
  - Forgetting $+ C$, or adding it only after solving for $y$.
  - Dropping $abs(y)$ without checking the sign of $y$.
  - Forgetting to replace $display((d y)/(d x))$ by the equation in $display((d^2 y)/(d x^2))$.
  - Writing $T = T_0 e^(-k t)$ instead of $T = A + (T_0 - A) e^(-k t)$.
  - Missing units on a rate: units of $y$ per unit of $t$.
]
],
[
#qr([Exponential models])[
  $ (d y)/(d t) = k y, quad y(0) = y_0 quad => quad y = y_0 e^(k t). $
  - $k > 0$ growth, $k < 0$ decay. $k = display(1/y) display((d y)/(d t))$ is the relative growth rate.
  - From two values: $k = display((ln("ratio"))/"time")$.
  - Doubling time $display((ln 2)/k)$. Half-life $display((ln 2)/abs(k))$.
  - Continuous compounding: $A = P e^(r t)$ solves $display((d A)/(d t)) = r A$.
  - The rate at a given amount comes straight from the equation: $display((d y)/(d t)) = k y$.
]
#qr([Newton's Law of Cooling])[
  $ (d T)/(d t) = -k (T - A), quad k > 0, $
  $ T(0) = T_0 quad => quad T = A + (T_0 - A) e^(-k t). $
  $T -> A$ (room temperature) as $t -> oo$. It covers heating too. Find $k$ from a second reading.
]
#qr([Models $(d y)/(d t) = k(M - y)$, $k > 0$])[
  $ y = M - (M - y_0) e^(-k t), quad y -> M. $
  Equilibrium $y = M$. $y_0 < M$: increasing, concave down. $y_0 > M$: decreasing, concave up. Rewrite $a - b y = b(display(a/b) - y)$.
]
#qr([The AP free-response checklist])[
  Separate, antidifferentiate, include $+ C$, use the initial condition, solve for $y$, state the domain. Without the constant of integration, the solution part can earn only the separation and antiderivative points.
]
])
