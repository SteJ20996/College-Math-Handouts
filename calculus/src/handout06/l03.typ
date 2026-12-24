#import "tpl.typ": *

#lesson(3, [The Trapezoidal Rule], [Goal: estimate an area with trapezoids, and tell when an estimate is too big or too small from the shape of the graph.], newpage: false)

== Trapezoids instead of rectangles

#grid(columns: (1fr, 35%), column-gutter: 16pt, align: horizon, [
A rectangle has a flat top, so it misses the slope of the graph. A better shape joins the two points of the graph at the ends of each subinterval with a *straight segment*. The shape under this segment is a *trapezoid*: two vertical sides with heights $f(x_"left")$ and $f(x_"right")$, and a width $w$.

The area of one trapezoid is
$ w dot (f(x_"left") + f(x_"right"))/2. $
In words: width $times$ the *average* of the two heights.
], fig("n03_trap", width: 100%, caption: [Trapezoids for $y = x^2 + 1$ on $[0, 4]$. The tops are straight segments.]))

#defbox(title: "Trapezoidal sum")[
  A *trapezoidal sum* adds the areas of the trapezoids over all the subintervals. When all $n$ subintervals have the same width $w$, with inputs $x_0 = a, x_1, dots, x_n = b$:
  $ T = w/2 [f(x_0) + 2 f(x_1) + 2 f(x_2) + dots + 2 f(x_(n - 1)) + f(x_n)]. $
  Each *inside* value is used twice, once by the trapezoid on its left and once by the one on its right. The two *end* values are used once.
]

#example("3.1", [A trapezoidal sum from a formula])[
  Find the trapezoidal sum for $f(x) = x^2 + 1$ on $[0, 4]$ with $4$ subintervals of equal width. Compare it with the left and right sums from Example 2.1.

  #sol[ The width is $1$, and $f(0), f(1), dots, f(4)$ are $1, 2, 5, 10, 17$. Trapezoid by trapezoid:
  $ 1 dot (1 + 2)/2 + 1 dot (2 + 5)/2 + 1 dot (5 + 10)/2 + 1 dot (10 + 17)/2 = 1.5 + 3.5 + 7.5 + 13.5 = 26. $
  With the formula: $display(1/2) [1 + 2(2) + 2(5) + 2(10) + 17] = display(1/2) (52) = 26$.
  \
  In Example 2.1 the left sum was $18$ and the right sum was $34$. Their average is $display((18 + 34)/2) = 26$, the same number.]
]

The last line of Example 3.1 is no accident. Each trapezoid is the average of its left rectangle and its right rectangle, so:

#keybox(title: "Trapezoidal sum as an average")[
  When the left sum $L$ and the right sum $R$ use the same subintervals,
  $ T = (L + R)/2. $
]

#example("3.2", [Water flowing into a tank, again])[
  Use the table of Example 2.2 and a trapezoidal sum with $4$ subintervals to estimate the water that flows into the tank from $t = 0$ to $t = 8$ minutes.
  #vtable(([$t$ (minutes)], [$0$], [$2$], [$4$], [$6$], [$8$]), ([$R(t)$ (gal/min)], [$4$], [$7$], [$9$], [$10$], [$11$]))

  #sol[ The width is $2$, so $display(w/2) = 1$:
  $ T = 1 dot [4 + 2(7) + 2(9) + 2(10) + 11] = 4 + 14 + 18 + 20 + 11 = 67 "gallons". $
  Check: $display((L + R)/2) = display((60 + 74)/2) = 67$. About $67$ gallons flow in.]
]

#check("3.1")[
  + Find the area of a trapezoid with vertical sides $6$ and $10$ and width $3$.
  + For some function, the left sum is $40$ and the right sum is $52$, with the same subintervals. Find the trapezoidal sum.
  + Find the trapezoidal sum for $f(x) = x^3$ on $[0, 2]$ with $2$ equal subintervals.
  + Find the trapezoidal sum for $f(x) = display(1/x)$ on $[1, 3]$ with $2$ equal subintervals.
  + A cart's velocity $v(t)$, in #box[m/s], is given in the table. Use a trapezoidal sum with $4$ subintervals to estimate the distance it travels from $t = 0$ to $t = 40$.
    #vtable(([$t$ (s)], [$0$], [$10$], [$20$], [$30$], [$40$]), ([$v(t)$ (m/s)], [$0$], [$8$], [$12$], [$14$], [$15$]))
]

== Trapezoids of different widths

When the inputs in a table are not equally spaced, the formula with $display(w/2)$ does not apply. Find each trapezoid with *its own width* and add. This is the most common form on the AP exam.

#grid(columns: (1fr, 37%), column-gutter: 16pt, align: horizon, [
#example("3.3", [A draining tank])[
  Water drains from a tank at the rate $D(t)$ gallons per hour.
  #vtable(([$t$ (hours)], [$0$], [$1$], [$3$], [$6$], [$8$]), ([$D(t)$ (gal/h)], [$30$], [$28$], [$22$], [$14$], [$12$]))
  (a) Use a trapezoidal sum with the $4$ subintervals in the table to estimate how much water drains out from $t = 0$ to $t = 8$. \
  (b) The tank holds $500$ gallons at $t = 0$. Estimate the amount at $t = 8$.

  #sol[ (a) The widths are $1$, $2$, $3$, $2$:
  $ 1 dot (30 + 28)/2 + 2 dot (28 + 22)/2 + 3 dot (22 + 14)/2 + 2 dot (14 + 12)/2 $
  $ = 29 + 50 + 54 + 26 = 159 "gallons". $
  (b) Water leaves the tank, so subtract: $500 - 159 = 341$ gallons.]
]
], fig("n03_uneven", width: 100%, caption: [Example 3.3: each trapezoid has its own width. The numbers are the areas.]))

#check("3.2")[
  A car's velocity $v(t)$, in #box[ft/s], is given in the table.
  #vtable(([$t$ (s)], [$0$], [$4$], [$6$], [$10$], [$12$]), ([$v(t)$ (ft/s)], [$10$], [$18$], [$20$], [$26$], [$30$]))
  + Use a trapezoidal sum with the $4$ subintervals in the table to estimate the distance the car travels from $t = 0$ to $t = 12$.
  + At $t = 0$ the car is $50$ ft past a road sign, moving away from it. About how far past the sign is it at $t = 12$?
  + Use trapezoids to estimate the distance from $t = 0$ to $t = 6$ only.
  + Why can you not use the formula $display(w/2) [f(x_0) + 2 f(x_1) + dots + f(x_n)]$ with this table?
]

== Is the estimate too big or too small?

For left and right sums, the answer came from whether $f$ is increasing or decreasing (Lesson 2). For trapezoidal and midpoint sums, the answer comes from the *concavity* of $f$ (Handout 5).

#fig("n03_why", width: 66%, caption: [A concave-up graph on one subinterval $[a, b]$ with midpoint $m$.])

- *Trapezoid.* When $f$ is concave up, the graph bends below its chords. The top of each trapezoid is a chord, so it lies above the graph, and the trapezoid holds too much area.
- *Midpoint.* Tilt the top of the midpoint rectangle about the dot until it matches the tangent line at $m$. The triangle you cut off on one side equals the triangle you add on the other, so the area does not change. When $f$ is concave up, the tangent line lies below the graph, so the midpoint rectangle holds too little area.

#keybox(title: "Over or under? (trapezoidal and midpoint sums)")[
  #vtable(([], [$f$ concave up on $[a, b]$], [$f$ concave down on $[a, b]$]), ([Trapezoidal sum], [overestimate], [underestimate]), ([Midpoint sum], [underestimate], [overestimate]))
  The concavity must hold on the whole interval. Recall: $f'' > 0$ means concave up, and $f'' < 0$ means concave down.
]

#example("3.4", [Four estimates of one area])[
  For $f(x) = x^2 + 1$ on $[0, 4]$ with $4$ equal subintervals, we found $L = 18$, $R = 34$, $M = 25$, and $T = 26$. The exact area is $display(76/3) approx 25.33$. Explain the order $L < M < "exact" < T < R$.

  #sol[ $f'(x) = 2x > 0$ on $(0, 4)$, so $f$ is increasing: the left sum is an underestimate and the right sum is an overestimate.
  \
  $f''(x) = 2 > 0$, so $f$ is concave up: the midpoint sum is an underestimate and the trapezoidal sum is an overestimate.
  \
  The midpoint and trapezoidal sums are much closer to the exact area than the left and right sums.]
]

#example("3.5", [A car speeding up])[
  A car speeds up from rest. Its velocity $v(t)$, in #box[ft/s], is increasing and concave down on $0 <= t <= 12$ seconds.
  #vtable(([$t$ (s)], [$0$], [$4$], [$8$], [$12$]), ([$v(t)$ (ft/s)], [$0$], [$40$], [$64$], [$76$]))
  (a) Use a trapezoidal sum with $3$ subintervals to estimate the distance traveled. Is it an overestimate or an underestimate? \
  (b) Use the left and right sums to finish the statement: the distance is between $dots$ and $dots$ feet.

  #sol[ (a) $T = display(4/2) [0 + 2(40) + 2(64) + 76] = 2(284) = 568$ ft. It is an underestimate because $v$ is concave down on $[0, 12]$.
  \
  (b) $L = 4(0 + 40 + 64) = 416$ ft and $R = 4(40 + 64 + 76) = 720$ ft. Since $v$ is increasing, $L$ is too small and $R$ is too big. Since $T$ is also too small, the distance is between $568$ and $720$ feet.]
]

#check("3.3")[
  + Is the trapezoidal sum for $f(x) = e^x$ on $[0, 1]$ an overestimate or an underestimate? Why?
  + For $f(x) = sqrt(x)$ on $[1, 4]$, is the trapezoidal sum too big or too small? What about the midpoint sum?
  + #calc For $f(x) = ln x$ on $[1, 3]$ with $2$ equal subintervals, find the trapezoidal sum and the midpoint sum. Which one is an overestimate? Why?
  + The function $g$ is increasing and concave up on $[0, 4]$. The sums $L$, $R$, $M$, $T$ all use the same $4$ subintervals. Put them and the exact area $A$ in order from smallest to largest.
  + A car brakes, and its velocity is decreasing and concave up on $0 <= t <= 8$. Which of the left, right, midpoint, and trapezoidal sums overestimate the stopping distance?
]

#warnbox[
  - *Forgetting to divide by $2$.* A trapezoid's area is width $times$ the *average* of the two heights.
  - *Doubling the end values.* In the formula $display(w/2) [f(x_0) + 2 f(x_1) + dots + 2 f(x_(n - 1)) + f(x_n)]$, only the inside values are doubled.
  - *Using the equal-width formula on an uneven table.* With different widths, find each trapezoid with its own width.
  - *Mixing up the concavity rule.* Concave up: the trapezoid is *over* and the midpoint is *under*. If you forget, draw one curved piece and its chord.
  - *Using the wrong property.* Increasing or decreasing decides left and right sums. Concavity decides trapezoidal and midpoint sums.
]

#practice(3)[
  + Find the area of a trapezoid with vertical sides $3$ and $7$ and width $2.5$.
  + For some function, $L = 12.4$ and $R = 15.0$ with the same subintervals. Find $T$.
  + Find the trapezoidal sum for $f(x) = x^2$ on $[0, 2]$ with $4$ equal subintervals. (Compare Practice 2, Problems 1 and 2.)
  + Find the trapezoidal sum for $f(x) = display(1/x)$ on $[1, 2]$ with $2$ equal subintervals.
  + Find the trapezoidal sum for $f(x) = sqrt(x)$ on $[0, 4]$ with $4$ equal subintervals. Is it too big or too small? Why?
  + Find the trapezoidal sum for $f(x) = sin x$ on $[0, pi]$ with $2$ equal subintervals. Is it too big or too small? Why?
  + #block(breakable: false)[Water flows into a tank at the rate $R(t)$ gallons per minute. Use a trapezoidal sum with $4$ subintervals to estimate the water that flows in from $t = 0$ to $t = 12$.
    #vtable(([$t$ (min)], [$0$], [$3$], [$6$], [$9$], [$12$]), ([$R(t)$ (gal/min)], [$10$], [$14$], [$16$], [$17$], [$17.5$]))]
  + #block(breakable: false)[Rain falls at the rate $r(t)$ millimeters per hour. Use a trapezoidal sum with the $4$ subintervals in the table to estimate the rain from $t = 0$ to $t = 8$.
    #vtable(([$t$ (hours)], [$0$], [$2$], [$3$], [$6$], [$8$]), ([$r(t)$ (mm/h)], [$4$], [$6$], [$7$], [$5$], [$2$]))]
  + For the table in Problem 8, find the left and right sums with the same subintervals. Show that their average equals your trapezoidal sum.
  + The function $f$ is increasing and concave down on $[a, b]$. The sums $L$, $R$, $M$, $T$ all use the same subintervals. Put them and the exact area $A$ in order from smallest to largest.
  + #block(breakable: false)[A car brakes. Its velocity $v(t)$, in #box[ft/s], is decreasing and concave up on $0 <= t <= 8$ seconds.
    #vtable(([$t$ (s)], [$0$], [$2$], [$4$], [$6$], [$8$]), ([$v(t)$ (ft/s)], [$50$], [$30$], [$18$], [$10$], [$6$]))
    Find the trapezoidal sum with $4$ subintervals. Is it an overestimate or an underestimate? Also find the left and right sums, and say which is an overestimate.]
  + #block(breakable: false)[*AP style.* Water flows into a tank at the rate $W(t)$ liters per minute, where $W$ is increasing and concave down on $0 <= t <= 15$. At $t = 0$ the tank holds $50$ liters.
    #vtable(([$t$ (min)], [$0$], [$4$], [$7$], [$10$], [$15$]), ([$W(t)$ (L/min)], [$8$], [$11$], [$12$], [$12.5$], [$13$]))
    (a) Use a trapezoidal sum with the $4$ subintervals in the table to estimate the water that flows in from $t = 0$ to $t = 15$. (b) Estimate the amount in the tank at $t = 15$. (c) Is your estimate in (a) too big or too small? Explain.]
  + *AP style.* For $f(x) = x^3$ on $[0, 2]$ with $2$ equal subintervals, find $L$, $R$, $M$, and $T$. The exact area is $4$. Explain why $L < M < 4 < T < R$.
]
