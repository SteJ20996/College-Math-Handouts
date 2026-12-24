#import "tpl.typ": *

#lesson(10, [Derivatives of Polar Curves], [Goal: find the slope, the tangent line, and the horizontal and vertical tangents of a polar curve $r = f(theta)$, and explain what $(dif r)/(dif theta)$ says about motion toward or away from the pole.], newpage: false)

== A polar curve is a parametric curve

In Lesson 9 we sketched polar curves $r = f(theta)$. Now we want their *slopes*. The slope of a curve is always $display((dif y)/(dif x))$, the rate of change of $y$ with respect to $x$, in the $x y$-plane. The key fact is that each point of the curve has
$ x = r cos theta = f(theta) cos theta, quad y = r sin theta = f(theta) sin theta. $
These are parametric equations (Lesson 1) with the parameter $theta$ in place of $t$. So the slope formula of Lesson 2 works, with $theta$ in place of $t$:
$ (dif y)/(dif x) = (display((dif y)/(dif theta)))/(display((dif x)/(dif theta))), quad "provided" (dif x)/(dif theta) != 0. $
Both $x$ and $y$ are *products* of two functions of $theta$, namely $f(theta)$ and $cos theta$ (or $sin theta$). So we need the product rule:
$ (dif x)/(dif theta) = f'(theta) cos theta - f(theta) sin theta, quad (dif y)/(dif theta) = f'(theta) sin theta + f(theta) cos theta. $

#keybox(title: "Slope of a polar curve")[
  #set par(justify: false)
  For the polar curve $r = f(theta)$, write $x = f(theta) cos theta$ and $y = f(theta) sin theta$. Then
  $ (dif y)/(dif x) = (display((dif y)/(dif theta)))/(display((dif x)/(dif theta))) = (f'(theta) sin theta + f(theta) cos theta)/(f'(theta) cos theta - f(theta) sin theta), quad "provided" (dif x)/(dif theta) != 0. $
  Do not memorize the long fraction. Write $x$ and $y$, and use the product rule each time.
]

To find a *tangent line*, you need a point and a slope, both in #box[$x y$-coordinates]. So change the point to #box[$x y$-coordinates] first: $x = f(theta) cos theta$, $y = f(theta) sin theta$. The tangent line is a line in $x$ and $y$, never an equation in $r$ and $theta$.

#example("10.1", [Slope and a tangent line])[
  (a) Find $display((dif y)/(dif x))$ for the circle $r = 3$ at $theta = display(pi/4)$. #h(0.5em) (b) Find the tangent line to the cardioid $r = 1 + cos theta$ at $theta = display(pi/2)$.

  #sol[ (a) Here $f(theta) = 3$, so $x = 3 cos theta$ and $y = 3 sin theta$. Then $display((dif x)/(dif theta)) = -3 sin theta$ and $display((dif y)/(dif theta)) = 3 cos theta$, so
  $ (dif y)/(dif x) = (3 cos theta)/(-3 sin theta) = -cot theta, quad "and at" theta = pi/4: quad (dif y)/(dif x) = -1. $
  *Check with geometry.* The point is $(display((3 sqrt(2))/2), display((3 sqrt(2))/2))$. The radius to it has slope $1$, and a tangent line to a circle is perpendicular to the radius, so its slope is $-1$. #sym.checkmark
  \
  (b) Here $f(theta) = 1 + cos theta$ and $f'(theta) = -sin theta$. At $theta = display(pi/2)$: $f = 1$, $f' = -1$, $cos theta = 0$, $sin theta = 1$.
  $ (dif x)/(dif theta) = (-1)(0) - (1)(1) = -1, quad (dif y)/(dif theta) = (-1)(1) + (1)(0) = -1, quad (dif y)/(dif x) = (-1)/(-1) = 1. $
  The point is $x = 1 dot cos display(pi/2) = 0$, $y = 1 dot sin display(pi/2) = 1$, that is, $(0, 1)$. The tangent line is $y - 1 = 1(x - 0)$, or $y = x + 1$.]
]

#example("10.2", [A tangent line to a spiral])[
  Find the tangent line to the spiral $r = theta$ at $theta = display(pi/2)$.

  #sol[ Here $x = theta cos theta$ and $y = theta sin theta$. By the product rule,
  $ (dif x)/(dif theta) = cos theta - theta sin theta, quad (dif y)/(dif theta) = sin theta + theta cos theta. $
  At $theta = display(pi/2)$: $display((dif x)/(dif theta)) = 0 - display(pi/2) dot 1 = -display(pi/2)$ and $display((dif y)/(dif theta)) = 1 + 0 = 1$. So the slope is $display((dif y)/(dif x)) = display(1/(-pi/2)) = -display(2/pi) approx -0.637$.]
  #grid(columns: (1fr, 32%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  The point is $x = display(pi/2) cos display(pi/2) = 0$ and $y = display(pi/2) sin display(pi/2) = display(pi/2)$, so the tangent line is
  $ y = pi/2 - 2/pi x. $
  The negative slope fits the picture. At this point the spiral moves to the left ($display((dif x)/(dif theta)) < 0$) and up ($display((dif y)/(dif theta)) > 0$), so it falls from left to right.
  ], fig("p10_spiral", width: 100%, caption: [The spiral $r = theta$, $0 <= theta <= 2 pi$, and its tangent line at $theta = display(pi/2)$.]))
]

#check("10.1")[
  + Find $display((dif y)/(dif x))$ for the circle $r = 2$ at $theta = display(pi/3)$.
  + Find $display((dif y)/(dif x))$ for the circle $r = 4 sin theta$ at $theta = display(pi/6)$.
  + Find the tangent line to the spiral $r = theta$ at $theta = pi$.
  + Find the slope and the tangent line of the rose $r = cos 2 theta$ at $theta = display(pi/6)$.
]

== Horizontal and vertical tangents

This works exactly as in Lesson 2, with $theta$ in place of $t$.

#keybox(title: "Horizontal and vertical tangent lines of a polar curve")[
  #set par(justify: false)
  + Write $x = f(theta) cos theta$ and $y = f(theta) sin theta$, and find $display((dif x)/(dif theta))$ and $display((dif y)/(dif theta))$.
  + *Horizontal tangent:* solve $display((dif y)/(dif theta)) = 0$, and check that $display((dif x)/(dif theta)) != 0$ there.
  + *Vertical tangent:* solve $display((dif x)/(dif theta)) = 0$, and check that $display((dif y)/(dif theta)) != 0$ there.
  + If both are $0$ at some $theta$, the slope formula fails. Look at the graph, or look closer.
  + Change each $theta$ you found to a point in #box[$x y$-coordinates].
]

#example("10.3", [The circle $r = 2 sin theta$])[
  Find the points where the circle $r = 2 sin theta$, $0 <= theta < pi$, has a horizontal or a vertical tangent line.

  #sol[ With the double angle and power-reducing identities (Toolkit),
  $ x = 2 sin theta cos theta = sin 2 theta, quad y = 2 sin^2 theta = 1 - cos 2 theta, $
  so $display((dif x)/(dif theta)) = 2 cos 2 theta$ and $display((dif y)/(dif theta)) = 2 sin 2 theta$.
  \
  *Horizontal:* $sin 2 theta = 0$ gives $theta = 0$ or $display(pi/2)$. There $display((dif x)/(dif theta)) = 2$ and $-2$, not $0$. At $theta = 0$, $r = 0$, the pole $(0, 0)$. At $theta = display(pi/2)$, $r = 2$, the point $(0, 2)$.
  \
  *Vertical:* $cos 2 theta = 0$ gives $theta = display(pi/4)$ or $display((3 pi)/4)$. There $display((dif y)/(dif theta)) = 2$ and $-2$, not $0$. Both have $r = sqrt(2)$, which gives the points $(1, 1)$ and $(-1, 1)$.]
  #grid(columns: (1fr, 30%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  *Check.* The circle is $x^2 + (y - 1)^2 = 1$ (Example 9.3), with center $(0, 1)$ and radius $1$. Its bottom and top are $(0, 0)$ and $(0, 2)$, where the tangent lines are horizontal. Its sides are $(plus.minus 1, 1)$, where they are vertical. #sym.checkmark
  ], fig("p10_circle", width: 100%, caption: [Horizontal (green) and vertical (orange) tangent points.]))
]

#example("10.4", [The cardioid $r = 1 + cos theta$])[
  #set par(justify: false)
  Find the points where $r = 1 + cos theta$, $0 <= theta < 2 pi$, has a horizontal or a vertical tangent line.

  #sol[ $f(theta) = 1 + cos theta$ and $f'(theta) = -sin theta$. By the product rule,
  $ (dif x)/(dif theta) = -sin theta cos theta - (1 + cos theta) sin theta = -sin theta (1 + 2 cos theta), $
  $ (dif y)/(dif theta) = -sin^2 theta + (1 + cos theta) cos theta = 2 cos^2 theta + cos theta - 1 = (2 cos theta - 1)(cos theta + 1), $
  where we used $sin^2 theta = 1 - cos^2 theta$.
  \
  *Horizontal:* $display((dif y)/(dif theta)) = 0$ when $cos theta = display(1/2)$ ($theta = display(pi/3)$, $display((5 pi)/3)$) or $cos theta = -1$ ($theta = pi$). At $display(pi/3)$, $display((dif x)/(dif theta)) = -display(sqrt(3)/2) dot 2 = -sqrt(3) != 0$, and at $display((5 pi)/3)$ it is $sqrt(3) != 0$. Both have $r = display(3/2)$: the points are $(display(3/4), display((3 sqrt(3))/4))$ and $(display(3/4), -display((3 sqrt(3))/4))$.]
  #grid(columns: (1fr, 35%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  *Vertical:* $display((dif x)/(dif theta)) = 0$ when $sin theta = 0$ ($theta = 0$, $pi$) or $cos theta = -display(1/2)$ ($theta = display((2 pi)/3)$, $display((4 pi)/3)$). At $theta = 0$, $display((dif y)/(dif theta)) = 2 != 0$: the point $(2, 0)$. At $display((2 pi)/3)$ and $display((4 pi)/3)$, $display((dif y)/(dif theta)) = -1 != 0$, and $r = display(1/2)$: the points $(-display(1/4), display(sqrt(3)/4))$ and $(-display(1/4), -display(sqrt(3)/4))$.
  \
  *At $theta = pi$*, both derivatives are $0$, so the formula fails. This is the pole, where the cardioid has its sharp point (a *cusp*). It is neither a horizontal nor a vertical tangent point in our list.
  ], fig("p10_cardioid", width: 100%, caption: [Horizontal (green) and vertical (orange) tangent points of the cardioid.]))
]

#check("10.2")[
  + Find the points where the circle $r = 3$ has horizontal and vertical tangent lines.
  + Find the points where the circle $r = 4 cos theta$, $0 <= theta < pi$, has horizontal and vertical tangent lines. (Hint: $x = 2 + 2 cos 2 theta$ and $y = 2 sin 2 theta$.) Check with the circle $(x - 2)^2 + y^2 = 4$.
  + For $r = 1 - sin theta$, show that $display((dif x)/(dif theta)) = -cos 2 theta - sin theta$ and $display((dif y)/(dif theta)) = cos theta (1 - 2 sin theta)$. Then decide whether the tangent line is horizontal, vertical, or neither at $theta = 0$, at $theta = display(pi/6)$, and at $theta = display((7 pi)/6)$.
  + Find all $theta$ in $[0, 2 pi)$ where the spiral $r = e^theta$ has a horizontal tangent line, and all $theta$ where it has a vertical tangent line.
]

== The tangent line at the pole

When a polar curve passes through the pole at $theta = alpha$, we have $f(alpha) = 0$. Then the product rule formulas become simple:
$ (dif x)/(dif theta) = f'(alpha) cos alpha - 0, quad (dif y)/(dif theta) = f'(alpha) sin alpha + 0. $
If $f'(alpha) != 0$, the slope is $display((f'(alpha) sin alpha)/(f'(alpha) cos alpha)) = tan alpha$. This is the slope of the line through the pole at angle $alpha$.

#keybox(title: "Tangent line at the pole")[
  #set par(justify: false)
  If $f(alpha) = 0$ and $f'(alpha) != 0$, then the curve $r = f(theta)$ passes through the pole at $theta = alpha$, and its tangent line there is the line $theta = alpha$. In $x y$-form this is $y = (tan alpha) x$, or the $y$-axis $x = 0$ when $cos alpha = 0$.
]

#example("10.5", [Tangent lines at the pole])[
  #grid(columns: (1fr, 29%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  Find the tangent lines at the pole for (a) the rose $r = cos 2 theta$, #h(0.3em) (b) the circle $r = 2 sin theta$, #h(0.3em) (c) the cardioid $r = 1 + cos theta$.

  #sol[ (a) $cos 2 theta = 0$ at $theta = display(pi/4)$, $display((3 pi)/4)$, $display((5 pi)/4)$, $display((7 pi)/4)$. There $f'(theta) = -2 sin 2 theta = plus.minus 2 != 0$. The lines $theta = display(pi/4)$ and $theta = display((5 pi)/4)$ are both $y = x$. The lines $theta = display((3 pi)/4)$ and $theta = display((7 pi)/4)$ are both $y = -x$. So the rose crosses itself at the pole along two lines, $y = x$ and $y = -x$.]
  ], fig("p10_pole", width: 100%, caption: [The rose $r = cos 2 theta$ and its tangent lines at the pole.]))
  #sol[ (b) $2 sin theta = 0$ at $theta = 0$, and $f'(0) = 2 cos 0 = 2 != 0$. The tangent line is $theta = 0$, the $x$-axis $y = 0$. This agrees with the horizontal tangent at the pole in Example 10.3.
  \
  (c) $1 + cos theta = 0$ at $theta = pi$, but $f'(pi) = -sin pi = 0$. The rule does not apply. (This is the cusp of Example 10.4.)]
]

#check("10.3")[
  + Find the tangent lines at the pole of the rose $r = sin 3 theta$, $0 <= theta < pi$.
  + Find the tangent line at the pole of the circle $r = 4 cos theta$.
  + The limaçon $r = 1 + 2 cos theta$ passes through the pole twice (Example 9.6). Find both tangent lines there.
]

== What $(dif r)/(dif theta)$ tells you

The derivative $display((dif r)/(dif theta)) = f'(theta)$ is the rate of change of $r$ with respect to $theta$. It is *not* the slope of the curve. In Example 10.1(b), at $theta = display(pi/2)$ on $r = 1 + cos theta$, $display((dif r)/(dif theta)) = -1$, but the slope is $display((dif y)/(dif x)) = 1$.

What $display((dif r)/(dif theta))$ does tell you is how the *distance from the pole* changes as $theta$ increases. That distance is $abs(r)$.
- When $r > 0$, the distance is $r$. If $display((dif r)/(dif theta)) > 0$, $r$ grows, so the point moves *away from* the pole. If $display((dif r)/(dif theta)) < 0$, it moves *toward* the pole.
- When $r < 0$, the distance is $abs(r) = -r$, so the meaning *flips*. If $display((dif r)/(dif theta)) < 0$, $r$ becomes more negative, $abs(r)$ grows, and the point moves *away from* the pole.

#keybox(title: [Reading $(dif r)/(dif theta)$, $(dif x)/(dif theta)$, and $(dif y)/(dif theta)$])[
  #set par(justify: false)
  - *Farther from or closer to the pole:* if $r$ and $display((dif r)/(dif theta))$ have the *same sign*, the point moves away from the pole. If they have *opposite signs*, it moves toward the pole. (This is like Handout 4: an object on a line speeds up when $v$ and $a$ have the same sign.)
  - *Right or left:* $display((dif x)/(dif theta)) > 0$ means $x$ increases, so the point moves right as $theta$ increases. $display((dif x)/(dif theta)) < 0$ means it moves left.
  - *Up or down:* $display((dif y)/(dif theta)) > 0$ means the point moves up. $display((dif y)/(dif theta)) < 0$ means it moves down.
]

#example("10.6", [Toward or away from the pole])[
  (a) For $r = 1 + cos theta$ at $theta = display(pi/2)$, is the point moving toward or away from the pole as $theta$ increases? Is it moving up or down, right or left?
  \
  (b) For $r = 1 + 2 cos theta$ at $theta = display((5 pi)/6)$, is the point moving toward or away from the pole?

  #sol[ (a) $r = 1 > 0$ and $display((dif r)/(dif theta)) = -sin display(pi/2) = -1 < 0$. The signs are opposite, so the point is moving *toward* the pole. From Example 10.1(b), $display((dif x)/(dif theta)) = -1 < 0$ and $display((dif y)/(dif theta)) = -1 < 0$, so the point is moving left and down. (Look at the cardioid in Example 9.5: past the top, it heads down and to the left toward the pole.)
  \
  (b) $r = 1 + 2 cos display((5 pi)/6) = 1 - sqrt(3) approx -0.732 < 0$ and $display((dif r)/(dif theta)) = -2 sin display((5 pi)/6) = -1 < 0$. The signs are the same, so the point is moving *away from* the pole. In detail: the distance is $abs(r) = sqrt(3) - 1$, and it changes at the rate $-display((dif r)/(dif theta)) = 1 > 0$. This point is on the inner loop, which grows from the pole at $theta = display((2 pi)/3)$ to the point $(1, 0)$ at $theta = pi$.]
]

On the AP exam, a free-response question often asks about a polar curve in several parts. Each part uses one idea of this lesson.

#example("10.7", [An AP-style question])[
  #set par(justify: false)
  Consider the curve $r = 2 + cos 2 theta$. (a) At $theta = display(pi/6)$, is the curve moving toward or away from the origin as $theta$ increases? Explain. (b) Find the slope of the curve at $theta = display(pi/6)$ and the tangent line there. (c) At $theta = display(pi/6)$, is the point moving up or down?

  #sol[ $f(theta) = 2 + cos 2 theta$ and $f'(theta) = -2 sin 2 theta$. At $theta = display(pi/6)$:
  $ f(pi/6) = 2 + 1/2 = 5/2, quad f'(pi/6) = -2 sin pi/3 = -sqrt(3). $
  \
  (a) $r = display(5/2) > 0$ and $display((dif r)/(dif theta)) = -sqrt(3) < 0$. Since $r > 0$ and $r$ is decreasing, the curve is moving *toward* the origin.
  \
  (b) With $cos display(pi/6) = display(sqrt(3)/2)$ and $sin display(pi/6) = display(1/2)$:
  $ (dif x)/(dif theta) = (-sqrt(3))(sqrt(3)/2) - 5/2 dot 1/2 = -3/2 - 5/4 = -11/4, quad (dif y)/(dif theta) = (-sqrt(3))(1/2) + 5/2 dot sqrt(3)/2 = (3 sqrt(3))/4. $
  So the slope is
  $ (dif y)/(dif x) = ((3 sqrt(3))/4) div (-11/4) = -(3 sqrt(3))/11 approx -0.472. $
  The point is $x = display(5/2 dot sqrt(3)/2 = (5 sqrt(3))/4)$, $y = display(5/2 dot 1/2 = 5/4)$, and the tangent line is
  $ y = 5/4 - (3 sqrt(3))/11 (x - (5 sqrt(3))/4). $
  (c) $display((dif y)/(dif theta)) = display((3 sqrt(3))/4) > 0$, so the point is moving *up* (and, since $display((dif x)/(dif theta)) < 0$, to the left).]
]

#check("10.4")[
  + For $r = 3 + sin theta$ at $theta = display(pi/4)$, is the point moving toward or away from the pole? Explain.
  + For $r = 1 + 2 sin theta$ at $theta = display((5 pi)/3)$, is the point moving toward or away from the pole? Explain.
  + For $r = 2 cos 2 theta$ at $theta = display(pi/3)$, is the point moving toward or away from the pole? Explain.
  + For $r = 1 + cos theta$ at $theta = display(pi/3)$, find $display((dif r)/(dif theta))$, $display((dif x)/(dif theta))$, and $display((dif y)/(dif theta))$, and say what each one tells you about the motion of the point.
]

#warnbox[
  - *Using $(dif r)/(dif theta)$ as the slope.* The slope of the curve is $display((dif y)/(dif x)) = display((dif y)/(dif theta)) div display((dif x)/(dif theta))$. The derivative $display((dif r)/(dif theta))$ only says how $r$ changes.
  - *Dropping the product rule.* $r$ depends on $theta$, so $display((dif x)/(dif theta))$ is $f'(theta) cos theta - f(theta) sin theta$, not just $-f(theta) sin theta$.
  - *Writing the tangent line in $r$ and $theta$.* Change the point to #box[$x y$-coordinates] first. The tangent line is $y - y_0 = m(x - x_0)$.
  - *Calling a point with both derivatives $0$ a tangent point.* If $display((dif x)/(dif theta)) = 0$ and $display((dif y)/(dif theta)) = 0$ (the cusp of a cardioid), the formula tells you nothing.
  - *Reading "away from the pole" from $(dif r)/(dif theta)$ alone.* When $r < 0$, a negative $display((dif r)/(dif theta))$ means the point moves *away* from the pole. Compare the signs of $r$ and $display((dif r)/(dif theta))$.
]

#practice(10)[
  + Find $display((dif y)/(dif x))$ for the circle $r = 5$ at $theta = display((2 pi)/3)$.
  + Find $display((dif y)/(dif x))$ for the circle $r = 2 cos theta$ at $theta = display(pi/3)$.
  + Find the tangent line to $r = 1 + sin theta$ at $theta = 0$.
  + Find the tangent line to $r = 3 - 2 sin theta$ at $theta = pi$.
  + For $r = 4 - 2 sin theta$ at $theta = display(pi/6)$, is the point moving toward or away from the pole? Explain.
  + For $r = 1 + 2 cos theta$ at $theta = display((3 pi)/4)$, find $r$ and $display((dif r)/(dif theta))$. Is the point moving toward or away from the pole? Explain.
  + Find the tangent lines at the pole of the rose $r = 3 sin 2 theta$.
  + Find the tangent lines at the pole of the limaçon $r = 1 - 2 sin theta$.
  + Find the slope and the tangent line of the spiral $r = theta$ at $theta = display(pi/4)$.
  + Find the points where the cardioid $r = 1 - cos theta$, $0 <= theta < 2 pi$, has horizontal and vertical tangent lines. At which $theta$ are both derivatives $0$?
  + #block(breakable: false)[*AP style.* For the polar curve $r = 2 + 3 cos theta$, what is the value of $display((dif y)/(dif x))$ at $theta = display(pi/2)$?
    #choices([$-3$], [$-display(3/2)$], [$display(2/3)$], [$display(3/2)$])]
  + *AP style.* A polar curve $r = f(theta)$ has $f(2) = -1.5$ and $f'(2) = 0.8$. At $theta = 2$, is the curve moving toward or away from the origin? Explain. At what rate is the distance from the origin changing?
  + #calc *AP style.* Consider the curve $r = theta + sin 2 theta$ for $0 <= theta <= pi$. (a) Find $display((dif y)/(dif x))$ at $theta = 1$. (b) At $theta = 2$, is the curve moving toward or away from the origin? Explain. (c) At $theta = 2$, is the point moving up or down? Explain.
]
