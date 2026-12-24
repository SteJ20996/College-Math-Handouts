#import "tpl.typ": *

#lesson(1, [Exploring Accumulation of Change], [Goal: find how much of something builds up from its rate, using the area between the rate graph and the horizontal axis.], newpage: false)

== Amount equals rate times time

In Handout 4 you used the derivative as a *rate of change*: gallons per minute, meters per second, miles per hour. This handout goes the other way. If we know the rate, how much has built up? Building up an amount from its rate is called *accumulation*.

Start with the simplest case, a rate that stays the same. If water flows into a tank at $3$~#box[gal/min] for $5$ minutes, then $3 dot 5 = 15$ gallons flow in:
$ "amount" = "rate" times "time". $

#grid(columns: (1fr, 36%), column-gutter: 16pt, align: horizon, [
Now look at the graph of the rate. It is a horizontal line at height $3$. The region between this line and the $t$-axis from $t = 0$ to $t = 5$ is a rectangle. Its height is $3$ and its width is $5$, so its area is $3 dot 5 = 15$. This is the same number as the amount of water.

So the amount is the *area between the rate graph and the horizontal axis*. This idea is the heart of the whole handout.
], fig("n01_const", width: 100%, caption: [A constant rate of $3$~#box[gal/min] for $5$ minutes.]))

#defbox(title: "Units of an area under a rate graph")[
  The height has the units of the rate, and the width has the units of the input, so
  $ "units of area" = ("units of rate") times ("units of input"). $
  Examples: #box[(gal/min)] $times$ (min) $=$ gallons; #box[(m/s)] $times$ (s) $=$ meters; #box[(mi/h)] $times$ (h) $=$ miles.
]

#grid(columns: (1fr, 32%), column-gutter: 16pt, align: horizon, [
#example("1.1", [A rate that changes in steps])[
  A car drives at $40$~#box[mi/h] for $2$ hours and then at $60$~#box[mi/h] for $1.5$ hours. How far does it go? Show the distance as an area.

  #sol[ In each part the speed is constant, so use rate $times$ time:
  $ 40 dot 2 + 60 dot 1.5 = 80 + 90 = 170. $
  The car goes $170$ miles. The graph of the speed has two flat pieces. The region under it is two rectangles, with areas $80$ and $90$.]
]
], fig("n01_steps", width: 100%, caption: [The distance is the total area of the two rectangles.]))

#check("1.1")[
  + A faucet runs at $2.5$~#box[gal/min] for $8$ minutes. How much water comes out?
  + A cyclist rides at $18$~#box[km/h] for $1.5$ hours and then at $12$~#box[km/h] for $0.5$ hours. How far does the cyclist ride?
  + Give the units of the area under each rate graph: (a) a rate in liters per second against time in seconds; (b) a rate in dollars per day against time in days.
  + The graph of a rate is a horizontal line from $t = 0$ to $t = 4$ hours, and the area under it is $26$ miles. What is the rate?
]

== Area under a rate graph that changes

When the rate changes all the time, we cannot just multiply. But the area idea still works. Over a very short time the rate hardly changes, so the amount is close to rate $times$ (short time). That is the area of a thin rectangle under the graph. Adding up all the thin rectangles gives the area under the graph. (Lessons 2 to 4 make this exact.)

#keybox(title: "Accumulation as area")[
  If a rate is never negative on an interval, then the amount accumulated over that interval equals the *area between the graph of the rate and the horizontal axis* over that interval.
]

When the rate graph is made of straight line segments, we find the area with geometry. Cut the region into rectangles, triangles, and trapezoids:
- rectangle: width $times$ height; #h(1em) triangle: $display(1/2) dot$ base $dot$ height;
- trapezoid with two vertical parallel sides $h_1$ and $h_2$ and width $w$: $display(1/2) (h_1 + h_2) dot w$.

#grid(columns: (1fr, 33%), column-gutter: 16pt, align: horizon, [
#example("1.2", [A runner speeds up])[
  A runner starts from rest. Her velocity increases at a steady rate for $4$ seconds until it reaches $6$~#box[m/s]. Then it stays at $6$~#box[m/s] for $6$ more seconds. (a) How far does she run in the $10$ seconds? (b) How far does she run in the first $2$ seconds?

  #sol[ (a) The region is a triangle and a rectangle:
  $ 1/2 dot 4 dot 6 + 6 dot 6 = 12 + 36 = 48. $
  She runs $48$ meters.
  \
  (b) The velocity rises by $1.5$~#box[m/s] each second, so $v(2) = 3$. The area is a triangle: $display(1/2) dot 2 dot 3 = 3$ meters.]
]
], fig("n01_runner", width: 100%, caption: [Velocity $v$ in #box[m/s]\; the area is the distance in meters.]))

#grid(columns: (1fr, 33%), column-gutter: 16pt, align: horizon, [
#example("1.3", [Rainfall])[
  During a storm, rain falls at the rate $r(t)$ inches per hour, where $t$ is in hours. The graph of $r$ is made of segments joining $(0, 0.1)$, $(2, 0.3)$, $(5, 0.3)$, and $(6, 0)$. How much rain falls from $t = 0$ to $t = 6$?

  #sol[ Cut the region into three pieces:
  - trapezoid on $[0, 2]$: $display(1/2) (0.1 + 0.3) dot 2 = 0.4$;
  - rectangle on $[2, 5]$: $0.3 dot 3 = 0.9$;
  - triangle on $[5, 6]$: $display(1/2) dot 1 dot 0.3 = 0.15$.
  Total: $0.4 + 0.9 + 0.15 = 1.45$ inches of rain.]
]
], fig("n01_rain", width: 100%, caption: [Rainfall rate $r$ in #box[in/h]\; the area is inches of rain.]))

#check("1.2")[
  + Water flows into a tank at a rate that rises steadily from $0$ at $t = 0$ to $10$~#box[gal/min] at $t = 4$ minutes, then falls steadily to $0$ at $t = 10$. How much water flows in?
  + A car's speed rises steadily from $20$~#box[ft/s] at $t = 0$ to $50$~#box[ft/s] at $t = 6$ seconds. How far does the car go in these $6$ seconds?
  + The graph of a rate $r(t)$, in liters per minute, is made of segments joining $(0, 4)$, $(2, 4)$, $(5, 1)$, and $(8, 1)$. How many liters accumulate from $t = 0$ to $t = 8$?
  + A cart's velocity rises steadily from $0$ at $t = 0$ to its top speed at $t = 4$ seconds, then falls steadily to $0$ at $t = 10$. The cart travels $35$ meters. What is its top speed?
]

== Area below the axis: net change

A rate can be negative. Water can flow *out* of a tank; a car can back up; a temperature can fall. When the rate is negative, its graph is below the axis, and the amount is *decreasing*.

#keybox(title: "Signed area and net change")[
  - Area *above* the horizontal axis counts as an *increase* ($+$).
  - Area *below* the horizontal axis counts as a *decrease* ($-$).
  The *net change* in the amount is (area above) $-$ (area below). Then
  $ "final amount" = "starting amount" + "net change". $
]

#grid(columns: (1fr, 37%), column-gutter: 16pt, align: horizon, [
#example("1.4", [Filling and draining a tank])[
  Water flows into and out of a tank at the rate $R(t)$ gallons per minute, shown in the figure. When $R > 0$ water flows in; when $R < 0$ it drains out. At $t = 0$ the tank holds $50$ gallons. Find (a) the net change in the water over $0 <= t <= 8$; (b) the amount at $t = 8$; (c) the amount at $t = 4$.

  #sol[ (a) Above the axis: a triangle, $display(1/2) dot 4 dot 6 = 12$. Below: a trapezoid with parallel sides $4$ and $2$ and height $3$, so $display(1/2) (4 + 2) dot 3 = 9$. Net change: $12 - 9 = 3$ gallons.
  \
  (b) $50 + 3 = 53$ gallons.
  \
  (c) $50 + 12 = 62$ gallons.]
]
], fig("n01_tank", width: 100%, caption: [Blue: water flows in. Red: water drains out.]))

In Example 1.4 the tank holds the most water at $t = 4$: before $t = 4$ water flows in ($R > 0$), and after $t = 4$ it drains out ($R < 0$). This is the same reasoning as the First Derivative Test from Handout 5, since $R$ is the derivative of the amount of water.

#check("1.3")[
  + In Example 1.4, how much water is in the tank at $t = 2$?
  + In Example 1.4, how much water is in the tank at $t = 5$?
  + A rate graph (gal/h against hours) has area $20$ above the axis on $[0, 6]$ and area $7$ below it on $[6, 10]$. Find the net change. A tank starts with $40$ gallons; how much does it hold at $t = 10$?
  + Coffee at $180$ degrees Fahrenheit cools at $2$ degrees per minute for $10$ minutes. What is its temperature then?
  + Water flows at the rate $R(t)$ (gal/min) whose graph is made of segments joining $(0, 4)$, $(3, 4)$, $(5, 0)$, and $(9, -4)$. The tank starts with $10$ gallons. How much is in it at $t = 9$? When is the amount greatest, and what is it?
]

== Net change in position and total distance

For a moving object, the rate is the velocity $v(t)$. When $v > 0$ the object moves forward (to the right); when $v < 0$ it moves backward. Two different questions can be asked:
- *Net change in position* (also called *displacement*): how far it ends up from where it started. This is (area above) $-$ (area below).
- *Total distance traveled*: how far it moved in all, forward and backward. This is (area above) $+$ (area below).
Handout 8 studies distance in more detail. Here we only need the idea.

#grid(columns: (1fr, 37%), column-gutter: 16pt, align: horizon, [
#example("1.5", [Forward and back])[
  A particle moves along a line with the velocity $v(t)$ in #box[m/s] shown in the figure, for $0 <= t <= 8$ seconds. At $t = 0$ it is at position $3$ m. Find (a) the net change in position; (b) the total distance traveled; (c) the position at $t = 8$.

  #sol[ Above the axis: a trapezoid with parallel sides $4$ and $2$ and height $4$, so $display(1/2) (4 + 2) dot 4 = 12$. Below: a triangle, $display(1/2) dot 4 dot 2 = 4$.
  \
  (a) $12 - 4 = 8$ m. #h(1em) (b) $12 + 4 = 16$ m. \
  (c) $3 + 8 = 11$, so it is at position $11$ m.]
]
], fig("n01_vel", width: 100%, caption: [The particle moves forward for $4$ s, then back.]))

#check("1.4")[
  + A velocity graph has area $10$ above the axis and area $4$ below the axis. Find the net change in position and the total distance traveled.
  + In Example 1.5, where is the particle at $t = 4$? Is that its farthest point to the right? Explain.
  + A walker moves forward at $1.5$~#box[m/s] for $4$ seconds, then walks back at $1$~#box[m/s] for $2$ seconds. Find the net change in position and the total distance.
  + Can the net change in position be $0$ while the total distance is not $0$? Explain with an example.
]

#warnbox[
  - *Wrong units.* The area under a rate in #box[gal/min] against minutes is in *gallons*, not #box[gal/min]. Multiply the units.
  - *Adding the area below the axis.* For a net change, area below the axis is *subtracted*. Add it only for total distance.
  - *Confusing the rate with the amount.* "$R(5) = -3$" says water drains at $3$~#box[gal/min] at that moment. It does not say how much water is in the tank.
  - *Forgetting the starting amount.* The net change is not the final amount. Final amount $=$ starting amount $+$ net change.
  - *Forgetting the $display(1/2)$.* A triangle's area is $display(1/2)$ base $dot$ height, and a trapezoid's is $display(1/2) (h_1 + h_2) dot w$.
]

#practice(1)[
  + A pump moves water at $4.5$~#box[gal/min] for $12$ minutes. How much water does it move?
  + A plane flies at $480$~#box[mi/h] for $2.5$ hours and then at $520$~#box[mi/h] for $1.5$ hours. How far does it fly?
  + Give the units of the area under each rate graph: (a) kilograms per hour against hours; (b) people per minute against minutes; (c) ft#super[3] per second against seconds.
  + A car's speed rises steadily from $0$ to $30$~#box[m/s] in $12$ seconds. How far does it go in that time?
  + The rainfall rate $r(t)$ (in/h) has a graph made of segments joining $(0, 0)$, $(1, 0.5)$, $(3, 0.5)$, and $(4, 0)$. How much rain falls from $t = 0$ to $t = 4$?
  + Water flows into a tank at the rate $R(t)$ (gal/min) whose graph is made of segments joining $(0, 2)$, $(4, 6)$, and $(6, 6)$. The tank holds $20$ gallons at $t = 0$. How much does it hold at $t = 6$?

  #grid(columns: (1fr, 38%), column-gutter: 14pt, align: horizon, [
  #set enum(start: 7)
  Problems 7 to 9 use the graph of the velocity $v(t)$, in #box[ft/s], of an object moving along a line for $0 <= t <= 11$ seconds.
  + How far does the object move forward from $t = 0$ to $t = 6$?
  + Find the net change in position and the total distance traveled from $t = 0$ to $t = 11$.
  + At $t = 0$ the object is at position $4$ ft. Find its position at $t = 6$ and at $t = 11$.
  ], fig("n01_prac", width: 100%, caption: [The graph for Problems 7 to 9.]))

  #set enum(start: 10)
  + Water flows into a tank at a rate that rises steadily from $2$~#box[gal/min] at $t = 0$ to $k$~#box[gal/min] at $t = 10$ minutes. In those $10$ minutes, $60$ gallons flow in. Find $k$.
  + Water flows into a tank at the rate $R(t)$ liters per minute. $R(t) = 5$ for $0 <= t <= 4$; then $R$ decreases steadily to $-3$ at $t = 12$. The tank holds $100$ liters at $t = 0$. (a) When is $R(t) = 0$? (b) How much water is in the tank at $t = 12$? (c) When does the tank hold the most water, and how much?
  + *AP style.* Water flows into and out of a reservoir at the rate $R(t)$, in thousands of gallons per day, for $0 <= t <= 10$ days. The graph of $R$ is made of segments joining $(0, 3)$, $(4, 3)$, $(6, -3)$, and $(10, -3)$. At $t = 0$ the reservoir holds $50$ thousand gallons. (a) How much does it hold at $t = 10$? (b) At what time is the amount greatest? Justify. (c) Does the reservoir hold more water at $t = 4$ or at $t = 10$?
  + *AP style.* A cyclist rides along a straight road. Over one hour, her total distance traveled is $20$ km and her net change in position is $8$ km. Find the area above the axis and the area below the axis on the graph of her velocity.
]
