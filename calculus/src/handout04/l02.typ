#import "tpl.typ": *

#lesson(2, [Estimating Rates from Tables and Graphs], [Goal: estimate a derivative from data or a graph and interpret its sign and units.])

== Estimating a derivative from a table

Often we do not have a formula, only measured values. We cannot differentiate a table, but we can *estimate* the derivative with a difference quotient.

The table gives the temperature $H(t)$, in~°C, of a pot of water on a stove, $t$ minutes after the burner is turned on. The times are not evenly spaced.

#vtable(
  ([$t$ (minutes)], [$0$], [$2$], [$5$], [$9$], [$12$]),
  ([$H(t)$ (°C)], [$20$], [$29$], [$40$], [$52$], [$58$]),
)

#keybox(title: [Estimating $f'(a)$ from a table])[
  Use the average rate of change over the *smallest interval around* $a$ that the table allows:
  - If $a$ is *between* two table times, use those two times.
  - If $a$ is a table time *inside* the table, use the times just before and just after it.
  - If $a$ is the *first or last* time, use $a$ and its one neighbor (a one-sided estimate).

  Always show the quotient, such as $display((H(5) - H(2))/(5 - 2))$, and give units.
]

Why the interval *around* $a$? On one side of $a$ the graph may be a bit steeper, and on the other side a bit less steep. A quotient that reaches across $a$ lets these two errors partly cancel. That is why it is usually the better estimate.

#example("2.1", [Interior points])[
  Use the table above to estimate (a) $H'(4)$ #h(1em) (b) $H'(5)$. Interpret (a).

  #sol[ (a) $t = 4$ lies between $2$ and $5$:
  $ H'(4) approx (H(5) - H(2))/(5 - 2) = (40 - 29)/3 = 11/3 approx 3.67 "°C per minute". $
  At $t = 4$ minutes, the temperature of the water is increasing at about 3.67~°C per minute.
  \
  (b) $t = 5$ is in the table. Use the times on each side of it, $2$ and $9$:
  $ H'(5) approx (H(9) - H(2))/(9 - 2) = (52 - 29)/7 = 23/7 approx 3.29 "°C per minute". $]
]

#example("2.2", [Endpoints])[
  Estimate $H'(0)$ and $H'(12)$. What do the two estimates suggest?

  #sol[ Each end has only one neighbor, so the estimates are one-sided.
  $ H'(0) approx (29 - 20)/(2 - 0) = 4.5 "°C per minute", quad H'(12) approx (58 - 52)/(12 - 9) = 2 "°C per minute". $
  The water warms quickly at first and more slowly later.]
]

#check("2.1")[
  The depth $D(t)$ of water in a pond, in feet, is measured on day $t$ of a dry spell.
  #vtable(
    ([$t$ (days)], [$0$], [$3$], [$4$], [$8$], [$10$]),
    ([$D(t)$ (feet)], [$12.0$], [$10.5$], [$10.1$], [$8.9$], [$8.5$]),
  )
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
  + Estimate $D'(2)$.
  + Estimate $D'(6)$.
  ],
  [
  #set enum(start: 3)
  + Estimate $D'(10)$.
  + Estimate $D'(4)$ using days 3 and 8.
  ])
  #set enum(start: 5)
  + Interpret your answer to Problem 2 in a sentence.
]

== Reading rates from a graph

On a graph, $f'(a)$ is the slope of the tangent line at $x = a$. To estimate it, draw (or use) the tangent line, pick two points on it that sit on grid lines, and compute rise over run.

#keybox(title: [What the graph tells you about $f'$])[
  - The graph *rises* (left to right) $arrow.r.double$ $f' > 0$. The graph *falls* $arrow.r.double$ $f' < 0$.
  - A *flat* tangent (a peak or a valley of a smooth graph) $arrow.r.double$ $f' = 0$.
  - The *steeper* the graph, the *larger* the size of $f'$.
]

#example("2.3", [Slopes from a graph], breakable: true)[
  #grid(columns: (1fr, 37%), column-gutter: 12pt, align: horizon,
  [The dashed line is tangent to the graph of $f$ at $x = 2$.
  (a) Estimate $f'(2)$.
  (b) Is $f'(6)$ positive, negative, or zero?
  (c) Find $f'(4)$.
  (d) On $[0, 8]$, where is $f'$ largest?],
  fig("k02_tangent", width: 100%, caption: [The graph of $f$ and its tangent at $x = 2$.]))

  #sol[ (a) The tangent passes through $(0, 2)$ and $(4, 8)$, so $display(f'(2) approx (8 - 2)/(4 - 0) = 1.5)$.
  \
  (b) The graph falls at $x = 6$, so $f'(6) < 0$.
  \
  (c) The graph has its peak at $x = 4$, where the tangent is flat: $f'(4) = 0$.
  \
  (d) The graph rises most steeply at the left end, so $f'$ is largest at $x = 0$.]
]

#check("2.2")[
  #grid(columns: (1fr, 40%), column-gutter: 12pt, align: horizon,
  [$N(t)$ is the number of students, in hundreds, who have heard a rumor $t$ days after it starts. The dashed line is tangent to the graph at $t = 5$.],
  fig("k02_rumor", width: 100%, caption: [The graph of $N$ and its tangent line at $t = 5$.]))
  + Is $N'(2)$ positive, negative, or zero? Explain.
  + Use the tangent line to estimate $N'(5)$. Give units, and give the answer in people per day too.
  + On about which day is the rumor spreading fastest?
  + Is $N'(9)$ closer to $0$ or closer to $N'(5)$? Explain from the graph.
  + Over which interval is the average rate of change of $N$ greatest: $[0, 2]$, $[4, 6]$, or $[8, 10]$?
]

== Estimating the second derivative

If the table lists values of a *rate*, then the same difference quotient estimates the rate of change of that rate, which is a second derivative.

The table in Example 2.4 gives the velocity $v(t)$ of a car, in #box[ft/s], $t$ seconds after it leaves a stop sign. Here $v(t) = s'(t)$ for its position $s(t)$, so $v'(t) = s''(t)$ is the acceleration.

#example("2.4", [Acceleration from a velocity table])[
  #grid(columns: (1fr, auto), column-gutter: 12pt, align: horizon,
  [Estimate $v'(3)$ and interpret it. Then estimate $v'(8)$ and compare.],
  vtable(
    ([$t$ (seconds)], [$0$], [$2$], [$5$], [$6$], [$10$]),
    ([$v(t)$ (#box[ft/s])], [$0$], [$18$], [$36$], [$40$], [$52$]),
  ))

  #sol[ Use the times on each side of each point. The units are #box[ft/s] per second.
  $ v'(3) approx (36 - 18)/(5 - 2) = 6, quad v'(8) approx (52 - 40)/(10 - 6) = 3. $
  At $t = 3$ seconds, the velocity of the car is increasing at about 6 feet per second per second. At $t = 8$ it still speeds up, but more slowly.]
]

== The average rate is reached at some moment

If a table shows that a quantity went up from one time to another, its average rate of change over that interval is positive. There is more. If the function is *differentiable*, its graph is smooth, so at some moment in between the instantaneous rate *equals* the average rate.

#keybox(title: "A preview of the Mean Value Theorem")[
  If $f$ is differentiable on $[a, b]$, then there is at least one $c$ between $a$ and $b$ with
  $ f'(c) = (f(b) - f(a))/(b - a). $
  In particular, if $f(a) = f(b)$, there is a $c$ between $a$ and $b$ with $f'(c) = 0$. Handout 5 states this theorem with full conditions.
]

#example("2.5", [There must be a time])[
  $H$ is the differentiable temperature function from the first table. Explain why there is a time $t$ with $5 < t < 9$ at which $H'(t) = 3$.

  #sol[ The average rate on $[5, 9]$ is $display((H(9) - H(5))/(9 - 5) = (52 - 40)/4 = 3)$~°C per minute. Since $H$ is differentiable, there is a time $c$ between $5$ and $9$ with $H'(c) = 3$.]
]

#check("2.3", breakable: true)[
  + The table gives values of $f'(x)$. Estimate $f''(2)$ and $f''(5)$.
    #vtable(
      ([$x$], [$1$], [$3$], [$4$], [$7$]),
      ([$f'(x)$], [$5$], [$2$], [$1$], [$-2$]),
    )
  + Use the car table in Example 2.4 to estimate $v'(5.5)$, with units.
  + The car's velocity $v$ is differentiable. Explain why there is a time between $t = 0$ and $t = 10$ when the acceleration is $5.2$ #box[ft/s] per second.
  + Water enters a tank at a rate $R(t)$ liters per hour, where $R$ is differentiable, with $R(0) = 30$, $R(1) = 34$, $R(4) = 34$, and $R(6) = 28$. Explain why $R'(t) = 0$ for some $t$ between $1$ and $4$.
]

#warnbox[
  - *Using an interval that does not reach across the point.* To estimate $H'(4)$, use $[2, 5]$, not $[0, 2]$.
  - *Dividing by the wrong number.* With uneven spacing, divide by the real change in time, $5 - 2 = 3$, not by $1$ for "one column".
  - *Reading the height instead of the slope.* $f'(2)$ is the slope of the tangent line at $x = 2$, not the value $f(2)$.
  - *Wrong units for a second derivative.* From a table of velocities in #box[ft/s], the estimate of $v'$ is in #box[ft/s] per second, not #box[ft/s].
  - *Claiming "there must be a time" without a reason.* The average rate is reached at some moment only when the function is differentiable. Say so.
]

#practice(2)[
  #block(breakable: false)[Problems 1 to 7 use this table of the amount of rainwater $W(t)$, in liters, in a barrel $t$ hours after a storm starts. $W$ is differentiable.
  #vtable(
    ([$t$ (hours)], [$0$], [$1$], [$3$], [$4$], [$7$]),
    ([$W(t)$ (liters)], [$10$], [$14$], [$22$], [$25$], [$31$]),
  )]
  + Estimate $W'(2)$.
  + Estimate $W'(5)$.
  + Estimate $W'(3)$ using the hours on each side of $t = 3$.
  + Estimate $W'(0)$.
  + Interpret your answer to Problem 2 in a sentence.
  + A student estimated $W'(2)$ with $display((W(3) - W(0))/(3 - 0))$. Why is $display((W(3) - W(1))/(3 - 1))$ a better choice?
  + Find the average rate of change of $W$ on $[0, 7]$. Must there be a time between $0$ and $7$ when the water comes in at exactly that rate? Explain.

  #block(breakable: false)[Problems 8 and 9 use this table of a runner's velocity $v(t)$, in meters per second. $v$ is differentiable.
  #vtable(
    ([$t$ (seconds)], [$0$], [$3$], [$5$], [$8$], [$10$]),
    ([$v(t)$ (#box[m/s])], [$0$], [$4.2$], [$5.4$], [$6.0$], [$6.0$]),
  )]
  #set enum(start: 8)
  + Estimate $v'(4)$, give units, and interpret it.
  + Estimate $v'(9)$. Explain why the runner's acceleration must be exactly $0$ at some time between $t = 8$ and $t = 10$.
  + The table gives values of $f'(x)$. Estimate $f''(3)$. Based on the table, is $f''$ more likely positive or negative on $[1, 5]$? Explain.
    #vtable(
      ([$x$], [$1$], [$2$], [$4$], [$5$]),
      ([$f'(x)$], [$6$], [$4$], [$3$], [$1$]),
    )
  #block(breakable: false)[Problems 11 to 13 use this graph of $g$. The dashed line is tangent to the graph at $x = 4$.
  #grid(columns: (46%, 1fr), column-gutter: 14pt, align: horizon,
  fig("k02_pgraph", width: 100%, caption: [The graph of $g$ and its tangent line at $x = 4$.]),
  [
  #set enum(start: 11)
  + On which intervals is $g'(x) > 0$? On which is $g'(x) < 0$?
  + Use the tangent line to estimate $g'(4)$.
  + Find $g'(2)$ and $g'(6)$. Which is greater, $g'(4)$ or $g'(7)$?
  ])]
  #set enum(start: 14)
  + Water flows into a tank at a rate $r(t)$ gallons per hour, where $r$ is differentiable.
    #vtable(
      ([$t$ (hours)], [$0$], [$2$], [$3$], [$7$], [$8$]),
      ([$r(t)$ (#box[gal/hr])], [$120$], [$150$], [$156$], [$132$], [$120$]),
    )
    (a) Estimate $r'(5)$. Give units and interpret it.
    (b) Must there be a time $t$, $0 < t < 8$, at which $r'(t) = 0$? Explain.
    (c) Of the intervals $[0, 2]$, $[2, 3]$, $[3, 7]$, and $[7, 8]$, on which is the average rate of change of $r$ greatest?
]
