#import "tpl.typ": *

#part([Mixed Review: AP-Style Questions], about: [Questions in the style of the AP Calculus AB exam, mixing all ten lessons. No calculator unless a question carries the calculator label. Choose the best answer for each multiple-choice question.])

== Section I: Multiple Choice

#set enum(numbering: "1.", spacing: 1.3em)
#let mc(q, a, b, c, d, wide: false, stack: false) = block(breakable: false)[#q #v(2pt) #if stack { grid(columns: 1, row-gutter: 6pt, [(A) #a], [(B) #b], [(C) #c], [(D) #d]) } else if wide { choices2(a, b, c, d) } else { choices(a, b, c, d) }]

+ #mc([The volume of a balloon is $V(t)$ cubic centimeters at time $t$ seconds. Which statement best explains $V'(4) = 12$?], [At $t = 4$ seconds, the volume of the balloon is $12$ cubic centimeters.], [At $t = 4$ seconds, the volume is increasing at a rate of $12$ cubic centimeters per second.], [During the first $4$ seconds, the volume increased by $12$ cubic centimeters.], [At $t = 4$ seconds, the radius of the balloon is increasing at $12$ centimeters per second.], stack: true)
+ #mc([A particle moves along a line with position $s(t) = t^3 - 6t^2 + 9t$. What is its velocity at $t = 2$?], [$-3$], [$2$], [$-6$], [$3$])
+ #mc([A particle moves along the $x$-axis with position $x(t) = t^2 - 8t + 3$ for $t >= 0$. For which times is it moving to the left?], [$t > 4$], [$0 <= t < 4$], [$t > 8$], [$0 <= t < 8$], wide: true)
+ #mc([The velocity of a particle is $v(t) = t^2 - 4t + 3$. At $t = 2.5$, the particle is], [speeding up, because $a(2.5) > 0$], [slowing down, because $v(2.5) < 0$ and $a(2.5) > 0$], [speeding up, because $v(2.5) < 0$ and $a(2.5) < 0$], [at rest, because $v(2.5) = 0$], stack: true)

#block(breakable: false)[Questions 5 and 6 refer to the table, which gives the amount of water $W(t)$, in gallons, in a tank at selected times $t$, in hours. $W$ is differentiable.
#align(center, table(
  columns: 5, align: center + horizon, inset: (x: 12pt, y: 6pt), stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if x == 0 { accent-light } else { none },
  [$t$ (hours)], [$0$], [$2$], [$5$], [$9$],
  [$W(t)$ (gallons)], [$100$], [$112$], [$130$], [$142$],
))]

#set enum(start: 5)
+ #mc([Using the data in the table, the best estimate of $W'(3.5)$ is], [$6$ gallons per hour], [$9$ gallons per hour], [$display(14/3)$ gallons per hour], [$3$ gallons per hour], wide: true)
+ #mc([By the reasoning of Lesson 2, there must be a time $c$ with $5 < c < 9$ at which $W'(c)$ equals], [$display(12/9)$], [$12$], [$3$], [$display(142/9)$])
+ #mc([$display(lim_(x -> 0) (e^(3x) - 1)/x =)$], [$0$], [$1$], [$3$], [nonexistent])
+ #mc([$display(lim_(x -> 0) (x - sin x)/x^3 =)$], [$0$], [$display(1/6)$], [$display(1/3)$], [$1$])
+ #mc([The radius of a sphere is increasing at $2$ cm per second. How fast is the volume increasing when the radius is $5$ cm?], [$100 pi$ #box[cm#super[3]/s]], [$200 pi$ #box[cm#super[3]/s]], [$50 pi$ #box[cm#super[3]/s]], [$40 pi$ #box[cm#super[3]/s]], wide: true)
+ #mc([A $10$-foot ladder leans against a wall. The bottom slides away from the wall at $3$ feet per second. How fast is the top moving when the bottom is $6$ feet from the wall?], [$-4$ #box[ft/s]], [$-3$ #box[ft/s]], [$display(-9/4)$ #box[ft/s]], [$display(-4/3)$ #box[ft/s]])
+ #mc([The tangent line to $y = sqrt(x)$ at $x = 9$ is used to estimate $sqrt(9.6)$. The estimate is], [$3.1$, an overestimate], [$3.1$, an underestimate], [$3.2$, an overestimate], [$3.2$, an underestimate], wide: true)
+ #mc([The cost of making $x$ items is $C(x) = 0.01x^2 + 5x + 200$ dollars. Using marginal cost, the approximate cost of making the $101$st item is], [$\$7$], [$\$1200$], [$\$7.01$], [$\$12$])
+ #mc([A particle moves with position $s(t) = sin t$ for $0 <= t <= 2 pi$. At which times does it change direction?], [$t = 0$ and $t = pi$], [$t = pi$ only], [$display(t = pi/2)$ only], [$display(t = pi/2)$ and $display(t = (3pi)/2)$], wide: true)
+ #mc([Water flows into a tank at $R(t) = 20 + 4t$ gallons per minute and drains out at $D(t) = t^2$ gallons per minute. At $t = 6$ minutes, the amount of water in the tank is], [increasing at $80$ gallons per minute], [decreasing at $8$ gallons per minute], [increasing at $44$ gallons per minute], [increasing at $8$ gallons per minute], stack: true)
+ #mc([The functions $f$ and $g$ are differentiable, $f(1) = g(1) = 0$, $f'(1) = 4$, and $g'(1) = -2$. What is $display(lim_(x -> 1) f(x)/g(x))$?], [$2$], [$display(-1/2)$], [$0$], [$-2$])
+ #mc([#calc #h(3pt) Water is poured at $5$ cubic feet per minute into a tank shaped like an upside-down cone. At every depth $h$, the radius of the water surface is $display(h/2)$. How fast is the depth rising when the depth is $4$ feet?], [$0.099$ #box[ft/min]], [$1.592$ #box[ft/min]], [$0.199$ #box[ft/min]], [$0.398$ #box[ft/min]])
+ #mc([A ball is thrown upward so that its height is $h(t) = -16t^2 + 64t + 80$ feet after $t$ seconds. What is its greatest height?], [$80$ feet], [$128$ feet], [$144$ feet], [$160$ feet])

#v(10pt)
== Section II: Free Response

#set enum(numbering: "(a)", spacing: 1.1em, start: 1)
#let frq(n, body) = block(width: 100%, above: 14pt, below: 10pt, breakable: false)[#text(weight: "bold", fill: accent, size: 11.5pt)[Question #n] #v(4pt) #body]

#frq(1)[
  A particle moves along the $x$-axis. Its position at time $t$ seconds is $x(t) = t^3 - 6t^2 + 9t + 1$ meters, for $0 <= t <= 5$.
  + Find the velocity $v(t)$ and the acceleration $a(t)$.
  + At what times is the particle at rest? On what interval is it moving to the left?
  + Is the particle speeding up or slowing down at $t = 2.5$? Give a reason.
  + Find the total distance the particle travels from $t = 0$ to $t = 5$.
]

#frq(2)[
  The amount of water in a tank is $W(t)$ gallons at time $t$ hours. $W$ is twice differentiable. Selected values are shown.
  #align(center, table(
    columns: 6, align: center + horizon, inset: (x: 12pt, y: 6pt), stroke: 0.5pt + rgb("#9aa7b4"),
    fill: (x, y) => if x == 0 { accent-light } else { none },
    [$t$ (hours)], [$0$], [$3$], [$5$], [$8$], [$12$],
    [$W(t)$ (gallons)], [$150$], [$168$], [$175$], [$171$], [$160$],
  ))
  + Use the data to estimate $W'(4)$. Show the computation and explain the meaning of your answer in context, with units.
  + Must there be a time $t$ with $5 < t < 8$ at which $W'(t) = display(-4/3)$? Explain.
  + It is known that $W'(8) = -3$. Use the tangent line at $t = 8$ to estimate $W(9)$.
  + For $8 < t < 12$, $W''(t) > 0$. Is your estimate in part (c) too large or too small? Explain.
]

#frq(3)[
  A tank is shaped like an upside-down cone with height $12$ feet and top radius $6$ feet. Water drains out at $2$ cubic feet per minute. Let $h$ be the depth of the water and $r$ the radius of the water surface.
  + Explain why $display(r = h/2)$, and show that the volume of water is $display(V = (pi h^3)/12)$.
  + How fast is the depth changing when the depth is $4$ feet?
  + How fast is the radius $r$ changing at that moment?
  + How fast is the area of the water surface changing at that moment?
]

#frq(4)[
  The function $f$ is twice differentiable, and $f''$ is continuous. Also $f(2) = 0$, $f'(2) = 5$, $f''(2) = -6$, and $f''(x) < 0$ for all $x$.
  + Write the tangent line to $f$ at $x = 2$, and use it to estimate $f(2.2)$. Is the estimate too large or too small? Explain.
  + Find $display(lim_(x -> 2) f(x)/(x^2 - 4))$.
  + Find $display(lim_(x -> 2) (f(x) - 5(x - 2))/(x - 2)^2)$.
  + Let $h(x) = ln(1 + f(x))$. Use the tangent line to $h$ at $x = 2$ to estimate $h(2.1)$.
]

#v(6pt)
#tipbox(title: "Writing Free-Response Answers")[
  - Show the setup before the number, for example $display(W'(4) approx (W(5) - W(3))/(5 - 3))$.
  - Every answer in context needs units, and an interpretation needs the time, the quantity, the direction, and the rate.
  - For speeding up or slowing down, give the signs of both $v$ and $a$.
  - Before you use L'Hôpital's Rule, write that the top and bottom both go to $0$ (or both to $plus.minus oo$).
  - On the AP exam, a calculator answer should be correct to three decimal places.
]
