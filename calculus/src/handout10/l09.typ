#import "tpl.typ": *

#lesson(9, [Polar Coordinates and Polar Graphs], [Goal: describe a point by a distance and an angle, change between polar and $x y$-coordinates, and sketch the standard polar curves from a table of values.], newpage: false)

== Points in polar coordinates

So far every point in the plane has had $x y$-coordinates: go $x$ units across, then $y$ units up. *Polar coordinates* describe the same point in another way: how far it is from the origin, and in which direction. A radar screen works like this. It shows each airplane by its distance from the station and the angle of the beam that finds it.

#defbox(title: "Polar coordinates")[
  #set par(justify: false)
  Start with a fixed point $O$, called the *pole* (it is the origin), and a ray that starts at the pole, called the *polar axis* (it is the positive $x$-axis). A point $P$ has *polar coordinates* $(r, theta)$ when you reach $P$ this way: turn to the angle $theta$, measured from the polar axis (counterclockwise is positive, clockwise is negative), then go a distance $r$ along the ray at that angle. In this lesson the angle is always in radians.
]

#grid(columns: (1fr, 38%), column-gutter: 14pt, align: horizon, [
#set par(justify: false)
A *polar grid* helps you plot points. It has circles centered at the pole (the points with $r = 1$, $r = 2$, and so on) and rays from the pole at equal angles. The grid on the right has a ray every $display(pi/6)$.

*Negative $r$.* If $r < 0$, turn to the angle $theta$ as before, but then go the distance $abs(r)$ *backward*, through the pole, in the opposite direction. The opposite direction is the angle $theta + pi$. So the polar point $(-2, display(pi/3))$ is the same point as $(2, display((4 pi)/3))$. It is the red point $D$ in the figure.
], fig("p09_points", width: 100%, caption: [The points of Example 9.1 on a polar grid.]))

#example("9.1", [Plotting polar points])[
  (a) Plot the polar points $A(2, display(pi/6))$, $B(3, display((5 pi)/6))$, $C(1, display((3 pi)/2))$, and $D(-2, display(pi/3))$.
  \
  (b) Give two other names for $A$: one with $r > 0$ and one with $r < 0$.

  #sol[ (a) See the polar grid figure (the points of Example 9.1). For $A$, turn to the ray at $display(pi/6)$ and go out $2$ units. For $B$, turn to $display((5 pi)/6)$, in the second quadrant, and go out $3$.

  The angle $display((3 pi)/2)$ points straight down, so $C$ is $1$ unit below the pole. For $D$, the ray $display(pi/3)$ points into the first quadrant (dashed), but $r = -2 < 0$, so go $2$ units the other way, into the third quadrant (red segment).
  \
  (b) Adding $2 pi$ to the angle turns all the way around and back: $(2, display(pi/6 + 2 pi)) = (2, display((13 pi)/6))$. Adding $pi$ to the angle and changing the sign of $r$ also gives $A$: $(-2, display(pi/6 + pi)) = (-2, display((7 pi)/6))$.]
]

In $x y$-coordinates every point has exactly one name. In polar coordinates every point has *many* names.

#keybox(title: "Many names for one point")[
  #set par(justify: false)
  For any whole number $k$, these all name the same point as $(r, theta)$:
  $ (r, theta + 2 k pi) quad "and" quad (-r, theta + pi + 2 k pi). $
  The pole is $(0, theta)$ for *every* angle $theta$, since a distance of $0$ in any direction stays at the pole.
]

#check("9.1")[
  + Describe where each polar point is (on which axis or in which quadrant, and how far from the pole): (a) $(3, display(pi/2))$ #h(0.5em) (b) $(2, pi)$ #h(0.5em) (c) $(4, display((5 pi)/4))$
  + In which quadrant is the polar point $(-3, display(pi/6))$? Give a name for it with $r > 0$.
  + Give two other names for the polar point $(4, display(pi/3))$: one with $r > 0$ and a negative angle, and one with $r < 0$.
  + Which of these polar points are the same point as $(2, display((3 pi)/4))$? \ (a) $(2, -display((5 pi)/4))$ #h(0.3em) (b) $(-2, -display(pi/4))$ #h(0.3em) (c) $(-2, display((3 pi)/4))$ #h(0.3em) (d) $(2, display((11 pi)/4))$
]

== Changing between polar and $x y$-coordinates

#grid(columns: (1fr, 31%), column-gutter: 14pt, align: horizon, [
#set par(justify: false)
Put a point $P$ in the first quadrant. Its polar coordinates are $(r, theta)$ and its $x y$-coordinates are $(x, y)$. The segment from the pole to $P$ has length $r$. It is the long side of a right triangle with legs $x$ and $y$ and angle $theta$ at the pole. By the definitions of sine and cosine, $cos theta = display(x/r)$ and $sin theta = display(y/r)$. By the Pythagorean theorem, $x^2 + y^2 = r^2$.
], fig("p09_tri", width: 100%, caption: [One point, two kinds of coordinates.]))

#keybox(title: "Conversion formulas")[
  #set par(justify: false)
  *Polar to $x y$:* #h(0.4em) $x = r cos theta, quad y = r sin theta$.
  \
  *$x y$ to polar:* #h(0.4em) $r^2 = x^2 + y^2, quad tan theta = display(y/x)$ (when $x != 0$).
  \
  The first two formulas work for every point, even when $r < 0$. The formula for $tan theta$ needs care: two angles in $[0, 2 pi)$ have the same tangent, and they differ by $pi$. Pick the one that puts the point in the *right quadrant*. If $x = 0$, the point is on the $y$-axis, and $theta = display(pi/2)$ or $display((3 pi)/2)$.
]

#example("9.2", [Converting points])[
  (a) Write each polar point in $x y$-coordinates: #h(0.3em) $(4, display(pi/3))$, #h(0.3em) $(-3, display(pi/6))$, #h(0.3em) $(5, pi)$.
  \
  (b) Write each point given in $x y$-coordinates in polar form, with $r > 0$ and $0 <= theta < 2 pi$: #h(0.3em) $(1, 1)$, #h(0.3em) $(-1, sqrt(3))$, #h(0.3em) $(0, -5)$.

  #sol[ (a) For $(4, display(pi/3))$: $x = 4 cos display(pi/3) = 4 dot display(1/2) = 2$ and $y = 4 sin display(pi/3) = 4 dot display(sqrt(3)/2) = 2 sqrt(3)$. The point is $(2, 2 sqrt(3))$.
  \
  For $(-3, display(pi/6))$: $x = -3 cos display(pi/6) = -display((3 sqrt(3))/2)$ and $y = -3 sin display(pi/6) = -display(3/2)$. The point is $(-display((3 sqrt(3))/2), -display(3/2))$, in the third quadrant, as negative $r$ predicts.
  \
  For $(5, pi)$: $x = 5 cos pi = -5$ and $y = 5 sin pi = 0$. The point is $(-5, 0)$.
  \
  (b) For $(1, 1)$: $r = sqrt(1 + 1) = sqrt(2)$ and $tan theta = 1$. The point is in the first quadrant, so $theta = display(pi/4)$. Polar form: $(sqrt(2), display(pi/4))$.
  \
  For $(-1, sqrt(3))$: $r = sqrt(1 + 3) = 2$ and $tan theta = -sqrt(3)$. The two angles are $display((2 pi)/3)$ and $display((5 pi)/3)$. The point has $x < 0$ and $y > 0$, so it is in the second quadrant, and $theta = display((2 pi)/3)$. Polar form: $(2, display((2 pi)/3))$. (A calculator gives $arctan(-sqrt(3)) = -display(pi/3)$, which points into the fourth quadrant. That is the wrong angle.)
  \
  For $(0, -5)$: $r = 5$, and the point is on the negative $y$-axis, so $theta = display((3 pi)/2)$. Polar form: $(5, display((3 pi)/2))$.]
]

#check("9.2")[
  + Write the polar point $(6, display((2 pi)/3))$ in $x y$-coordinates.
  + Write the polar point $(-4, display(pi/4))$ in $x y$-coordinates.
  + Write the point $(3, -3)$ (in $x y$-coordinates) in polar form with $r > 0$ and $0 <= theta < 2 pi$.
  + A student changes the point $(-2, 2)$ to polar form. The student finds $r = 2 sqrt(2)$ and $tan theta = -1$, takes $theta = -display(pi/4)$ from a calculator, and writes $(2 sqrt(2), -display(pi/4))$. What went wrong? Give a correct polar form.
]

== Changing equations

A *polar equation* is an equation in $r$ and $theta$, such as $r = 3$ or $r = 2 sin theta$. To change it to an $x y$-equation, use $x = r cos theta$, $y = r sin theta$, and $r^2 = x^2 + y^2$. Often you must first *multiply both sides by $r$*, so that $r cos theta$, $r sin theta$, or $r^2$ appears. To go the other way, replace $x$ with $r cos theta$ and $y$ with $r sin theta$, then solve for $r$.

#example("9.3", [From polar to $x y$ and back])[
  Write (a) to (d) as $x y$-equations and name each graph. Write (e) as a polar equation.
  \
  (a) $r = 3$ #h(1em) (b) $theta = display(pi/4)$ #h(1em) (c) $r cos theta = 3$ #h(1em) (d) $r = 2 sin theta$ #h(1em) (e) $x^2 + y^2 = 6x$

  #sol[ (a) Square both sides: $r^2 = 9$, so $x^2 + y^2 = 9$. This is the circle of radius $3$ centered at the pole. It makes sense: every point is $3$ units from the pole.
  \
  (b) Every point has angle $display(pi/4)$, so $tan theta = 1$, that is, $display(y/x) = 1$, or $y = x$. Points with $r > 0$ fill the ray in the first quadrant, and points with $r < 0$ fill the opposite ray. Together they make the whole line $y = x$.
  \
  (c) $r cos theta$ is $x$, so the equation is $x = 3$, a vertical line.
  \
  (d) Multiply both sides by $r$: $r^2 = 2 r sin theta$, so $x^2 + y^2 = 2y$. Move $2y$ to the left and complete the square:
  $ x^2 + y^2 - 2y + 1 = 1 quad "so" quad x^2 + (y - 1)^2 = 1. $
  This is the circle of radius $1$ centered at $(0, 1)$. (Multiplying by $r$ adds no new point: the only new solution would have $r = 0$, the pole, and the pole is already on $r = 2 sin theta$, at $theta = 0$.)
  \
  (e) Replace $x^2 + y^2$ with $r^2$ and $x$ with $r cos theta$: $r^2 = 6 r cos theta$. Divide by $r$: $r = 6 cos theta$. (Dividing by $r$ loses only the pole, and $r = 6 cos theta$ passes through the pole at $theta = display(pi/2)$.)]
]

The same steps work for $r = 2a cos theta$ and $r = 2a sin theta$ for any number $a$. These circles appear again and again.

#keybox(title: "Circles in polar form")[
  #set par(justify: false)
  - $r = a$: the circle of radius $abs(a)$ centered at the pole.
  - $r = 2a cos theta$: the circle of radius $abs(a)$ centered at $(a, 0)$, through the pole. Its $x y$-equation is $(x - a)^2 + y^2 = a^2$.
  - $r = 2a sin theta$: the circle of radius $abs(a)$ centered at $(0, a)$, through the pole. Its $x y$-equation is $x^2 + (y - a)^2 = a^2$.
  The last two circles are traced exactly once as $theta$ goes from $0$ to $pi$.
]

#check("9.3")[
  + Write $r = 5$ as an $x y$-equation.
  + Write $r sin theta = -2$ as an $x y$-equation and describe its graph.
  + Write $r = 6 cos theta$ as an $x y$-equation. Find the center and the radius of the circle.
  + Write $x^2 + y^2 = 8y$ as a polar equation.
  + Write the line $y = sqrt(3) x$ as a polar equation.
]

== Graphing a polar curve from a table

The *graph* of a polar equation $r = f(theta)$, called a *polar curve*, is the set of all points with a name $(r, theta)$ that makes the equation true. To sketch it, make a table of $theta$ and $r = f(theta)$, plot each polar point, and connect the points *in order of increasing $theta$*. As $theta$ grows, the point moves along the curve, so a polar curve has a direction, just like a parametric curve in Lesson 1.

*Symmetry saves work.* Since $cos(-theta) = cos theta$, a curve built only from $cos theta$ looks the same above and below the polar axis: it is *symmetric about the polar axis* (the $x$-axis). Since $sin(pi - theta) = sin theta$, a curve built only from $sin theta$ is *symmetric about the line $theta = display(pi/2)$* (the $y$-axis). So you can make the table for half of the curve and reflect it.

#example("9.4", [A circle from a table])[
  #grid(columns: (1fr, 31%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  Sketch $r = 2 sin theta$ for $0 <= theta <= pi$ from a table. Then say what happens for $pi <= theta <= 2 pi$.

  #sol[ Use angles that are multiples of $display(pi/4)$.
  #vtable(([$theta$], [$0$], [$display(pi/4)$], [$display(pi/2)$], [$display((3 pi)/4)$], [$pi$]), ([$r$], [$0$], [$sqrt(2) approx 1.41$], [$2$], [$sqrt(2) approx 1.41$], [$0$]))
  The point starts at the pole, moves out to $(2, display(pi/2))$ at the top, and comes back to the pole. The curve is the circle $x^2 + (y - 1)^2 = 1$ of Example 9.3(d), traced counterclockwise.]
  ], fig("p09_circle", width: 100%, caption: [$r = 2 sin theta$, $0 <= theta <= pi$. The labels are the $theta$-values.]))
  For $pi < theta < 2 pi$, $sin theta < 0$, so $r < 0$. For example, $theta = display((5 pi)/4)$ gives $r = -sqrt(2)$, and the polar point $(-sqrt(2), display((5 pi)/4))$ is the same point as $(sqrt(2), display(pi/4))$. So the point goes around the *same circle a second time*. To draw the circle once, $0 <= theta <= pi$ is enough.
]

#example("9.5", [The cardioid $r = 1 + cos theta$])[
  #grid(columns: (1fr, 33%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  Sketch $r = 1 + cos theta$ for $0 <= theta <= 2 pi$.

  #sol[ The curve uses only $cos theta$, so it is symmetric about the polar axis. Make the table for $0 <= theta <= pi$.
  #vtable(([$theta$], [$0$], [$display(pi/3)$], [$display(pi/2)$], [$display((2 pi)/3)$], [$pi$]), ([$r$], [$2$], [$display(3/2)$], [$1$], [$display(1/2)$], [$0$]))
  As $theta$ goes from $0$ to $pi$, $r$ shrinks from $2$ to $0$: the point moves from $(2, 0)$ over the top to the pole. Reflect this half in the polar axis to get the rest, for $pi <= theta <= 2 pi$.]
  ], fig("p09_cardioid", width: 100%, caption: [The cardioid $r = 1 + cos theta$. The labels are $theta$-values.]))
  This heart-shaped curve is called a *cardioid* (from the Greek word for heart). It touches the pole once, at $theta = pi$, where it comes to a sharp point.
]

The other cardioids are $r = a(1 plus.minus cos theta)$ and $r = a(1 plus.minus sin theta)$ with $a > 0$. For example, $r = 2 - 2 sin theta$ is $0$ at $theta = display(pi/2)$ and largest, $r = 4$, at $theta = display((3 pi)/2)$. So its sharp point is at the pole and the heart hangs below the pole.

#example("9.6", [A limaçon with an inner loop])[
  #grid(columns: (1fr, 36%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  Sketch $r = 1 + 2 cos theta$ for $0 <= theta <= 2 pi$.

  #sol[ Again the curve is symmetric about the polar axis.
  #vtable(([$theta$], [$0$], [$display(pi/3)$], [$display(pi/2)$], [$display((2 pi)/3)$], [$pi$]), ([$r$], [$3$], [$2$], [$1$], [$0$], [$-1$]))
  From $theta = 0$ to $display((2 pi)/3)$, $r$ shrinks from $3$ to $0$, and the point moves from $(3, 0)$ over the top to the pole (blue).]
  ], fig("p09_limacon", width: 100%, caption: [$r = 1 + 2 cos theta$. The inner loop (red) has $r < 0$. The gray dot is the pole.]))
  For $display((2 pi)/3) < theta < display((4 pi)/3)$, $cos theta < -display(1/2)$, so $r < 0$. These points are drawn on the *opposite side* of the pole. At $theta = pi$, $r = -1$, and the polar point $(-1, pi)$ is the point $(1, 0)$ in $x y$-coordinates. So this part makes a small loop inside the big one (red). For $display((4 pi)/3) <= theta <= 2 pi$, $r$ is positive again, and the point goes around the bottom half of the big loop back to $(3, 0)$.
]

#keybox(title: [Limaçons $r = a + b cos theta$ or $r = a + b sin theta$ (with $a > 0$, $b > 0$)])[
  #set par(justify: false)
  A *limaçon* (from the French word for snail) has one of these shapes:
  - $a < b$: an *inner loop*, as in $r = 1 + 2 cos theta$. Here $r$ is negative for some $theta$.
  - $a = b$: a *cardioid*, as in $r = 1 + cos theta$.
  - $a > b$: no loop, and the curve never reaches the pole, as in $r = 3 + 2 cos theta$.
]

== Roses and a spiral

Curves $r = a cos(n theta)$ and $r = a sin(n theta)$, where $n >= 2$ is a whole number, look like flowers and are called *roses*. Each "leaf" is a *petal*.

Follow $r = cos 2 theta$. At $theta = 0$, $r = 1$. As $theta$ grows to $display(pi/4)$, $r$ shrinks to $0$: the point goes from $(1, 0)$ back to the pole, the top half of the right petal. For $display(pi/4) < theta < display((3 pi)/4)$, $r < 0$. At $theta = display(pi/2)$, $r = -1$, and the polar point $(-1, display(pi/2))$ is the point $(0, -1)$. So this part draws the *bottom* petal. Going on to $2 pi$ draws all four petals.

#fig("p09_roses", width: 92%, caption: [Two roses and the spiral $r = theta$. On the roses, the circle is $r = 1$. On the spiral, the circles are $r = 4$, $8$, $12$.])

#keybox(title: "The petal rule for roses")[
  #set par(justify: false)
  For $r = a cos(n theta)$ or $r = a sin(n theta)$ with a whole number $n >= 2$, every petal has length $abs(a)$ (its tip is $abs(a)$ from the pole), and
  - if $n$ is *odd*, the rose has $n$ petals, all traced once as $theta$ goes from $0$ to $pi$;
  - if $n$ is *even*, the rose has $2n$ petals, and you need $0 <= theta <= 2 pi$ to trace them all.
]

For $r = sin 3 theta$, $n = 3$ is odd, so there are $3$ petals of length $1$. The tips are where $abs(sin 3 theta) = 1$: at $theta = display(pi/6)$ ($r = 1$), $theta = display(pi/2)$ ($r = -1$, so this tip points straight *down*), and $theta = display((5 pi)/6)$ ($r = 1$). The curve passes through the pole where $sin 3 theta = 0$: $theta = 0$, $display(pi/3)$, $display((2 pi)/3)$, and $pi$.

*A spiral.* In $r = theta$ (for $theta >= 0$), the distance from the pole equals the angle. As $theta$ grows, the point turns counterclockwise and moves steadily outward. Each full turn adds $2 pi approx 6.28$ to $r$. This curve is the *spiral of Archimedes* (third picture above).

#check("9.4")[
  + Make a table for $r = 4 cos theta$ at $theta = 0$, $display(pi/4)$, $display(pi/2)$, $display((3 pi)/4)$, $pi$. Which point in $x y$-coordinates does $theta = display((3 pi)/4)$ give? What is the curve?
  + For the cardioid $r = 2 - 2 sin theta$, find $r$ at $theta = 0$, $display(pi/2)$, $pi$, and $display((3 pi)/2)$. At which $theta$ does it pass through the pole? Which point of the curve is farthest from the pole?
  + For $r = 1 - 2 sin theta$, find the angles in $[0, 2 pi)$ where $r = 0$, and the interval of $theta$ where $r < 0$. What does the curve have because of this?
  + For each rose, give the number of petals, the length of a petal, and an interval of $theta$ that traces it once: (a) $r = 3 sin 2 theta$ #h(0.4em) (b) $r = cos 5 theta$ #h(0.4em) (c) $r = 2 cos 4 theta$
]

#warnbox[
  - *Using $arctan(y/x)$ without checking the quadrant.* A calculator gives an angle between $-display(pi/2)$ and $display(pi/2)$, which points to the right. For a point with $x < 0$, add $pi$.
  - *Plotting negative $r$ on the same ray.* If $r < 0$, go backward through the pole. The polar point $(-2, display(pi/3))$ is in the third quadrant, not the first.
  - *Thinking a point has only one name.* $(2, display(pi/6))$, $(2, display((13 pi)/6))$, and $(-2, display((7 pi)/6))$ are the same point. A point can be on a curve even if one of its names does not fit the equation.
  - *Forgetting to multiply by $r$.* To change $r = 2 sin theta$ to $x y$-form, multiply by $r$ first: $r^2 = 2 r sin theta$ gives $x^2 + y^2 = 2y$. Do not mix $x$, $y$, and $theta$ in one equation.
  - *Tracing an even rose on $[0, pi]$ only.* $r = cos 2 theta$ on $0 <= theta <= pi$ draws only part of the four petals. Even $n$ needs $0 <= theta <= 2 pi$.
]

#practice(9)[
  + Write the polar point $(6, display(pi/6))$ in $x y$-coordinates.
  + Write the polar point $(-2, display((3 pi)/4))$ in $x y$-coordinates.
  + Write the point $(-sqrt(3), 1)$ (in $x y$-coordinates) in polar form with $r > 0$ and $0 <= theta < 2 pi$.
  + Write the point $(0, 4)$ (in $x y$-coordinates) in polar form in two ways: once with $r > 0$ and once with $r < 0$.
  + Write $r = 10 cos theta$ as an $x y$-equation. Find the center and the radius of the circle.
  + Write $r(cos theta + sin theta) = 4$ as an $x y$-equation. What is its graph?
  + Write each $x y$-equation in polar form: (a) $x^2 + y^2 = 16$ #h(0.5em) (b) $x = -3$ #h(0.5em) (c) $x^2 + y^2 = -10x$
  + For the cardioid $r = 1 - cos theta$, find $r$ at $theta = 0$, $display(pi/2)$, $pi$, and $display((3 pi)/2)$. Where is its sharp point, and which point of the curve is farthest from the pole?
  + For $r = 3 + 2 cos theta$, find the largest and the smallest value of $r$ and the $theta$ where each happens. Does the curve pass through the pole? Explain.
  + For the rose $r = 2 cos 3 theta$: how many petals does it have, how long is each petal, and what interval of $theta$ traces it once? Find the angles in $[0, pi)$ where it passes through the pole.
  + Show that the polar point $(1, 0)$ lies on the curve $r = 1 + 2 cos theta$, even though $1 + 2 cos 0 = 3$. (Hint: find another name for the point.)
  + Write $r = display(2/(1 - cos theta))$ as an $x y$-equation. (Hint: first write it as $r - r cos theta = 2$.) What kind of curve is it?
  + #block(breakable: false)[*AP style.* Which of these is an $x y$-equation for the polar curve $r = 4 sin theta$?
    #choices2([$x^2 + y^2 = 4$], [$x^2 + y^2 = 4y$], [$y = 4x$], [$x^2 + (y - 4)^2 = 16$])]
  + #block(breakable: false)[*AP style.* For which values of $theta$ in $[0, 2 pi]$ is $r = 1 - 2 cos theta$ negative?
    #choices2([$display(pi/3) < theta < display((5 pi)/3)$], [$display(pi/6) < theta < display((11 pi)/6)$], [$0 <= theta < display(pi/3)$ and $display((5 pi)/3) < theta <= 2 pi$], [$display((2 pi)/3) < theta < display((4 pi)/3)$])]
]
