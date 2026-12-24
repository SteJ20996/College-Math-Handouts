#import "tpl.typ": *

#lesson(8, [Planar Motion: Displacement, Position, and Distance Traveled], [Goal: use integrals of the velocity components to find where a particle is, how far it ends from its start, and how far it travels along its path.], newpage: false)

== Position at a later time

In Lesson 7 we went *forward*: from the position we found the velocity and the acceleration. Now we go *backward*, as in Handout 8. The Fundamental Theorem of Calculus works on each component by itself. Since $x(t)$ is an antiderivative of $x'(t)$,
$ integral_a^b x'(t) dif t = x(b) - x(a), $
and the same is true for $y$. In words: the change in $x$ is the integral of $x'$, and the change in $y$ is the integral of $y'$. This is the vector rule $bold(r)(b) = bold(r)(a) + integral_a^b bold(r)'(t) dif t$ of Lesson 6, written out one component at a time.

#keybox(title: "Position from velocity")[
  #set par(justify: false)
  If a particle is at $(x(a), y(a))$ at time $t = a$, then at a later time $t = b$
  $ x(b) = x(a) + integral_a^b x'(t) dif t, #h(2em) y(b) = y(a) + integral_a^b y'(t) dif t. $
  "Where it ends = where it started + how much it moved," once for $x$ and once for $y$.
]

#example("8.1", [Position by hand])[
  A particle has velocity $bold(v)(t) = vt(2t, 3t^2 - 4)$, and at $t = 0$ it is at the point $(1, -2)$. Find its position at $t = 2$. Then find its position at any time $t$.

  #sol[ For each component, add the change to the starting value:
  $ x(2) = 1 + integral_0^2 2t dif t = 1 + [t^2]_0^2 = 1 + 4 = 5, $
  $ y(2) = -2 + integral_0^2 (3t^2 - 4) dif t = -2 + [t^3 - 4t]_0^2 = -2 + (8 - 8) = -2. $
  At $t = 2$ the particle is at $(5, -2)$. For any time $t$, the same steps with $t$ as the upper limit give $x(t) = t^2 + 1$ and $y(t) = t^3 - 4t - 2$. Check: $x(0) = 1$, $y(0) = -2$, and the derivatives are $2t$ and $3t^2 - 4$.]
]

On the AP exam, $x'(t)$ or $y'(t)$ often has no antiderivative that we can write down, such as $sin(t^2)$ or $sqrt(1 + t^3)$. Then the same formula still works. Write the integral by hand, and let the calculator find its value.

#example("8.2", [Position with a calculator])[
  #calc A particle moves with $x'(t) = sqrt(1 + t^3)$ and $y'(t) = sin(t^2)$. At $t = 0$ it is at $(2, 1)$. Find its position at $t = 2$.

  #sol[ $ x(2) = 2 + integral_0^2 sqrt(1 + t^3) dif t approx 2 + 3.241 = 5.241, #h(2em) y(2) = 1 + integral_0^2 sin(t^2) dif t approx 1 + 0.805 = 1.805. $
  The particle is at about $(5.241, 1.805)$. Keep the unrounded values in the calculator and round only at the end.]
]

#check("8.1")[
  + A particle has velocity $bold(v)(t) = vt(4t, 6)$, and at $t = 0$ it is at $(1, -3)$. Find its position at $t = 2$.
  + A particle has $x'(t) = 3t^2 - 2$ and $y'(t) = e^t$. At $t = 0$ it is at $(0, 4)$. Find its position at $t = 1$.
  + A particle has $x'(t) = 2t - 1$ and $y'(t) = t^2$. At $t = 3$ it is at $(5, 10)$. Where was it at $t = 0$?
  + #calc A particle has $x'(t) = e^(-t^2)$ and $y'(t) = ln(1 + t^2)$. At $t = 0$ it is at $(1, -1)$. Find its position at $t = 2$.
]

== Displacement

The *displacement* of a particle from $t = a$ to $t = b$ is its change in position: the vector from the point where it starts to the point where it ends.

#defbox(title: "Displacement vector")[
  #set par(justify: false)
  $ "displacement" = bold(r)(b) - bold(r)(a) = vt(integral_a^b x'(t) dif t, integral_a^b y'(t) dif t). $
  Its length, $sqrt((x(b) - x(a))^2 + (y(b) - y(a))^2)$, is the *straight-line distance* between the start point and the end point.
]

Displacement does not care about the route. Two particles can take very different paths and have the same displacement, as long as they start at the same point and end at the same point.

#example("8.3", [Displacement and its length])[
  #grid(columns: (1fr, 22%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  A particle has velocity $bold(v)(t) = vt(2t, 3t^2)$ for $0 <= t <= 2$, and it starts at the origin. Find its displacement vector and the straight-line distance from its start point to its end point.

  #sol[ $ "displacement" = vt(integral_0^2 2t dif t, integral_0^2 3t^2 dif t) = vt(4, 8). $
  Its length is $sqrt(4^2 + 8^2) = sqrt(80) = 4 sqrt(5) approx 8.944$. The particle ends at $(4, 8)$, about $8.944$ units from where it started.]
  ], fig("p08_disp", width: 100%, caption: [The path $x = t^2$, $y = t^3$ (blue) and the displacement vector (red).]))
]

#check("8.2")[
  For each velocity, find the displacement vector on the interval and its length.
  + $bold(v)(t) = vt(2t, 1)$, #h(3pt) $0 <= t <= 3$
  + $bold(v)(t) = vt(cos t, sin t)$, #h(3pt) $0 <= t <= pi$
  + $bold(v)(t) = vt(3t^2 - 6t, 4)$, #h(3pt) $0 <= t <= 3$. Where does the particle end, compared with where it started?
]

== Total distance traveled

The *total distance traveled* is how far the particle goes along its path, like the number on a car's odometer. On a line (Handout 8) it was the integral of the speed $abs(v(t))$. In the plane it is the same idea: integrate the speed.

#defbox(title: "Total distance traveled")[
  #set par(justify: false)
  The total distance traveled by a particle from $t = a$ to $t = b$ is
  $ "total distance" = integral_a^b norm(bold(v)(t)) dif t = integral_a^b sqrt((x'(t))^2 + (y'(t))^2) dif t. $
]

This is the arc length integral of Lesson 4, with time as the parameter. The difference is only in what it measures. Arc length is the length of the curve. Distance traveled counts every trip along the curve. When the particle traces its path exactly once, the two are equal. When it goes back over part of its path, the distance traveled is larger. Also, the distance traveled is never less than the length of the displacement, since a straight segment is the shortest way between two points. This makes a good check.

#example("8.4", [Distance traveled versus displacement])[
  For the particle of Example 8.3, find the total distance traveled from $t = 0$ to $t = 2$, and compare it with the length of the displacement.

  #sol[ The speed is $sqrt((2t)^2 + (3t^2)^2) = sqrt(4t^2 + 9t^4) = sqrt(t^2 (4 + 9t^2)) = t sqrt(4 + 9t^2)$, since $t >= 0$. Let $u = 4 + 9t^2$, so $dif u = 18 t dif t$. When $t = 0$, $u = 4$, and when $t = 2$, $u = 40$:
  $ integral_0^2 t sqrt(4 + 9t^2) dif t = 1/18 integral_4^40 u^(1/2) dif u = 1/27 [u^(3/2)]_4^40 = (80 sqrt(10) - 8)/27 approx 9.073. $
  The particle travels about $9.073$ units, a little more than the $8.944$ units of its displacement, because its path bends. (This path is the curve $x = t^2$, $y = t^3$ of Lesson 4, traced once, so $9.073$ is also its arc length.)]
]

#example("8.5", [Going back over the path])[
  #grid(columns: (1fr, 26%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  (a) A particle moves with $x(t) = sin t$ and $y(t) = 2 sin t$ for $0 <= t <= pi$. Find its displacement and the total distance traveled.
  \
  (b) A particle moves with $x(t) = 3 cos t$, $y(t) = 3 sin t$ for $0 <= t <= 4 pi$. Find the total distance traveled and the length of its path.

  #sol[ (a) The particle is always on the line $y = 2x$. At $t = 0$ it is at $(0, 0)$, at $t = display(pi/2)$ at $(1, 2)$, and at $t = pi$ back at $(0, 0)$. The displacement is $vt(0, 0)$.]
  ], fig("p08_back", width: 100%, caption: [In (a) the particle goes out to $(1, 2)$ and comes back.]))
  The speed is $sqrt(cos^2 t + 4 cos^2 t) = sqrt(5) abs(cos t)$, so
  $ "total distance" = integral_0^pi sqrt(5) abs(cos t) dif t = sqrt(5) (integral_0^(pi/2) cos t dif t - integral_(pi/2)^pi cos t dif t) = sqrt(5) (1 + 1) = 2 sqrt(5). $
  This is twice the length $sqrt(5)$ of the segment from $(0, 0)$ to $(1, 2)$: out and back.
  \
  (b) The speed is $sqrt(9 sin^2 t + 9 cos^2 t) = 3$, so the total distance is $integral_0^(4 pi) 3 dif t = 12 pi approx 37.699$. The path is the circle of radius $3$, with length $2 pi dot 3 = 6 pi$. The particle goes around twice, so the distance traveled is twice the length of the path. Its displacement is $vt(0, 0)$.
]

#check("8.3")[
  + A particle has velocity $bold(v)(t) = vt(2t, t^2 - 1)$ for $0 <= t <= 3$. Show that its speed is $t^2 + 1$. Find the total distance traveled and the length of the displacement, and check that the distance is the larger one.
  + A particle moves with $x(t) = 5 cos t$, $y(t) = 5 sin t$ for $0 <= t <= 3 pi$. Find the total distance traveled and the length of the displacement.
  + #calc A particle has velocity $bold(v)(t) = vt(t^2 - 4, 2t)$. Find the total distance traveled from $t = 0$ to $t = 3$.
  + A particle moves with $x(t) = 3 sin t$ and $y(t) = 4 sin t$ for $0 <= t <= pi$. Without a long calculation, find the displacement and the total distance traveled. Explain.
]

== Distance from the origin, average speed, and an AP question

Three more quantities come up often.
- The *distance from the origin* at time $t$ is the length of the position vector, $norm(bold(r)(t)) = sqrt((x(t))^2 + (y(t))^2)$. It uses the position, not the velocity.
- The *average speed* on $[a, b]$ is the total distance traveled divided by the time, $display(("total distance")/(b - a))$.
- *Farthest left or right* (or lowest or highest): $x(t)$ is a function of $t$, so use the Candidates Test from Handout 5. Check the endpoints and the times where $x'(t) = 0$ (or changes sign).

#example("8.6", [A full AP free-response question])[
  #grid(columns: (1fr, 34%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  #calc A particle moves in the $x y$-plane so that for $0 <= t <= 3$,
  $ x'(t) = e^(t/2) - 2 #h(1em) "and" #h(1em) y'(t) = sin(t^2), $
  where $x$ and $y$ are in meters and $t$ is in seconds. At $t = 0$ the particle is at $(1, 2)$.
  ], fig("p08_ap", width: 100%, caption: [The path for $0 <= t <= 3$. At the farthest-left point the velocity is vertical.]))
  (a) Find the speed of the particle and its acceleration vector at $t = 2$.
  \
  (b) Find the position of the particle at $t = 3$ and its distance from the origin then.
  \
  (c) Find the total distance traveled by the particle from $t = 0$ to $t = 3$, and its average speed on $[0, 3]$.
  \
  (d) At what time is the particle farthest to the left? At that time, is it moving straight up or straight down?

  #sol[ (a) $x'(2) = e - 2 approx 0.718$ and $y'(2) = sin 4 approx -0.757$, so the speed is $sqrt((e - 2)^2 + sin^2 4) approx 1.043$~#box[m/s]. Next, $x''(t) = display(1/2) e^(t/2)$ and $y''(t) = 2t cos(t^2)$, so
  $ bold(a)(2) = vt(e/2, 4 cos 4) approx vt(1.359, -2.615) med "m/s"^2. $
  (b) $x(3) = 1 + integral_0^3 (e^(t/2) - 2) dif t approx 1.963$ and $y(3) = 2 + integral_0^3 sin(t^2) dif t approx 2.774$. The particle is at about $(1.963, 2.774)$, and its distance from the origin is $sqrt(1.963^2 + 2.774^2) approx 3.398$~#box[m].
  \
  (c) $integral_0^3 sqrt((e^(t/2) - 2)^2 + sin^2 (t^2)) dif t approx 3.347$~#box[m]. The average speed is about $display(3.347/3) approx 1.116$~#box[m/s].
  \
  (d) $x'(t) = 0$ when $e^(t/2) = 2$, so $t = 2 ln 2 approx 1.386$. For $t < 2 ln 2$, $x'(t) < 0$ (moving left), and after it $x'(t) > 0$ (moving right). Candidates:
  $ x(0) = 1, #h(1.5em) x(2 ln 2) = 1 + integral_0^(2 ln 2) x'(t) dif t approx 0.227, #h(1.5em) x(3) approx 1.963. $
  The particle is farthest left at $t = 2 ln 2 approx 1.386$~#box[s]. Then $x' = 0$ and $y' = sin((2 ln 2)^2) approx 0.939 > 0$, so it is moving straight up.]

  In (c), the distance traveled, $3.347$~#box[m], is more than the straight-line distance from $(1, 2)$ to $(1.963, 2.774)$, about $1.236$~#box[m]. The check passes.
]

#check("8.4")[
  + A particle has position $bold(r)(t) = vt(2t, t^2 - 1)$. Find its distance from the origin at time $t$ as a simple formula, then at $t = 3$.
  + Find the average speed of the particle in Problem 1 of Check 8.3 on $[0, 3]$.
  + A particle has $x'(t) = 3 - t^2$ and $y'(t) = 2t$, and at $t = 0$ it is at $(0, 1)$. For $0 <= t <= 3$, at what time is the particle farthest to the right? Where is it then?
]

#warnbox[
  - *Forgetting the starting point.* $integral_0^3 x'(t) dif t$ is the *change* in $x$, not $x(3)$. Add the starting value: $x(3) = x(0) + integral_0^3 x'(t) dif t$.
  - *Mixing up displacement and distance.* Displacement is a vector found from $integral x'$ and $integral y'$, and it can be $vt(0, 0)$. Total distance traveled is a number found from $integral sqrt((x')^2 + (y')^2)$. It is never less than the length of the displacement.
  - *Integrating the wrong thing.* Total distance is not $integral (x' + y') dif t$, and it is not $sqrt((integral x' dif t)^2 + (integral y' dif t)^2)$ (that is the length of the displacement). The square root goes *inside* the integral.
  - *Using arc length when the path is traced more than once.* The arc length of the curve counts each part once. The distance traveled counts each trip, so on a circle traced twice it is twice the circumference.
  - *Speed from the position.* Distance traveled integrates the speed $sqrt((x'(t))^2 + (y'(t))^2)$, not the distance from the origin $sqrt((x(t))^2 + (y(t))^2)$.
]

#practice(8)[
  + A particle has velocity $bold(v)(t) = vt(6t, 2)$, and at $t = 0$ it is at $(1, 0)$. Find its position at $t = 3$.
  + A particle has velocity $bold(v)(t) = vt(cos t, -sin t)$, and at $t = 0$ it is at $(0, 1)$. Find its position at $t = display(pi/2)$.
  + A particle has velocity $bold(v)(t) = vt(3t^2, 4t)$. Find its displacement vector from $t = 0$ to $t = 2$ and its length.
  + A particle has velocity $bold(v)(t) = vt(3t^2, 3t)$. Show that its speed is $3t sqrt(t^2 + 1)$ for $t >= 0$, and find the total distance traveled from $t = 0$ to $t = sqrt(3)$.
  + A particle has velocity $bold(v)(t) = vt(6t, 3t^2 - 3)$. Show that its speed is $3(t^2 + 1)$, and find the total distance traveled from $t = 0$ to $t = 2$. Then find the average speed on $[0, 2]$.
  + A particle moves with $x(t) = 2 cos(pi t)$, $y(t) = 2 sin(pi t)$ for $0 <= t <= 3$. Find the total distance traveled, the length of the path (the circle), and the length of the displacement.
  + A particle has velocity $bold(v)(t) = vt(2t, 2)$, and at $t = 0$ it is at $(-4, 0)$. (a) Find its position at time $t$. (b) Find its distance from the origin at $t = 2$. (c) For $t >= 0$, when is it closest to the origin, and how close does it get?
  + A particle moves with $x(t) = t^2 - 2t$ and $y(t) = 2t^2 - 4t$ for $0 <= t <= 2$. Find its displacement and the total distance traveled. Why is the distance not $0$?
  + The table gives the velocity component $x'(t)$, in meters per second, of a particle at some times $t$ (in seconds), and $x(0) = 5$ meters.
    #vtable(([$t$ (s)], [$0$], [$1$], [$3$], [$4$]), ([$x'(t)$ (m/s)], [$2$], [$4$], [$3$], [$-1$]))
    Use a trapezoidal sum with the three intervals to estimate $x(4)$.
  + #calc A particle has $x'(t) = sqrt(1 + t^2)$ and $y'(t) = cos(t^2)$, and at $t = 0$ it is at $(0, 1)$. Find its position at $t = 2$.
  + #calc A particle has velocity $bold(v)(t) = vt(e^(-t), 2 sin t)$. Find the total distance traveled from $t = 0$ to $t = 2$, and the length of the displacement on $[0, 2]$.
  + #block(breakable: false)[*AP style.* A particle moves in the $x y$-plane with velocity $vt(x'(t), y'(t))$. Which expression gives the total distance traveled from $t = 0$ to $t = 3$?
    #choices2([$integral_0^3 (x'(t) + y'(t)) dif t$], [$sqrt((integral_0^3 x'(t) dif t)^2 + (integral_0^3 y'(t) dif t)^2)$], [$integral_0^3 sqrt((x'(t))^2 + (y'(t))^2) dif t$], [$integral_0^3 sqrt((x(t))^2 + (y(t))^2) dif t$])]
  + #calc *AP style.* A particle moves in the $x y$-plane so that $x'(t) = 2 cos(t^2)$ and $y'(t) = sqrt(t + 1)$ for $0 <= t <= 2$, where $x$ and $y$ are in meters and $t$ is in seconds. At $t = 0$ the particle is at $(-2, 3)$. (a) Find the position of the particle at $t = 2$. (b) Find the distance of the particle from the origin at $t = 2$. (c) Find the total distance traveled from $t = 0$ to $t = 2$. (d) At what time in $0 < t < 2$ is the particle farthest to the right? Is it moving straight up or straight down then?
]
