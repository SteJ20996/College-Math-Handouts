#import "tpl.typ": *

#lesson(12, [Behaviors of Implicit Relations], [Goal: use implicit derivatives to find horizontal and vertical tangents, concavity, and the high and low points of a curve that is not the graph of one function.])

== Horizontal and vertical tangents

In Handout 3 you used *implicit differentiation* on curves such as $x^2 + y^2 = 25$: differentiate both sides with respect to $x$, treating $y$ as a function of $x$, then solve for $display((d y)/(d x))$. The result is often a fraction whose top and bottom contain both $x$ and $y$:
$ (d y)/(d x) = N/D. $
A *horizontal tangent* has slope $0$. A *vertical tangent* is a vertical line, so its slope is undefined.

#keybox(title: "Horizontal and vertical tangents")[
  Write $display((d y)/(d x) = N/D)$.
  - *Horizontal tangent:* $N = 0$ and $D != 0$.
  - *Vertical tangent:* $D = 0$ and $N != 0$.
  - The point must be *on the curve*: solve the condition together with the equation of the curve.
  - If $N = 0$ and $D = 0$ at the same point, this test gives no answer.
]

#example("12.1", [A circle])[
  Find the points on the circle $x^2 + y^2 = 25$ where the tangent line is horizontal, and where it is vertical.

  #sol[ $2x + 2y display((d y)/(d x)) = 0$, so $display((d y)/(d x) = (-x)/y)$. Here $N = -x$ and $D = y$.
  \
  *Horizontal:* $N = 0$ gives $x = 0$. On the circle, $y^2 = 25$, so $y = plus.minus 5$. The points are $(0, 5)$ and $(0, -5)$, and $D = plus.minus 5 != 0$ there.
  \
  *Vertical:* $D = 0$ gives $y = 0$, so $x = plus.minus 5$. The points are $(5, 0)$ and $(-5, 0)$, and $N != 0$ there.
  \
  This matches the picture of a circle: flat at the top and bottom, straight up and down at the left and right.]
]

#example("12.2", [A tilted ellipse])[
  Find the points on $x^2 + x y + y^2 = 3$ where the tangent line is horizontal or vertical.

  #sol[ Differentiate: $2x + y + x y' + 2y y' = 0$, so $(x + 2y) y' = -(2x + y)$ and
  $ (d y)/(d x) = -(2x + y)/(x + 2y). $
  *Horizontal:* $2x + y = 0$, so $y = -2x$. Then $x^2 - 2x^2 + 4x^2 = 3x^2 = 3$, so $x = plus.minus 1$. The points are $(1, -2)$ and $(-1, 2)$. There $D = x + 2y$ is $-3$ and $3$, not $0$.
  \
  *Vertical:* $x + 2y = 0$, so $x = -2y$. Then $4y^2 - 2y^2 + y^2 = 3y^2 = 3$, so $y = plus.minus 1$. The points are $(-2, 1)$ and $(2, -1)$. There $N = -(2x + y)$ is $3$ and $-3$, not $0$.]
]

#grid(columns: (1fr, 30%), column-gutter: 16pt, align: horizon, [
The figure shows the curve of Example 12.2. At the two red points the curve is flat: these are the highest and lowest points. At the two green points the curve goes straight up and down: these are the points farthest to the left and to the right.

So horizontal tangents tell you where $y$ may be largest or smallest, and vertical tangents tell you where $x$ may be largest or smallest.
], fig("m12_ellipse", width: 100%, caption: [Red: horizontal tangents. #linebreak() Green: vertical tangents.]))

#check("12.1")[
  + Find the points on $x^2 + y^2 = 16$ with a horizontal tangent, and those with a vertical tangent.
  + Find the points on the ellipse $x^2 + 4y^2 = 16$ with a horizontal tangent, and those with a vertical tangent.
  + Find the points on the circle $(x - 1)^2 + (y + 2)^2 = 9$ with a horizontal tangent, and those with a vertical tangent.
  + Find the points on $x^2 - x y + y^2 = 12$ with a horizontal tangent, and those with a vertical tangent.
  + Show that the curve $y^3 - 3y = x$ has no horizontal tangent. Find the points where its tangent is vertical.
]

== The second derivative and concavity

To find $display((d^2 y)/(d x^2))$, differentiate again with respect to $x$. Remember that $y$ is a function of $x$, so the derivative of $y$ is $y'$, and the derivative of $y'$ is $y''$ (Chain Rule). Then replace $y'$ by its formula or its value. As in Lesson 6, $y'' > 0$ at a point means the curve is *concave up* there (it bends upward), and $y'' < 0$ means *concave down*.

#tipbox(title: "Put numbers in early")[
  When you only need $y''$ at one point, differentiate the equation twice, then put in $x$, $y$, and $y'$ at that point. Then solve for $y''$. This is often shorter than finding a general formula.
]

#example("12.3", [Second derivative on a circle])[
  For $x^2 + y^2 = 25$, show that $display((d^2 y)/(d x^2) = -25/y^3)$. Then find the concavity at $(3, 4)$ and at $(3, -4)$.

  #sol[ From Example 12.1, $y' = display((-x)/y)$. Use the Quotient Rule:
  $ y'' = -(1 dot y - x dot y')/y^2 = -(y - x dot ((-x)/y))/y^2 = -(y^2 + x^2)/y^3 = -25/y^3, $
  using $x^2 + y^2 = 25$ in the last step.
  \
  At $(3, 4)$: $y'' = display(-25/64) < 0$, so the curve is concave down (the top half bends down).
  \
  At $(3, -4)$: $y'' = display(25/64) > 0$, so the curve is concave up (the bottom half bends up).]
]

#example("12.4", [Concavity at one point])[
  The point $(1, 1)$ is on the curve $x^2 + x y + y^2 = 3$. Find $y'$ and $y''$ there, and describe the concavity.

  #sol[ Differentiate once: $2x + y + x y' + 2y y' = 0$. At $(1, 1)$: $3 + 3y' = 0$, so $y' = -1$.
  \
  Differentiate again. The derivative of $x y'$ is $y' + x y''$, and the derivative of $2y y'$ is $2(y')^2 + 2y y''$:
  $ 2 + y' + (y' + x y'') + (2(y')^2 + 2y y'') = 0. $
  At $(1, 1)$ with $y' = -1$: $2 - 1 - 1 + y'' + 2 + 2y'' = 0$, so $2 + 3y'' = 0$ and $y'' = -display(2/3)$.
  \
  Since $y'' < 0$, the curve is concave down at $(1, 1)$.]
]

#check("12.2")[
  + For $x^2 + y^2 = 100$, show that $y'' = display(-100/y^3)$. Find the concavity at $(6, 8)$ and at $(6, -8)$.
  + For $y^2 = 4x$, find $y'$ and $y''$ at $(1, 2)$ and at $(1, -2)$.
  + For $x y = 4$, find $y'$ and $y''$ at $(2, 2)$. Is the curve concave up or down there?
  + For $x^2 - x y + y^2 = 3$, find $y'$ and $y''$ at $(-1, 1)$, and describe the concavity.
]

== High and low points of an implicit curve

At a point with a horizontal tangent, the curve may have a peak, a valley, or neither. The Second Derivative Test of Lesson 7 works here too.

#keybox(title: "Second Derivative Test on an implicit curve")[
  Suppose $(a, b)$ is on the curve and $display((d y)/(d x) = 0)$ there.
  - If $display((d^2 y)/(d x^2)) > 0$ at $(a, b)$, the curve is concave up and $y$ has a *relative minimum* there.
  - If $display((d^2 y)/(d x^2)) < 0$ at $(a, b)$, the curve is concave down and $y$ has a *relative maximum* there.
  - Put $y' = 0$ into the second-derivative equation first: many terms drop out.
]

#example("12.5", [Top and bottom of the tilted ellipse])[
  For $x^2 + x y + y^2 = 3$, decide whether $y$ has a relative maximum or minimum at each point with a horizontal tangent, $(1, -2)$ and $(-1, 2)$.

  #sol[ From Example 12.4, $2 + 2y' + 2(y')^2 + (x + 2y) y'' = 0$. Put $y' = 0$:
  $ 2 + (x + 2y) y'' = 0 quad => quad y'' = -2/(x + 2y). $
  At $(1, -2)$: $x + 2y = -3$, so $y'' = display(2/3)$. Since $y' = 0$ and $y'' > 0$, $y$ has a relative minimum there.
  \
  At $(-1, 2)$: $x + 2y = 3$, so $y'' = -display(2/3)$. Since $y' = 0$ and $y'' < 0$, $y$ has a relative maximum there.
  \
  This matches the figure after Example 12.2: $(-1, 2)$ is the highest point and $(1, -2)$ the lowest.]
]

#example("12.6", [AP style])[
  Consider the curve $y^2 = x^3 - 3x + 3$. #h(0.3em) (a) Find $display((d y)/(d x))$. #h(0.3em) (b) Find all points with a horizontal tangent. #h(0.3em) (c) At each one, does $y$ have a relative maximum, a relative minimum, or neither? Justify.

  #sol[ (a) $2y y' = 3x^2 - 3$, so $y' = display((3x^2 - 3)/(2y))$.
  \
  (b) $N = 0$ gives $x = plus.minus 1$. If $x = 1$, then $y^2 = 1$; if $x = -1$, then $y^2 = 5$. The points are $(1, 1)$, $(1, -1)$, $(-1, sqrt(5))$, and $(-1, -sqrt(5))$. None has $y = 0$, so $D != 0$ at each.
  \
  (c) Differentiate $2y y' = 3x^2 - 3$ again: $2(y')^2 + 2y y'' = 6x$. With $y' = 0$ this gives $y'' = display((3x)/y)$. The table below the example shows the result at each point.]
]

#grid(columns: (1fr, 33%), column-gutter: 16pt, align: horizon, [
#vtable(([Point], [$y'' = display((3x)/y)$], [$y$ has a relative]), ([$(1, 1)$], [$3$], [minimum]), ([$(1, -1)$], [$-3$], [maximum]), ([$(-1, sqrt(5))$], [$-display(3/sqrt(5))$], [maximum]), ([$(-1, -sqrt(5))$], [$display(3/sqrt(5))$], [minimum]))

Write one sentence for each point, for example: "At $(1, 1)$, $display((d y)/(d x)) = 0$ and $display((d^2 y)/(d x^2)) = 3 > 0$, so $y$ has a relative minimum there."
], fig("m12_cubic", width: 100%, caption: [The curve $y^2 = x^3 - 3x + 3$ and its four points with a horizontal tangent.]))

#check("12.3")[
  + For the ellipse $x^2 + 4y^2 = 16$, the tangent is horizontal at $(0, 2)$ and $(0, -2)$. Use $y''$ to decide whether $y$ has a relative maximum or minimum at each.
  + The curve $x^2 - x y + y^2 = 12$ has horizontal tangents at $(2, 4)$ and $(-2, -4)$. Decide whether $y$ has a relative maximum or minimum at each, and justify.
  + For $y^3 + y = x^2 - 4x + 6$, find the point with a horizontal tangent and decide whether $y$ has a relative maximum or minimum there.
  + For $y^2 - 2y = x^3 - 3x$, find all points with a horizontal tangent. (One value of $x$ gives no point on the curve.) Decide whether $y$ has a relative maximum or minimum at each.
]

#warnbox[
  - *A point that is not on the curve.* Setting $N = 0$ gives only a condition such as $y = -2x$. Solve it together with the curve's equation.
  - *Forgetting to check $D$.* A horizontal tangent needs $N = 0$ *and* $D != 0$.
  - *Losing the Chain Rule.* The derivative of $y^2$ is $2y y'$, and the derivative of $y'$ is $y''$, not $0$.
  - *Leaving $y'$ in the answer for $y''$.* Replace $y'$ by its formula or its value at the point.
  - *Mixing up the two kinds of tangent.* At a vertical tangent, $x$ (not $y$) may be largest or smallest nearby. A relative maximum or minimum of $y$ is found at a horizontal tangent.
]

#practice(12)[
  + Find the points on $x^2 + y^2 = 49$ with a horizontal tangent, and those with a vertical tangent.
  + Find the points on $9x^2 + y^2 = 36$ with a horizontal tangent, and those with a vertical tangent.
  + Find the points on $(x + 3)^2 + (y - 1)^2 = 16$ with a horizontal tangent, and those with a vertical tangent.
  + Find the points on $x^2 + x y + y^2 = 12$ with a horizontal tangent, and those with a vertical tangent.
  + Show that $y^3 + x y = 2$ has no horizontal tangent, and find the point with a vertical tangent.
  + Find the points on $4x^2 + y^2 - 8x + 4y = 8$ with a horizontal tangent, and those with a vertical tangent.
  + For $x^2 + y^2 = 25$, find the concavity at $(-3, 4)$ and at $(4, -3)$.
  + The point $(1, 2)$ is on $x^3 + y^3 = 9$. Find $y'$ and $y''$ there.
  + The point $(1, 1)$ is on $x^2 - 3x y + y^2 = -1$. Write the tangent line there, and find the concavity.
  + For $y^3 + y = x^2 - 6x + 11$, find the point with a horizontal tangent, and decide whether $y$ has a relative maximum or minimum there.
  + Find the points on $x^2 - x y + y^2 = 27$ with a horizontal tangent. Decide whether $y$ has a relative maximum or minimum at each, and justify.
  + For $y^2 = x^3 - 12x + 20$, find the points with a horizontal tangent and $y > 0$. Decide whether $y$ has a relative maximum or minimum at each.
  + *AP style.* Consider the curve $x^2 y + y^3 = 10$. \ (a) Show that $display((d y)/(d x) = (-2x y)/(x^2 + 3y^2))$. \ (b) Write the tangent line at $(1, 2)$. \ (c) Find the point on the curve with a horizontal tangent. \ (d) Does $y$ have a relative maximum or minimum at that point? Justify. \ (e) Show that the curve has no vertical tangent.
]
