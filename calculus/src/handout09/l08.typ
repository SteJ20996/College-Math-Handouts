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

#lesson(8, [Euler's Method: Accuracy, Concavity, and AP Questions], [Goal: decide from the concavity of the solution whether an Euler estimate is too big or too small, see how the error shrinks as the step size shrinks, and answer a full AP-style question that joins the tangent line, Euler's method, and separation of variables.], newpage: false)

== Too big or too small?

In Lesson 5 of Handout 7 you decided whether a tangent line approximation was too big or too small from the *concavity* of the solution curve. Euler's method is a chain of tangent line steps, so the same idea works for it.

#grid(columns: (1fr, 1fr), column-gutter: 12pt, align: horizon,
  fig("p08_under", width: 80%, caption: [$(dif y)/(dif x) = x + y$, $y(0) = 1$, steps of $0.5$. The curves are concave up: the Euler path stays below.]),
  fig("p08_over", width: 80%, caption: [$(dif y)/(dif x) = 2 - y$, $y(0) = 0$, steps of $0.5$. The curves are concave down: the Euler path stays above.]),
)

Look at the left figure (Example 7.1). The true solution is concave up, so it bends upward, away from its tangent line. The first step follows the tangent line at $(0, 1)$, so it ends *below* the curve, at $(0.5, 1.5)$.

The second step starts from that low point. It follows the tangent line of the solution curve through $(0.5, 1.5)$, the gray dashed curve. That curve is concave up too, so the step ends below it. And the gray curve lies below the true curve, because two solution curves of the same equation never cross. So the second step ends even further below the true curve. Each step adds to the gap, and the final estimate is too small. In the right figure every curve is concave down, and everything is turned around.

#keybox(title: "Concavity decides: over or under")[
  #set par(justify: false)
  Suppose $(dif^2 y)/(dif x^2) > 0$ at every point that the solution curve and the Euler path pass through, on the *whole* stretch of the steps. Then the curves there are concave up and lie above their tangent lines, so Euler's method gives an *underestimate*. If $(dif^2 y)/(dif x^2) < 0$ on the whole stretch, the curves are concave down and Euler's method gives an *overestimate*. This holds for steps to the right and to the left.
  \
  *AP sentence:* "The Euler approximation is an underestimate because $(dif^2 y)/(dif x^2) > 0$ on this interval, so the solution curve is concave up and lies above the tangent line segments of Euler's method."
]

To find the concavity, find $(dif^2 y)/(dif x^2)$ from the equation as in Lesson 5 of Handout 7: differentiate both sides with respect to $x$ (every derivative of an expression in $y$ gets a factor $(dif y)/(dif x)$), then replace $(dif y)/(dif x)$ by the right side of the equation.

#example("8.1", [An underestimate])[
  In Example 7.1, $(dif y)/(dif x) = x + y$ and $f(0) = 1$, and Euler's method with two steps of $0.5$ gave $f(1) approx 2.5$. Is this an overestimate or an underestimate?

  #sol[ Differentiate: $(dif^2 y)/(dif x^2) = 1 + (dif y)/(dif x) = 1 + x + y$.
  \
  For $x >= 0$ and $y > 0$ the slope $x + y$ is positive. So on the stretch $0 <= x <= 1$ both the solution and the Euler path rise from $y = 1$ and keep $y >= 1$. Then $1 + x + y > 0$ at every point they pass through. The solution is concave up, so $2.5$ is an *underestimate*. This agrees with the exact value $2e - 2 approx 3.437$.]
]

#example("8.2", [An overestimate])[
  Let $y = f(x)$ solve $(dif y)/(dif x) = 2 - y$ with $f(0) = 0$. (a) Use Euler's method with two steps of $0.5$ to approximate $f(1)$. (b) Is it an overestimate or an underestimate? (c) Check with the exact solution.

  #sol[ (a) At $(0, 0)$ the slope is $2$, so $Delta y = 1$ and the next point is $(0.5, 1)$. There the slope is $2 - 1 = 1$, so $Delta y = 0.5$ and the next point is $(1, 1.5)$. So $f(1) approx 1.5$.
  \
  (b) $(dif^2 y)/(dif x^2) = -(dif y)/(dif x) = -(2 - y) = y - 2$. The line $y = 2$ is an equilibrium solution, and the solution starting at $y = 0$ never crosses it, so it stays below $2$. The Euler path also stays below $2$ (its values are $0$, $1$, $1.5$). So $(dif^2 y)/(dif x^2) = y - 2 < 0$ on the whole stretch: the curves are concave down, and $1.5$ is an *overestimate*.
  \
  (c) Separate: $display(1/(2 - y)) dif y = dif x$, so $-ln abs(2 - y) = x + C$. With $f(0) = 0$ this gives $y = 2 - 2e^(-x)$, so $f(1) = 2 - 2e^(-1) approx 1.264$. Indeed $1.5$ is too big.]
]

The rule needs *one* sign on the *whole* stretch. If the concavity changes inside the stretch, some steps are too high and others too low, and concavity alone cannot tell which effect wins.

#example("8.3", [When concavity cannot decide])[
  Let $(dif y)/(dif x) = x^2$ with $y(-1) = 0$. Use Euler's method with two steps of $1$ to approximate $y(1)$. Can concavity tell whether it is too big or too small?

  #sol[ At $(-1, 0)$ the slope is $1$, so the next point is $(0, 1)$. There the slope is $0$, so the next point is $(1, 1)$. So $y(1) approx 1$.
  \
  $(dif^2 y)/(dif x^2) = 2x$, which is negative for $x < 0$ and positive for $x > 0$. The curve is concave down on the first step and concave up on the second. So concavity *cannot* decide. We must compute: the exact solution is $y = display((x^3 + 1)/3)$, so $y(1) = display(2/3)$, and here the estimate $1$ happens to be too big.]
]

#check("8.1")[
  Find $(dif^2 y)/(dif x^2)$ and decide whether the Euler estimate is an overestimate or an underestimate. Give a reason.
  + $(dif y)/(dif x) = x + y$, $y(0) = 2$. Two steps of $0.5$ gave $y(1) approx 4.75$ (Check 7.1, item 1).
  + $(dif y)/(dif x) = -y$, $y(0) = 4$. Two steps of $0.5$ gave $y(1) approx 1$ (Check 7.2, item 2).
  + $(dif y)/(dif x) = -x/y$, $y(0) = 2$. First find the Euler estimate of $y(1)$ with two steps of $0.5$.
  + $(dif y)/(dif x) = y^2$, $y(0) = 1$. Two steps of $0.2$ gave $y(0.4) approx 1.488$ (Check 7.3, item 1).
  + $(dif y)/(dif x) = cos x$, $y(0) = 0$. Without computing, can concavity decide whether an Euler estimate of $y(3)$ is too big or too small? What about an estimate of $y(6)$?
]

== How the error shrinks when the step size shrinks

In Example 7.3 the smaller step gave a better estimate. How much better? We compare three step sizes for two equations whose exact solutions we know.

#example("8.4", [A table of errors])[
  Approximate $y(1)$ with Euler's method for (i) $(dif y)/(dif x) = 2x$, $y(0) = 0$ (exact $y = x^2$, so $y(1) = 1$), and (ii) $(dif y)/(dif x) = y$, $y(0) = 1$ (exact $y = e^x$, so $y(1) = e approx 2.718$), with $Delta x = 0.5$, $0.25$, and $0.1$.

  #sol[ (i) Each step adds $Delta y = 2x_n Delta x$. With $Delta x = 0.1$ (ten steps) the total is
  $ 0.2 (0 + 0.1 + 0.2 + dots.h + 0.9) = 0.2 dot 4.5 = 0.9. $
  The same work gives $0.5$ for $Delta x = 0.5$ and $0.75$ for $Delta x = 0.25$.
  \
  (ii) Each step multiplies $y$ by $1 + Delta x$ (Example 7.3). So the estimates are $1.5^2 = 2.25$, $1.25^4 approx 2.441$, and $1.1^10 approx 2.594$.]
  #grid(columns: (1fr, 37%), column-gutter: 12pt, align: horizon, [
  #set par(justify: false)
  #align(center, table(
    columns: 5,
    align: center + horizon,
    inset: (x: 6pt, y: 5pt),
    stroke: 0.5pt + rgb("#9aa7b4"),
    fill: (x, y) => if y == 0 { accent-light } else { none },
    [$Delta x$], [(i) estimate], [(i) error], [(ii) estimate], [(ii) error],
    [$0.5$], [$0.5$], [$0.5$], [$2.25$], [$0.468$],
    [$0.25$], [$0.75$], [$0.25$], [$2.441$], [$0.277$],
    [$0.1$], [$0.9$], [$0.1$], [$2.594$], [$0.125$],
  ))
  In (i) the error equals the step size exactly. In (ii) halving the step from $0.5$ to $0.25$ cuts the error from $0.468$ to $0.277$, roughly in half. Every estimate is too small, as the concavity predicts: $(dif^2 y)/(dif x^2) = 2 > 0$ in (i), and $(dif^2 y)/(dif x^2) = y > 0$ in (ii).
  ], fig("p08_error", width: 100%, caption: [Equation (ii) against $y = e^x$: steps of $0.5$ (red), $0.25$ (orange), and $0.1$ (green).]))
]

#keybox(title: "Step size and error")[
  For Euler's method, the error at a fixed $x$ is roughly *proportional to the step size*. Cut $Delta x$ in half and the error is roughly cut in half, but you do twice as many steps. With any fixed step size the error does not become $0$.
]

#check("8.2")[
  + $(dif y)/(dif x) = 2x$, $y(0) = 0$. Use five steps of $0.2$ to approximate $y(1)$. Find the error. Does it fit the table?
  + For the same equation, predict the error of $y(1)$ for $Delta x = 0.01$. How many steps are needed to make the error $0.001$?
  + #calc $(dif y)/(dif x) = y$, $y(0) = 1$. Use five steps of $0.2$ to approximate $y(1)$. Find the error, and say where it fits in the table.
  + $(dif y)/(dif x) = -2y$, $y(0) = 1$. Approximate $y(1)$ with $Delta x = 0.5$ and with $Delta x = 0.25$. The exact value is $e^(-2) approx 0.135$. Find both errors.
  + True or false: "Doubling the number of steps always cuts the error *exactly* in half." Use the table of Example 8.4 to explain.
]

== The tangent line, Euler's method, and the exact solution

A tangent line approximation is Euler's method with *one* step. When the equation is separable, we can also find the exact value and compare all three.

#example("8.5", [Three answers to one question])[
  Let $y = f(x)$ solve $(dif y)/(dif x) = x y$ with $f(0) = 2$. Approximate $f(1)$ with (a) the tangent line at $x = 0$, (b) Euler's method with two steps of $0.5$. (c) Find the exact value. (d) Explain the order of the three numbers.

  #sol[ (a) The slope at $(0, 2)$ is $0 dot 2 = 0$. The tangent line is $y = 2$, so $f(1) approx 2$.
  \
  (b) At $(0, 2)$ the slope is $0$, so the next point is $(0.5, 2)$. There the slope is $0.5 dot 2 = 1$, so $Delta y = 0.5$ and the next point is $(1, 2.5)$. So $f(1) approx 2.5$.
  \
  (c) Separate: $display(1/y) dif y = x dif x$, so $ln abs(y) = display(x^2/2) + C$ and $y = A e^(x^2/2)$. With $f(0) = 2$, $A = 2$. So $f(1) = 2 e^(1/2) = 2 sqrt(e) approx 3.297$.
  \
  (d) $(dif^2 y)/(dif x^2) = y + x (dif y)/(dif x) = y + x^2 y = y(1 + x^2)$, which is positive because $y > 0$ here. The curve is concave up, so both estimates are too small. The tangent line keeps the starting slope $0$ the whole way. Euler's method updates the slope halfway, so it does better: $2 < 2.5 < 3.297$.]
]

#check("8.3")[
  Let $y = f(x)$ solve $(dif y)/(dif x) = 3 - y$ with $f(0) = 1$.
  + Use the tangent line at $x = 0$ to approximate $f(1)$.
  + Use Euler's method with two steps of $0.5$ to approximate $f(1)$. (Compare Check 7.1, item 2.)
  + Find $(dif^2 y)/(dif x^2)$. Are the estimates in items 1 and 2 too big or too small? Explain.
  + Find the exact solution by separation of variables and evaluate $f(1)$. Put the three values in order.
]

== A full AP-style free-response question

On the AP exam, Euler's method usually comes inside a longer question with several parts. Here is a complete example, with the work that earns the points.

#example("8.6", [AP-style walk-through])[
  Let $y = f(x)$ be the particular solution of the differential equation $(dif y)/(dif x) = x(y + 1)$ with $f(1) = 1$.
  \
  (a) Write an equation for the line tangent to the graph of $f$ at $x = 1$. Use it to approximate $f(1.2)$.
  \
  (b) Use Euler's method, starting at $x = 1$, with two steps of equal size, to approximate $f(1.2)$.
  \
  (c) Find $(dif^2 y)/(dif x^2)$ in terms of $x$ and $y$. Is the approximation in part (b) an overestimate or an underestimate? Explain.
  \
  (d) Find $y = f(x)$, the particular solution with $f(1) = 1$.

  #sol[ (a) The slope at $(1, 1)$ is $1 dot (1 + 1) = 2$. The tangent line is $y = 1 + 2(x - 1)$, so $f(1.2) approx 1 + 2(0.2) = 1.4$.
  \
  (b) Two equal steps from $1$ to $1.2$: $Delta x = 0.1$.
  #etable(
    ([$0$], [$1$], [$1$], [$1(1 + 1) = 2$], [$0.2$]),
    ([$1$], [$1.1$], [$1.2$], [$1.1(2.2) = 2.42$], [$0.242$]),
    ([$2$], [$1.2$], [$1.442$], [], []),
  )
  So $f(1.2) approx 1.442$.
  \
  (c) Product rule, with the derivative of $y + 1$ equal to $(dif y)/(dif x)$:
  $ (dif^2 y)/(dif x^2) = (y + 1) + x (dif y)/(dif x) = (y + 1) + x^2 (y + 1) = (y + 1)(1 + x^2). $
  For $x > 0$ and $y > -1$ the slope $x(y + 1)$ is positive, so the solution and the Euler path rise from $y = 1$ and keep $y >= 1$ on $1 <= x <= 1.2$. There $(y + 1)(1 + x^2) > 0$. The approximation is an *underestimate* because $(dif^2 y)/(dif x^2) > 0$ on this interval, so the solution curve is concave up and lies above the tangent line segments of Euler's method.
  \
  (d) Separate: $display(1/(y + 1)) dif y = x dif x$. Integrate: $ln abs(y + 1) = display(x^2/2) + C$. Use $f(1) = 1$: $ln 2 = display(1/2) + C$, so $C = ln 2 - display(1/2)$. Near the point $(1, 1)$, $y + 1 > 0$, so
  $ y + 1 = e^(x^2/2 + ln 2 - 1/2) = 2 e^((x^2 - 1)/2), quad "so" quad f(x) = 2 e^((x^2 - 1)/2) - 1. $
  Then $f(1.2) = 2e^(0.22) - 1 approx 1.492$. As part (c) predicts, both estimates are too small, and Euler's method is closer: $1.4 < 1.442 < 1.492$.]
]

#tipbox(title: "What earns the points")[
  - Tangent line: the slope from the equation, and the equation of the line.
  - Euler: show both steps (the two slopes and the two $Delta y$'s), not only the final number.
  - Second derivative: $(dif y)/(dif x)$ replaced, so the answer uses only $x$ and $y$; then a sentence that names the sign of $(dif^2 y)/(dif x^2)$, the concavity, and over or under.
  - Separation: separate correctly, antiderivatives, use the initial condition for $C$, solve for $y$.
]

#warnbox[
  - *Deciding from the first derivative.* Whether the curve rises or falls does not decide over or under. The *second* derivative (concavity) decides.
  - *Turning the rule around.* Concave up means the curve lies *above* its tangent lines, so the estimate is too *small*.
  - *Checking the sign at one point only.* You need the sign of $(dif^2 y)/(dif x^2)$ on the whole stretch that the curve and the Euler path pass through.
  - *Leaving $(dif y)/(dif x)$ in $(dif^2 y)/(dif x^2)$, or losing the chain rule factor.* The derivative of $y^2$ is $2y (dif y)/(dif x)$, and then $(dif y)/(dif x)$ is replaced by the equation.
  - *Thinking small steps give the exact answer.* Smaller steps make the error smaller, but it does not become $0$.
]

#practice(8)[
  + Let $(dif y)/(dif x) = 3y$ with $y(0) = 2$. Use Euler's method with two steps of $0.5$ to approximate $y(1)$. Find $(dif^2 y)/(dif x^2)$ and decide whether the estimate is too big or too small.
  + Let $(dif y)/(dif x) = 1 - y$ with $y(0) = 0$. Use two steps of $0.5$ to approximate $y(1)$. Is it an overestimate or an underestimate? Check with the exact value $1 - e^(-1) approx 0.632$.
  + Let $(dif y)/(dif x) = y^2$ with $y(0) = 1$. Use two steps of $0.25$ to approximate $y(0.5)$. Decide over or under, then compare with the exact solution $y = display(1/(1 - x))$.
  + Let $(dif y)/(dif x) = y - 3$ with $y(0) = 1$. Use two steps of $0.5$ to approximate $y(1)$. Decide over or under. (Hint: $y = 3$ is an equilibrium solution.)
  + Let $(dif y)/(dif x) = 2x + 1$ with $y(0) = 0$. Approximate $y(1)$ with $Delta x = 0.5$ and with $Delta x = 0.25$, find both errors, and predict the estimate for $Delta x = 0.1$.
  + Let $(dif y)/(dif x) = 2x y$ with $f(0) = 1$. Use two steps of $0.5$ to approximate $f(1)$. Decide over or under, and find the exact value by separation of variables.
  + Let $(dif y)/(dif x) = x/y$ with $y(0) = 2$. Two steps of $0.5$ give $y(1) approx 2.125$. Show that $(dif^2 y)/(dif x^2) = display((y^2 - x^2)/y^3)$ and decide over or under. (The exact value is $sqrt(5) approx 2.236$.)
  + Let $(dif y)/(dif x) = x^2 - 4$. (a) An Euler estimate is made with steps to the right from $x = 0.5$ to $x = 2$. Over or under? (b) What if the steps go from $x = -1$ to $x = 2$?
  + Let $y = f(x)$ solve $(dif y)/(dif x) = 1 + y^2$ with $f(0) = 1$. (a) Approximate $f(0.2)$ with the tangent line at $x = 0$. (b) Approximate $f(0.2)$ with two Euler steps of $0.1$. (c) Explain why both are too small. (d) #calc The exact solution is $y = tan(x + display(pi/4))$. Find $f(0.2)$.
  + Let $(dif y)/(dif x) = 2x$ with $y(0) = 0$. Show that Euler's method with $n$ equal steps from $x = 0$ to $x = 1$ gives $y(1) approx 1 - display(1/n)$, so the error is exactly $Delta x$. (Use $0 + 1 + 2 + dots.h + (n - 1) = display((n(n - 1))/2)$.)
  + *AP style.* Let $y = f(x)$ solve $(dif y)/(dif x) = 2 - y$ with $f(0) = 1$. Euler's method with two steps of equal size gives an approximation of $f(1)$. Which is true?
    #choices2([$1.75$, an overestimate], [$1.75$, an underestimate], [$1.5$, an overestimate], [$1.5$, an underestimate])
  + *AP style.* For a certain differential equation, Euler's method with $Delta x = 0.1$ estimates $y(2)$ with an error of about $0.12$. With $Delta x = 0.05$, the error is closest to
    #choices([$0.24$], [$0.12$], [$0.06$], [$0.01$])
  + *AP style.* Let $y = f(x)$ be the particular solution of $(dif y)/(dif x) = x y^2$ with $f(1) = 1$. (a) Use the tangent line at $x = 1$ to approximate $f(1.2)$. (b) Use Euler's method, starting at $x = 1$, with two steps of equal size to approximate $f(1.2)$. (c) Find $(dif^2 y)/(dif x^2)$ in terms of $x$ and $y$, and decide whether the estimate in (b) is too big or too small. (d) Find the particular solution $y = f(x)$, and use it to find $f(1.2)$.
]
