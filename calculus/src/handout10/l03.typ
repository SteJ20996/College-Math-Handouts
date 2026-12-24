#import "tpl.typ": *

#lesson(3, [Second Derivatives of Parametric Equations], [Goal: find the second derivative $(dif^2 y)/(dif x^2)$ of a parametric curve, use it to decide where the curve is concave up or concave down, and answer AP-style questions that ask for the slope, the tangent line, and the concavity at a point.], newpage: false)

== A formula for the second derivative

In Lesson 2 we found the slope of a parametric curve $x = x(t)$, $y = y(t)$:
$ (dif y)/(dif x) = (display((dif y)/(dif t)))/(display((dif x)/(dif t))), quad "provided" (dif x)/(dif t) != 0. $
The slope was usually a function of $t$, not of $x$. Now we want the *second derivative* $(dif^2 y)/(dif x^2)$. As in Handout 3, it is the derivative of the slope, and it tells us about *concavity*: the curve is concave up where $(dif^2 y)/(dif x^2) > 0$ and concave down where $(dif^2 y)/(dif x^2) < 0$ (Handout 5).

The second derivative is the derivative of $(dif y)/(dif x)$ *with respect to $x$*. But $(dif y)/(dif x)$ is written in terms of $t$. So we use the chain rule again, exactly as in Lesson 2. For any quantity $u$ that depends on $t$, the chain rule (see the Toolkit) says
$ (dif u)/(dif t) = (dif u)/(dif x) dot (dif x)/(dif t), quad "so" quad (dif u)/(dif x) = (display((dif u)/(dif t)))/(display((dif x)/(dif t))). $
With $u = y$ this is the slope formula of Lesson 2. Now take $u = (dif y)/(dif x)$, the slope itself. Then $(dif u)/(dif x)$ is the second derivative.

#defbox(title: "Second derivative of a parametric curve")[
  #set par(justify: false)
  If $x = x(t)$ and $y = y(t)$ are twice differentiable and $(dif x)/(dif t) != 0$, then
  $ (dif^2 y)/(dif x^2) = (display((dif)/(dif t) ((dif y)/(dif x))))/(display((dif x)/(dif t))). $
  In words: *differentiate the slope with respect to $t$, then divide by $(dif x)/(dif t)$.* The division is needed because we want the derivative with respect to $x$, not with respect to $t$.
]

#keybox(title: "Four steps for the second derivative")[
  #set par(justify: false)
  + Find $(dif x)/(dif t)$ and $(dif y)/(dif t)$.
  + Find the slope $(dif y)/(dif x)$ as a function of $t$, and simplify it.
  + Differentiate the slope with respect to $t$: find $(dif)/(dif t) ((dif y)/(dif x))$.
  + Divide the result of Step 3 by $(dif x)/(dif t)$ from Step 1.
]

#example("3.1", [Using the four steps])[
  Find $(dif^2 y)/(dif x^2)$ for each curve. (a) $x = t + 1$, $y = t^2 - 3t$. #h(1em) (b) $x = t^2$, $y = t^3$, for $t != 0$.

  #sol[ (a) *Step 1.* $(dif x)/(dif t) = 1$ and $(dif y)/(dif t) = 2t - 3$. \
  *Step 2.* $(dif y)/(dif x) = display((2t - 3)/1) = 2t - 3$. \
  *Step 3.* $(dif)/(dif t) (2t - 3) = 2$. \
  *Step 4.* $(dif^2 y)/(dif x^2) = display(2/1) = 2$.
  \
  *Check by eliminating the parameter.* Here $t = x - 1$, so $y = (x - 1)^2 - 3(x - 1)$, a parabola that opens up. Its second derivative with respect to $x$ is $2$. The two answers agree.

  (b) *Step 1.* $(dif x)/(dif t) = 2t$ and $(dif y)/(dif t) = 3t^2$. \
  *Step 2.* $(dif y)/(dif x) = display((3t^2)/(2t)) = display(3/2) t$. \
  *Step 3.* $(dif)/(dif t) (display(3/2) t) = display(3/2)$. \
  *Step 4.* Divide by $(dif x)/(dif t) = 2t$:
  $ (dif^2 y)/(dif x^2) = (3/2)/(2t) = 3/(4t). $
  *Check.* For $t > 0$ we have $t = sqrt(x) = x^(1/2)$, so $y = t^3 = x^(3/2)$. Then $(dif y)/(dif x) = display(3/2) x^(1/2)$ and $(dif^2 y)/(dif x^2) = display(3/4) x^(-1/2) = display(3/(4 sqrt(x))) = display(3/(4t))$. The answers agree.]
]

#warnbox(title: "Two wrong formulas")[
  #set par(justify: false)
  - $(dif^2 y)/(dif x^2)$ is *not* $display((display((dif^2 y)/(dif t^2)))/(display((dif^2 x)/(dif t^2))))$. In Example 3.1(b) this gives $display((6t)/2) = 3t$. At $t = 1$ that is $3$, but the true value is $display(3/4)$.
  - $(dif^2 y)/(dif x^2)$ is *not* $(dif)/(dif t) ((dif y)/(dif x))$ alone. In Example 3.1(b) this gives $display(3/2)$ at every $t$. Step 3 is not the end: you must still divide by $(dif x)/(dif t)$.
  In Example 3.1(a) the second mistake gives the right answer only because $(dif x)/(dif t) = 1$. Do not count on that.
]

#check("3.1")[
  Find $(dif^2 y)/(dif x^2)$ in terms of $t$.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $x = t - 2$, $y = t^3$
    + $x = 3t$, $y = t^2 + 5t$
  ],
  [
    #set enum(start: 3)
    + $x = t^2$, $y = 4t$, for $t > 0$
    + $x = t^3$, $y = t^2$, for $t != 0$
  ])
]

== Curves with $ln t$, $e^t$, sine, and cosine

The four steps do not change when the functions get harder. Step 3 is usually the longest step, since it may need the quotient rule or the chain rule. Simplify the slope in Step 2 first. A simpler slope makes Step 3 easier.

#example("3.2", [A logarithm and an exponential])[
  Find $(dif^2 y)/(dif x^2)$. (a) $x = 2t$, $y = ln t$, for $t > 0$. #h(1em) (b) $x = e^t$, $y = e^(2t) - t$.

  #sol[ (a) $(dif x)/(dif t) = 2$ and $(dif y)/(dif t) = display(1/t)$, so $(dif y)/(dif x) = display((1/t)/2 = 1/(2t))$. Write it as $display(1/2) t^(-1)$. Then
  $ (dif)/(dif t) (1/2 t^(-1)) = -1/2 t^(-2) = -1/(2t^2), quad quad (dif^2 y)/(dif x^2) = (-1/(2t^2))/2 = -1/(4t^2). $
  *Check.* $t = display(x/2)$, so $y = ln(display(x/2))$, $(dif y)/(dif x) = display(1/x)$ and $(dif^2 y)/(dif x^2) = display(-1/x^2) = display(-1/(4t^2))$.

  (b) $(dif x)/(dif t) = e^t$ and $(dif y)/(dif t) = 2e^(2t) - 1$. Divide each term by $e^t$:
  $ (dif y)/(dif x) = (2e^(2t) - 1)/e^t = 2e^t - e^(-t). $
  Then $(dif)/(dif t) (2e^t - e^(-t)) = 2e^t + e^(-t)$, and
  $ (dif^2 y)/(dif x^2) = (2e^t + e^(-t))/e^t = 2 + e^(-2t). $
  *Check.* $t = ln x$, so $y = x^2 - ln x$, $(dif y)/(dif x) = 2x - display(1/x)$ and $(dif^2 y)/(dif x^2) = 2 + display(1/x^2) = 2 + e^(-2t)$.]
]

#example("3.3", [The unit circle])[
  Find $(dif^2 y)/(dif x^2)$ for the circle $x = cos t$, $y = sin t$, where $sin t != 0$.

  #sol[ *Step 1.* $(dif x)/(dif t) = -sin t$ and $(dif y)/(dif t) = cos t$. \
  *Step 2.* $(dif y)/(dif x) = display((cos t)/(-sin t)) = display(-(cos t)/(sin t))$. (This is $-cot t$, as in Lesson 2.)
  \
  *Step 3.* Use the quotient rule, then $sin^2 t + cos^2 t = 1$:
  $ (dif)/(dif t) (-(cos t)/(sin t)) = -((sin t)(-sin t) - (cos t)(cos t))/(sin^2 t) = (sin^2 t + cos^2 t)/(sin^2 t) = 1/(sin^2 t). $
  *Step 4.* Divide by $(dif x)/(dif t) = -sin t$:
  $ (dif^2 y)/(dif x^2) = (1/(sin^2 t))/(-sin t) = -1/(sin^3 t) = -csc^3 t. $]
]

#check("3.2")[
  Find $(dif^2 y)/(dif x^2)$ in terms of $t$.
  + $x = 4t$, $y = e^(2t)$
  + $x = t^2$, $y = ln t$, for $t > 0$
  + $x = e^t$, $y = t e^t$
  + $x = 2 cos t$, $y = 3 sin t$, where $sin t != 0$
]

== Concavity of a parametric curve

The curve is *concave up* at a $t$-value where $(dif^2 y)/(dif x^2) > 0$, and *concave down* where $(dif^2 y)/(dif x^2) < 0$. To find the $t$-intervals of concavity, find where $(dif^2 y)/(dif x^2)$ is positive and where it is negative, as in Handout 5. The new point is that the sign depends on *two* things: the sign of Step 3 and the sign of $(dif x)/(dif t)$.

#example("3.4", [Concavity on $t$-intervals])[
  Let $x = t^2 + 1$ and $y = t^3 - 3t$. For which values of $t$ is the curve concave up? Concave down?

  #grid(columns: (1fr, 33%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  #sol[ $(dif x)/(dif t) = 2t$ and $(dif y)/(dif t) = 3t^2 - 3$. For $t != 0$, split the slope into two terms:
  $ (dif y)/(dif x) = (3t^2 - 3)/(2t) = 3/2 t - 3/(2t). $
  Differentiate with respect to $t$:
  $ (dif)/(dif t) ((dif y)/(dif x)) = 3/2 + 3/(2t^2) = (3t^2 + 3)/(2t^2). $
  Then divide by $(dif x)/(dif t) = 2t$:
  $ (dif^2 y)/(dif x^2) = (3t^2 + 3)/(2t^2 dot 2t) = (3(t^2 + 1))/(4t^3). $]
  ], fig("p03_concave", width: 100%, caption: [The curve of Example 3.4 for $-2 <= t <= 2$, with the direction of increasing $t$.]))
  The top, $3(t^2 + 1)$, is always positive. So the sign of $(dif^2 y)/(dif x^2)$ is the sign of $t^3$, which is the sign of $t$. The curve is *concave up for $t > 0$* and *concave down for $t < 0$*. At $t = 0$ the curve is at $(1, 0)$, where $(dif x)/(dif t) = 0$ and $(dif y)/(dif t) = -3 != 0$: a vertical tangent (Lesson 2), and $(dif^2 y)/(dif x^2)$ does not exist there.
]

#tipbox(title: [Watch the sign of $(dif x)/(dif t)$])[
  #set par(justify: false)
  In Example 3.4, Step 3 gave $display((3t^2 + 3)/(2t^2))$, which is positive for every $t != 0$. Yet the curve is concave down for $t < 0$. The sign changed in Step 4, when we divided by $(dif x)/(dif t) = 2t < 0$. When $(dif x)/(dif t) < 0$, the point moves to the *left* as $t$ increases, and the sign of Step 3 is flipped. Never decide concavity from Step 3 alone.
]

Look again at the circle in Example 3.3. For $0 < t < pi$ the point $(cos t, sin t)$ is on the top half, $sin t > 0$, and $(dif^2 y)/(dif x^2) = display(-1/(sin^3 t)) < 0$: the top half is concave down. For $pi < t < 2 pi$ the point is on the bottom half, $sin t < 0$, and $(dif^2 y)/(dif x^2) > 0$: the bottom half is concave up. This matches the picture of a circle.

#check("3.3")[
  + For $x = t^2$, $y = t^3$ (Example 3.1(b)), is the curve concave up or concave down at $t = 2$? At $t = -1$?
  + Let $x = t + 1$ and $y = t^3 - 6t^2$. Find $(dif^2 y)/(dif x^2)$, and find the $t$-intervals where the curve is concave up and where it is concave down.
  + Let $x = e^t$ and $y = e^(-t)$. Show that the curve is concave up for every $t$.
  + Let $x = 1 - t^2$ and $y = t^3$. Find $(dif^2 y)/(dif x^2)$, and find the $t$-intervals where the curve is concave up and where it is concave down.
]

== AP-style questions: slope, tangent line, and concavity

On the AP exam the second derivative often comes as the last part of a question about one point of a curve: find the slope, write the tangent line, then decide the concavity there. Sometimes the question gives $(dif y)/(dif x)$ already, and you only do Steps 3 and 4.

#example("3.5", [Slope, tangent line, and concavity at a point])[
  A curve is given by $x = t^2 - 2t$, $y = t^3 + t$. (a) Find the value of $t$ at the point $(3, -2)$. (b) Find the slope there and an equation of the tangent line. (c) Is the curve concave up or concave down at $(3, -2)$?

  #grid(columns: (1fr, 30%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  #sol[ (a) Solve $t^2 - 2t = 3$: $(t - 3)(t + 1) = 0$, so $t = 3$ or $t = -1$. Then $y(3) = 27 + 3 = 30$, but $y(-1) = -1 - 1 = -2$. So $t = -1$.]
  ], fig("p03_tangent", width: 100%, caption: [The curve of Example 3.5 for $-1.8 <= t <= -0.2$ and its tangent line at $(3, -2)$.]))
  (b) $(dif x)/(dif t) = 2t - 2$ and $(dif y)/(dif t) = 3t^2 + 1$. At $t = -1$ these are $-4$ and $4$, so the slope is $display(4/(-4)) = -1$. The tangent line is
  $ y + 2 = -(x - 3). $
  (c) The slope is $(dif y)/(dif x) = display((3t^2 + 1)/(2t - 2))$. By the quotient rule,
  $ (dif)/(dif t) ((dif y)/(dif x)) = ((6t)(2t - 2) - (3t^2 + 1)(2))/((2t - 2)^2) = (6t^2 - 12t - 2)/((2t - 2)^2). $
  At $t = -1$ this is $display((6 + 12 - 2)/16) = 1$. Divide by $(dif x)/(dif t) = -4$: $(dif^2 y)/(dif x^2) = display(-1/4) < 0$. The curve is *concave down* at $(3, -2)$. Step 3 gave a positive number, but $(dif x)/(dif t) < 0$ flipped the sign, as in the tip above. In the figure the curve lies below its tangent line, as a concave down curve should.
]

#example("3.6", [When the slope is given])[
  (a) A curve has $(dif y)/(dif x) = t^2 + display(1/t)$ and $(dif x)/(dif t) = 2t$, for $t > 0$. Find $(dif^2 y)/(dif x^2)$, and decide the concavity at $t = 1$.

  (b) A curve has $(dif x)/(dif t) = e^t$ and $(dif y)/(dif x) = t^2 - 4t$. For which $t$ is the curve concave down?

  #sol[ (a) Only Steps 3 and 4 are left. $(dif)/(dif t) (t^2 + t^(-1)) = 2t - t^(-2) = 2t - display(1/t^2)$. Divide by $2t$:
  $ (dif^2 y)/(dif x^2) = (2t - 1/t^2)/(2t) = 1 - 1/(2t^3). $
  At $t = 1$ this is $1 - display(1/2) = display(1/2) > 0$, so the curve is concave up there.

  (b) $(dif)/(dif t) (t^2 - 4t) = 2t - 4$, so $(dif^2 y)/(dif x^2) = display((2t - 4)/e^t)$. Since $e^t > 0$ for every $t$, the sign is the sign of $2t - 4$. The curve is concave down for $t < 2$ (and concave up for $t > 2$).]
]

#check("3.4")[
  + A curve has $(dif y)/(dif x) = 3t^2 - t$ and $(dif x)/(dif t) = 2$. Find $(dif^2 y)/(dif x^2)$ at $t = 1$.
  + A curve has $(dif y)/(dif x) = ln t$ and $(dif x)/(dif t) = t^2$, for $t > 0$. Show that the curve is concave up for every $t > 0$.
  + The curve $x = t^2 - 1$, $y = t^3 - t$ passes through the origin at $t = 1$ and at $t = -1$ (Lesson 2). Find $(dif^2 y)/(dif x^2)$ at each of these $t$-values, and decide the concavity for each pass.
  + Let $x = sin t$ and $y = cos(2t)$, for $0 < t < display(pi/2)$. Find $(dif^2 y)/(dif x^2)$. Then use $cos(2t) = 1 - 2 sin^2 t$ to eliminate the parameter and check your answer.
]

#warnbox[
  - *Using a point instead of a $t$-value.* If the question gives a point $(x, y)$, first find the value of $t$ that gives *both* coordinates, then substitute that $t$.
  - *Using a wrong formula.* $(dif^2 y)/(dif x^2)$ is not $display((display((dif^2 y)/(dif t^2)))/(display((dif^2 x)/(dif t^2))))$, and it is not Step 3 alone. Differentiate the slope with respect to $t$, then divide by $(dif x)/(dif t)$.
  - *Dividing by the wrong thing in Step 4.* Divide by $(dif x)/(dif t)$, not by $(dif y)/(dif t)$ and not by $(dif^2 x)/(dif t^2)$.
  - *Not simplifying the slope first.* $display((2e^(2t) - 1)/e^t)$ is easier to differentiate as $2e^t - e^(-t)$. A long quotient rule is a common place for sign errors.
  - *Deciding concavity from Step 3 alone.* When $(dif x)/(dif t) < 0$, Step 4 flips the sign. Look at the sign of the final answer.
]

#practice(3)[
  + Find $(dif^2 y)/(dif x^2)$ for $x = t + 3$, $y = t^2 - t^3$.
  + Find $(dif^2 y)/(dif x^2)$ for $x = 5t$, $y = t^3$.
  + Find $(dif^2 y)/(dif x^2)$ for $x = ln t$, $y = t^2$, for $t > 0$. Check by eliminating the parameter.
  + Find $(dif^2 y)/(dif x^2)$ for $x = e^(-t)$, $y = e^(2t)$. Check by eliminating the parameter.
  + Find $(dif^2 y)/(dif x^2)$ for $x = t^2 + t$, $y = t^2 - t$, for $t > 0$.
  + For the circle $x = 3 cos t$, $y = 3 sin t$, find $(dif^2 y)/(dif x^2)$ in terms of $t$ and its value at $t = display(pi/2)$. Which point is this, and does the answer fit the picture?
  + Let $x = 2t + 1$ and $y = t^4 - 6t^2$. Find the $t$-intervals where the curve is concave up and where it is concave down.
  + Let $x = 4 - t^2$ and $y = t^3 - 12t$. Find $(dif^2 y)/(dif x^2)$, and find the $t$-intervals where the curve is concave up and where it is concave down.
  + #calc A curve has $(dif y)/(dif x) = e^t + t^2$ and $x = 3t^2 + 1$. Find $(dif^2 y)/(dif x^2)$ at $t = 1$. Give the exact value and a decimal.
  + A curve is given by $x = t^2 + 1$, $y = 2t^3 - 3$. Find the tangent line at the point $(2, -1)$, and decide whether the curve is concave up or concave down there.
  + Show that the cycloid $x = t - sin t$, $y = 1 - cos t$ has $(dif^2 y)/(dif x^2) = display(-1/(1 - cos t)^2)$ for $0 < t < 2 pi$. What does this tell you about the shape of one arch?
  + #block(breakable: false)[*AP style.* A curve is given by $x = 3t^2$ and $y = t^3 + 4$. What is the value of $(dif^2 y)/(dif x^2)$ at $t = 2$?
    #choices([$2$], [$display(1/2)$], [$display(1/12)$], [$display(1/24)$])]
  + *AP style.* A curve is given by $x = t^3 - 3t$ and $y = t^2 + 2t$. (a) Find $(dif y)/(dif x)$ in terms of $t$, and simplify it for $t != plus.minus 1$. (b) Find an equation of the tangent line at $t = 2$. (c) Find $(dif^2 y)/(dif x^2)$ at $t = 2$. Is the curve concave up or concave down there? (d) Find the point where the curve has a vertical tangent line.
]
