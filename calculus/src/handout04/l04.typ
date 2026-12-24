#import "tpl.typ": *

#lesson(4, [Acceleration, Speeding Up, and Slowing Down], [Goal: use acceleration with velocity to decide when an object speeds up or slows down, and work with vertical motion.])

== Acceleration

Handout 3 (Lesson 11) introduced acceleration. Velocity tells how fast position changes. *Acceleration* tells how fast velocity changes.

#defbox(title: "Acceleration")[
  If a particle has position $s(t)$ and velocity $v(t)$, its *acceleration* is
  $ a(t) = v'(t) = s''(t). $
  Its units are velocity units per time unit. If $v$ is in meters per second, then $a$ is in meters per second per second, written m/s#super[2].
]

$a(t) > 0$ means the velocity is increasing. $a(t) < 0$ means the velocity is decreasing. This is about the *velocity*, not the speed, as the next part shows.

#example("4.1", [Finding acceleration])[
  A particle has position $s(t) = t^3 - 9t^2 + 24t$ feet at time $t$ seconds (the particle of Lesson 3). Find $v(t)$ and $a(t)$. Compare the motion at $t = 1$ and $t = 5$.

  #sol[ $v(t) = 3t^2 - 18t + 24$ ft/s and $a(t) = v'(t) = 6t - 18$ ft/s#super[2].
  \
  At $t = 1$: $v = 9$ and $a = -12$. At $t = 5$: $v = 9$ and $a = 12$.
  \
  The velocity is the same, $9$ ft/s, at both times. At $t = 1$ the velocity is dropping by about $12$ ft/s each second. At $t = 5$ it is rising by about $12$ ft/s each second.]
]

#check("4.1")[
  + A particle has position $s(t) = 2t^3 - 5t^2 + t$ meters at time $t$ seconds. Find $a(t)$ and $a(2)$.
  + A particle has position $s(t) = 4 sin(2t)$ cm at time $t$ seconds. Find $a(display(pi/4))$.
  + A particle has velocity $v(t) = t + e^(-t)$ m/s. Find $a(0)$. What does it tell you?
  + A particle has position $s(t) = t^3 - 6t^2 + 5$. When is its acceleration $0$, and what is its velocity at that time?
]

== Speeding up and slowing down

Speed is $|v(t)|$, the distance of $v$ from $0$. So the question "is the particle speeding up?" asks whether $v$ is moving *away from* $0$.

- If $v > 0$ and $a > 0$: $v$ is positive and growing, like $3, 4, 5$. Speed goes up.
- If $v < 0$ and $a < 0$: $v$ is negative and decreasing, like $-3, -4, -5$. The speed $3, 4, 5$ goes up.
- If $v > 0$ and $a < 0$: $v$ is positive and shrinking toward $0$. Speed goes down.
- If $v < 0$ and $a > 0$: $v$ is negative and rising toward $0$, like $-5, -4, -3$. Speed goes down.

#keybox(title: "Speeding up or slowing down")[
  - $v$ and $a$ have the *same sign*: the particle is *speeding up*.
  - $v$ and $a$ have *opposite signs*: the particle is *slowing down*.
  A negative acceleration alone does not mean slowing down. You always need both signs.
]

To find every interval, put the zeros of $v$ and the zeros of $a$ on one time line and make a sign chart with a row for each.

#example("4.2", [A sign chart with two rows])[
  For $s(t) = t^3 - 9t^2 + 24t$ on $0 <= t <= 6$, find when the particle is speeding up and when it is slowing down.

  #sol[ $v(t) = 3(t - 2)(t - 4)$ is zero at $t = 2$ and $4$. $a(t) = 6t - 18 = 6(t - 3)$ is zero at $t = 3$. These three times split the interval into four pieces.
  #vtable(([Interval], [$0 < t < 2$], [$2 < t < 3$], [$3 < t < 4$], [$4 < t < 6$]), ([sign of $v$], [$+$], [$-$], [$-$], [$+$]), ([sign of $a$], [$-$], [$-$], [$+$], [$+$]), ([speed], [slowing down], [speeding up], [slowing down], [speeding up]))
  The particle speeds up for $2 < t < 3$ and $4 < t < 6$. It slows down for $0 < t < 2$ and $3 < t < 4$.]
]

#example("4.3", [Velocity given directly])[
  (a) $v(t) = 3t^2 - 12t + 9$ m/s. Is the particle speeding up or slowing down at $t = 4$? At $t = display(5/2)$?
  \
  (b) $v(t) = cos t$ m/s. Is the particle speeding up or slowing down at $t = 2$?

  #sol[ (a) $a(t) = 6t - 12$. At $t = 4$: $v = 9 > 0$ and $a = 12 > 0$. Same sign: speeding up.
  \
  At $t = display(5/2)$: $v = display(75/4) - 30 + 9 = display(-9/4) < 0$ and $a = 3 > 0$. Opposite signs: slowing down.
  \
  (b) $a(t) = -sin t$. Since $display(pi/2) < 2 < pi$, the angle $2$ is in the second quadrant, so $cos 2 < 0$ and $sin 2 > 0$. Then $v(2) < 0$ and $a(2) = -sin 2 < 0$. Same sign: speeding up.]
]

#check("4.2")[
  + A particle has velocity $v(t) = 2t - 5$. Is it speeding up or slowing down at $t = 1$?
  + A particle has velocity $v(t) = t^2 - 4t$. Is it speeding up or slowing down at $t = 1$?
  + A particle has position $s(t) = t^3 - 3t^2$. Is it speeding up or slowing down at $t = 3$?
  + A particle has velocity $v(t) = sin t$. Is it speeding up or slowing down at $t = 2$?
  + A particle has position $s(t) = 2t^3 - 15t^2 + 36t$ for $t >= 0$. Make a sign chart with rows for $v$ and $a$. When is it speeding up?
]

== Reading velocity graphs and tables

On a graph of $v$ against $t$, the slope is $v'(t) = a(t)$. The speed is the distance from the graph to the $t$-axis. This gives a quick picture test:

#keybox(title: "Velocity graph to speed")[
  - Graph moving *away from* the $t$-axis: speeding up. #h(1em) Graph moving *toward* the $t$-axis: slowing down.
  - The speed is greatest where the graph is *farthest* from the $t$-axis, above or below it.
  - The graph of speed $|v(t)|$ is the graph of $v$ with the parts below the axis flipped up.
]

#fig("k04_velocity", width: 56%, caption: [Velocity $v(t) = 4 sin(display((pi t)/3))$ m/s. Green bands: speeding up. Orange bands: slowing down.])

#example("4.4", [Reading a velocity graph], breakable: true)[
  The graph above shows the velocity of a particle for $0 <= t <= 6$ seconds. (a) When is the particle speeding up? (b) What is its greatest speed, and when? (c) Find the sign of $a(4)$ from the graph and say what the particle is doing at $t = 4$.

  #sol[ (a) The graph moves away from the $t$-axis for $0 < t < 1.5$ and $3 < t < 4.5$.
  \
  (b) The graph is farthest from the axis at $t = 1.5$ ($v = 4$) and $t = 4.5$ ($v = -4$). The greatest speed is $4$ m/s at both times. At $t = 4.5$ the velocity is at its lowest, but the speed is at its greatest.
  \
  (c) The graph falls at $t = 4$, so $a(4) < 0$. With $v(4) < 0$: moving left and speeding up.]
]

When velocity is given only in a table, estimate the acceleration with a difference quotient from nearby data, as in Handout 2:
$ a(t) approx (v(t_2) - v(t_1))/(t_2 - t_1) quad "for" t "between" t_1 "and" t_2. $

#example("4.5", [Velocity from a table])[
  A particle's velocity $v(t)$, in meters per second, is differentiable and has these values.
  #vtable(([$t$ (seconds)], [$0$], [$4$], [$10$], [$16$], [$20$]), ([$v(t)$ (m/s)], [$2$], [$8$], [$11$], [$5$], [$-3$]))
  (a) Estimate $a(13)$. Include units. (b) Assume $v(13) > 0$. Is the particle speeding up or slowing down at $t = 13$? (c) Must the particle be at rest at some time with $16 < t < 20$?

  #sol[ (a) $a(13) approx display((v(16) - v(10))/(16 - 10) = (5 - 11)/6) = -1$ meter per second per second.
  \
  (b) $v(13) > 0$ and $a(13) < 0$ (estimated): opposite signs, so it is slowing down.
  \
  (c) Yes. $v$ is differentiable, so it is continuous. $v(16) = 5 > 0$ and $v(20) = -3 < 0$, so by the Intermediate Value Theorem $v(c) = 0$ for some $c$ with $16 < c < 20$.]
]

#fig("k04_vgraph", width: 53%, caption: [Velocity $v(t)$ in m/s of a particle for $0 <= t <= 8$ seconds, made of straight pieces.])

#check("4.3")[
  + Use the graph of $v(t)$ just above. Find $a(1)$ and $a(5)$, with units.
  + Is the particle speeding up or slowing down at $t = 5$? At $t = 7$?
  + On what intervals is the particle speeding up? (Hint: $v = 0$ at $t = display(16/3)$.)
  + What is the greatest speed for $0 <= t <= 8$, and when does it happen?
  + A cart has $v(0) = 10$, $v(3) = 16$, $v(5) = 13$, and $v(8) = 4$, in ft/s, with $t$ in seconds. Estimate $a(4)$. Include units.
]

== Vertical motion

An object thrown straight up or dropped moves on a vertical line, with "up" as the positive direction. Near the surface of the Earth, with no air resistance, its height is
$ h(t) = -16t^2 + v_0 t + h_0 "(feet)" quad "or" quad h(t) = -4.9t^2 + v_0 t + h_0 "(meters)", $
where $v_0$ is the starting velocity and $h_0$ is the starting height. The acceleration is constant: $a = -32$ #box[ft/s#super[2]] or $a = -9.8$ #box[m/s#super[2]] (gravity pulls down).

#keybox(title: "Vertical motion questions")[
  - *Maximum height:* the object stops rising when $v(t) = 0$. Solve for $t$, then find $h(t)$.
  - *Hits the ground:* solve $h(t) = 0$ and keep the positive time.
  - *Impact velocity:* $v$ at that time (negative, since it moves down). *Impact speed:* its size.
]

#fig("k04_height", width: 52%, caption: [Height of the ball in Example 4.6, in feet, against time in seconds.])

#example("4.6", [A ball thrown up from a roof])[
  A ball is thrown upward from a roof $48$ ft high at $32$ ft/s, so $h(t) = -16t^2 + 32t + 48$. Find the maximum height, the time it hits the ground, and its velocity and speed at impact. Is it speeding up or slowing down at $t = 2$?

  #sol[ $v(t) = -32t + 32$ ft/s and $a = -32$ ft/s#super[2].
  \
  *Top:* $v = 0$ at $t = 1$, and $h(1) = -16 + 32 + 48 = 64$ ft.
  \
  *Ground:* $-16t^2 + 32t + 48 = -16(t - 3)(t + 1) = 0$, so $t = 3$ s.
  \
  *Impact:* $v(3) = -96 + 32 = -64$ ft/s. The speed is $64$ ft/s.
  \
  At $t = 2$: $v = -32 < 0$ and $a = -32 < 0$. Same sign: speeding up (it is falling faster and faster).]
]

#check("4.4")[
  + A ball has height $h(t) = -16t^2 + 64t$ feet. Find its maximum height.
  + For the ball in Problem 1, when does it hit the ground, and what are its impact velocity and speed?
  + A ball has height $h(t) = -4.9t^2 + 19.6t + 24.5$ meters. Find the maximum height and the time it hits the ground.
  + A stone is dropped from a cliff $144$ ft high, so $h(t) = -16t^2 + 144$. When does it hit the ground, and how fast is it moving then?
]

#warnbox[
  - *"Negative acceleration means slowing down."* Not always. A falling ball has $a < 0$ and speeds up, because $v < 0$ too. Compare the signs of $v$ and $a$.
  - *Using only the sign of $v$.* $v > 0$ tells the direction, not whether the speed grows. You need $a$ as well.
  - *Forgetting the zeros of $a$.* In a sign chart, mark the zeros of both $v$ and $a$, or you will miss an interval.
  - *Impact speed with a minus sign.* The impact velocity is negative; the impact speed is its size, such as $64$ ft/s.
  - *Wrong units for acceleration.* If $v$ is in ft/s and $t$ in seconds, then $a$ is in ft/s#super[2] (feet per second per second).
]

#practice(4)[
  + For $s(t) = t^3 - 6t^2 + 4t$, find $v(t)$, $a(t)$, and $a(3)$.
  + For $s(t) = 5 cos t$, find $a(pi)$.
  + A particle has velocity $v(t) = t^2 - 2t - 8$. Is it speeding up or slowing down at $t = 3$?
  + A particle has velocity $v(t) = cos t$. Is it speeding up or slowing down at $t = display((3pi)/4)$?
  + A particle has velocity $v(t) = (t - 3) e^t$. Find $a(t)$. Is it speeding up or slowing down at $t = 1$?
  + A particle has position $s(t) = t^3 - 6t^2 + 9t$ for $t >= 0$. When is it speeding up, and when slowing down?
  + A particle has velocity $v(t) = t^2 - 6t + 8$ for $0 <= t <= 5$. When is it speeding up, and when slowing down?
  + A particle has position $s(t) = 2 sin t$ for $0 <= t <= 2pi$. When is it speeding up, and when slowing down?
  + A ball has height $h(t) = -16t^2 + 96t$ feet. Find its maximum height, the time it hits the ground, and its impact velocity.
  + A ball is thrown upward at $14.7$ m/s from a ledge $19.6$ m high: $h(t) = -4.9t^2 + 14.7t + 19.6$. Find the maximum height, the time it hits the ground, and the impact speed.
  + A ball has height $h(t) = -16t^2 + 48t + 160$ feet. (a) When is it rising, and when falling? (b) Find its maximum height. (c) Find its velocity and speed at $t = 4$. Is it speeding up or slowing down then?
  + A car's velocity $v(t)$, in ft/s, is differentiable, with $v(t) > 0$ for $0 < t <= 12$ seconds.
    #vtable(([$t$ (seconds)], [$0$], [$2$], [$5$], [$9$], [$12$]), ([$v(t)$ (ft/s)], [$0$], [$18$], [$30$], [$24$], [$12$]))
    (a) Estimate $a(7)$. Include units. (b) Using your estimate, is the car speeding up or slowing down at $t = 7$? (c) Must there be a time with $2 < t < 5$ when $v(t) = 20$ ft/s? Explain.
  + #calc A toy train moves along a straight track with velocity $v(t) = 2 sin(0.6t) - 0.5t$ m/s. Find $a(4)$. Is the speed increasing or decreasing at $t = 4$? Explain.
  + A particle has position $s(t) = t^3 - 9t^2 + 15t$ feet for $1 <= t <= 5$ seconds. (a) When is it speeding up, and when slowing down? (b) What is its greatest speed on this interval, and when?
  + An object has height $h(t) = -16t^2 + v_0 t + h_0$ feet, with $v_0 > 0$. Show that its maximum height is $h_0 + display((v_0^2)/64)$ feet.
]
