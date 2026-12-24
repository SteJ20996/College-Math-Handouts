#import "preamble.typ": *

#sectionhead([Section II, Part A: Free Response], [Question 1 #h(1fr) 15 minutes #h(1fr) Graphing calculator required])

Show all of your work. Your work is graded on the correctness of your methods as well as your answers. Write any expression that you evaluate on the calculator, and give decimal answers correct to three decimal places. Use radian mode.

#v(6pt)
#frq(1, 9)[
  #grid(columns: (1fr, auto), column-gutter: 14pt, align: (left + top, center + top),
  [The figure shows the polar curves $r = 2 + sin(2theta)$ and $r = 2$ for $0 <= theta <= 2pi$. The two curves meet at $theta = 0$, $display(pi/2)$, $pi$, and $display((3pi)/2)$.

  Let $R$ be the shaded region in the first quadrant that is inside the graph of $r = 2 + sin(2theta)$ and outside the graph of $r = 2$.],
  fig("q1_polar", width: 2.75in))
]
#qpart("a")[Find the area of $R$.]
#v(1fr)
#qpart("b")[Find the value of $display((dif r)/(dif theta))$ at $theta = 0.4$. As $theta$ increases through $0.4$, is the point on the curve $r = 2 + sin(2theta)$ moving toward the origin or away from the origin? Give a reason for your answer.]
#v(1fr)
#pagebreak()
#text(size: 9.5pt, fill: gray-c)[Question 1, continued]
#v(4pt)
#qpart("c")[Find the slope of the line tangent to the curve $r = 2 + sin(2theta)$ at the point where $theta = display(pi/6)$.]
#v(1fr)
#qpart("d")[For $0 < theta < display(pi/2)$, there is one point on the curve $r = 2 + sin(2theta)$ where the line tangent to the curve is horizontal. Find the value of $theta$ at this point, and find the $y$-coordinate of the point.]
#v(1fr)
#align(center, text(size: 10pt, fill: gray-c, style: "italic")[End of Part A. Do not go on to Part B until you are told to.])

#sectionhead([Section II, Part B: Free Response], [Questions 2–4 #h(1fr) 45 minutes #h(1fr) No calculator allowed])

Show all of your work. Your work is graded on the correctness of your methods as well as your answers. Answers without supporting work may not earn credit.

#v(6pt)
#frq(2, 9)[
  The function $f$ is defined on the closed interval $-4 <= x <= 5$. Its graph, shown below, consists of two line segments and a semicircle. Let $g(x) = integral_0^x f(t) dif t$.
  #fig("q2_graph", width: 4.3in)
]
#qpart("a")[Find the average value of $f$ on the closed interval $-4 <= x <= 5$.]
#v(1fr)
#qpart("b")[On the open interval $-4 < x < 5$, find the $x$-coordinate of each point where $g$ has a relative minimum or a relative maximum. Classify each point, and justify your answer.]
#v(1.2fr)
#pagebreak()
#text(size: 9.5pt, fill: gray-c)[Question 2, continued]
#v(4pt)
#qpart("c")[Find $lim_(x -> 0) display((g(x) - x)/x^2)$.]
#v(1fr)
#qpart("d")[Let $k(x) = g(x^2 - 1)$. Find $k'(2)$.]
#v(1fr)

#pagebreak()
#frq(3, 9)[
  Let $y = f(x)$ be the particular solution of the differential equation
  $ (dif y)/(dif x) = (3 - x)/y $
  with the initial condition $f(0) = 2$. The solution satisfies $f(x) > 0$ on an open interval that contains $0 <= x <= 3$.
]
#qpart("a")[Use Euler's method, starting at $x = 0$ with two steps of equal size, to approximate $f(1)$. Show the work that leads to your answer.]
#v(1fr)
#qpart("b")[Find $display((dif^2 y)/(dif x^2))$ in terms of $x$ and $y$. Write the second-degree Taylor polynomial for $f$ about $x = 0$, and use it to approximate $f(1)$.]
#v(1.3fr)
#pagebreak()
#text(size: 9.5pt, fill: gray-c)[Question 3, continued]
#v(4pt)
#qpart("c")[Use separation of variables to find $y = f(x)$, the particular solution of the differential equation with the initial condition $f(0) = 2$.]
#v(1.5fr)
#qpart("d")[Find the $x$-coordinate of the point where $f$ has a relative maximum. Justify your answer.]
#v(1fr)

#pagebreak()
#frq(4, 9)[
  The function $f$ is defined by the power series
  $ f(x) = sum_(n = 1)^oo ((-1)^(n + 1) x^n)/(n dot 2^n) = x/2 - x^2/8 + x^3/24 - dots.c + ((-1)^(n + 1) x^n)/(n dot 2^n) + dots.c $
  for all real numbers $x$ for which the series converges.
]
#qpart("a")[Find the interval of convergence of the power series for $f$. Justify your answer.]
#v(1.4fr)
#qpart("b")[Write the first three nonzero terms and the general term of the power series for $f'(x)$. Use this series to find the value of $f'(1)$.]
#v(1fr)
#pagebreak()
#text(size: 9.5pt, fill: gray-c)[Question 4, continued]
#v(4pt)
#qpart("c")[Use the first two nonzero terms of the power series for $f$ to approximate $f(1)$. Show that this approximation differs from $f(1)$ by less than $display(1/20)$. Is the approximation greater than or less than $f(1)$? Give a reason for your answer.]
#v(1.4fr)
#qpart("d")[Find the value of $f^((5)) (0)$.]
#v(1fr)
#align(center, text(size: 10pt, weight: "bold", fill: gray-c)[End of Exam])
