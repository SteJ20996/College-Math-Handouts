#import "tpl.typ": *

#part([Mixed Review: AP-Style Questions], about: [Questions in the style of the AP Calculus AB exam, mixing all twelve lessons. No calculator unless a question carries the calculator label. Choose the best answer for each multiple-choice question.])

== Section I: Multiple Choice

#set enum(numbering: "1.", spacing: 1.7em)
#let mc(q, a, b, c, d, wide: false, stack: false) = block(breakable: false)[#q #v(2pt) #if stack { grid(columns: 1, row-gutter: 6pt, [(A) #a], [(B) #b], [(C) #c], [(D) #d]) } else if wide { choices2(a, b, c, d) } else { choices(a, b, c, d) }]

+ #mc([What is the average value of $f(x) = 3x^2 - 2x$ on the interval $[1, 3]$?], [$8$], [$9$], [$10$], [$18$])
+ #mc([Let $f(x) = x^2$. For which value of $c$ in the interval $[0, 3]$ is $f(c)$ equal to the average value of $f$ on $[0, 3]$?], [$sqrt(3)$], [$1$], [$display(3/2)$], [$3$])
+ #mc([A particle moves along a line with velocity $v(t) = t^2 - 2t$ for $0 <= t <= 3$. What is the total distance traveled by the particle from $t = 0$ to $t = 3$?], [$0$], [$display(4/3)$], [$3$], [$display(8/3)$])
+ #mc([A particle moves along the $x$-axis with acceleration $a(t) = 6t$. At time $t = 0$ its velocity is $-3$ and its position is $x = 1$. What is the position of the particle at time $t = 2$?], [$2$], [$3$], [$9$], [$10$])
+ #mc([A tank holds $100$ gallons of water at time $t = 0$. Water flows in at the rate $6t + 5$ gallons per hour and drains out at the constant rate of $3$ gallons per hour. How many gallons of water are in the tank at $t = 2$ hours?], [$16$], [$114$], [$116$], [$122$])
+ #mc([What is the area of the region enclosed by the graphs of $y = x^2$ and $y = 2x + 3$?], [$9$], [$display(32/3)$], [$20$], [$display(88/3)$])
+ #block(breakable: false)[#grid(columns: (1fr, 31%), column-gutter: 14pt, align: (top, horizon),
    [The region bounded by the graphs of $y = sqrt(x)$ and $y = x - 2$ and the $x$-axis is shown at the right. Which of the following gives the area of the region?
    #choices2([$integral_0^2 (y + 2 - y^2) dif y$], [$integral_0^4 (sqrt(x) - x + 2) dif x$], [$integral_0^2 (y^2 - y - 2) dif y$], [$integral_2^4 (sqrt(x) - x + 2) dif x$])],
    fig("p13_mc7", width: 100%, caption: [The region for Question 7.]))]
+ #mc([What is the total area of the regions enclosed by the graphs of $y = x^3$ and $y = 4x$?], [$0$], [$4$], [$8$], [$24$])
+ #mc([The base of a solid is the region bounded by the graph of $y = 4 - x^2$ and the $x$-axis. Cross sections of the solid perpendicular to the $x$-axis are squares. What is the volume of the solid?], [$display(32/3)$], [$display(256/15)$], [$display((512 pi)/15)$], [$display(512/15)$])
+ #mc([The base of a solid is the region between the graphs of $y = x$ and $y = x^2$ for $0 <= x <= 1$. Cross sections of the solid perpendicular to the $x$-axis are semicircles whose diameters lie in the base. What is the volume of the solid?], [$display(pi/240)$], [$display(pi/120)$], [$display(pi/60)$], [$display(pi/30)$])
+ #mc([The region enclosed by the graphs of $y = 2x$ and $y = x^2$ is revolved about the $x$-axis. What is the volume of the solid generated?], [$display((16 pi)/15)$], [$display((4 pi)/3)$], [$display((64 pi)/15)$], [$display((32 pi)/3)$])
+ #mc([#calc #h(3pt) What is the average value of $f(x) = sqrt(1 + x^3)$ on the interval $[0, 2]$?], [$1.000$], [$1.414$], [$1.621$], [$3.241$])
+ #mc([#calc #h(3pt) A particle moves along the $x$-axis with velocity $v(t) = cos(display(t^2/2))$ for $0 <= t <= 3$. What is the total distance traveled by the particle from $t = 0$ to $t = 3$?], [$0.211$], [$0.576$], [$1.382$], [$2.188$])
+ #mc([#calc #h(3pt) A tank holds $120$ gallons of water at time $t = 0$. For $0 <= t <= 4$ hours, water is pumped in at the rate $P(t) = 10 + 6 sin(display(t^2/4))$ gallons per hour and drains out at the rate $D(t) = 2t + 5$ gallons per hour. To the nearest thousandth, how many gallons of water are in the tank at $t = 4$?], [$133.657$], [$13.657$], [$112.459$], [$169.657$])
+ #mc([#calc #h(3pt) What is the area of the region enclosed by the graphs of $y = cos x$ and $y = x^2$?], [$0.547$], [$1.095$], [$1.468$], [$2.190$])
+ #mc([#calc #h(3pt) The region bounded by the graph of $y = e^x$, the horizontal line $y = 3$, and the $y$-axis is revolved about the line $y = 3$. What is the volume of the solid generated?], [$1.888$], [$5.930$], [$12.566$], [$18.496$])
+ #mc([#calc #h(3pt) The region enclosed by the graphs of $y = e^x$ and $y = x + 2$ is revolved about the horizontal line $y = -1$. What is the volume of the solid generated?], [$4.853$], [$9.341$], [$17.099$], [$29.346$])

#v(10pt)
#tipbox(title: "Writing Free-Response Answers")[
  - *Show the integral* you evaluate, with its limits, before the number. On calculator parts, the set-up earns points, and a bare answer may earn nothing.
  - Give calculator answers to *three decimal places*. Store intersection points in the calculator at full accuracy, and round only the final answer.
  - Give *units* with every answer in context. The units of $integral_a^b f(t) dif t$ are (units of $f$) $times$ (units of $t$). Use #box[square units] for an area and #box[cubic units] for a volume when no units are given.
  - When asked for the *meaning* of an integral, name the quantity with its units, the action, and the time interval: "the total number of gallons of water that flowed into the tank from $t = 0$ to $t = 8$ hours."
  - Answer "increasing or decreasing" questions with a reason: compare the rate in with the rate out, or give the sign of the derivative.
  - For volumes of revolution, $R$ and $r$ are *distances* from the axis. Put $pi$ in front of the integral and keep the squares inside: $pi integral_a^b (R(x)^2 - r(x)^2) dif x$.
]

#set enum(spacing: 1.3em)
== Section II: Free Response

#set enum(numbering: "(a)", spacing: 0.85em, start: 1)
#let frq(n, body) = block(width: 100%, above: 12pt, below: 8pt, breakable: true)[#block(sticky: true, below: 8pt, text(weight: "bold", fill: accent, size: 11.5pt)[Question #n]) #body]

#frq(1)[
  #grid(columns: (1fr, 31%), column-gutter: 16pt, align: (top, horizon),
  [#calc #h(3pt) Let $f(x) = 3 cos(display(x/2))$ and $g(x) = x$. Let $R$ be the region in the first quadrant bounded by the graphs of $f$ and $g$ and the $y$-axis. Let $S$ be the region bounded by the graphs of $f$ and $g$ and the vertical line $x = pi$, as shown in the figure.
  + Find the area of $R$ and the area of $S$.
  + Find the volume of the solid generated when $R$ is revolved about the horizontal line $y = 4$.],
  fig("p13_frq1", width: 100%, caption: [Regions $R$ and $S$ for Question 1.]))
  #set enum(start: 3)
  + Region $S$ is the base of a solid whose cross sections perpendicular to the $x$-axis are semicircles with diameters in $S$. Find the volume of the solid.
]

#frq(2)[
  #calc #h(3pt) A particle moves along the $x$-axis. Its velocity at time $t$ seconds is
  $ v(t) = sqrt(t^3 + 1) - 2t "meters per second", quad 0 <= t <= 5. $
  At time $t = 0$ the particle is at position $x = 3$ meters.
  + For $0 < t < 5$, find all times at which the particle is moving to the left. Give a reason for your answer.
  + Find the displacement of the particle and the total distance traveled by the particle from $t = 0$ to $t = 5$.
  + Find the position of the particle at time $t = 5$.
  + Find the average velocity of the particle for $0 <= t <= 5$. Is the speed of the particle increasing or decreasing at time $t = 3$? Give a reason for your answer.
]

#frq(3)[
  #calc #h(3pt) A tank holds $200$ gallons of water at time $t = 0$. For $0 <= t <= 8$ hours, water flows into the tank at the rate $E(t) = 30 + 10 sin(display(t/2))$ gallons per hour, and water drains out of the tank at the rate $L(t) = 4t + 12$ gallons per hour. Selected values of $E(t)$, rounded to one decimal place, are shown in the table.
  #vtable(([$t$ (hours)], [$0$], [$2$], [$3$], [$5$], [$8$]), ([$E(t)$ (gallons per hour)], [$30.0$], [$38.4$], [$40.0$], [$36.0$], [$22.4$]))
  + Use a trapezoidal sum with the four subintervals indicated by the table to approximate $inline(integral_0^8 E(t) dif t)$. Using correct units, explain the meaning of $inline(integral_0^8 E(t) dif t)$ in the context of the problem.
  + Is the amount of water in the tank increasing or decreasing at time $t = 6$? Give a reason for your answer.
  + Write an expression involving an integral for $A(t)$, the number of gallons of water in the tank at time $t$, for $0 <= t <= 8$.
  + At what time $t$, for $0 <= t <= 8$, is the amount of water in the tank greatest? Find this greatest amount. Justify your answer.
]

#frq(4)[
  #grid(columns: (1fr, 33%), column-gutter: 14pt, align: (top, horizon),
  [The graph of the continuous function $f$ on the interval $[-2, 6]$ is shown at the right. It consists of a semicircle and two line segments. Let $g(x) = integral_(-2)^x f(t) dif t$.
  + Find $g(2)$ and $g(6)$.
  + Find the average value of $f$ on the interval $[-2, 6]$.
  + Find every $c$ in $[-2, 6]$ for which $f(c)$ equals the average value from part (b).
  + The region bounded by the graph of $f$ and the $x$-axis for $2 <= x <= 6$ is revolved about the $x$-axis. Find the volume of the solid generated.],
  fig("p13_frq4", width: 100%, caption: [The graph of $f$ for Question 4.]))
]
