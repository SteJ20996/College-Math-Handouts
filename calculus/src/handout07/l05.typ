#import "tpl.typ": *

#lesson(5, [Reading a Differential Equation Without Solving It], [Goal: use the equation $display((d y)/(d x)) = F(x, y)$ itself to find slopes, tangent lines, second derivatives, concavity, and extrema of a solution, without finding a formula for the solution.], newpage: false)

== The slope at a point and the tangent line

Many differential equations are hard to solve, and on the AP exam many questions do not ask you to solve them. The equation already tells you a lot. In Lessons 3 and 4 you used it to draw slope fields. Now we use it for numbers.

Let $y = f(x)$ be a solution of $display((d y)/(d x)) = F(x, y)$, and suppose its graph (its *solution curve*) passes through the point $(x_0, y_0)$, so $f(x_0) = y_0$. The equation says that the slope of the curve at that point is $F(x_0, y_0)$. You only have to substitute the point into the right side.

With the slope you can write the *tangent line* at the point, as in Handout 4:
$ y = y_0 + F(x_0, y_0) (x - x_0). $
For $x$ close to $x_0$, the curve stays close to its tangent line. This gives the *tangent line approximation*
$ f(x_0 + h) approx y_0 + F(x_0, y_0) dot h, $
where $h$ is a small step to the right ($h > 0$) or to the left ($h < 0$).

#example("5.1", [Slope, tangent line, approximation])[
  Let $y = f(x)$ be the particular solution of $display((d y)/(d x)) = x + y$ with $f(0) = 1$. (a) Find the slope of the solution curve at $(0, 1)$. (b) Write the tangent line there. (c) Use it to approximate $f(0.2)$.

  #sol[ (a) Substitute $x = 0$, $y = 1$: $lr((d y)/(d x)|)_((0, 1)) = 0 + 1 = 1$.
  \
  (b) $y = 1 + 1 dot (x - 0)$, that is, $y = 1 + x$.
  \
  (c) $f(0.2) approx 1 + 0.2 = 1.2$.]
]

#check("5.1")[
  + For $display((d y)/(d x)) = 3x - y$, find the slope of the solution curve through $(2, 1)$.
  + Let $y = f(x)$ solve $display((d y)/(d x)) = y^2 - x$ with $f(0) = 2$. Write the tangent line at $x = 0$ and approximate $f(0.1)$.
  + Let $y = f(x)$ solve $display((d y)/(d x)) = display((x + 1)/y)$ with $f(3) = 2$. Write the tangent line at $x = 3$ and approximate $f(2.9)$. (The step is to the left.)
]

== The second derivative from the equation

To learn about concavity we need $display((d^2 y)/(d x^2))$. We do not have a formula for $y$, but we can still differentiate *the equation*. Treat $y$ as a function of $x$, as in implicit differentiation (Handout 3): the derivative of $y$ is $display((d y)/(d x))$, and the derivative of $y^2$ is $2y display((d y)/(d x))$ by the chain rule. Then use the equation once more to replace $display((d y)/(d x))$, so the answer contains only $x$ and $y$.

#keybox(title: [Finding $display((d^2 y)/(d x^2))$ from $display((d y)/(d x)) = F(x, y)$])[
  + Differentiate both sides of the equation with respect to $x$. Use the product, quotient, and chain rules. Every time you differentiate an expression in $y$, multiply by $display((d y)/(d x))$.
  + Replace every $display((d y)/(d x))$ by $F(x, y)$.
  + To get a number, substitute the point $(x_0, y_0)$ at the end.
]

#example("5.2", [Two second derivatives])[
  Find $display((d^2 y)/(d x^2))$ in terms of $x$ and $y$. (a) $display((d y)/(d x)) = x + y$ #h(2em) (b) $display((d y)/(d x)) = x y^2$, and its value at $(1, 2)$.

  #sol[ (a) Differentiate: $display((d^2 y)/(d x^2)) = 1 + display((d y)/(d x))$. Replace $display((d y)/(d x))$ by $x + y$:
  $ (d^2 y)/(d x^2) = 1 + x + y. $
  (b) Use the product rule on $x dot y^2$. The derivative of $y^2$ is $2y display((d y)/(d x))$:
  $ (d^2 y)/(d x^2) = 1 dot y^2 + x dot 2y (d y)/(d x) = y^2 + 2x y dot x y^2 = y^2 + 2x^2 y^3. $
  At $(1, 2)$: $display((d^2 y)/(d x^2)) = 4 + 2 dot 1 dot 8 = 20$.]
]

#example("5.3", [A product with a cosine])[
  Let $display((d y)/(d x)) = (y - 1) cos x$. Find $display((d^2 y)/(d x^2))$, and its value at $(0, 3)$ and at $(0, 0)$.

  #sol[ Product rule: the derivative of $y - 1$ is $display((d y)/(d x))$, and the derivative of $cos x$ is $-sin x$.
  $ (d^2 y)/(d x^2) = (d y)/(d x) cos x - (y - 1) sin x = (y - 1) cos^2 x - (y - 1) sin x. $
  In the last step $display((d y)/(d x))$ was replaced by $(y - 1) cos x$. Factor: $display((d^2 y)/(d x^2)) = (y - 1)(cos^2 x - sin x)$.
  \
  At $(0, 3)$: $(3 - 1)(1 - 0) = 2$. #h(1em) At $(0, 0)$: $(0 - 1)(1 - 0) = -1$.]
]

#check("5.2")[
  Find $display((d^2 y)/(d x^2))$ in terms of $x$ and $y$.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $display((d y)/(d x)) = 2x - y$
    + $display((d y)/(d x)) = y^2$
  ],
  [
    #set enum(start: 3)
    + $display((d y)/(d x)) = x^2 y$
    + $display((d y)/(d x) = (x + 1)/y)$; also its value at $(3, 2)$
  ])
]

== Concavity: overestimate or underestimate?

The sign of $display((d^2 y)/(d x^2))$ on an interval tells how the curve bends there (Handout 5). Look at the *whole interval* between the point of tangency and the $x$-value you want, not only at the point.

#grid(columns: (1fr, 34%), column-gutter: 16pt, align: horizon, [
#set par(justify: false)
- If $display((d^2 y)/(d x^2)) > 0$ on the whole interval, the curve is *concave up* there. It bends upward away from its tangent line, so it lies *above* the tangent line. The tangent line value is too small: an *underestimate*.
- If $display((d^2 y)/(d x^2)) < 0$ on the whole interval, the curve is *concave down* there and lies *below* the tangent line. The tangent line value is too big: an *overestimate*.
This holds on both sides of the point, for a step to the right or to the left.
], fig("p05_tangent", width: 100%, caption: [Example 5.4(a): the curve is concave up, so it lies above its tangent line.]))

#keybox(title: "The justification sentence")[
  "The approximation is an underestimate because $display((d^2 y)/(d x^2)) > 0$ on the whole interval between the two $x$-values, so the solution curve is concave up there and lies above its tangent line." For an overestimate, change "$> 0$", "up", and "above" to "$< 0$", "down", and "below".
]

#example("5.4", [Deciding with the second derivative])[
  (a) In Example 5.1, is $f(0.2) approx 1.2$ an overestimate or an underestimate? \
  (b) Let $y = g(x)$ solve $display((d y)/(d x)) = (y - 1) cos x$ with $g(0) = 0$. Approximate $g(0.1)$ with the tangent line at $x = 0$ and decide whether it is too big or too small.

  #sol[ (a) From Example 5.2(a), $display((d^2 y)/(d x^2)) = 1 + x + y$. On $[0, 0.2]$ the slope $x + y$ starts at $1$ and stays positive, so $y >= 1$ and $1 + x + y >= 2 > 0$. The curve is concave up there and lies above its tangent line, so $1.2$ is an *underestimate*. (The true solution is $y = 2e^x - x - 1$; you can check it as in Lesson 2. It gives $f(0.2) approx 1.2428$, which is indeed larger.)
  \
  (b) The slope at $(0, 0)$ is $(0 - 1) cos 0 = -1$, so the tangent line is $y = -x$ and $g(0.1) approx -0.1$. From Example 5.3, $display((d^2 y)/(d x^2)) = (y - 1)(cos^2 x - sin x)$. On $[0, 0.1]$, $y < 1$ (the curve cannot cross the equilibrium solution $y = 1$), $sin x <= 0.1$, and $cos^2 x = 1 - sin^2 x >= 0.99$. So $display((d^2 y)/(d x^2)) < 0$: the curve is concave down there and lies below its tangent line, so $-0.1$ is an *overestimate*.]
]

#check("5.3")[
  Approximate with the tangent line, then say whether the value is an overestimate or an underestimate, with a reason.
  + $display((d y)/(d x)) = x + y$, $f(0) = -2$. Approximate $f(0.1)$.
  + $display((d y)/(d x)) = y^2$, $f(0) = 1$. Approximate $f(0.1)$. (Use Check 5.2, item 2.)
  + $display((d y)/(d x)) = display((x + 1)/y)$, $f(3) = 2$. Approximate $f(2.9)$. (Use Check 5.1, item 3, and Check 5.2, item 4.)
]

== Relative extrema of a solution

A solution has a horizontal tangent where $display((d y)/(d x)) = 0$. To decide whether that point is a relative maximum or minimum, use the *Second Derivative Test* (Handout 5): find $display((d^2 y)/(d x^2))$ from the equation and look at its sign at the point.

#keybox(title: "Second Derivative Test for a solution curve")[
  Suppose the solution $y = f(x)$ passes through $(a, b)$ and $display((d y)/(d x)) = 0$ there.
  - If $display((d^2 y)/(d x^2)) > 0$ at $(a, b)$, then $f$ has a *relative minimum* at $x = a$.
  - If $display((d^2 y)/(d x^2)) < 0$ at $(a, b)$, then $f$ has a *relative maximum* at $x = a$.
  AP sentence: "$f$ has a relative minimum at $x = a$ because $f'(a) = 0$ and $f''(a) > 0$."
]

#example("5.5", [A maximum or a minimum?])[
  Consider $display((d y)/(d x)) = y(3 - x)$. Let $f$ be the solution through $(3, 2)$ and $g$ the solution through $(3, -2)$. Does each have a relative maximum, a relative minimum, or neither at $x = 3$?

  #grid(columns: (1fr, 40%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  #sol[ At both points $display((d y)/(d x)) = y(3 - 3) = 0$, so both curves have a horizontal tangent at $x = 3$. Product rule:
  $ (d^2 y)/(d x^2) = (d y)/(d x) (3 - x) + y(-1) = y(3 - x)^2 - y. $
  At $(3, 2)$: $display((d^2 y)/(d x^2)) = 0 - 2 = -2 < 0$. So $f$ has a relative maximum at $x = 3$ because $f'(3) = 0$ and $f''(3) < 0$.
  \
  At $(3, -2)$: $display((d^2 y)/(d x^2)) = 0 + 2 = 2 > 0$. So $g$ has a relative minimum at $x = 3$ because $g'(3) = 0$ and $g''(3) > 0$.]
  ], fig("p05_extrema", width: 100%, caption: [The two solutions of Example 5.5, on the slope field.]))
  (Through $(3, 0)$ the solution is the constant $y = 0$, an equilibrium solution. It has no relative maximum or minimum in this sense.)
]

#check("5.4")[
  The solution $y = f(x)$ passes through the given point. Show that $display((d y)/(d x)) = 0$ there, then decide whether $f$ has a relative maximum or a relative minimum there. Justify.
  + $display((d y)/(d x)) = x - 2y$, point $(2, 1)$
  + $display((d y)/(d x)) = 3 - x y$, point $(1, 3)$
  + $display((d y)/(d x)) = (x - 2) e^y$, point $(2, 5)$
]

== Regions where solutions rise or bend upward

The equation gives the sign of $display((d y)/(d x))$ and of $display((d^2 y)/(d x^2))$ at *every* point of the plane, not just at one point. So we can describe whole regions where all solutions are increasing, or all are concave up. Write each condition as an inequality and solve it for $y$.

#example("5.6", [Regions for $display((d y)/(d x)) = y - x$])[
  For $display((d y)/(d x)) = y - x$: (a) Where in the $x y$-plane are solution curves increasing? (b) Where are they concave up?

  #sol[ (a) Increasing where $display((d y)/(d x)) > 0$: $y - x > 0$, that is, $y > x$. This is the region above the line $y = x$. (On the line itself, the slopes are $0$.)]
  #grid(columns: (1fr, 37%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  (b) $display((d^2 y)/(d x^2)) = display((d y)/(d x)) - 1 = (y - x) - 1$. Concave up where $y - x - 1 > 0$, that is, $y > x + 1$: the region above the line $y = x + 1$ (shaded). Below that line the curves are concave down.
  \
  The line $y = x + 1$ is itself a solution: its slope is $1$, and $y - x = 1$ on it. Solution curves never cross it, so each curve is concave up everywhere or concave down everywhere.
  ], fig("p05_regions", width: 100%, caption: [Slopes are $0$ on the dashed line $y = x$. Solutions are concave up above the green line $y = x + 1$ (shaded) and concave down below it.]))
]

#check("5.5")[
  + For $display((d y)/(d x)) = x + 2y$, where are solution curves increasing?
  + For $display((d y)/(d x)) = x - y$, find $display((d^2 y)/(d x^2))$ and the region where solution curves are concave up.
  + For $display((d y)/(d x)) = x y$, where are solution curves concave down?
]

#warnbox[
  - *Leaving $display((d y)/(d x))$ in the second derivative.* For $display((d y)/(d x)) = x + y$, the answer $display((d^2 y)/(d x^2)) = 1 + display((d y)/(d x))$ is not finished. Replace $display((d y)/(d x))$ by $x + y$.
  - *Differentiating $y$ as if it were a constant.* The derivative of $y^2$ is $2y display((d y)/(d x))$, not $0$ and not just $2y$.
  - *Mixing up over and under.* Concave up means the curve is above the tangent line, so the tangent line value is an *under*\estimate.
  - *Forgetting to check $display((d y)/(d x)) = 0$.* The Second Derivative Test only works at a point with a horizontal tangent.
  - *Using only a number as a reason.* "$display((d^2 y)/(d x^2)) = 2$" is not a justification. Say what it means: positive on the whole interval, so concave up there, so the curve lies above the tangent line.
]

#practice(5)[
  + For $display((d y)/(d x)) = x^2 - y$, find the slope of the solution curve through $(2, 1)$.
  + For $display((d y)/(d x)) = x y - 4$, is the solution through $(1, 2)$ increasing or decreasing at $x = 1$? Give a reason.
  + Let $f$ solve $display((d y)/(d x)) = 2y - x$ with $f(0) = 1$. Write the tangent line at $x = 0$ and approximate $f(0.1)$.
  + Let $f$ solve $display((d y)/(d x)) = display(x/y)$ with $f(2) = -1$. Write the tangent line at $x = 2$ and approximate $f(2.1)$.
  #block(breakable: false)[In Problems 5 to 8, find $display((d^2 y)/(d x^2))$ in terms of $x$ and $y$.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
  #set enum(start: 5)
  + $display((d y)/(d x)) = 3x^2 + y$
  + $display((d y)/(d x)) = y^3$
  ],
  [
  #set enum(start: 7)
  + $display((d y)/(d x)) = x e^y$
  + $display((d y)/(d x)) = y sin x$; also its value at $(0, 2)$
  ])]
  #set enum(start: 9, number-align: start)
  + Let $f$ solve $display((d y)/(d x)) = x - y$ with $f(0) = 3$. Approximate $f(0.1)$ with the tangent line at $x = 0$. Is it an overestimate or an underestimate? Justify.
  + The solution $f$ of $display((d y)/(d x)) = -display(x/y)$ passes through $(0, 5)$. Does $f$ have a relative maximum or a relative minimum at $x = 0$? Justify.
  + For $display((d y)/(d x)) = x + y - 1$, describe the region where solution curves are increasing and the region where they are concave up.
  + For $display((d y)/(d x)) = y^2 - 1$, for which values of $y$ are solution curves increasing? Find $display((d^2 y)/(d x^2))$ and the values of $y$ where solution curves are concave up.
  + *AP style.* Let $y = f(x)$ be the particular solution of $display((d y)/(d x)) = 5 - x^2 y$ with $f(1) = 2$. \
    (a) Write the tangent line to the graph of $f$ at $x = 1$ and use it to approximate $f(1.2)$. \
    (b) Find $display((d^2 y)/(d x^2))$ in terms of $x$ and $y$. Is the approximation in (a) an overestimate or an underestimate? Justify.
  + *AP style.* Let $y = f(x)$ be the particular solution of $display((d y)/(d x)) = y - x^2$ with $f(2) = 4$. Which statement is true about $f$ at $x = 2$?
    #choices2([$f$ has a relative minimum.], [$f$ has a relative maximum.], [$f$ is increasing.], [$f$ is decreasing.])
]
