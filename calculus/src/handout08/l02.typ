#import "tpl.typ": *

#lesson(2, [Connecting Position, Velocity, and Acceleration of Functions Using Integrals], [Goal: go backward from acceleration to velocity to position with integrals, and tell displacement apart from total distance traveled.], newpage: false)

== Position from velocity

In Handout 4 you went *forward*: from the position $s(t)$ of a particle moving along a line, you found the velocity $v(t) = s'(t)$ and the acceleration $a(t) = v'(t)$. Now we go *backward*. Since velocity is the rate of change of position, the Fundamental Theorem of Calculus (Handout 6) gives
$ integral_a^b v(t) dif t = s(b) - s(a). $
The right side is the change in position from time $a$ to time $b$.

#defbox(title: "Displacement")[
  The *displacement* of a particle from $t = a$ to $t = b$ is its change in position, $s(b) - s(a)$. It is found from the velocity by
  $ "displacement" = integral_a^b v(t) dif t. $
  It is the *signed area* between the graph of $v$ and the $t$-axis. A positive displacement means the particle ends to the right of where it started; a negative one, to the left.
]

If we also know where the particle was at one time, we can find where it is at any other time:
$ s(b) = s(a) + integral_a^b v(t) dif t, quad "and in particular" quad s(t) = s(0) + integral_0^t v(u) dif u. $
"Where you end up = where you started + how much you moved." (The letter $u$ inside the integral is just a name for the time variable, so that it is not confused with the upper limit $t$.)

#example("2.1", [Position from velocity])[
  A particle moves along the $x$-axis with velocity $v(t) = 3t^2 - 12$ meters per second, and its position at $t = 0$ is $s(0) = 5$ meters. (a) Find the displacement from $t = 0$ to $t = 3$. (b) Find $s(3)$. (c) Find a formula for $s(t)$.

  #sol[ (a) $integral_0^3 (3t^2 - 12) dif t = [t^3 - 12t]_0^3 = 27 - 36 = -9$ meters. The particle ends $9$ m to the left of where it started.
  \
  (b) $s(3) = s(0) + integral_0^3 v(t) dif t = 5 + (-9) = -4$ meters.
  \
  (c) $s(t) = 5 + integral_0^t (3u^2 - 12) dif u = 5 + [u^3 - 12u]_0^t = t^3 - 12t + 5$. Check: $s'(t) = 3t^2 - 12 = v(t)$ and $s(0) = 5$. #sym.checkmark]
]

#check("2.1")[
  + $v(t) = 2t + 3$ m/s and $s(0) = 4$ m. Find $s(2)$.
  + $v(t) = 3t^2 - 6t$ ft/s and $s(1) = 2$ ft. Find $s(3)$.
  + $v(t) = cos t$ cm/s and $s(0) = -1$ cm. Find a formula for $s(t)$, then find $s(display(pi/2))$.
  + $v(t) = display(6/(t + 1))$ m/s for $t >= 0$, and $s(0) = 0$. Find $s(3)$.
]

== Displacement versus total distance traveled

Displacement counts motion to the left as negative, so back-and-forth motion can cancel out. The *total distance traveled* counts every bit of motion as positive. Since speed is $abs(v(t))$, distance is the integral of speed.

#defbox(title: "Total distance traveled")[
  The *total distance traveled* from $t = a$ to $t = b$ is
  $ "total distance" = integral_a^b abs(v(t)) dif t. $
  It is the *total* (unsigned) area between the graph of $v$ and the $t$-axis. It is never negative, and it is never less than the size of the displacement.
]

To integrate $abs(v(t))$ by hand, find the times where $v$ *changes sign*. Split the interval there. On each piece, integrate $v$ and take the absolute value of the result. Then add.

#example("2.2", [A velocity that changes sign])[
  #grid(columns: (1fr, 36%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  A particle has velocity $v(t) = t^2 - 4t + 3$ ft/s for $0 <= t <= 4$. Find (a) the displacement and (b) the total distance traveled.

  #sol[ An antiderivative of $v$ is $F(t) = display(t^3/3) - 2t^2 + 3t$.
  \
  (a) Displacement $= integral_0^4 v(t) dif t$
  $ = F(4) - F(0) = 64/3 - 32 + 12 = 4/3 "ft". $]
  ], fig("p02_vsigned", width: 100%, caption: [$v(t) = (t - 1)(t - 3)$. Blue area counts $+$, red area counts $-$.]))
  (b) Factor: $v(t) = (t - 1)(t - 3)$. So $v > 0$ on $(0, 1)$, $v < 0$ on $(1, 3)$, and $v > 0$ on $(3, 4)$. Split at $t = 1$ and $t = 3$:
  $ integral_0^1 v dif t = F(1) - F(0) = 4/3, quad integral_1^3 v dif t = F(3) - F(1) = 0 - 4/3 = -4/3, quad integral_3^4 v dif t = 4/3 - 0 = 4/3. $
  Total distance $= display(4/3) + abs(-display(4/3)) + display(4/3) = 4$ ft. The particle moved $4$ ft in all, but it ended only $display(4/3)$ ft from its start.
]

When the velocity graph is made of line segments, find each area with geometry: triangles, rectangles, and trapezoids. The graph also tells you when the particle moves right ($v > 0$) and left ($v < 0$). To find where it is *farthest* left or right, use the Candidates Test from Handout 5: the position $s$ can have its largest or smallest value only at an endpoint or where $v = s'$ changes sign.

#example("2.3", [Reading a velocity graph])[
  #grid(columns: (1fr, 44%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  A particle moves along a line with velocity $v(t)$~#box[m/s], shown for $0 <= t <= 10$ seconds. Its position at $t = 0$ is $s(0) = -3$ m.
  \
  (a) Find the displacement and the total distance traveled on $[0, 10]$.
  \
  (b) Find $s(5)$ and $s(10)$.
  \
  (c) When on $[0, 10]$ is the particle farthest to the right? What is its position then?
  ], fig("p02_vgraph", width: 100%, caption: [The graph of $v$. The numbers are signed areas.]))

  #sol[ The areas: on $[0, 2]$ a triangle, $display(1/2) dot 2 dot 4 = 4$; on $[2, 5]$ a rectangle, $3 dot 4 = 12$; on $[5, 7]$ a triangle, $4$; on $[7, 9]$ a triangle below the axis, $-display(1/2) dot 2 dot 3 = -3$; on $[9, 10]$ a rectangle below the axis, $-3$.
  \
  (a) Displacement $= 4 + 12 + 4 - 3 - 3 = 14$ m. Total distance $= 4 + 12 + 4 + 3 + 3 = 26$ m.
  \
  (b) $s(5) = -3 + (4 + 12) = 13$ m and $s(10) = -3 + 14 = 11$ m.
  \
  (c) $v$ changes from positive to negative only at $t = 7$. Candidates: $s(0) = -3$, #h(3pt) $s(7) = -3 + 20 = 17$, #h(3pt) $s(10) = 11$. The particle is farthest to the right at $t = 7$ seconds, at $s = 17$ m. (It is farthest to the left at $t = 0$.)]
]

#check("2.2")[
  For Problems 1 to 3, find the displacement and the total distance traveled on the interval. Velocity is in m/s.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $v(t) = 2t - 6$, #h(3pt) $0 <= t <= 5$
    + $v(t) = cos t$, #h(3pt) $0 <= t <= pi$
  ],
  [
    #set enum(start: 3)
    + $v(t) = t^2 - 1$, #h(3pt) $0 <= t <= 2$
  ])
  #grid(columns: (1fr, 38%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  #set enum(start: 4)
  + The velocity $v(t)$, in m/s, of a particle is shown for $0 <= t <= 6$ seconds, and $s(0) = 3$ m. (a) Find the displacement and the total distance traveled on $[0, 6]$. (b) Find $s(6)$. (c) When is the particle farthest to the left, and where is it then?
  ], fig("p02_vg2", width: 100%, caption: [The graph of $v$ for Problem 4.]))
]

== Velocity from acceleration

Acceleration is the rate of change of velocity, $a(t) = v'(t)$. So the same idea works one level up:
$ v(t) = v(0) + integral_0^t a(u) dif u. $
With an acceleration, a starting velocity, and a starting position, find the position in *two steps*: first integrate $a$ to get $v$, then integrate $v$ to get $s$. Each step needs its own starting value.

#example("2.4", [From acceleration to position])[
  A particle has acceleration $a(t) = 6t - 4$ m/s#super[2], with $v(0) = -2$ m/s and $s(0) = 1$ m.
  (a) Find $v(t)$. #h(1em) (b) Find $s(t)$ and $s(2)$. #h(1em) (c) Is the particle speeding up or slowing down at $t = 2$?

  #sol[ (a) $v(t) = -2 + integral_0^t (6u - 4) dif u = -2 + [3u^2 - 4u]_0^t = 3t^2 - 4t - 2$ m/s.
  \
  (b) $s(t) = 1 + integral_0^t (3u^2 - 4u - 2) dif u = t^3 - 2t^2 - 2t + 1$ m. So $s(2) = 8 - 8 - 4 + 1 = -3$ m.
  \
  (c) Recall from Handout 4: the particle speeds up when $v$ and $a$ have the *same sign*, and slows down when they have opposite signs. At $t = 2$: $v(2) = 12 - 8 - 2 = 2 > 0$ and $a(2) = 12 - 4 = 8 > 0$. Same sign, so the particle is *speeding up*.]
]

You can also do it with indefinite integrals: $v(t) = integral (6t - 4) dif t = 3t^2 - 4t + C$, and $v(0) = -2$ gives $C = -2$. Both ways give the same answer. The definite-integral form $v(t) = v(0) + integral_0^t a(u) dif u$ puts the starting value in for you.

#check("2.3")[
  + $a(t) = 4$ m/s#super[2] and $v(0) = -3$ m/s. Find $v(t)$ and $v(2)$.
  + $a(t) = 6t$ m/s#super[2], $v(0) = 2$ m/s, and $s(0) = 1$ m. Find $v(t)$, $s(t)$, and $s(2)$.
  + A ball is thrown straight up from a height of $20$ ft with velocity $32$ ft/s. Its acceleration is $a(t) = -32$ ft/s#super[2]. Find $v(t)$ and the height $s(t)$, then the greatest height of the ball.
  + $a(t) = e^(-t)$ m/s#super[2], $v(0) = 0$, and $s(0) = 0$. Find $v(t)$ and $s(2)$.
]

== Velocity from a table, and average velocity

When only a table of velocities is known, *estimate* the displacement with a Riemann sum or a trapezoidal sum (Handout 6). The *average velocity* on $[a, b]$ can be found two ways, and they agree:
$ "average velocity" = (s(b) - s(a))/(b - a) = 1/(b - a) integral_a^b v(t) dif t. $
The first is the average rate of change of position. The second is the average value of velocity (Lesson 1).

#example("2.5", [A table of velocities])[
  #grid(columns: (1fr, auto), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  A runner moves along a straight path. The runner's velocity $v(t)$, in meters per second, is positive for $0 < t <= 10$ and is shown at some times $t$ (in seconds).
  ], vtable(([$t$ (s)], [$0$], [$2$], [$5$], [$6$], [$10$]), ([$v(t)$ (m/s)], [$0$], [$6$], [$9$], [$8$], [$4$])))
  (a) Use a trapezoidal sum with the four intervals to estimate $integral_0^10 v(t) dif t$. Explain its meaning, with units.
  \
  (b) Estimate the runner's average velocity on $[0, 10]$.
  \
  (c) Find the runner's average acceleration on $[2, 5]$.

  #sol[ (a) The widths are $2$, $3$, $1$, $4$:
  $ integral_0^10 v(t) dif t approx 2 dot (0 + 6)/2 + 3 dot (6 + 9)/2 + 1 dot (9 + 8)/2 + 4 dot (8 + 4)/2 = 6 + 22.5 + 8.5 + 24 = 61. $
  The units are (m/s) times s, which is meters. Meaning: the runner's displacement from $t = 0$ to $t = 10$ seconds is about $61$ meters. Since $v > 0$, the runner never turns back, so this is also the distance run.
  \
  (b) Average velocity $approx display(61/10) = 6.1$ m/s.
  \
  (c) Average acceleration is the average rate of change of velocity: $display((v(5) - v(2))/(5 - 2) = (9 - 6)/3) = 1$ m/s#super[2]. (This is also the average value of $a$ on $[2, 5]$.)]
]

== Calculator questions

On calculator questions the velocity is often a formula you cannot integrate by hand. The calculator does three jobs: find where $v(t) = 0$ (where the particle can change direction), evaluate $integral_a^b v(t) dif t$ (displacement), and evaluate $integral_a^b abs(v(t)) dif t$ (total distance) directly, with no need to split the interval. Store long decimals in the calculator, and round only the final answer to three decimal places.

#example("2.6", [An AP-style particle question])[
  #grid(columns: (1fr, 36%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  #calc A particle moves along the $x$-axis with velocity $v(t) = 2 sin(e^(t/4)) + 1$ for $0 <= t <= 6$ ($t$ in seconds, $v$ in m/s). Its position at $t = 0$ is $x(0) = -2$ m.
  \
  (a) At what time does the particle change direction?
  \
  (b) Find the position of the particle at $t = 6$.
  \
  (c) Find the total distance traveled on $[0, 6]$.
  \
  (d) Is the particle speeding up or slowing down at $t = 5.5$? Explain.
  ], fig("p02_vcalc", width: 100%, caption: [The graph of $v$ on $[0, 6]$.]))

  #sol[ (a) Solve $v(t) = 0$ on the calculator: $t approx 5.196$. The graph shows that $v$ changes from positive to negative there, so the particle changes direction at $t approx 5.196$ seconds.
  \
  (b) $x(6) = -2 + integral_0^6 v(t) dif t approx -2 + 11.69628 approx 9.696$ m.
  \
  (c) Total distance $= integral_0^6 abs(v(t)) dif t approx 12.573$ m.
  \
  (d) $v(5.5) approx -0.453 < 0$ and $a(5.5) = v'(5.5) approx -1.359 < 0$ (use the calculator's numerical derivative). Velocity and acceleration have the same sign, so the particle is speeding up.]
]

#check("2.4")[
  + #block(breakable: false)[A car's velocity $v(t)$, in meters per minute, is positive and is shown in the table. (a) Use a trapezoidal sum with the four intervals to estimate $integral_0^8 v(t) dif t$, and explain its meaning with units. (b) Use your answer to estimate the car's average velocity on $[0, 8]$.
    #vtable(([$t$ (min)], [$0$], [$2$], [$4$], [$6$], [$8$]), ([$v(t)$ (m/min)], [$10$], [$14$], [$20$], [$16$], [$12$]))]
  + A particle has velocity $v(t) = 3t^2 + 2$ ft/s. Find its average velocity on $[0, 2]$.
  + #calc A particle has velocity $v(t) = cos(t^2)$ m/s for $0 <= t <= 2$. Find the time where it changes direction, its displacement, and its total distance traveled on $[0, 2]$.
]

#warnbox[
  - *Using $integral_a^b v(t) dif t$ for total distance.* That is the displacement. Distance needs $integral_a^b abs(v(t)) dif t$: split where $v$ changes sign, or use the calculator.
  - *Forgetting the starting position.* $integral_a^b v(t) dif t$ is the *change* in position. To get the position, add it to $s(a)$.
  - *Using one starting value for two steps.* From $a(t)$, use $v(0)$ to find $v(t)$, then $s(0)$ to find $s(t)$. Do not put $s(0)$ in the velocity.
  - *Wrong candidates for farthest left or right.* Check the endpoints and the times where $v$ *changes sign*, not only where $v = 0$.
  - *Missing units.* An integral of velocity (m/s) over time (s) is in meters. An average velocity is in m/s.
]

#practice(2)[
  + A particle has velocity $v(t) = 4t - 2$ m/s and $s(0) = 3$ m. Find $s(3)$.
  + $v(t) = 6 - 2t$ ft/s for $0 <= t <= 5$. Find the displacement and the total distance traveled.
  + $v(t) = sin t$ m/s for $0 <= t <= 2 pi$. Find the displacement and the total distance traveled.
  + $v(t) = t^3 - 4t$ m/s for $0 <= t <= 3$. Find the displacement and the total distance traveled.
  + A particle has acceleration $a(t) = 2t + 1$ m/s#super[2], $v(0) = -6$ m/s, and $s(0) = 0$. (a) Find $v(t)$ and $s(t)$. (b) Find $s(3)$. (c) Find the total distance traveled on $[0, 3]$.
  + A particle has acceleration $a(t) = 12 cos(2t)$ cm/s#super[2], $v(0) = 0$, and $s(0) = 0$. Find $v(t)$, $s(t)$, and $s(display(pi/2))$.
  #grid(columns: (1fr, 38%), column-gutter: 14pt, align: horizon, [
    #set par(justify: false)
    #set enum(start: 7)
    + The velocity $v(t)$, in m/s, of a particle is shown for $0 <= t <= 8$ seconds, and $s(0) = 1$ m. (a) Find the displacement and the total distance traveled. (b) Find $s(8)$. (c) When is the particle farthest left and farthest right on $[0, 8]$? Give the positions.
    ], fig("p02_vpr", width: 100%, caption: [The graph of $v$ for Problem 7.]))
  #set enum(start: 8)
  + #block(breakable: false)[A cyclist's velocity $v(t)$, in ft/s, is positive and is shown in the table, and the cyclist's position at $t = 0$ is $100$ ft. (a) Use a right Riemann sum and then a trapezoidal sum, each with the four intervals, to estimate $integral_0^12 v(t) dif t$. (b) Use the trapezoidal estimate to estimate the cyclist's position at $t = 12$ and average velocity on $[0, 12]$.
    #vtable(([$t$ (s)], [$0$], [$3$], [$5$], [$9$], [$12$]), ([$v(t)$ (ft/s)], [$20$], [$26$], [$30$], [$18$], [$12$]))]
  + A particle has position $s(t) = t^3 - 3t^2$ meters. Find its average velocity on $[1, 4]$ in two ways: from the positions, and as the average value of $v(t)$.
  + A ball is thrown straight up from the ground with velocity $64$ ft/s, and $a(t) = -32$ ft/s#super[2]. (a) Find its height $s(t)$. (b) Find its greatest height and when it hits the ground. (c) Find its displacement and the total distance it travels from the throw until it hits the ground.
  + A particle has $a(t) = 6t - 6$ m/s#super[2], $v(0) = -9$ m/s, and $s(0) = 0$. (a) Find $v(t)$. Is the particle speeding up or slowing down at $t = 2$? (b) Find the total distance traveled on $[0, 4]$.
  + #calc *AP style.* A particle moves along the $x$-axis with velocity $v(t) = 4 sin(display(t^2/3))$ for $0 <= t <= 4$ ($t$ in seconds, $v$ in m/s), and $x(0) = 1$ m. (a) When does the particle change direction? (b) Find $x(4)$. (c) Find the total distance traveled. (d) Is the particle speeding up or slowing down at $t = 3.5$? Explain.
  + #block(breakable: false)[*AP style.* A particle has velocity $v(t) = t^2 - 6t + 8$ for $0 <= t <= 5$. Which expression gives the total distance traveled on $[0, 5]$?
    #choices2([$integral_0^5 v(t) dif t$], [$integral_0^2 v(t) dif t - integral_2^4 v(t) dif t + integral_4^5 v(t) dif t$], [$abs(integral_0^5 v(t) dif t)$], [$integral_0^4 v(t) dif t - integral_4^5 v(t) dif t$])]
]
