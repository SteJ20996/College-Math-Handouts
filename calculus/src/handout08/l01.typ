#import "tpl.typ": *

#lesson(1, [Finding the Average Value of a Function on an Interval], [Goal: find the average value of a function on an interval with an integral, read it as the height of a rectangle, find where the function takes its average value, and tell it apart from an average rate of change.])

== From the average of numbers to the average of a function

You already know how to average a list of numbers: add them and divide by how many there are. For example, if the temperature at four times of the day is $60$, $64$, $70$, and $66$ degrees Fahrenheit (°F), the average is
$ (60 + 64 + 70 + 66)/4 = 260/4 = 65 "°F". $
But the temperature does not jump from reading to reading. It changes all the time, and it has a value at *every* moment. How do we average infinitely many values? We take more and more readings, and see where the average goes.

Let $f$ be continuous on $[a, b]$. Cut $[a, b]$ into $n$ equal pieces of width $Delta x = display((b - a)/n)$, and pick one point $x_i$ in each piece. The average of the $n$ sample values is
$ (f(x_1) + f(x_2) + dots.h + f(x_n))/n. $
Since $Delta x = display((b - a)/n)$, we have $display(1/n = (Delta x)/(b - a))$. So the average of the samples is
$ 1/(b - a) [f(x_1) Delta x + f(x_2) Delta x + dots.h + f(x_n) Delta x]. $
The bracket is a Riemann sum (Handout 6). As $n -> oo$, it becomes the definite integral $integral_a^b f(x) dif x$. This limit is what we call the average of $f$.

#defbox(title: "Average value of a function")[
  If $f$ is continuous on $[a, b]$, the *average value* of $f$ on $[a, b]$ is
  $ f_"avg" = 1/(b - a) integral_a^b f(x) dif x. $
  In words: integrate $f$ over the interval, then divide by the *length* of the interval, $b - a$.
]

The average value has a simple picture. Multiply both sides of the definition by $b - a$:
$ f_"avg" dot (b - a) = integral_a^b f(x) dif x. $

#grid(columns: (1fr, 34%), column-gutter: 14pt, align: horizon, [
#keybox(title: "The rectangle picture")[
  #set par(justify: false)
  The left side is the area of a rectangle with base $b - a$ and height $f_"avg"$. The right side is the (signed) area under the graph of $f$. So $f_"avg"$ is the *height of the rectangle over $[a, b]$ that has the same area as the region under $f$*. The part of the region above the rectangle would exactly fill the gaps below the curve.
]
], fig("p01_avgrect", width: 100%, caption: [$f(x) = x^2$ on $[0, 3]$: the dashed rectangle of height $3$ has area $9$, the same as the shaded region.]))

#example("1.1", [Three first examples])[
  Find the average value of (a) $f(x) = x^2$ on $[0, 3]$, #h(0.3em) (b) $f(x) = sqrt(x)$ on $[0, 4]$, #h(0.3em) (c) $f(x) = sin x$ on $[0, pi]$.

  #sol[ (a) The length of the interval is $3 - 0 = 3$.
  $ f_"avg" = 1/3 integral_0^3 x^2 dif x = 1/3 [x^3/3]_0^3 = 1/3 dot 9 = 3. $
  This is the picture above: the rectangle of height $3$ over $[0, 3]$ has area $9$.
  \
  (b) Write $sqrt(x) = x^(1/2)$. The length is $4$.
  $ f_"avg" = 1/4 integral_0^4 x^(1/2) dif x = 1/4 [2/3 x^(3/2)]_0^4 = 1/4 dot 2/3 dot 8 = 4/3. $
  (c) The length is $pi$.
  $ f_"avg" = 1/pi integral_0^pi sin x dif x = 1/pi [-cos x]_0^pi = 1/pi (1 + 1) = 2/pi approx 0.637. $
  The graph of $sin x$ rises to $1$, but it spends a lot of time near $0$, so the average is less than $1$.]
]

Any integral from Handout 6 can appear inside the average, including substitution. If the average is given and something in the problem is unknown, set up the same formula and solve for the unknown.

#example("1.2", [Exponentials, logarithms, substitution, and an unknown])[
  (a) Find the average value of $e^x$ on $[0, ln 3]$. #h(1em) (b) Find the average value of $display(1/x)$ on $[1, e]$.
  \
  (c) Find the average value of $f(x) = x sqrt(x^2 + 9)$ on $[0, 4]$.
  \
  (d) Find $k > 0$ so that the average value of $f(x) = x^2$ on $[0, k]$ is $12$.

  #sol[ (a) $f_"avg" = display(1/(ln 3)) integral_0^(ln 3) e^x dif x = display(1/(ln 3)) [e^x]_0^(ln 3) = display((3 - 1)/(ln 3) = 2/(ln 3)) approx 1.820$.
  \
  (b) $f_"avg" = display(1/(e - 1)) integral_1^e display(1/x) dif x = display(1/(e - 1)) [ln abs(x)]_1^e = display((1 - 0)/(e - 1) = 1/(e - 1)) approx 0.582$.
  \
  (c) Let $u = x^2 + 9$, so $dif u = 2x dif x$ and $x dif x = display(1/2) dif u$. Change the limits: $x = 0$ gives $u = 9$, and $x = 4$ gives $u = 25$.
  $ integral_0^4 x sqrt(x^2 + 9) dif x = 1/2 integral_9^25 u^(1/2) dif u = 1/2 [2/3 u^(3/2)]_9^25 = 1/3 (125 - 27) = 98/3. $
  So $f_"avg" = display(1/4 dot 98/3 = 49/6) approx 8.167$.
  \
  (d) $f_"avg" = display(1/k) integral_0^k x^2 dif x = display(1/k dot k^3/3 = k^2/3)$. Set $display(k^2/3) = 12$: $k^2 = 36$, and since $k > 0$, $k = 6$.]
]

#check("1.1")[
  Find the average value of the function on the interval.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $f(x) = 3x^2$ on $[0, 2]$
    + $f(x) = 6 - 2x$ on $[1, 3]$
  ],
  [
    #set enum(start: 3)
    + $f(x) = cos x$ on $[0, display(pi/2)]$
    + $f(x) = x (x^2 + 1)^3$ on $[0, 1]$
  ])
]

== Average value from a graph or a table

When $f$ is given by a graph made of lines and parts of circles, find $integral_a^b f(x) dif x$ with geometry, as in Handout 6. Area *below* the $x$-axis counts as *negative*. So an average value can be negative, or even $0$.

#example("1.3", [Average value from a graph])[
  #grid(columns: (1fr, 42%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  The graph of $f$ on $[0, 8]$ is made of two line segments and a semicircle of radius $2$, as shown. Find the average value of $f$ on (a) $[0, 4]$, (b) $[4, 8]$, (c) $[0, 8]$.

  #sol[ Find the signed area of each piece.
  - On $[0, 2]$: a rectangle $2$ wide and $2$ tall, area $4$.
  - On $[2, 4]$: a triangle with base $2$ and height $2$, area $display(1/2) dot 2 dot 2 = 2$.
  - On $[4, 8]$: a semicircle of radius $2$ *below* the axis, area $-display(1/2) pi (2)^2 = -2 pi$.]
  ], fig("p01_geo", width: 100%, caption: [The graph of $f$. The numbers are the areas of the pieces.]))
  (a) $f_"avg" = display(1/(4 - 0)) (4 + 2) = display(6/4 = 3/2)$.
  \
  (b) $f_"avg" = display(1/(8 - 4)) (-2 pi) = -display(pi/2) approx -1.571$. The average is negative because $f <= 0$ on $[4, 8]$.
  \
  (c) $f_"avg" = display(1/8) (4 + 2 - 2 pi) = display((6 - 2 pi)/8 = (3 - pi)/4) approx -0.035$. The positive area $6$ is a little smaller than the negative area $2 pi approx 6.283$, so the average is slightly below $0$.
]

When $f$ is given only by a table of values, we cannot find the integral exactly. We *estimate* it with a Riemann sum or a trapezoidal sum (Handout 6), and then divide by $b - a$.

#example("1.4", [Average value from a table])[
  #grid(columns: (1fr, auto), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  The temperature $T(t)$, in °F, was measured at the times $t$ (in hours after 6 a.m.) shown in the table. Use a trapezoidal sum with the four intervals in the table to estimate the average temperature from $t = 0$ to $t = 10$.
  ], vtable(([$t$ (hours)], [$0$], [$2$], [$5$], [$7$], [$10$]), ([$T(t)$ (°F)], [$60$], [$64$], [$71$], [$69$], [$62$])))

  #sol[ The intervals have widths $2$, $3$, $2$, $3$ (they are not equal, so find each trapezoid separately):
  $ integral_0^10 T(t) dif t approx 2 dot (60 + 64)/2 + 3 dot (64 + 71)/2 + 2 dot (71 + 69)/2 + 3 dot (69 + 62)/2 $
  $ = 124 + 202.5 + 140 + 196.5 = 663. $
  The units of this integral are °F times hours, which has no simple meaning. Dividing by the length of the interval, $10$ hours, brings back degrees:
  $ T_"avg" approx 663/10 = 66.3 "°F". $
  The average temperature from 6 a.m. to 4 p.m. was about $66.3$ °F.]
]

#check("1.2")[
  #grid(columns: (1fr, 42%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  The graph of $g$ on $[0, 6]$ is made of two line segments and a semicircle of radius $2$ centered at $(3, 0)$. Find the average value of $g$ on the interval.
  + $[0, 1]$
  + $[1, 5]$
  + $[0, 6]$
  ], fig("p01_g2", width: 100%, caption: [The graph of $g$.]))
  #set enum(start: 4)
  + Find the average value of $f(x) = x^2 - 4$ on $[0, 3]$. Why is it negative?
  + The depth $D(x)$ of a stream, in feet, is measured at distances $x$ (in feet) from one bank. Use a trapezoidal sum with the four intervals to estimate the average depth across the stream from $x = 0$ to $x = 4$.
    #vtable(([$x$ (ft)], [$0$], [$1$], [$2$], [$3$], [$4$]), ([$D(x)$ (ft)], [$3$], [$5$], [$6$], [$4$], [$2$]))
]

== Where the function equals its average

Look again at the picture of $f(x) = x^2$ on $[0, 3]$. The curve starts below the line $y = 3$ and ends above it. Since $f$ is continuous, it must cross the line somewhere in between. So at some point $c$, $f(c) = f_"avg"$. This is always true for a continuous function.

#keybox(title: "Mean Value Theorem for Integrals")[
  If $f$ is continuous on $[a, b]$, then there is at least one number $c$ in $[a, b]$ with
  $ f(c) = f_"avg" = 1/(b - a) integral_a^b f(x) dif x. $
  In words: a continuous function *takes on its average value* at least once on the interval.
]

To find $c$: compute $f_"avg"$, solve $f(c) = f_"avg"$, and keep only the solutions that lie in $[a, b]$. There may be more than one.

#example("1.5", [Finding where $f(c) = f_"avg"$])[
  #grid(columns: (1fr, 36%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  (a) Find all $c$ in $[-2, 2]$ with $f(c) = f_"avg"$ for $f(x) = 4 - x^2$.

  #sol[ (a) The length of the interval is $4$.
  $ f_"avg" = 1/4 integral_(-2)^2 (4 - x^2) dif x = 1/4 [4x - x^3/3]_(-2)^2 $
  $ = 1/4 (16/3 + 16/3) = 8/3. $
  Solve $4 - c^2 = display(8/3)$: $c^2 = display(4/3)$, so $c = plus.minus display(2/sqrt(3)) = plus.minus display((2 sqrt(3))/3) approx plus.minus 1.155$. Both are in $[-2, 2]$, so there are two answers. The figure shows both points.]
  ], fig("p01_mvt", width: 100%, caption: [$4 - x^2$ meets the line $y = display(8/3)$ at $c_1$ and $c_2$.]))
  (b) #calc For $f(x) = sqrt(1 + x^3)$ on $[0, 2]$, find $f_"avg"$ and the value $c$ in $[0, 2]$ where $f(c) = f_"avg"$.

  #sol[ (b) This integral cannot be done by hand, so use the calculator:
  $ f_"avg" = 1/2 integral_0^2 sqrt(1 + x^3) dif x approx 1/2 (3.24131) approx 1.621. $
  Solve $sqrt(1 + c^3) = 1.62065$ (keep the stored value, not the rounded one). Square: $1 + c^3 = 2.62652$, so $c = root(3, 1.62652) approx 1.176$. This is in $[0, 2]$. (You can also let the calculator solve $f(x) - f_"avg" = 0$ directly.)]
]

#check("1.3")[
  Find every value $c$ in the interval with $f(c) = f_"avg"$.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $f(x) = 2x + 1$ on $[0, 4]$
    + $f(x) = x^2$ on $[0, 6]$
  ],
  [
    #set enum(start: 3)
    + $f(x) = sqrt(x)$ on $[0, 9]$
    + $f(x) = 3x^2 - 2x$ on $[0, 2]$
  ])
]

== Average value of a rate, and the average rate of change

Two phrases sound alike but mean different things.

- The *average value* of $f$ on $[a, b]$ uses an *integral*: $display(1/(b - a)) integral_a^b f(x) dif x$.
- The *average rate of change* of $f$ on $[a, b]$ (Handouts 2 and 4) uses a *difference quotient*: $display((f(b) - f(a))/(b - a))$. It is the slope of the secant line.

They are connected in one special case. Suppose the function we average is itself a *rate*, $F'$. By the Fundamental Theorem of Calculus (Handout 6), $integral_a^b F'(x) dif x = F(b) - F(a)$. So
$ "average value of" F' "on" [a, b] = 1/(b - a) integral_a^b F'(x) dif x = (F(b) - F(a))/(b - a) = "average rate of change of" F. $

#keybox(title: "Average value of a rate")[
  #set par(justify: false)
  The average value of a *rate* $F'$ on $[a, b]$ equals the average rate of change of the *amount* $F$ on $[a, b]$. For example, the average value of velocity is the change in position divided by the change in time: the average velocity (Lesson 2).
  \
  *Units.* The average value has the *same units as the function* you average. The average of a temperature (°F) is in °F. The average of a rate in gallons per hour is in gallons per hour.
]

#example("1.6", [Do not mix them up])[
  (a) For $f(x) = x^2$ on $[1, 3]$, find the average value of $f$ and the average rate of change of $f$. Then find the average value of $f'$.
  \
  (b) The temperature in a greenhouse is $H(t) = 70 + 8 sin(display((pi t)/12))$ degrees Fahrenheit, where $t$ is the number of hours after 6 a.m. Find the average temperature from $t = 0$ to $t = 12$, with units.

  #sol[ (a) *Average value* (integral): $display(1/(3 - 1)) integral_1^3 x^2 dif x = display(1/2) [display(x^3/3)]_1^3 = display(1/2 dot 26/3 = 13/3) approx 4.333$.
  \
  *Average rate of change* (difference quotient): $display((f(3) - f(1))/(3 - 1) = (9 - 1)/2) = 4$.
  \
  They are different numbers. The average value of $f' = 2x$ is $display(1/2) integral_1^3 2x dif x = display(1/2) [x^2]_1^3 = display(8/2) = 4$, the same as the average rate of change of $f$, as the Key Idea says.
  \
  (b) The length of the interval is $12$ hours:
  $ H_"avg" = 1/12 integral_0^12 (70 + 8 sin((pi t)/12)) dif t. $
  For the sine part, let $u = display((pi t)/12)$, so $dif t = display(12/pi) dif u$, and the limits become $u = 0$ and $u = pi$:
  $ integral_0^12 8 sin((pi t)/12) dif t = 8 dot 12/pi integral_0^pi sin u dif u = 96/pi [-cos u]_0^pi = 192/pi. $
  So $H_"avg" = display(1/12) (840 + display(192/pi)) = 70 + display(16/pi) approx 75.093$ °F. The answer is a temperature, in degrees, not degrees per hour.]
]

#check("1.4")[
  + For $f(x) = x^3$ on $[0, 2]$, find the average value of $f$ and the average rate of change of $f$.
  + Let $f(x) = sqrt(x)$. Find the average value of $f'$ on $[1, 9]$ without integrating, then check it by integrating $f'$.
  + Water flows into a tank at the rate $r(t) = 3 + 2t$ liters per minute for $0 <= t <= 4$. Find the average value of $r$ on $[0, 4]$ with units. How many liters flow in during these $4$ minutes?
  + $C(t)$ is the temperature of a liquid in degrees Celsius, $t$ minutes after it is put in a fridge. Give the units of (a) $display(1/10) integral_0^10 C(t) dif t$ and (b) $C'(4)$. Say in words what each one means.
]

#block(breakable: false, warnbox[
  - *Forgetting to divide by $b - a$.* $integral_a^b f(x) dif x$ is an area (or a total), not an average. The average is that integral divided by the length of the interval.
  - *Dividing by the wrong number.* Divide by $b - a$, the length of the interval. Do not divide by $b$, by $2$, or by the number of rows in a table.
  - *Mixing up average value and average rate of change.* The average value of $f$ uses $integral_a^b f(x) dif x$. The average rate of change of $f$ uses $f(b) - f(a)$. Read which one the question asks for.
  - *Wrong units.* An average value has the units of $f$ itself. The average of a temperature is in degrees, not degrees per hour.
  - *Keeping a $c$ outside the interval.* When you solve $f(c) = f_"avg"$, throw away solutions that are not in $[a, b]$.
])

#practice(1)[
  #block(breakable: false)[In Problems 1 to 6, find the average value of the function on the interval.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
  + $f(x) = 4x^3$ on $[0, 2]$
  + $f(x) = 6 - x$ on $[0, 6]$
  + $f(x) = display(1/x^2)$ on $[1, 3]$
  ],
  [
  #set enum(start: 4)
  + $f(x) = sec^2 x$ on $[0, display(pi/4)]$
  + $f(x) = e^(-x)$ on $[0, 2]$
  + $f(x) = display(x/(x^2 + 1))$ on $[0, 2]$
  ])]
  #set enum(start: 7)
  + Let $f(x) = x^2 - 2x$ on $[0, 3]$. Find $f_"avg"$, and find every $c$ in $[0, 3]$ with $f(c) = f_"avg"$.
  + Find every $c$ in $[1, 4]$ with $f(c) = f_"avg"$ for $f(x) = 3 sqrt(x)$.
  + Let $f(x) = 2$ for $0 <= x <= 2$ and $f(x) = 6 - 2x$ for $2 < x <= 5$. Sketch the graph, then use geometry to find the average value of $f$ on $[0, 5]$.
  + Find the constant $a$ so that the average value of $f(x) = a x + 3$ on $[0, 4]$ is $11$.
  + The temperature $W(t)$ of water in a pot, in °C, is measured at the times $t$ (in minutes) in the table. Use a trapezoidal sum with the four intervals to estimate the average temperature of the water from $t = 0$ to $t = 12$.
    #vtable(([$t$ (min)], [$0$], [$4$], [$6$], [$10$], [$12$]), ([$W(t)$ (°C)], [$50$], [$46$], [$41$], [$35$], [$33$]))
  + Rain falls into a barrel at the rate $r(t)$ liters per hour, where $t$ is in hours. Suppose $display(1/4) integral_0^4 r(t) dif t = 7.5$. Explain the meaning of this equation in context, with units. How much rain fell into the barrel from $t = 0$ to $t = 4$?
  + #calc *AP style.* The temperature of a cup of coffee is $H(t) = 70 + 110 e^(-0.08 t)$ degrees Fahrenheit, where $t$ is the number of minutes after it is poured, $0 <= t <= 10$. (a) Find the average temperature of the coffee over the first $10$ minutes. (b) At what time $t$ in $[0, 10]$ is the temperature equal to this average?
  + #block(breakable: false)[*AP style.* $f$ is differentiable on $[1, 5]$ with $f(1) = 4$ and $f(5) = 12$. What is the average value of $f'$ on $[1, 5]$?
    #choices([$2$], [$3$], [$4$], [$8$])]
]
