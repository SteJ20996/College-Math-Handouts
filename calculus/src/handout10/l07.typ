#import "tpl.typ": *

#lesson(7, [Planar Motion: Velocity, Acceleration, and Speed], [Goal: describe a particle moving in the plane with its velocity and acceleration vectors, find its speed, tell which way it moves, and decide whether its speed is increasing or decreasing.], newpage: false)

== Velocity and acceleration vectors

In Handout 4 a particle moved along a line. Its position was one number $x(t)$, its velocity was $x'(t)$, and its acceleration was $x''(t)$. Now the particle moves in the plane. (A *particle* is an object that we treat as a single point, such as a ball, a car, or a drone seen from far away.) At time $t$ it is at the point $(x(t), y(t))$, so its position needs two numbers. As in Lesson 5, we collect them in the *position vector*
$ bold(r)(t) = vt(x(t), y(t)). $
The path of the particle is the parametric curve of Lesson 1, with the time $t$ as the parameter. The velocity and the acceleration are the first and second derivatives of the position vector, taken component by component.

#defbox(title: "Velocity, acceleration, and speed in the plane")[
  #set par(justify: false)
  A particle moves in the $x y$-plane with position $(x(t), y(t))$ at time $t$.
  - The *velocity vector* is $bold(v)(t) = bold(r)'(t) = vt(x'(t), y'(t))$.
  - The *acceleration vector* is $bold(a)(t) = bold(v)'(t) = vt(x''(t), y''(t))$.
  - The *speed* is the length (magnitude) of the velocity vector:
  $ "speed" = norm(bold(v)(t)) = sqrt((x'(t))^2 + (y'(t))^2). $
  Speed is a number, not a vector, and it is never negative.
]

The component $x'(t)$ is how fast the particle moves in the $x$ direction, and $y'(t)$ is how fast it moves in the $y$ direction. The velocity vector, drawn with its tail at the particle, is tangent to the path and points the way the particle is going (Lesson 5). Its length is the speed. The units of speed are units of length per unit of time, such as #box[m/s].

#example("7.1", [A thrown ball])[
  #grid(columns: (1fr, 40%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  A ball moves in a vertical plane with $x(t) = 2t$ and $y(t) = 4t - t^2$ for $0 <= t <= 4$. Here $x$ and $y$ are in meters and $t$ is in seconds. Find $bold(v)(t)$ and $bold(a)(t)$. Then find the velocity, the acceleration, and the speed at $t = 1$, $t = 2$, and $t = 3$.

  #sol[ Differentiate each component:
  $ bold(v)(t) = vt(2, 4 - 2t), #h(2em) bold(a)(t) = vt(0, -2). $]
  ], fig("p07_ball", width: 100%, caption: [The path, with $bold(v)(1)$, $bold(v)(2)$, $bold(v)(3)$ (red) and $bold(a)(1)$ (green), drawn to scale.]))
  At $t = 1$ the ball is at $(2, 3)$, with $bold(v)(1) = vt(2, 2)$ and speed $sqrt(2^2 + 2^2) = sqrt(8) = 2 sqrt(2) approx 2.828$~#box[m/s].
  \
  At $t = 2$ the ball is at $(4, 4)$, with $bold(v)(2) = vt(2, 0)$ and speed $2$~#box[m/s].
  \
  At $t = 3$ the ball is at $(6, 3)$, with $bold(v)(3) = vt(2, -2)$ and speed $2 sqrt(2) approx 2.828$~#box[m/s].
  \
  The acceleration is $vt(0, -2)$~#box[m/s#super[2]] at every time. It points straight down. This is gravity (in this made-up example it is weaker than on Earth).

  In the figure, each velocity vector starts at the ball and is tangent to the path. At the top, $bold(v)(2)$ is horizontal: the ball is moving straight to the right. The $x$-component of velocity stays $2$ the whole time, while the $y$-component goes from positive (rising) to negative (falling).
]

#example("7.2", [Velocity and acceleration at one time])[
  A particle moves with $x(t) = t^3 - 3t$ and $y(t) = e^(2t) + sin(pi t)$. Find the velocity vector, the acceleration vector, and the speed at $t = 0$.

  #sol[ $x'(t) = 3t^2 - 3$ and $x''(t) = 6t$. By the chain rule, $y'(t) = 2e^(2t) + pi cos(pi t)$ and $y''(t) = 4e^(2t) - pi^2 sin(pi t)$. At $t = 0$:
  $ bold(v)(0) = vt(-3, 2 + pi), #h(2em) bold(a)(0) = vt(0, 4). $
  The speed is $sqrt((-3)^2 + (2 + pi)^2) = sqrt(9 + (2 + pi)^2) approx 5.953$.]
]

#check("7.1")[
  + A particle has position $bold(r)(t) = vt(3t + 1, t^2)$. Find $bold(v)(t)$ and $bold(a)(t)$, then the speed at $t = 2$.
  + A particle moves with $x(t) = t^3$ and $y(t) = 2t^2 - t$. Find $bold(v)(1)$, $bold(a)(1)$, and the speed at $t = 1$.
  + A particle moves with $x(t) = cos(2t)$ and $y(t) = sin t$. Find the velocity vector, the acceleration vector, and the speed at $t = display(pi/4)$.
  + A particle moves with $x(t) = e^t$ and $y(t) = t e^t$. Find $bold(v)(0)$, $bold(a)(0)$, and the speed at $t = 0$.
]

== Which way is the particle moving?

The signs of the two velocity components tell us the direction of motion, one direction at a time. This is the same idea as in Handout 4, used once for $x$ and once for $y$.

#keybox(title: "Reading the direction of motion")[
  #set par(justify: false)
  - $x'(t) > 0$: moving to the *right*. #h(1.5em) $x'(t) < 0$: moving to the *left*.
  - $y'(t) > 0$: moving *up*. #h(1.5em) $y'(t) < 0$: moving *down*.
  - $x'(t) = 0$ and $y'(t) != 0$: moving *straight up or straight down* (the velocity vector is vertical).
  - $y'(t) = 0$ and $x'(t) != 0$: moving *straight left or straight right* (the velocity vector is horizontal).
  - The particle is *at rest* only when $x'(t) = 0$ *and* $y'(t) = 0$ at the same time.
  - The *slope of the path* at time $t$ is $display((dif y)/(dif x) = (y'(t))/(x'(t)))$ when $x'(t) != 0$ (Lesson 2).
]

#example("7.3", [Direction, rest, and slope])[
  #grid(columns: (1fr, 30%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  A particle moves for $0 <= t <= 4$ with velocity
  $ bold(v)(t) = vt(t^2 - 4t + 3, t^2 - 3t + 2). $
  (a) When is it moving to the left? When is it moving up? \
  (b) Is the particle ever at rest? \
  (c) When does it move straight up or down, and when straight left or right? \
  (d) Find the speed at $t = 0$ and the slope of the path at $t = 4$.

  #sol[ Factor: $x'(t) = (t - 1)(t - 3)$ and $y'(t) = (t - 1)(t - 2)$. \
  (a) $x'(t) < 0$ between its zeros, so the particle moves left for $1 < t < 3$ (and right for $0 < t < 1$ and $3 < t < 4$). $y'(t) > 0$ outside its zeros, so it moves up for $0 < t < 1$ and $2 < t < 4$ (and down for $1 < t < 2$).]
  ], fig("p07_dir", width: 100%, caption: [The path from the origin for $0 <= t <= 3.6$, with $bold(v)(2)$ and $bold(v)(3)$ to scale.]))
  (b) Both components are $0$ at $t = 1$, so the particle is at rest at $t = 1$. At no other time are both $0$.
  \
  (c) $x'(3) = 0$ and $y'(3) = 2 > 0$, so at $t = 3$ the particle moves straight up. $y'(2) = 0$ and $x'(2) = -1 < 0$, so at $t = 2$ it moves straight to the left.
  \
  (d) $bold(v)(0) = vt(3, 2)$, so the speed is $sqrt(9 + 4) = sqrt(13) approx 3.606$. At $t = 4$, $bold(v)(4) = vt(3, 6)$, so the slope is $display(6/3) = 2$.

  The figure shows the path. At $t = 1$ the particle stops, and the path has a sharp point there (a cusp). After that it turns around and goes back down and to the left.
]

#check("7.2")[
  + A particle has velocity $bold(v)(t) = vt(2t - 6, 4 - t^2)$. At $t = 1$, is it moving left or right? Up or down? Find its speed and the slope of its path at $t = 1$.
  + A particle moves with $x(t) = t^2 - 6t$ and $y(t) = t^3 - 3t$ for $0 < t < 4$. On which intervals is it moving to the left? On which intervals is it moving up?
  + For the particle in Problem 2, find each time when it moves straight up or straight down, and each time when it moves straight left or straight right. Say which direction.
  + A particle has velocity $bold(v)(t) = vt(t^2 - 4, t^2 - 2t)$ for $t >= 0$. Is it ever at rest? If so, when? Find the slope of its path at $t = 3$.
]

== Is the speed increasing or decreasing?

On a line (Handout 4), a particle speeds up when $v$ and $a$ have the same sign. In the plane, the velocity and the acceleration are vectors, and there is no single sign to compare. So we go back to the meaning: the speed is increasing when its derivative is positive. Differentiate the speed with the chain rule:
$ (dif)/(dif t) sqrt((x'(t))^2 + (y'(t))^2) = (2 x'(t) x''(t) + 2 y'(t) y''(t))/(2 sqrt((x'(t))^2 + (y'(t))^2)) = (x'(t) x''(t) + y'(t) y''(t))/norm(bold(v)(t)). $
When the particle is moving, the bottom is positive. So only the sign of the top matters.

#keybox(title: "Speeding up or slowing down")[
  #set par(justify: false)
  At a time $t$ when the particle is not at rest,
  - the speed is *increasing* if $x'(t) x''(t) + y'(t) y''(t) > 0$;
  - the speed is *decreasing* if $x'(t) x''(t) + y'(t) y''(t) < 0$.
  The rate of change of the speed is $display((x' x'' + y' y'')/norm(bold(v)))$. On a line, $y' = y'' = 0$, and the test becomes "$x'$ and $x''$ have the same sign", the rule from Handout 4.
]

#example("7.4", [Speeding up or slowing down?])[
  (a) For the ball of Example 7.1, is the speed increasing or decreasing at $t = 1$? At $t = 3$? \
  (b) A particle has velocity $bold(v)(t) = vt(t^2 - 1, 2t)$ for $t > 0$. Show that its speed is always increasing, in two ways.

  #sol[ (a) $bold(v)(t) = vt(2, 4 - 2t)$ and $bold(a)(t) = vt(0, -2)$. \
  At $t = 1$: $x' x'' + y' y'' = 2 dot 0 + 2 dot (-2) = -4 < 0$. The speed is decreasing. \
  At $t = 3$: $x' x'' + y' y'' = 2 dot 0 + (-2) dot (-2) = 4 > 0$. The speed is increasing.

  This fits the picture: the ball slows down on the way up and speeds up on the way down. Its smallest speed, $2$~#box[m/s], is at the top, at $t = 2$. \
  (b) *Way 1: the test.* $bold(a)(t) = vt(2t, 2)$, so
  $ x' x'' + y' y'' = (t^2 - 1)(2t) + (2t)(2) = 2t^3 + 2t = 2t(t^2 + 1) > 0 "for" t > 0. $
  *Way 2: the speed itself.* $(t^2 - 1)^2 + (2t)^2 = t^4 - 2t^2 + 1 + 4t^2 = t^4 + 2t^2 + 1 = (t^2 + 1)^2$, so the speed is $t^2 + 1$. Its derivative $2t$ is positive for $t > 0$. (The keybox formula gives the same rate: $display((2t(t^2 + 1))/(t^2 + 1)) = 2t$.)]
]

#check("7.3")[
  + At $t = 2$ a particle has $bold(v)(2) = vt(3, -4)$ and $bold(a)(2) = vt(1, 2)$. Is its speed increasing or decreasing at $t = 2$? At what rate?
  + A particle moves with $x(t) = t^2$ and $y(t) = t^3$. Is its speed increasing or decreasing at $t = 1$? At what rate?
  + A particle has velocity $bold(v)(t) = vt(cos t, 2 sin t)$. Is its speed increasing or decreasing at $t = display(pi/4)$?
  + A particle has velocity $bold(v)(t) = vt(6 - 2t, 4)$. Is its speed increasing or decreasing at $t = 1$? At $t = 4$? At what time is its speed the smallest, and what is that speed?
]

== Velocity from a table, and motion on a circle

On the AP exam the velocity is often given in a table instead of a formula. Then we cannot differentiate, but we can *estimate* the acceleration. As in Handout 4, the derivative at a time between two table values is about the difference quotient (the average rate of change) over that interval. Do this for each component.

#example("7.5", [A velocity table])[
  A drone flies so that its velocity components, in meters per second, are given in the table for some times $t$ (in seconds).
  #vtable(([$t$ (s)], [$0$], [$1$], [$3$], [$4$], [$6$]), ([$x'(t)$ (m/s)], [$2$], [$3$], [$7$], [$6$], [$2$]), ([$y'(t)$ (m/s)], [$-1$], [$0$], [$4$], [$5$], [$2$]))
  (a) Find the speed of the drone at $t = 4$. #h(1em) (b) Describe the direction of motion at $t = 1$ and at $t = 6$. \
  (c) Estimate the acceleration vector $bold(a)(2)$.

  #sol[ (a) $sqrt(6^2 + 5^2) = sqrt(61) approx 7.810$~#box[m/s]. \
  (b) At $t = 1$: $x'(1) = 3 > 0$ and $y'(1) = 0$, so the drone moves straight to the right. At $t = 6$: both components are positive, so it moves to the right and up. \
  (c) Use the table values on each side of $t = 2$, at $t = 1$ and $t = 3$:
  $ bold(a)(2) approx vt((x'(3) - x'(1))/(3 - 1), (y'(3) - y'(1))/(3 - 1)) = vt((7 - 3)/2, (4 - 0)/2) = vt(2, 2) med "m/s"^2. $]
]

#example("7.6", [Moving around a circle])[
  A particle moves on the circle $x(t) = 3 cos t$, $y(t) = 3 sin t$. Find $bold(v)(t)$, the speed, and $bold(a)(t)$. In which direction does the acceleration vector point?

  #grid(columns: (1fr, 28%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  #sol[ $bold(v)(t) = vt(-3 sin t, 3 cos t)$, and the speed is $sqrt(9 sin^2 t + 9 cos^2 t) = 3$.]
  ], fig("p07_circle", width: 100%, caption: [At $t = display(pi/3)$: $bold(v)$ is tangent to the circle, and $bold(a)$ points to the center.]))
  The speed is the constant $3$, because $sqrt(9 sin^2 t + 9 cos^2 t) = sqrt(9 (sin^2 t + cos^2 t)) = sqrt(9)$.

  Next, $bold(a)(t) = vt(-3 cos t, -3 sin t) = -bold(r)(t)$. The vector $-bold(r)(t)$ goes from the particle back to the origin, so the acceleration always points to the *center* of the circle. At $t = display(pi/3)$ the particle is at $(display(3/2), display((3 sqrt(3))/2))$, with $bold(v) = vt(-display((3 sqrt(3))/2), display(3/2))$ and $bold(a) = vt(-display(3/2), -display((3 sqrt(3))/2))$.

  The speed test agrees: $x' x'' + y' y'' = 9 sin t cos t - 9 sin t cos t = 0$, so the speed neither increases nor decreases. Even so, the acceleration is not zero, because the *direction* of the velocity keeps changing. In the plane, an acceleration can change the direction of motion, the speed, or both.
]

#check("7.4")[
  For Problems 1 to 3, a particle moves so that its velocity components, in meters per second, are given in the table.
  #vtable(([$t$ (s)], [$0$], [$2$], [$4$], [$5$], [$8$]), ([$x'(t)$ (m/s)], [$1$], [$4$], [$8$], [$6$], [$0$]), ([$y'(t)$ (m/s)], [$3$], [$0$], [$-2$], [$-6$], [$-4$]))
  + Estimate the acceleration vector $bold(a)(3)$.
  + Find the speed at $t = 5$. In which direction is the particle moving at $t = 4$?
  + At which times in the table is the particle moving straight up, down, left, or right? Say which.
  + A particle moves with $x(t) = 2 cos(3t)$ and $y(t) = 2 sin(3t)$. Show that its speed is constant. Find $bold(a)(t)$ and its length, and say where it points.
  + A particle moves on the ellipse $x(t) = 4 cos t$, $y(t) = 2 sin t$. Find its speed at $t = 0$ and at $t = display(pi/2)$. Is the speed constant?
]

#warnbox[
  - *Adding the components to get the speed.* The speed is $sqrt((x')^2 + (y')^2)$, not $x' + y'$ and not $abs(x') + abs(y')$. For $bold(v) = vt(3, 4)$ the speed is $5$, not $7$.
  - *Using the position instead of the velocity.* $sqrt((x(t))^2 + (y(t))^2)$ is the distance from the origin (Lesson 8), not the speed. The speed uses the *derivatives* $x'(t)$ and $y'(t)$.
  - *"At rest" from one component.* $x'(t) = 0$ alone means the particle moves straight up or down. It is at rest only when $x'(t) = 0$ and $y'(t) = 0$ at the same time $t$.
  - *Judging the speed by one component.* $y'' < 0$ does not mean the particle is slowing down. Use the sign of $x' x'' + y' y''$, which uses all four numbers.
  - *Wrong slope.* The slope of the path is $display((y'(t))/(x'(t)))$. It is not $display((y''(t))/(x''(t)))$, and it is not the speed.
]

#practice(7)[
  + A particle has position $bold(r)(t) = vt(4t - 1, t^2 + 3)$. Find $bold(v)(t)$, $bold(a)(t)$, and the speed at $t = 1$.
  + A particle moves with $x(t) = 4 sqrt(t)$ and $y(t) = t^2$ for $t > 0$. Find $bold(v)(4)$, $bold(a)(4)$, and the speed at $t = 4$.
  + A particle moves with $x(t) = 2 sin(pi t)$ and $y(t) = 2 cos(pi t)$. Show that its speed is constant. Does it move clockwise or counterclockwise? (Hint: look at $bold(v)(0)$ at the starting point.)
  + A particle has velocity $bold(v)(t) = vt(t^2 - 9, 3t - t^2)$. At $t = 2$, which way is it moving (left or right, up or down)? Find its speed and the slope of its path at $t = 2$.
  + A particle moves with $x(t) = t^3 - 3t^2$ and $y(t) = t^2 - 4t$ for $t >= 0$. (a) When is it at rest? (b) When does it move straight up or straight down? Which one? (c) Does it ever move straight left or straight right?
  + A particle moves with $x(t) = e^t$ and $y(t) = e^(-t)$. Describe its direction of motion at $t = 0$, and find the speed and the slope of its path at $t = 0$.
  + At $t = 3$ a particle has $bold(v)(3) = vt(-2, 5)$ and $bold(a)(3) = vt(4, 1)$. Is its speed increasing or decreasing at $t = 3$? At what rate?
  + A particle has velocity $bold(v)(t) = vt(ln(t + 1), t - 2)$ for $t >= 0$. Is its speed increasing or decreasing at $t = 1$? Explain.
  + The table gives the velocity components, in meters per second, of a particle at some times $t$ (in seconds).
    #vtable(([$t$ (s)], [$0$], [$1$], [$2$], [$4$]), ([$x'(t)$ (m/s)], [$3$], [$5$], [$4$], [$-2$]), ([$y'(t)$ (m/s)], [$2$], [$2$], [$0$], [$-3$]))
    (a) Find the speed at $t = 4$. (b) Describe the direction of motion at $t = 2$. (c) Estimate $bold(a)(3)$.
  + A particle moves with $x(t) = 4 cos(2t)$ and $y(t) = 4 sin(2t)$. Find its speed. Show that $bold(a)(t) = -4 bold(r)(t)$, and find $bold(a)(0)$. Where does $bold(a)(0)$ point?
  + A particle moves on the ellipse $x(t) = 3 cos t$, $y(t) = sin t$ for $0 <= t < 2 pi$. Show that the speed is $sqrt(1 + 8 sin^2 t)$. Where on the ellipse is the particle fastest, and where is it slowest? Give the points and the speeds.
  + A particle moves with $x(t) = t^3 - 3t$ and $y(t) = 3t^2$. (a) Show that its speed is $3(t^2 + 1)$. (b) For $-2 <= t <= 2$, when is the speed smallest? (c) Find the time $t > 0$ when the particle moves straight up or down. Which one?
  + #block(breakable: false)[*AP style.* A particle moves in the $x y$-plane with $x(t) = t^3 - 4t$ and $y(t) = t^2 + 2t$. What is the speed of the particle at $t = 1$?
    #choices([$3$], [$sqrt(15)$], [$sqrt(17)$], [$5$])]
  + #calc *AP style.* A particle moves in the $x y$-plane so that $x'(t) = 2t - 3$ and $y'(t) = 3 sin(t^2)$ for $0 <= t <= 3$. (a) Find the speed of the particle and its acceleration vector at $t = 2$. (b) Is the speed increasing or decreasing at $t = 2$? Explain. (c) Find the slope of the path at $t = 2$. (d) Find the time $t$ in $0 < t < 3$ when the particle moves straight up or straight down. Which one is it?
]
