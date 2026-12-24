#import "head.typ": *

// ================= SECTION I PART A =================
#part([Section I, Part A: Multiple Choice], about: [15 questions #h(4pt)·#h(4pt) 30 minutes #h(4pt)·#h(4pt) No calculator. Choose the best answer for each question and write its letter on the answer sheet on page 2.])

#mc(1, [What is the value of $integral_1^4 (3 sqrt(x) - display(2/x^2)) dif x$?], [$11$], [$display(25/2)$], [$display(29/2)$], [$display(31/2)$])

#mc(2, [Let $f(x) = 2x^3 + 3x^2 - 36x + 5$. On which open interval is $f$ decreasing?], [$(-infinity, -3)$], [$(-2, 3)$], [$(-3, 2)$], [$(2, infinity)$])

#mc(3, [Let $f(x) = sqrt(x + 3)$. What value of $c$ satisfies the conclusion of the Mean Value Theorem for $f$ on the interval $[-2, 6]$?], [$1$], [$2$], [$3$], [$4$])

#mc(4, [The function $y = 3 e^(-2x) + 1$ is a solution of which of the following differential equations?], [$display((dif y)/(dif x)) = -2y$], [$display((dif y)/(dif x)) = 1 - 2y$], [$display((dif y)/(dif x)) = 2y - 2$], [$display((dif y)/(dif x)) = 2 - 2y$], wide: true)

#mc(5, [Let $F(x) = integral_1^(3x) sqrt(t^2 + 7) dif t$. What is the value of $F'(1)$?], [$4$], [$12$], [$16$], [$48$])

#mc(6, [What is the value of $integral_0^1 6x (x^2 + 1)^2 dif x$?], [$7$], [$8$], [$14$], [$21$])

#mc(7, [The function $f$ is continuous on $[0, 7]$. Selected values of $f$ are shown in the table.
  #vtable(([$x$], [$0$], [$2$], [$3$], [$7$]), ([$f(x)$], [$4$], [$6$], [$5$], [$9$]))
  Using the three subintervals shown in the table, what is the trapezoidal sum approximation of $integral_0^7 f(x) dif x$?], [$34$], [$42$], [$43.5$], [$53$])

#mc(8, [The second derivative of a function $f$ is $f''(x) = x (x - 1)(x + 2)^2 (x - 4)^3$. How many points of inflection does the graph of $f$ have?], [$0$], [$1$], [$2$], [$3$])

#mc(9, [The derivative of a function $f$ is $f'(x) = x (x - 3)^2$. At which values of $x$ does $f$ have a relative minimum?], [$x = 0$ only], [$x = 3$ only], [$x = 0$ and $x = 3$], [none], wide: true)

#mc(10, [Let $y = f(x)$ be the solution of the differential equation $display((dif y)/(dif x)) = 2x y^2$ with initial condition $f(0) = display(1/3)$. What is the value of $f(1)$?], [$display(1/4)$], [$display(1/2)$], [$2$], [$4$])

#mc(11, [What is the area of the region enclosed by the graphs of $y = x^2 - 2x$ and $y = x + 4$?], [$display(13/2)$], [$display(61/6)$], [$display(25/2)$], [$display(125/6)$])

#block(breakable: false, above: 11pt, below: 11pt)[#grid(columns: (22pt, 1fr, 33%), column-gutter: (0pt, 14pt), align: (top, top, horizon),
  text(weight: "bold")[12.],
  [The slope field shown at the right is drawn at the points $(x, y)$ where $x$ and $y$ are integers from $-2$ to $2$. Which of the following differential equations has this slope field?
  #v(4pt)
  #grid(columns: 1, row-gutter: 9pt, [(A) $display((dif y)/(dif x)) = x + y$], [(B) $display((dif y)/(dif x)) = x y$], [(C) $display((dif y)/(dif x)) = x - y$], [(D) $display((dif y)/(dif x)) = y - x$])],
  fig("mc_slopefield", width: 100%, caption: [Slope field for Question 12.]))]

#mc(13, [The region bounded by the graph of $y = 2 sec x$, the $x$-axis, the $y$-axis, and the line $x = display(pi/3)$ is revolved about the $x$-axis. What is the volume of the solid generated?], [$4 pi sqrt(3)$], [$8 pi$], [$8 pi sqrt(3)$], [$16 pi$])

#mc(14, [What is the value of $integral_(-2)^(-1) display(1/(x^2 + 4x + 5)) dif x$?], [$display(1/2)$], [$ln 2$], [$display(pi/4)$], [$display(pi/2)$])

#mc(15, [A particle moves along a line so that its velocity at time $t$ is $v(t) = t^2 - 6t + 5$. What is the total distance traveled by the particle from $t = 0$ to $t = 6$?], [$6$], [$display(46/3)$], [$16$], [$18$])

// ================= SECTION I PART B =================
#part([Section I, Part B: Multiple Choice], about: [8 questions #h(4pt)·#h(4pt) 20 minutes #h(4pt)·#h(4pt) A graphing calculator is required. Use radian mode. If the exact answer is not one of the choices, pick the choice that best approximates it.])

#mc(16, [A population of bacteria grows according to $display((dif P)/(dif t)) = k P$, where $k$ is a constant and $t$ is measured in hours. At time $t = 0$ there are $500$ bacteria, and the population doubles every $6$ hours. How many bacteria are there at $t = 10$ hours?], [$1333.333$], [$1587.401$], [$2000.000$], [$2647.245$])

#mc(17, [People enter a museum at the rate $r(t) = 20 + 8 sin(display(t/3))$ people per hour, where $t$ is measured in hours after the museum opens. Which of the following best approximates the number of people who enter the museum during the first $6$ hours?], [$120.000$], [$120.015$], [$144.000$], [$153.988$])

#mc(18, [What is the average value of $f(x) = ln(1 + x^2)$ on the interval $[0, 3]$?], [$1.135$], [$1.179$], [$2.303$], [$3.406$])

#mc(19, [A particle moves along the $x$-axis with velocity $v(t) = 2 cos(display(t^2/3))$. At time $t = 0$ the particle is at $x = 1$. What is the position of the particle at time $t = 3$?], [$-0.980$], [$2.436$], [$3.436$], [$5.336$])

#mc(20, [The derivative of a function $f$ is $f'(x) = e^(0.5 x) - 3x$. At what value of $x$ in the open interval $(0, 6)$ does $f$ have a relative minimum?], [$0.409$], [$3.584$], [$5.666$], [$f$ has no relative minimum on $(0, 6)$.], wide: true)

#mc(21, [The base of a solid is the region bounded by the graph of $y = display(3/(1 + x^2))$, the $x$-axis, the $y$-axis, and the line $x = 2$. Cross sections of the solid perpendicular to the $x$-axis are equilateral triangles. What is the volume of the solid?], [$2.937$], [$3.391$], [$6.782$], [$21.307$])

#mc(22, [The region enclosed by the graphs of $y = ln(x + 1)$ and $y = display(x/2)$ is revolved about the $x$-axis. What is the volume of the solid generated?], [$0.156$], [$0.322$], [$1.012$], [$1.324$])

#mc(23, [Let $F(x) = integral_1^x sqrt(t^3 + 1) dif t$. For what value of $x > 1$ is $F(x) = 5$?], [$2.499$], [$2.753$], [$3.000$], [$3.753$])

// ================= SECTION II PART A =================
#part([Section II, Part A: Free Response], about: [2 questions #h(4pt)·#h(4pt) 30 minutes #h(4pt)·#h(4pt) A graphing calculator is required. Show all of your work. Write the integral or equation you use before giving a calculator answer, and give decimal answers to three places. Use units where they apply.])

#frqhead(1, 9)
#calc #h(3pt) During a rainstorm, rainwater runs off a roof into a storage tank. For $0 <= t <= 10$ hours, rainwater flows into the tank at the rate
$ R(t) = 35 t e^(-0.4 t) "gallons per hour". $
During the same time, a pump removes water from the tank at the rate $U(t) = 8 + 2 sqrt(t)$ gallons per hour. At time $t = 0$ the tank holds $150$ gallons of water.

#pp("a", [How many gallons of rainwater flow into the tank from $t = 0$ to $t = 10$?])
#pp("b", [Is the amount of water in the tank increasing or decreasing at time $t = 6$? Give a reason for your answer.])
#pagebreak()
#pp("c", [At what time $t$, for $0 <= t <= 10$, does the tank hold the greatest amount of water? Find this greatest amount. Justify your answer.])
#pp("d", [The rain stops at $t = 10$. After that, no more water flows in, and the pump keeps removing water at the rate $U(t)$. Write, but do not solve, an equation involving one or more integrals whose solution is the time $T > 10$ at which the tank holds $150$ gallons again.])

#pagebreak()
#frqhead(2, 9)
#grid(columns: (1fr, 36%), column-gutter: 16pt, align: (top, horizon),
  [#calc #h(3pt) Let $f(x) = 6 - x^2$ and $g(x) = e^(x/2)$. Let $R$ be the region in the first quadrant bounded by the graphs of $f$ and $g$ and the $y$-axis, as shown in the figure.],
  fig("frq2_region", width: 100%, caption: [Region $R$ for Question 2.]))
#pp("a", [Find the area of $R$.])
#pp("b", [Find the volume of the solid generated when $R$ is revolved about the horizontal line $y = -1$.])
#pagebreak()
#pp("c", [Region $R$ is the base of a solid. For this solid, each cross section perpendicular to the $x$-axis is a rectangle whose height is twice the length of its base in $R$. Find the volume of the solid.])
#pp("d", [The vertical line $x = k$ divides $R$ into two regions of equal area. Find the value of $k$.])

// ================= SECTION II PART B =================
#part([Section II, Part B: Free Response], about: [2 questions #h(4pt)·#h(4pt) 30 minutes #h(4pt)·#h(4pt) No calculator. Show all of your work and justify your answers.])

#frqhead(3, 9)
The continuous function $f$ is defined on the closed interval $[-4, 6]$. The graph of $f$, shown below, consists of three line segments and a semicircle centered at the origin. Let $g$ be the function defined by $g(x) = integral_0^x f(t) dif t$.
#fig("frq3_graph", width: 72%, caption: [The graph of $f$ for Question 3.])
#pp("a", [Find $g(-4)$ and $g(4)$.])
#pp("b", [On what open intervals, if any, is the graph of $g$ both decreasing and concave up? Give a reason for your answer.])
#pagebreak()
#pp("c", [Find the absolute maximum value of $g$ on the interval $[-4, 6]$. Justify your answer.])
#pp("d", [Find $g''(1)$. Let $h(x) = x g(x)$. Find $h'(4)$.])

#pagebreak()
#frqhead(4, 9)
Consider the differential equation $display((dif y)/(dif x)) = (1 + x)(3 - y)$. Let $y = f(x)$ be the particular solution of the differential equation with initial condition $f(1) = 1$.
#grid(columns: (1fr, 34%), column-gutter: 16pt, align: (top, horizon),
  [#grid(columns: (24pt, 1fr), [(a)], [On the axes provided, sketch a slope field for the given differential equation at the nine points indicated.])],
  fig("frq4_grid", width: 100%))
#pp("b", [Write an equation for the line tangent to the graph of $f$ at $x = 1$. Use it to approximate $f(1.2)$.])
#pagebreak()
#pp("c", [Find $display((dif^2 y)/(dif x^2))$ in terms of $x$ and $y$. Is the approximation in part (b) an overestimate or an underestimate of $f(1.2)$? Give a reason for your answer.])
#pp("d", [Find $y = f(x)$, the particular solution of the differential equation with initial condition $f(1) = 1$.])

#v(-14pt)
#align(center, text(size: 10pt, fill: gray-c, style: "italic")[End of exam])
