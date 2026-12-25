#import "tpl.typ": *

// Euler table: header row, then rows of five entries (n, x_n, y_n, slope, Delta y).
#let etable(head: ([$n$], [$x_n$], [$y_n$], [slope at $(x_n, y_n)$], [$Delta y = "slope" dot Delta x$]), ..rows) = align(center, table(
  columns: head.len(),
  align: center + horizon,
  inset: (x: 8pt, y: 5pt),
  stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if y == 0 { accent-light } else { none },
  ..head,
  ..rows.pos().flatten(),
))

#lesson(7, [Euler's Method], [Goal: approximate values of a solution of a differential equation by following many short tangent line steps, organize the work in a table, and take steps to the right or to the left.], newpage: false)

== The idea: many short tangent line steps

Many differential equations cannot be solved by hand. For example, $(dif y)/(dif x) = x + y$ is not separable, so the method of Handout 7 does not work for it. But we can still find good *approximate* values of a solution.

You already know one way. In Lesson 5 of Handout 7 you used the *tangent line approximation*: at a known point $(x_0, y_0)$ the equation gives the slope, and
$ f(x_0 + Delta x) approx y_0 + ("slope at" (x_0, y_0)) dot Delta x. $
This works well only for a small $Delta x$. The tangent line keeps the starting slope the whole way, but the slope of the curve keeps changing.

The fix is simple. Do not go the whole way on one tangent line. Go a *short* step, stop, find the slope at the new point from the equation, and follow that new direction for the next short step. Then repeat. Each step is a tangent line approximation, so this method is the tangent line approximation of Handout 4 used again and again. It is called *Euler's method* (say "OY-ler"), after the Swiss mathematician Leonhard Euler.

#defbox(title: "Euler's method")[
  #set par(justify: false)
  Let $y = f(x)$ solve $(dif y)/(dif x) = F(x, y)$ with the initial condition $f(x_0) = y_0$. Choose a *step size* $Delta x$: the fixed amount that $x$ changes in each step. Then, starting from $(x_0, y_0)$, repeat
  $ x_(n + 1) = x_n + Delta x, quad quad y_(n + 1) = y_n + F(x_n, y_n) dot Delta x. $
  In words: *new $y$ = old $y$ + (slope at the old point) $times$ (step size).* The slope always comes from the point where the step *starts*. To reach a target value $x = b$, use $display((b - x_0)/(Delta x))$ steps.
]

#example("7.1", [Two steps of size $0.5$])[
  Let $y = f(x)$ be the solution of $(dif y)/(dif x) = x + y$ with $f(0) = 1$. Use Euler's method with two steps of equal size to approximate $f(1)$.

  #grid(columns: (1fr, 35%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  #sol[ Two equal steps from $x = 0$ to $x = 1$ means $Delta x = 0.5$.
  \
  *Step 1.* Start at $(0, 1)$. The slope there is $0 + 1 = 1$. So $Delta y = 1 dot 0.5 = 0.5$, and the new point is $x_1 = 0.5$, $y_1 = 1 + 0.5 = 1.5$.
  \
  *Step 2.* At $(0.5, 1.5)$ the slope is $0.5 + 1.5 = 2$. So $Delta y = 2 dot 0.5 = 1$, and $x_2 = 1$, $y_2 = 1.5 + 1 = 2.5$.
  \
  So $f(1) approx 2.5$.]
  ], fig("p07_idea", width: 100%, caption: [The Euler path (red) and the true solution (blue) on the slope field of $(dif y)/(dif x) = x + y$.]))
  The red broken line in the figure is the *Euler path*. Each piece has the slope of the field at its left end. The true solution is $y = 2e^x - x - 1$ (you can check it as in Lesson 2 of Handout 7), so $f(1) = 2e - 2 approx 3.437$. Our estimate is too small. Lesson 8 explains why, and how to see it without the formula.
]

#keybox(title: "The Euler table")[
  #set par(justify: false)
  Keep the work in a table with one row for each point. In each row, find the slope from the equation, then $Delta y = "slope" dot Delta x$. The $y$ in the next row is the $y$ above plus the $Delta y$ above. For Example 7.1 ($Delta x = 0.5$):
  #etable(
    ([$0$], [$0$], [$1$], [$0 + 1 = 1$], [$0.5$]),
    ([$1$], [$0.5$], [$1.5$], [$0.5 + 1.5 = 2$], [$1$]),
    ([$2$], [$1$], [$2.5$], [], []),
  )
  The last row needs no slope: it is the answer, $f(1) approx 2.5$.
]

#check("7.1")[
  Use Euler's method with the given steps. Show an Euler table.
  + $(dif y)/(dif x) = x + y$, $y(0) = 2$. Two steps of $0.5$ to approximate $y(1)$.
  + $(dif y)/(dif x) = 3 - y$, $y(0) = 1$. Two steps of $0.5$ to approximate $y(1)$.
  + $(dif y)/(dif x) = x y$, $y(2) = 1$. Two steps of $0.1$ to approximate $y(2.2)$.
  + $(dif y)/(dif x) = x^2 - y$, $y(0) = 1$. Three steps of $0.5$ to approximate $y(1.5)$.
]

== Comparing with an exact solution, and smaller steps

When we can also solve the equation, we can see how good the estimate is. The *error* of an estimate is the distance between the exact value and the estimate: $abs("exact" - "estimate")$.

#example("7.2", [A slope that uses only $x$])[
  Let $(dif y)/(dif x) = 2x$ with $y(0) = 0$. (a) Use Euler's method with four steps of size $0.5$ to approximate $y(2)$. (b) Find the exact value and the error.

  #sol[ (a) Here the slope is $2x_n$.
  #etable(
    ([$0$], [$0$], [$0$], [$0$], [$0$]),
    ([$1$], [$0.5$], [$0$], [$1$], [$0.5$]),
    ([$2$], [$1$], [$0.5$], [$2$], [$1$]),
    ([$3$], [$1.5$], [$1.5$], [$3$], [$1.5$]),
    ([$4$], [$2$], [$3$], [], []),
  )
  So $y(2) approx 3$.
  \
  (b) An antiderivative of $2x$ is $x^2$, and $y(0) = 0$ gives $y = x^2$. So $y(2) = 4$, and the error is $4 - 3 = 1$.]
]

#tipbox(title: [Euler's method and Riemann sums])[
  When the slope is a function $g(x)$ of $x$ alone, each $Delta y$ is $g(x_n) Delta x$, a rectangle of a *left Riemann sum* (Handout 6). In Example 7.2 the Euler estimate is $0.5(0 + 1 + 2 + 3) = 3$, the left Riemann sum for $integral_0^2 2x dif x = 4$.
]

#example("7.3", [Halving the step size])[
  Let $(dif y)/(dif x) = y$ with $y(0) = 1$. Approximate $y(1)$ with Euler's method using (a) two steps of $0.5$, (b) four steps of $0.25$. (c) The exact solution is $y = e^x$ (Handout 7). Find each error.

  #grid(columns: (1fr, 35%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  #sol[ Here the slope equals $y$, so $Delta y = y_n dot Delta x$ and $y_(n + 1) = y_n (1 + Delta x)$: each step *multiplies* $y$ by $1 + Delta x$.
  \
  (a) Each step multiplies by $1.5$: $1 -> 1.5 -> 2.25$. So $y(1) approx 2.25$.
  \
  (b) Each step multiplies by $1.25$:
  $ 1 -> 1.25 -> 1.5625 -> 1.953125 -> 2.44140625. $
  So $y(1) approx 2.441$.
  \
  (c) $e approx 2.718$. The errors are about $2.718 - 2.25 = 0.468$ and $2.718 - 2.441 = 0.277$.]
  ], fig("p07_steps", width: 100%, caption: [Steps of $0.5$ (red) and $0.25$ (green) for $(dif y)/(dif x) = y$, against $y = e^x$.]))
  The smaller steps follow the curve more closely, because the slope is updated more often. The price is more work: twice as many steps. Lesson 8 looks at how fast the error shrinks.
]

#check("7.2")[
  Use Euler's method, then compare with the exact value.
  + $(dif y)/(dif x) = 2x + 1$, $y(0) = 1$. Two steps of $0.5$ to approximate $y(1)$. The exact solution is $y = x^2 + x + 1$. Find the error.
  + $(dif y)/(dif x) = -y$, $y(0) = 4$. Two steps of $0.5$ to approximate $y(1)$. The exact value is $4 e^(-1) approx 1.472$.
  + $(dif y)/(dif x) = 3x^2$, $y(0) = 0$. Three steps of $0.5$ to approximate $y(1.5)$. Find the exact solution and the error.
  + $(dif y)/(dif x) = 2y$, $y(0) = 1$. Approximate $y(1)$ with two steps of $0.5$, then with four steps of $0.25$. The exact value is $e^2 approx 7.389$. Which estimate is closer?
]

== Other equations, and steps to the left

The method is the same for any equation: only the slope formula changes. Keep the signs carefully, and do not round in the middle; the numbers in these problems are exact decimals.

#example("7.4", [Two more equations])[
  (a) Let $(dif y)/(dif x) = x - 2y$ with $y(0) = 1$. Approximate $y(0.5)$ with two steps of $0.25$.
  \
  (b) Let $(dif y)/(dif x) = y^2$ with $y(0) = 1$. Approximate $y(0.2)$ with two steps of $0.1$.

  #sol[ (a)
  #etable(
    ([$0$], [$0$], [$1$], [$0 - 2 = -2$], [$-0.5$]),
    ([$1$], [$0.25$], [$0.5$], [$0.25 - 1 = -0.75$], [$-0.1875$]),
    ([$2$], [$0.5$], [$0.3125$], [], []),
  )
  So $y(0.5) approx 0.3125$. A negative slope gives a negative $Delta y$: the path goes down.
  \
  (b) The slope uses only $y$. At $(0, 1)$ the slope is $1^2 = 1$, so $Delta y = 0.1$ and the next point is $(0.1, 1.1)$. There the slope is $1.1^2 = 1.21$, so $Delta y = 0.121$ and the next point is $(0.2, 1.221)$. So $y(0.2) approx 1.221$.]
]

To estimate a value to the *left* of the starting point, use a negative step size, such as $Delta x = -0.2$. The formulas do not change. But watch the sign of $Delta y = "slope" dot Delta x$: when you walk to the left along a line with a *positive* slope, you go *down*.

#example("7.5", [Steps to the left])[
  Let $y = f(x)$ be the solution of $(dif y)/(dif x) = display(y/2) - x$ with $f(0) = 2$. Use Euler's method with two steps of equal size to approximate $f(-0.8)$.

  #grid(columns: (1fr, 35%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  #sol[ Two equal steps from $x = 0$ to $x = -0.8$ means $Delta x = -0.4$.
  \
  *Step 1.* At $(0, 2)$ the slope is $1 - 0 = 1$. So $Delta y = (1)(-0.4) = -0.4$, and the new point is $(-0.4, 1.6)$.
  \
  *Step 2.* At $(-0.4, 1.6)$ the slope is $0.8 - (-0.4) = 1.2$. So $Delta y = (1.2)(-0.4) = -0.48$, and the new point is $(-0.8, 1.12)$.]
  ], fig("p07_left", width: 100%, caption: [Two steps to the left on the slope field of $(dif y)/(dif x) = display(y/2) - x$.]))
  So $f(-0.8) approx 1.12$. The slopes are positive, so going *left* the path goes *down*. (The true solution is $y = 2x + 4 - 2e^(x/2)$, which gives $f(-0.8) approx 1.059$.)
]

#check("7.3")[
  Use Euler's method with the given steps. In items 2 to 4, $y = f(x)$ is the solution.
  + $(dif y)/(dif x) = y^2$, $y(0) = 1$. Two steps of $0.2$ to approximate $y(0.4)$.
  + $(dif y)/(dif x) = x + y$, $f(0) = 2$. Two steps of $-0.5$ to approximate $f(-1)$.
  + $(dif y)/(dif x) = x^2 + y^2$, $f(1) = 1$. Two steps of $0.1$ to approximate $f(1.2)$.
  + $(dif y)/(dif x) = x y$, $f(1) = 2$. Two equal steps to approximate $f(0)$.
]

== Euler's method in context

In an applied problem the variable is often time $t$, and the step is $Delta t$. Read the units: the slope is a rate, such as degrees per minute, so slope $dot Delta t$ is a change in degrees. Give the final answer in a sentence with units.

#example("7.6", [A cooling bowl of soup])[
  A bowl of soup is placed in a room at $20$~#box[°C]. Its temperature $T$, in °C, after $t$ minutes satisfies Newton's law of cooling (Handout 7):
  $ (dif T)/(dif t) = -0.1 (T - 20), quad T(0) = 90. $
  Use Euler's method with two steps of $5$ minutes to approximate $T(10)$.

  #sol[ Here $Delta t = 5$. The slope is in °C per minute.
  #etable(
    head: ([$n$], [$t_n$ (min)], [$T_n$ (°C)], [slope (°C/min)], [$Delta T = "slope" dot Delta t$]),
    ([$0$], [$0$], [$90$], [$-0.1(70) = -7$], [$-35$]),
    ([$1$], [$5$], [$55$], [$-0.1(35) = -3.5$], [$-17.5$]),
    ([$2$], [$10$], [$37.5$], [], []),
  )
  After $10$ minutes the soup is about $37.5$~#box[°C].]
  \
  Euler's method did not need a formula for $T$. Here separation of variables does give one, $T = 20 + 70 e^(-0.1 t)$, so $T(10) = 20 + 70 e^(-1) approx 45.752$~#box[°C]. A $5$-minute step is long for this problem, so the estimate is rough. More, shorter steps would do better.
]

#check("7.4")[
  Use Euler's method. Answer in a sentence with units.
  + A cup of tea cools by $(dif T)/(dif t) = -0.2 (T - 20)$, with $T$ in °C and $t$ in minutes. $T(0) = 80$. Use two steps of $2$ minutes to approximate $T(4)$.
  + A colony of bacteria grows by $(dif N)/(dif t) = 0.1 N$, with $t$ in hours. $N(0) = 200$. Use three steps of $1$ hour to approximate $N(3)$.
  + Salt is mixed into a tank so that the amount $S$ of salt, in kilograms, satisfies $(dif S)/(dif t) = 2 - 0.04 S$, with $t$ in minutes. $S(0) = 0$. Use two steps of $5$ minutes to approximate $S(10)$.
]

#warnbox[
  - *Using the slope at the new point.* The slope for a step comes from the point where the step *starts*, $(x_n, y_n)$.
  - *Adding the slope instead of $Delta y$.* The change is $"slope" dot Delta x$, not the slope itself. With $Delta x = 0.5$ and slope $2$, $y$ goes up by $1$, not by $2$.
  - *Using the true curve or the first slope at every step.* After the first step, every slope comes from the Euler point you just found, not from the starting point and not from the exact solution.
  - *Wrong signs on steps to the left.* With $Delta x < 0$, a positive slope gives a negative $Delta y$.
  - *Wrong number of steps, or early rounding.* The number of steps is $display(("target" - "start")/(Delta x))$. Keep all decimals until the end.
]

#practice(7)[
  + Let $(dif y)/(dif x) = x + y$ with $y(0) = 0$. Use Euler's method with two steps of $0.5$ to approximate $y(1)$.
  + Let $(dif y)/(dif x) = 1 + y$ with $y(0) = 2$. Use two steps of $0.1$ to approximate $y(0.2)$.
  + Let $(dif y)/(dif x) = x - y$ with $y(1) = 3$. Use two steps of $0.5$ to approximate $y(2)$.
  + A function $f$ has $f(2) = 5$. Some values of its derivative are in the table. Use Euler's method with two steps of $0.5$ to approximate $f(3)$.
    #vtable(([$x$], [$2$], [$2.5$], [$3$]), ([$f'(x)$], [$4$], [$-2$], [$1$]))
  + Let $(dif y)/(dif x) = 6x^2$ with $y(0) = 1$. Use two steps of $0.5$ to approximate $y(1)$. Then find the exact solution and the error.
  + Let $(dif y)/(dif x) = 2y$ with $y(0) = 3$. Use two steps of $0.25$ to approximate $y(0.5)$. The exact solution is $y = 3e^(2x)$; find the error.
  + Let $(dif y)/(dif x) = y - x$ with $y(0) = 2$. Use three steps of $0.5$ to approximate $y(1.5)$.
  + Let $(dif y)/(dif x) = x/y$ with $y(0) = 2$. Use two steps of $0.5$ to approximate $y(1)$. The exact solution is $y = sqrt(x^2 + 4)$; compare.
  + Let $y = f(x)$ solve $(dif y)/(dif x) = x + y$ with $f(0) = 1$. Use two steps of equal size to approximate $f(-0.5)$.
  + Let $(dif y)/(dif x) = 3x - y$ with $y(1) = 2$. Copy and complete the Euler table with $Delta x = 0.5$, and give the estimate of $y(2.5)$.
    #etable(
      ([$0$], [$1$], [$2$], [$1$], [$0.5$]),
      ([$1$], [$1.5$], [], [], []),
      ([$2$], [], [], [], []),
      ([$3$], [], [], [], []),
    )
  + The number of fish in a pond grows by $(dif P)/(dif t) = 0.02 P$, with $t$ in years. $P(0) = 500$. Use two steps of $5$ years to approximate $P(10)$.
  + A patient gets a drug through a drip. The amount $A$ of drug in the blood, in milligrams, satisfies $(dif A)/(dif t) = 6 - 0.3 A$, with $t$ in hours. $A(0) = 10$. Use two steps of $1$ hour to approximate $A(2)$.
  + *AP style.* Let $y = f(x)$ be the solution of $(dif y)/(dif x) = 2x - y$ with $f(1) = 3$. What is the approximation of $f(2)$ found with Euler's method, starting at $x = 1$, with two steps of equal size?
    #choices([$2$], [$2.5$], [$2.75$], [$3.25$])
  + #calc Let $(dif y)/(dif x) = y$ with $y(0) = 1$. (a) Show that Euler's method with $n$ equal steps from $x = 0$ to $x = 1$ gives $y(1) approx display((1 + 1/n)^n)$. (b) Evaluate this for $n = 10$ and $n = 100$, and compare with $e$.
]
