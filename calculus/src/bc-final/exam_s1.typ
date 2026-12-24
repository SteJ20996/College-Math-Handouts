#import "preamble.typ": *

#sectionhead([Section I, Part A: Multiple Choice], [Questions 1–18 #h(1fr) 38 minutes #h(1fr) No calculator allowed])

Choose the best answer for each question.

#set enum(numbering: "1.", spacing: 2.3em)

+ #mc([What is $lim_(x -> -1) display((x^2 - 2x - 3)/(x^2 + 3x + 2))$?], [$4$], [$-4$], [$0$], [The limit does not exist.], wide: true)
+ #mc([Let $f$ be the function defined by
  $ f(x) = cases(e^(x - 2) + k & "for" x < 2, k x - 1 & "for" x >= 2) $
  For what value of the constant $k$ is $f$ continuous for all real numbers?], [$0$], [$1$], [$-2$], [$2$])
+ #mc([What is $lim_(h -> 0) display((tan(display(pi/4) + h) - 1)/h)$?], [$2$], [$1$], [$sqrt(2)$], [$0$])
+ #mc([The point $(2, 3)$ lies on the curve $x^3 + 2x y - y^2 = 11$. What is the value of $display((dif y)/(dif x))$ at the point $(2, 3)$?], [$3$], [$6$], [$9$], [$-9$])
+ #mc([What is $lim_(x -> 0) display((ln(1 + 2x) - 2x)/x^2)$?], [$2$], [$-2$], [$-4$], [$0$])
+ #mc([What is the absolute minimum value of $f(x) = x^3 - 12x + 5$ on the closed interval $-5 <= x <= 3$?], [$-60$], [$-11$], [$-4$], [$21$])
+ #mc([A rectangle has its base on the $x$-axis and its two upper vertices on the parabola $y = 27 - x^2$. What is the greatest possible area of the rectangle?], [$54$], [$3$], [$108$], [$162$])
+ #mc([What is $lim_(n -> oo) sum_(k = 1)^n display(3/n) sqrt(1 + display((3k)/n))$?], [$display(14/9)$], [$display(16/3)$], [$display(28/3)$], [$display(14/3)$])
+ #mc([What is $integral (x + 1) sin(display(x/2)) dif x$?], [$-2(x + 1) cos(display(x/2)) - 4 sin(display(x/2)) + C$], [$-2(x + 1) cos(display(x/2)) + 4 sin(display(x/2)) + C$], [$2(x + 1) cos(display(x/2)) - 4 sin(display(x/2)) + C$], [$-display(1/2) (x + 1) cos(display(x/2)) + display(1/4) sin(display(x/2)) + C$], stack: true)
+ #mc([What is the value of $integral_1^oo display(4/(x^2 + 4x)) dif x$?], [$ln 4$], [$display(1/5)$], [$ln 5$], [The integral diverges.], wide: true)
+ #mc([Let $y = f(x)$ be the solution of the differential equation $display((dif y)/(dif x)) = x e^(-y)$ with the initial condition $f(0) = 0$. What is $f(2)$?], [$ln 3$], [$ln 2$], [$ln 5$], [$3$])
+ #mc([The size of a fish population $P(t)$ satisfies the logistic differential equation $display((dif P)/(dif t)) = 0.02 P (900 - P)$, where $t$ is measured in years and $P(0) = 100$. Which of the following is true?],
  [$lim_(t -> oo) P(t) = 450$, and $P$ grows fastest when $P = 225$.],
  [$lim_(t -> oo) P(t) = 18$, and $P$ grows fastest when $P = 9$.],
  [$lim_(t -> oo) P(t) = 900$, and $P$ grows fastest when $P = 900$.],
  [$lim_(t -> oo) P(t) = 900$, and $P$ grows fastest when $P = 450$.], stack: true)
+ #mc([What is the area of the region enclosed by the graphs of $y = sqrt(x)$ and $y = display(x/3)$?], [$display(27/2)$], [$display(9/2)$], [$18$], [$9$])
+ #mc([A curve is given by the parametric equations $x = t^3 - t$ and $y = t^2 + 2t$. What is the slope of the line tangent to the curve at the point where $t = 1$?], [$display(1/2)$], [$4$], [$2$], [$3$])
+ #mc([A particle moves in the $x y$-plane. Its position at time $t > 0$ is $vt(t^3 - 2t, 4 sqrt(t))$. What is the acceleration vector of the particle at time $t = 1$?], [$vt(6, -1)$], [$vt(1, 2)$], [$vt(6, 1)$], [$vt(-1, 4)$])
+ #mc([Which of the following series converge?
  #v(4pt)
  #grid(columns: (auto, auto, auto), column-gutter: 34pt,
    [I. #h(3pt) $sum_(n = 1)^oo display(1/n^(3\/2))$], [II. #h(3pt) $sum_(n = 1)^oo display(((-1)^n n)/(n + 3))$], [III. #h(3pt) $sum_(n = 1)^oo display(3^n/(n!))$])], [I only], [I and II only], [II and III only], [I and III only])
+ #mc([What is the coefficient of $x^4$ in the Maclaurin series for $f(x) = x^2 cos(3x)$?], [$-9$], [$-display(9/2)$], [$-display(3/2)$], [$display(9/2)$])
+ #mc([What is the interval of convergence of the power series $sum_(n = 1)^oo display((2x - 1)^n/(n dot 5^n))$?], [$-2 < x < 3$], [$-2 < x <= 3$], [$-2 <= x < 3$], [$-2 <= x <= 3$])

#v(6pt)
#align(center, text(size: 10pt, fill: gray-c, style: "italic")[End of Part A. Do not go on to Part B until you are told to.])

#sectionhead([Section I, Part B: Multiple Choice], [Questions 19–26 #h(1fr) 22 minutes #h(1fr) Graphing calculator required])

Choose the best answer for each question. If the exact value is not one of the choices, choose the choice that best approximates the exact value. Use radian mode.

#set enum(numbering: "1.", spacing: 1.0em, start: 19)

+ #mc([Let $f(x) = x^3 - 2x$ and $g(x) = e^(x\/3)$. At what value of $x$ in the interval $0 < x < 2$ are the lines tangent to the graphs of $f$ and $g$ parallel?], [$0.816$], [$1.069$], [$1.740$], [$0.904$])
+ #mc([The point $(1, b)$, where $b$ is a real number, lies on the curve $x^3 + y^3 + y = 4$. What is the value of $display((dif y)/(dif x))$ at this point?], [$-0.554$], [$-0.679$], [$1.213$], [$0.554$])
+ #mc([A particle moves along the $x$-axis. Its velocity at time $t >= 0$ is $v(t) = 3 - t^2 sin(display(t/2))$. At what time $t > 0$ does the particle change direction for the first time?], [$1.732$], [$4.578$], [$1.915$], [$6.123$])
+ #mc([The derivative of a function $f$ is $f'(x) = cos(x^2) - display(x/4)$. On the interval $0 < x < 3$, at how many values of $x$ does $f$ have a relative maximum?], [$1$], [$2$], [$3$], [$0$])
+ #mc([At time $t = 0$, a tank holds $200$ liters of water. For $0 <= t <= 8$ hours, water flows into the tank at the rate $r(t) = 40 + 15 sin(sqrt(t))$ liters per hour, and water drains out of the tank at the constant rate of $45$ liters per hour. To the nearest hundredth of a liter, how much water is in the tank at time $t = 8$?], [$49.97$], [$289.97$], [$609.97$], [$249.97$])
+ #mc([Let $R$ be the region enclosed by the graphs of $y = 2 cos x$ and $y = x^2 - 1$. What is the volume of the solid formed when $R$ is revolved about the horizontal line $y = -2$?], [$78.732$], [$15.965$], [$37.449$], [$46.803$])
+ #mc([A particle moves in the $x y$-plane with velocity vector $vt(1 + cos(t^2), 3e^(-t))$ for $t >= 0$. What is the total distance the particle travels from $t = 0$ to $t = 3$?], [$4.673$], [$6.554$], [$4.924$], [$0.174$])
+ #mc([What is the sum of the series $sum_(n = 1)^oo display(((-1)^(n + 1) (0.6)^n)/n)$?], [$-0.916$], [$0.470$], [$0.375$], [The series diverges.], wide: true)

#v(6pt)
#align(center, text(size: 10pt, fill: gray-c, style: "italic")[End of Section I.])
