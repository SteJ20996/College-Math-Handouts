#import "tpl.typ": *

#lesson(2, [Approximating Areas with Riemann Sums], [Goal: estimate the area under a curve, and the amount it stands for, by adding up the areas of rectangles.], newpage: false)

== Rectangles under a curve

Most rate graphs are curves, not straight lines. Then rectangles, triangles, and trapezoids cannot give the exact area. But we can *estimate* the area with rectangles:

+ Cut the interval $[a, b]$ into smaller intervals, called *subintervals*. In this section they all have the same width, $display((b - a)/n)$, where $n$ is the number of subintervals.
+ Over each subinterval draw a rectangle. Its height is the value of the function at one point of the subinterval.
+ Add the areas: width $times$ height for each rectangle.

#defbox(title: "Riemann sum")[
  A *Riemann sum* is a sum of rectangle areas, width $times$ height, used to estimate the area under a graph. The name honors the mathematician Bernhard Riemann. The point chosen in each subinterval gives the type of sum:
  - *left Riemann sum*: the height is the value at the *left endpoint*;
  - *right Riemann sum*: the height is the value at the *right endpoint*;
  - *midpoint Riemann sum*: the height is the value at the *middle* of the subinterval.
]

#example("2.1", [Left, right, and midpoint sums from a formula])[
  Estimate the area under $f(x) = x^2 + 1$ on $[0, 4]$ with $4$ subintervals of equal width, using (a) a left sum, (b) a right sum, (c) a midpoint sum.

  #sol[ The width is $display((4 - 0)/4) = 1$. The subintervals are $[0, 1]$, $[1, 2]$, $[2, 3]$, $[3, 4]$. The values we need: $f(0) = 1$, $f(1) = 2$, $f(2) = 5$, $f(3) = 10$, $f(4) = 17$.
  \
  (a) Left endpoints $0, 1, 2, 3$: #h(0.3em) $1 dot 1 + 1 dot 2 + 1 dot 5 + 1 dot 10 = 18$.
  \
  (b) Right endpoints $1, 2, 3, 4$: #h(0.3em) $1 dot 2 + 1 dot 5 + 1 dot 10 + 1 dot 17 = 34$.
  \
  (c) Midpoints $0.5, 1.5, 2.5, 3.5$. Then $f(0.5) = 1.25$, $f(1.5) = 3.25$, $f(2.5) = 7.25$, $f(3.5) = 13.25$:
  $ 1 dot 1.25 + 1 dot 3.25 + 1 dot 7.25 + 1 dot 13.25 = 25. $
  The exact area turns out to be $display(76/3) approx 25.33$ (Lesson 9 shows how to find it). The midpoint sum is the closest here.]
]

#fig("n02_lrm", width: 88%, caption: [Example 2.1. The dot on each rectangle marks the point whose height is used.])

With $n$ subintervals, each sum uses exactly $n$ heights. A left sum never uses $f(b)$, and a right sum never uses $f(a)$.

#check("2.1")[
  + For $f(x) = 2x$ on $[0, 3]$ with $3$ equal subintervals, find the left sum and the right sum.
  + For $g(x) = 10 - x^2$ on $[0, 3]$ with $3$ equal subintervals, find the left, right, and midpoint sums.
  + For $f(x) = display(1/x)$ on $[1, 3]$ with $4$ equal subintervals, find the right sum.
  + For $f(x) = sin x$ on $[0, pi]$ with $2$ equal subintervals, find the midpoint sum. Give the exact value and a decimal.
]

== Riemann sums from a table

On the AP exam a rate is often given only by a *table of values*. We can still form Riemann sums, but only with the inputs in the table. In context, the sum estimates an *amount*, so it has units (Lesson 1).

#example("2.2", [Water flowing into a tank])[
  Water flows into a tank at the rate $R(t)$ gallons per minute. Some values are shown.
  #vtable(([$t$ (minutes)], [$0$], [$2$], [$4$], [$6$], [$8$]), ([$R(t)$ (gal/min)], [$4$], [$7$], [$9$], [$10$], [$11$]))
  Estimate the amount of water that flows in from $t = 0$ to $t = 8$ using (a) a left sum with $4$ subintervals, (b) a right sum with $4$ subintervals, (c) a midpoint sum with $2$ subintervals of equal length.

  #sol[ (a) Each width is $2$ minutes: #h(0.3em) $2 dot 4 + 2 dot 7 + 2 dot 9 + 2 dot 10 = 60$ gallons.
  \
  (b) $2 dot 7 + 2 dot 9 + 2 dot 10 + 2 dot 11 = 74$ gallons.
  \
  (c) The subintervals are $[0, 4]$ and $[4, 8]$, with midpoints $t = 2$ and $t = 6$. Each width is $4$:
  #h(0.3em) $4 dot 7 + 4 dot 10 = 68$ gallons.
  \
  So about $60$ to $74$ gallons flow in during the $8$ minutes. A midpoint sum with $4$ subintervals is not possible: it would need $R(1)$, $R(3)$, $R(5)$, $R(7)$, which the table does not give.]
]

#check("2.2")[
  Rain falls at the rate $r(t)$ millimeters per hour, $t$ in hours.
  #vtable(([$t$ (hours)], [$0$], [$3$], [$6$], [$9$], [$12$]), ([$r(t)$ (mm/h)], [$2$], [$6$], [$10$], [$8$], [$4$]))
  + Use a left sum with $4$ subintervals to estimate the rain from $t = 0$ to $t = 12$. Explain what your answer means.
  + Use a right sum with $4$ subintervals.
  + Use a midpoint sum with $2$ subintervals of equal length.
  + Why can you not find a midpoint sum with $4$ subintervals from this table?
]

== Subintervals of different widths

A table does not always have equally spaced inputs. Then each rectangle uses *its own width*: the difference between the two inputs at its ends.

#grid(columns: (1fr, 37%), column-gutter: 16pt, align: horizon, [
#example("2.3", [A runner's velocity])[
  A runner's velocity $v(t)$, in #box[m/s], is measured at a few times.
  #vtable(([$t$ (s)], [$0$], [$3$], [$5$], [$9$], [$12$]), ([$v(t)$ (m/s)], [$2$], [$4.5$], [$5.5$], [$6$], [$6.2$]))
  Estimate the distance she runs from $t = 0$ to $t = 12$ using a left sum and a right sum with the $4$ subintervals in the table.

  #sol[ The widths are $3$, $2$, $4$, $3$. \
  Left: $3 dot 2 + 2 dot 4.5 + 4 dot 5.5 + 3 dot 6$ \
  $= 6 + 9 + 22 + 18 = 55$ meters. \
  Right: $3 dot 4.5 + 2 dot 5.5 + 4 dot 6 + 3 dot 6.2$ \
  $= 13.5 + 11 + 24 + 18.6 = 67.1$ meters.]
]
], fig("n02_uneven", width: 100%, caption: [The left sum in Example 2.3: each rectangle has its own width. The numbers are the areas.]))

#check("2.3")[
  Oil leaks from a tank at the rate $L(t)$ liters per hour, $t$ in hours.
  #vtable(([$t$ (hours)], [$0$], [$2$], [$3$], [$7$], [$8$]), ([$L(t)$ (L/h)], [$12$], [$10$], [$9$], [$5$], [$4$]))
  + List the widths of the four subintervals in the table.
  + Use a left sum with these $4$ subintervals to estimate how much oil leaks from $t = 0$ to $t = 8$.
  + Use a right sum with the same subintervals.
  + Use a left sum with the $2$ subintervals $[0, 3]$ and $[3, 8]$.
]

== Is the estimate too big or too small?

#fig("n02_overunder", width: 66%, caption: [For an increasing function, left rectangles stay under the curve and right rectangles stick out above it.])

If $f$ is increasing, the left endpoint of each subinterval is the lowest point there, so each left rectangle lies *under* the curve. Each right rectangle uses the highest point, so it sticks out *above* the curve. For a decreasing function it is the other way around.

#keybox(title: "Over or under? (left and right sums)")[
  - If $f$ is *increasing* on $[a, b]$: the left sum is an *underestimate* and the right sum is an *overestimate*.
  - If $f$ is *decreasing* on $[a, b]$: the left sum is an *overestimate* and the right sum is an *underestimate*.
  The function must be increasing (or decreasing) on the *whole* interval. A table alone cannot show this, so the problem must tell you. The midpoint sum depends on how the graph bends (Lesson 3).
]

#example("2.4", [Justifying an estimate])[
  In Example 2.2, $R$ is increasing on $0 <= t <= 8$. Is the left sum of $60$ gallons an underestimate or an overestimate? What can you say about the true amount?

  #sol[ The left sum is an *underestimate* because $R$ is increasing on $[0, 8]$. In the same way, the right sum of $74$ gallons is an overestimate. So the true amount of water is between $60$ and $74$ gallons.]
]

#example("2.5", [A car slowing down])[
  A car brakes to a stop. Its velocity $v(t)$, in #box[ft/s], is decreasing on $0 <= t <= 6$ seconds.
  #vtable(([$t$ (s)], [$0$], [$1$], [$3$], [$4$], [$6$]), ([$v(t)$ (ft/s)], [$60$], [$52$], [$32$], [$22$], [$0$]))
  Find the left and right sums with the $4$ subintervals in the table. Which is an overestimate? What can you say about the stopping distance?

  #sol[ The widths are $1$, $2$, $1$, $2$. \
  Left: #h(0.3em) $1 dot 60 + 2 dot 52 + 1 dot 32 + 2 dot 22 = 60 + 104 + 32 + 44 = 240$ ft. \
  Right: #h(0.3em) $1 dot 52 + 2 dot 32 + 1 dot 22 + 2 dot 0 = 52 + 64 + 22 + 0 = 138$ ft. \
  The left sum is an overestimate and the right sum is an underestimate, because $v$ is decreasing on $[0, 6]$. The stopping distance is between $138$ and $240$ feet.]
]

#check("2.4")[
  + A left sum is used to estimate the area under $f(x) = e^x$ on $[0, 2]$. Is it an overestimate or an underestimate? Why?
  + In Check 2.3, $L$ is decreasing on $0 <= t <= 8$. Which of your sums from Check 2.3, Problems 2 and 3, is an overestimate?
  + For $g(x) = 10 - x^2$ on $[0, 3]$ (Check 2.1, Problem 2), which sum is an overestimate: the left or the right? Why?
  + Find the right sum for $f(x) = cos x$ on $[0, display(pi/2)]$ with $2$ equal subintervals. Is it an underestimate or an overestimate?
  + A function increases on $[0, 2]$ and decreases on $[2, 4]$. Can you tell whether a left sum on $[0, 4]$ with $2$ subintervals is an overestimate? Explain.
]

#warnbox[
  - *Using too many heights.* With $n$ subintervals you use $n$ heights. A left sum does not use the last value; a right sum does not use the first one.
  - *Using one width for unequal subintervals.* Multiply each height by *its own* width.
  - *Wrong midpoint.* The midpoint sum uses $f$ at the middle *input*, such as $f(1.5)$. It is not the average of $f(1)$ and $f(2)$.
  - *A claim with no reason.* Write "The left sum is an underestimate *because* $R$ is increasing on $[0, 8]$." A table alone does not show that $R$ is increasing; it must be given.
  - *Leaving out units.* A Riemann sum for a rate in context is an amount: gallons, meters, millimeters of rain.
]

#practice(2)[
  + For $f(x) = x^2$ on $[0, 2]$ with $4$ equal subintervals, find the left sum.
  + For $f(x) = x^2$ on $[0, 2]$ with $4$ equal subintervals, find the right sum.
  + For $f(x) = x^2$ on $[0, 2]$ with $4$ equal subintervals, find the midpoint sum.
  + For $f(x) = sqrt(x)$ on $[0, 9]$ with $3$ equal subintervals, find the right sum. Give the exact value and a decimal.
  + For $f(x) = display(1/x)$ on $[1, 5]$ with $4$ equal subintervals, find the left sum.
  + #calc For $f(x) = e^x$ on $[0, 2]$ with $4$ equal subintervals, find the right sum to three decimal places. Is it too big or too small?

  #grid(columns: (1fr, 40%), column-gutter: 14pt, align: horizon, [
  #set enum(start: 7)
  + The figure shows the graph of $f$. Use $3$ subintervals of equal length on $[0, 6]$ to find the left sum, the right sum, and the midpoint sum.
  ], fig("n02_prac", width: 100%, caption: [The graph of $f$ for Problem 7.]))

  #set enum(start: 8)
  + #block(breakable: false)[People enter a park at the rate $P(t)$ people per hour, $t$ in hours after the park opens.
    #vtable(([$t$ (hours)], [$0$], [$2$], [$4$], [$6$], [$8$]), ([$P(t)$ (people/h)], [$120$], [$200$], [$260$], [$300$], [$180$]))
    Estimate the number of people who enter from $t = 0$ to $t = 8$ with a left sum and a right sum, each with $4$ subintervals.]
  + For the table in Problem 8, find the midpoint sum with $2$ subintervals of equal length. Can you say whether the left sum is an overestimate? Explain.
  + #block(breakable: false)[Water is pumped out of a pool at the rate $W(t)$ gallons per minute. $W$ is decreasing on $0 <= t <= 15$.
    #vtable(([$t$ (min)], [$0$], [$5$], [$7$], [$12$], [$15$]), ([$W(t)$ (gal/min)], [$40$], [$36$], [$30$], [$22$], [$20$]))
    Use a right sum with the $4$ subintervals in the table to estimate the water pumped out. Is it an overestimate or an underestimate? Why?]
  + Use a left sum with the subintervals in Problem 10. Then give an interval that must contain the true amount.
  + #block(breakable: false)[*AP style.* Rain falls at the rate $r(t)$ millimeters per hour, and $r$ is increasing on $0 <= t <= 10$ hours.
    #vtable(([$t$ (hours)], [$0$], [$2$], [$5$], [$9$], [$10$]), ([$r(t)$ (mm/h)], [$1$], [$2$], [$4$], [$7$], [$8$]))
    (a) Use a right sum with the $4$ subintervals in the table to estimate the rain from $t = 0$ to $t = 10$. (b) Is it an overestimate or an underestimate? Explain. (c) Find the left sum with the same subintervals.]
  + #block(breakable: false)[*AP style.* A car's velocity $v(t)$, in #box[ft/s], is given for $0 <= t <= 12$ seconds.
    #vtable(([$t$ (s)], [$0$], [$2$], [$4$], [$6$], [$8$], [$10$], [$12$]), ([$v(t)$ (ft/s)], [$0$], [$14$], [$24$], [$30$], [$34$], [$36$], [$37$]))
    Use a midpoint sum with $3$ subintervals of equal length to estimate the distance the car travels. Explain why a midpoint sum with $6$ subintervals cannot be found from this table.]
  + For an increasing function $f$ on $[0, 4]$, the left sum with $4$ equal subintervals is $10$ and the right sum is $14$. Find $f(4) - f(0)$. (Hint: compare the rectangles used by the two sums.)
]
