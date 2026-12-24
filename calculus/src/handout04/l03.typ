#import "tpl.typ": *

#lesson(3, [Straight-Line Motion: Position and Velocity], [Goal: use velocity to find a particle's direction, when it is at rest, and when it changes direction.])

== Position and displacement

Picture a small object, called a *particle*, that moves back and forth along a number line. Its *position* at time $t$ is a number $s(t)$, sometimes written $x(t)$. Positive positions are to the right of $0$ (or above $0$ on a vertical line), and negative positions are to the left (or below).

The *displacement* from time $t = a$ to time $t = b$ is the change in position:
$ "displacement" = s(b) - s(a). $
It tells where the particle ended up compared with where it started. It does not tell how far the particle went on the way.

For example, let $s(t) = t^2 - 6t + 5$ meters at time $t$ seconds. Then $s(0) = 5$, $s(3) = -4$, and $s(5) = 0$. The displacement from $t = 0$ to $t = 5$ is $s(5) - s(0) = 0 - 5 = -5$ m: the particle ends $5$ m to the left of where it started. But it moved $9$ m to the left first and then $4$ m back to the right. We come back to this in the last part of the lesson.

== Velocity and speed

#defbox(title: "Velocity and speed")[
  If $s(t)$ is the position of a particle, its *velocity* is
  $ v(t) = s'(t). $
  Velocity is the rate of change of position. Its units are position units per time unit, such as meters per second (m/s) or feet per second (ft/s).

  The *speed* is the size of the velocity, with no sign: #h(4pt) $"speed" = |v(t)|$.
]

#keybox(title: "What the sign of velocity tells you")[
  - $v(t) > 0$: the particle moves in the positive direction (right, or up).
  - $v(t) < 0$: the particle moves in the negative direction (left, or down).
  - $v(t) = 0$: the particle is *at rest* at that instant.
]

Velocity has a direction; speed does not. A velocity of $-3$ ft/s and a velocity of $3$ ft/s both have speed $3$ ft/s, but they point in opposite directions.

#example("3.1", [Velocity and speed at an instant])[
  (a) A particle has position $s(t) = t^3 - 9t^2 + 24t$ feet at time $t$ seconds. Find $v(t)$, then the velocity and speed at $t = 3$.
  \
  (b) A second particle has position $s(t) = 2 sin(display((pi t)/3))$ cm at time $t$ seconds. Find its velocity at $t = 1$ and $t = 2$.

  #sol[ (a) $v(t) = 3t^2 - 18t + 24$. At $t = 3$: $v(3) = 27 - 54 + 24 = -3$ ft/s. The particle moves left with speed $abs(-3) = 3$ ft/s.
  \
  (b) Chain Rule: $v(t) = 2 cos(display((pi t)/3)) dot display(pi/3) = display((2pi)/3) cos(display((pi t)/3))$.
  \
  At $t = 1$: $v(1) = display((2pi)/3 dot 1/2 = pi/3)$ cm/s. The particle moves right.
  \
  At $t = 2$: $v(2) = display((2pi)/3 dot (-1/2) = -pi/3)$ cm/s. It moves left, with speed $display(pi/3) approx 1.05$ cm/s.]
]

#check("3.1")[
  + For $s(t) = t^2 - 4t + 3$ meters, find $s(0)$, $s(4)$, and the displacement from $t = 0$ to $t = 4$.
  + A particle has position $s(t) = 4t - t^2$ meters at time $t$ seconds. Find $v(t)$, then $v(1)$ and $v(3)$. Which way is it moving at each time?
  + For the particle in Problem 2, find the speed at $t = 3$.
  + A particle has position $s(t) = 3 cos(2t)$ cm at time $t$ seconds. Find its velocity at $t = display(pi/4)$. Which way is it moving, and how fast?
  + A particle has position $x(t) = t e^(-t)$ meters at time $t$ seconds. Find $v(t)$ and $v(2)$. Which way is it moving at $t = 2$?
]

== At rest and changing direction

A particle is at rest when $v(t) = 0$. It *changes direction* only when $v(t)$ changes sign, from positive to negative or from negative to positive. So the times when $v(t) = 0$ are the only candidates, and a *sign chart* for $v$ tells which candidates are real turning points.

#keybox(title: "Steps for a motion question")[
  + Find $v(t) = s'(t)$.
  + Solve $v(t) = 0$. These times split the time interval into pieces.
  + Test one time in each piece to find the sign of $v$. Make a sign chart.
  + Read the chart: $+$ is right, $-$ is left. A sign change is a change of direction.
]

#example("3.2", [A full motion analysis])[
  A particle has position $s(t) = t^3 - 9t^2 + 24t$ for $0 <= t <= 6$. When is it at rest? When does it move right, and when left? When does it change direction?

  #sol[ $v(t) = 3t^2 - 18t + 24 = 3(t^2 - 6t + 8) = 3(t - 2)(t - 4)$. So $v(t) = 0$ at $t = 2$ and $t = 4$: the particle is at rest at these two times.
  Test points: $v(1) = 9$, #h(3pt) $v(3) = -3$, #h(3pt) $v(5) = 9$.
  #vtable(([Interval], [$0 < t < 2$], [$2 < t < 4$], [$4 < t < 6$]), ([sign of $v$], [$+$], [$-$], [$+$]), ([motion], [right], [left], [right]))
  The particle moves right for $0 < t < 2$, left for $2 < t < 4$, and right again for $4 < t < 6$. The sign of $v$ changes at both $t = 2$ and $t = 4$, so it changes direction at both times.]
]

The two figures below show the same motion in two ways. On the graph of $s$ against $t$, the particle moves right where the graph rises and left where it falls. The turning points are the peak and the valley. The *motion diagram* draws the path itself above the number line.

#fig("k03_position", width: 53%, caption: [Position $s(t) = t^3 - 9t^2 + 24t$. The graph has horizontal tangents at the turning points.])

#fig("k03_motion", width: 56%, caption: [Motion diagram for the same particle. It goes from $0$ to $20$, back to $16$, then out to $36$.])

#example("3.3", [At rest, but no turn])[
  A particle has position $s(t) = t^3 - 6t^2 + 12t$. When is it at rest? Does it ever change direction?

  #sol[ $v(t) = 3t^2 - 12t + 12 = 3(t - 2)^2$. This is $0$ only at $t = 2$, so the particle is at rest at $t = 2$. But $(t - 2)^2 >= 0$, so $v(t) > 0$ on both sides of $t = 2$. The sign does not change. The particle slows to a stop for an instant and then keeps moving right. It *never* changes direction.]
]

#check("3.2")[
  + For $s(t) = t^2 - 6t + 5$, $t >= 0$: when is the particle at rest? When does it move left? Right?
  + For $s(t) = 2t^3 - 15t^2 + 36t$, $t >= 0$, make a sign chart for $v$. When does it move right? Left?
  + A particle has position $s(t) = t^3 + 3t$. Is it ever at rest? Which way does it move?
  + A particle has position $s(t) = (t - 1)^3 + 4$. When is it at rest? Does it change direction then?
  + A particle has position $s(t) = t e^(-t)$ for $t >= 0$. When does it change direction?
]

== Total distance traveled

*Displacement* counts motion to the left as negative, so motion back and forth can cancel. *Total distance traveled* counts every piece of motion as positive. To find it without integrals, split the time interval at the turning points. On each piece the particle moves one way only, so the distance on that piece is the size of its change in position.

#keybox(title: "Total distance traveled")[
  + Find the times in the interval where $v$ changes sign (the turning points).
  + Find the position at the start, at each turning point, and at the end.
  + Add the sizes of the changes: $|s(t_1) - s(a)| + |s(t_2) - s(t_1)| + dots.h + |s(b) - s(t_k)|$.
]

#example("3.4", [Distance versus displacement])[
  (a) For the particle of Example 3.2 on $0 <= t <= 6$, find the displacement and the total distance traveled.
  \
  (b) Do the same for $s(t) = t^2 - 6t + 5$ meters on $0 <= t <= 5$.

  #sol[ (a) Positions: $s(0) = 0$, #h(3pt) $s(2) = 20$, #h(3pt) $s(4) = 16$, #h(3pt) $s(6) = 36$. Displacement: $s(6) - s(0) = 36$.
  \
  Distance: $|20 - 0| + |16 - 20| + |36 - 16| = 20 + 4 + 20 = 44$.
  \
  (b) $v(t) = 2t - 6$ changes sign at $t = 3$. $s(0) = 5$, $s(3) = -4$, $s(5) = 0$. Displacement: $-5$ m.
  \
  Distance: $abs(-4 - 5) + abs(0 - (-4)) = 9 + 4 = 13$ m.]
]

#check("3.3")[
  + For $s(t) = t^2 - 4t + 3$ on $0 <= t <= 4$, find the displacement and the total distance traveled.
  + For $s(t) = 2t^3 - 15t^2 + 36t$ on $0 <= t <= 4$, find the displacement and the total distance traveled.
  + For $s(t) = 4t - t^2$ meters on $0 <= t <= 5$, find the total distance traveled.
  + For $s(t) = 2 sin(display((pi t)/3))$ cm on $0 <= t <= 6$, find the total distance. (It turns at $t = 1.5$ and $4.5$.)
]

== Reading a position graph

On a graph of position against time, the slope at a point is $s'(t)$, which is the velocity. So you can read the motion straight from the shape of the graph.

#keybox(title: "Position graph to motion")[
  - Graph rising: moving right. #h(1em) Graph falling: moving left. #h(1em) Steeper graph: greater speed.
  - Horizontal tangent: at rest. #h(1em) Peak or valley: the particle turns around.
]

#fig("k03_graph", width: 53%, caption: [Position $x(t)$ of a particle, in meters, for $0 <= t <= 8$ seconds.])

#example("3.5", [Reading the graph])[
  Use the graph of $x(t)$ above. (a) When is the particle moving left? (b) When is it at rest? (c) Is the particle moving faster at $t = 1$ or at $t = 3$?

  #sol[ (a) The graph falls from $t = 2$ to $t = 6$, so the particle moves left for $2 < t < 6$.
  \
  (b) The tangent is horizontal at the peak $t = 2$ and the valley $t = 6$. The particle is at rest at these times.
  \
  (c) Near $t = 1$ the graph rises steeply. Near $t = 3$ it falls, but less steeply. So the speed is greater at $t = 1$.]
]

#check("3.4")[
  + Using the graph of $x(t)$ above Example 3.5, when is the particle moving right?
  + When does the particle change direction?
  + Find the displacement from $t = 0$ to $t = 8$.
  + Find the total distance traveled from $t = 0$ to $t = 8$.
]

#warnbox[
  - *Speed is not velocity.* Speed is $|v(t)|$ and is never negative. A velocity of $-5$ m/s is a speed of $5$ m/s.
  - *Every zero of $v$ is a turn.* Not true. The particle turns only where $v$ changes sign. With $v(t) = 3(t - 2)^2$ it stops at $t = 2$ but does not turn.
  - *Distance from the end points only.* $|s(b) - s(a)|$ is the size of the displacement. It equals the total distance only if the particle never turns in between.
  - *Reading height on a position graph as speed.* A high point on the graph of $s$ means the particle is far to the right, not that it is moving fast. Speed comes from the steepness.
  - *Leaving out units.* Velocity and speed carry units such as ft/s or m/s.
]

#practice(3)[
  + For $s(t) = t^2 - 8t + 7$ meters, find $v(t)$, $v(1)$, and $v(6)$. Which way is the particle moving at each time?
  + For $s(t) = t^3 - 12t$ feet, find the velocity and the speed at $t = 1$ second.
  + For $s(t) = 6t - t^2$ meters, find the displacement from $t = 1$ to $t = 5$. Did the particle stay still?
  + For $x(t) = 4 cos(display((pi t)/2))$ cm, find the velocity and the speed at $t = 1$ second.
  + A particle has position $s(t) = e^(2t) - 4t$. Find the time when it is at rest.
  + A particle has position $s(t) = 2t^3 - 9t^2 + 12t$ for $t >= 0$. When is it at rest? When does it move right, and when left?
  + A particle has position $s(t) = t^4 - 8t^3 + 18t^2$ for $t >= 0$. When is it at rest? Does it ever change direction? Explain with a sign chart.
  + A particle has position $s(t) = t^2 e^(-t)$ for $t >= 0$. When does it move right, and when left? When does it change direction?
  + For $s(t) = t^2 - 8t + 7$ meters on $0 <= t <= 6$, find the displacement and the total distance traveled.
  + For $s(t) = 2t^3 - 9t^2 + 12t$ on $0 <= t <= 3$, find the displacement and the total distance traveled.
  + For $s(t) = cos(pi t)$ on $0 <= t <= 3$, find the displacement and the total distance traveled.
  + A particle moves along the $x$-axis with position $x(t) = t^3 - 6t^2 + 9t + 1$ meters for $0 <= t <= 5$ seconds. (a) Find $v(t)$. (b) On what intervals does the particle move left? (c) Find the total distance traveled on $0 <= t <= 5$. (d) Draw a motion diagram for the particle.
  + Two particles move on the same line for $0 <= t <= 4$. Their positions are $s_1(t) = t^2 - 4t$ and $s_2(t) = 2t - t^2$. For what times are they moving in the same direction?
  + A particle has position $s(t) = t - 2 sin t$ for $0 <= t <= 2pi$. (a) When does it change direction? (b) Find the total distance traveled. Give an exact answer.
]
