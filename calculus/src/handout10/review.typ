#import "tpl.typ": *

#part([Mixed Review: AP-Style Questions], about: [Questions in the style of the AP Calculus BC exam, mixing all twelve lessons. No calculator unless a question carries the calculator label. Choose the best answer for each multiple-choice question.])

== Section I: Multiple Choice

#set enum(numbering: "1.", spacing: 1.3em)
#let mc(q, a, b, c, d, wide: false, stack: false) = block(breakable: false)[#q #v(2pt) #if stack { grid(columns: 1, row-gutter: 6pt, [(A) #a], [(B) #b], [(C) #c], [(D) #d]) } else if wide { choices2(a, b, c, d) } else { choices(a, b, c, d) }]

+ #mc([A curve is given by the parametric equations $x = 2t - 1$ and $y = 4t^2$. Which of the following is an equation of the curve in $x$ and $y$?], [$y = (x + 1)^2$], [$y = (x - 1)^2$], [$y = 4(x + 1)^2$], [$y = display((x + 1)^2/4)$])
+ #mc([A curve is given by $x = t^2 + 1$ and $y = t^3 - 2t$. What is the slope of the line tangent to the curve at the point where $t = 2$?], [$display(2/5)$], [$display(5/2)$], [$4$], [$10$])
+ #mc([Let $bold(r)(t) = vt(e^(2t), sin(3t))$. What is $bold(r)''(0)$?], [$vt(4, 0)$], [$vt(2, 3)$], [$vt(4, -9)$], [$vt(1, 0)$])
+ #mc([Which point in $x y$-coordinates is the same point as the polar point $(-2, display(pi/3))$?], [$(1, sqrt(3))$], [$(-1, sqrt(3))$], [$(-sqrt(3), -1)$], [$(-1, -sqrt(3))$])
+ #mc([The position vector $bold(r)(t)$ of a point has derivative $bold(r)'(t) = vt(6t^2, e^t)$, and $bold(r)(0) = vt(1, 3)$. What is $bold(r)(1)$?], [$vt(2, e - 1)$], [$vt(3, e + 3)$], [$vt(3, e + 2)$], [$vt(13, e + 3)$])
+ #mc([A curve is given by $x = t^2 - 3t$ and $y = 2t^3 - 6t$. At which of the following points does the curve have a horizontal tangent line?], [$(-display(9/4), -display(9/4))$], [$(0, 0)$], [$(1, -4)$], [$(4, 4)$])
+ #mc([Which of the following gives the length of the path $x = e^t$, $y = t^2$ from $t = 0$ to $t = 1$?], [$integral_0^1 sqrt(e^(2t) + t^4) dif t$], [$integral_0^1 sqrt(1 + 4t^2 e^(-2t)) dif t$], [$integral_0^1 sqrt(e^(2t) + 4t^2) dif t$], [$integral_0^1 (e^t + 2t) dif t$], wide: true)
+ #mc([A curve is given by $x = t^2$ and $y = t^3 + t$. What is the value of $display((dif^2 y)/(dif x^2))$ at $t = 1$?], [$display(1/2)$], [$1$], [$2$], [$3$])
+ #mc([What is the area of the region enclosed by one petal of the rose $r = 3 cos(2 theta)$?], [$display((3 pi)/8)$], [$display((9 pi)/8)$], [$display((9 pi)/4)$], [$display((9 pi)/2)$])
+ #mc([What is the slope of the line tangent to the polar curve $r = 2 sin theta$ at the point where $theta = display(pi/3)$?], [$-sqrt(3)$], [$-display(sqrt(3)/3)$], [$1$], [$sqrt(3)$])
+ #mc([A particle moves in the $x y$-plane with velocity vector $bold(v)(t) = vt(t^2 - 2, 2t)$. Which of the following is true at time $t = 1$?], [The speed is decreasing, because $x'(1) < 0$ and $x''(1) > 0$.], [The speed is decreasing, because $x'(1) x''(1) + y'(1) y''(1) < 0$.], [The speed is increasing, because $x'(1) x''(1) + y'(1) y''(1) > 0$.], [The speed is constant, because the particle is at rest at $t = 1$.], stack: true)
+ #mc([#calc #h(3pt) A particle moves in the $x y$-plane. Its velocity has $x$-component $x'(t) = cos(t^2)$, and the particle is at the point $(2, -1)$ at time $t = 0$. What is the $x$-coordinate of the particle at time $t = 2$?], [$-0.654$], [$0.461$], [$1.346$], [$2.461$])
+ #mc([#calc #h(3pt) What is the length of the path $x = t^2$, $y = t^3 - 3t$ from $t = 0$ to $t = 2$?], [$4.472$], [$6.519$], [$7.605$], [$10.000$])
+ #mc([#calc #h(3pt) A particle moves in the $x y$-plane with velocity vector $bold(v)(t) = vt(2t - 2, t^2 - 1)$. What is the total distance traveled by the particle from $t = 0$ to $t = 3$?], [$6.708$], [$8.997$], [$12.333$], [$45.600$])
+ #mc([#calc #h(3pt) What is the area of the region bounded by the polar curve $r = e^(sin theta)$ for $0 <= theta <= pi$ and the $x$-axis?], [$3.104$], [$6.624$], [$7.162$], [$13.248$])
+ #mc([#calc #h(3pt) What is the area of the region inside the polar curve $r = 4 cos theta$ and outside the circle $r = 2$?], [$2.174$], [$3.826$], [$7.653$], [$15.306$])
+ #mc([#calc #h(3pt) Consider the polar curve $r = 1 + 2 cos theta$. As $theta$ increases through $theta = 2.5$, which of the following is true about the point on the curve?], [The point moves toward the pole, because $display((dif r)/(dif theta)) < 0$.], [The point moves toward the pole, because $r < 0$.], [The point moves away from the pole, because $display((dif r)/(dif theta)) > 0$.], [The point moves away from the pole, because $r < 0$ and $display((dif r)/(dif theta)) < 0$.], stack: true)

#v(10pt)
#tipbox(title: "Writing Free-Response Answers")[
  - *Show the set-up* before the number: $display((dif y)/(dif t))$ and $display((dif x)/(dif t))$ before a slope, the integral with its limits before an area, a length, or a distance. Calculator answers: *three decimal places*.
  - *Position:* write $x(b) = x(a) + integral_a^b x'(t) dif t$ (and the same for $y$). Do not forget the starting value.
  - *Speed* is a number, $sqrt((x'(t))^2 + (y'(t))^2)$. The *acceleration* is a vector, $vt(x''(t), y''(t))$. For "speeding up", give the sign of $x' x'' + y' y''$.
  - *Polar area:* $display(1/2) integral r^2 dif theta$. Say where the limits come from (where the curves meet, or where $r = 0$). For $display((dif r)/(dif theta))$, say what it means for the *distance from the pole*, not for the slope.
  - *Justify* with a sentence that names the reason, and give *units* in context.
]

#set enum(spacing: 1.3em)
== Section II: Free Response

#set enum(numbering: "(a)", spacing: 0.85em, start: 1)
#let frq(n, body) = block(width: 100%, above: 12pt, below: 8pt, breakable: true)[#block(sticky: true, below: 8pt, text(weight: "bold", fill: accent, size: 11.5pt)[Question #n]) #body]

#frq(1)[
  #calc #h(3pt) A particle moves in the $x y$-plane so that for $0 <= t <= 3$ the components of its velocity vector are
  $ x'(t) = t^2 - 2t quad "and" quad y'(t) = 2 sin(t^2). $
  At time $t = 0$ the particle is at the point $(1, 4)$. Distance is measured in meters and time in seconds.
  + Find the speed of the particle at time $t = 2$, and find the acceleration vector of the particle at time $t = 2$.
  + Is the speed of the particle increasing or decreasing at time $t = 2$? Give a reason for your answer.
  + Find the position of the particle at time $t = 3$.
  + Find the total distance traveled by the particle from $t = 0$ to $t = 3$.
]

#frq(2)[
  A curve is given by the parametric equations $x = t^2 - 2t$ and $y = t^3 - 3t^2$ for all real numbers $t$.
  + Find $display((dif y)/(dif x))$ in terms of $t$.
  + Write an equation for the line tangent to the curve at the point where $t = 3$.
  + Find the $x y$-coordinates of every point on the curve where the tangent line is horizontal, and of every point where the tangent line is vertical.
  + Find $display((dif^2 y)/(dif x^2))$ in terms of $t$. Is the curve concave up or concave down at the point where $t = 3$? For which values of $t$ is the curve concave up?
]

#frq(3)[
  #grid(columns: (1fr, 38%), column-gutter: 12pt, align: (top, horizon),
  [#calc #h(3pt) The figure shows the cardioid $r = 2 + 2 cos theta$ and the circle $r = 3$. Let $R$ be the shaded region, which lies inside the cardioid and outside the circle.
  + Find the values of $theta$, for $0 <= theta < 2 pi$, where the two curves meet. Give the $x y$-coordinates of the points where they meet.
  + Find the area of $R$.
  + Find $display((dif r)/(dif theta))$ for the cardioid at $theta = display(pi/2)$. What is the distance from the origin to the point on the cardioid at $theta = display(pi/2)$? As $theta$ increases through $display(pi/2)$, is this point moving closer to the origin or farther from the origin? Explain.
  + Find the slope of the line tangent to the cardioid at $theta = display(pi/2)$, and write an equation for this tangent line in $x$ and $y$.],
  fig("p13_frq3", width: 100%, caption: [The region $R$ for Question 3.]))
]

#frq(4)[
  A particle moves in the $x y$-plane. The $x$-component of its velocity, $x'(t)$, is a differentiable function of $t$. Selected values of $x'(t)$ are given in the table. The $y$-component of its velocity is $y'(t) = 6t - 2t^2$. At time $t = 0$ the particle is at the point $(2, 1)$.
  #block(width: 100%, breakable: false)[#vtable(([$t$], [$0$], [$1$], [$2$], [$3$], [$4$]), ([$x'(t)$], [$4$], [$1$], [$-3$], [$-2$], [$1$]))]
  + Find the speed of the particle at time $t = 2$. Use the data in the table to estimate $x''(2)$, and give an estimate of the acceleration vector at time $t = 2$.
  + Based on your answers to part (a), is the speed of the particle increasing or decreasing at time $t = 2$? Explain.
  + Use a trapezoidal sum with the four intervals in the table to approximate $x(4)$. Find the exact value of $y(4)$.
  + Explain why there must be a time $t$ with $1 < t < 2$ when the particle is moving straight up.
]
