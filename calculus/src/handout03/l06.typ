#import "tpl.typ": *

#lesson(6, [Implicit Differentiation], [Goal: find $display((d y)/(d x))$ when $y$ is not solved for, and use it for tangent lines, horizontal tangents, and vertical tangents.])

== When $y$ is not alone

So far every function was *explicit*: $y = $ (a formula in $x$). Many curves are given by an equation instead, such as the circle
$ x^2 + y^2 = 25. $
This equation defines $y$ *implicitly*. Solving for $y$ gives two functions, $y = sqrt(25 - x^2)$ for the top half and $y = -sqrt(25 - x^2)$ for the bottom half. That is messy, and for many curves it is impossible. Implicit differentiation finds the slope without solving for $y$.

#fig("h06_circle", width: 50%, caption: [The circle $x^2 + y^2 = 25$ with its tangent lines at $(3, 4)$ and $(3, -4)$.])

== The key idea: $y$ is a function of $x$

Treat $y$ as an unknown function of $x$. Then any expression in $y$ is a composite, and the Chain Rule adds a factor of $display((d y)/(d x))$:
$ d/(d x) [y^2] = 2y (d y)/(d x), quad d/(d x) [sin y] = cos y (d y)/(d x), quad d/(d x) [e^y] = e^y (d y)/(d x). $
A term with both $x$ and $y$ needs the Product Rule: $display(d/(d x)) [x y] = 1 dot y + x (d y)/(d x)$.

#keybox(title: "Steps for implicit differentiation")[
  + Differentiate *both sides* of the equation with respect to $x$. Each $y$-term gets a factor $display((d y)/(d x))$.
  + Move all terms with $display((d y)/(d x))$ to one side and all other terms to the other side.
  + Factor out $display((d y)/(d x))$ and divide.
]

#example("6.1", [The circle])[
  For $x^2 + y^2 = 25$, find $display((d y)/(d x))$. Then find the slope at $(3, 4)$ and at $(3, -4)$.

  #sol[ Differentiate both sides: $2x + 2y display((d y)/(d x)) = 0$. So $display((d y)/(d x) = -x/y)$.
  \
  At $(3, 4)$: slope $display(-3/4)$. At $(3, -4)$: slope $display(-3/(-4) = 3/4)$. One formula gives the slope on both halves of the circle; you choose the half by plugging in the point.]
]

#example("6.2", [A product term])[
  For $x^2 + x y + y^2 = 7$, find $display((d y)/(d x))$ and the tangent line at $(1, 2)$.

  #sol[ Differentiate: $display(2x + (y + x (d y)/(d x)) + 2y (d y)/(d x) = 0)$. Collect the $display((d y)/(d x))$ terms:
  $ (x + 2y) (d y)/(d x) = -2x - y, quad "so" quad (d y)/(d x) = -(2x + y)/(x + 2y). $
  At $(1, 2)$ the slope is $display(-4/5)$. The tangent line is $display(y - 2 = -4/5 (x - 1))$.]
]

#example("6.3", [Exponential and trig terms])[
  Find $display((d y)/(d x))$ for (a) $e^y + x y = e$ #h(1em) (b) $sin y = x^2$.

  #sol[ (a) $display(e^y (d y)/(d x) + y + x (d y)/(d x) = 0)$, so $display((d y)/(d x) = -y/(e^y + x))$. At $(0, 1)$ the slope is $display(-1/e)$.
  \
  (b) $display(cos y (d y)/(d x) = 2x)$, so $display((d y)/(d x) = (2x)/(cos y))$.]
]

#check("6.1")[
  + Find $display((d y)/(d x))$ for $x^2 + y^2 = 100$. Then find the slope at $(-6, 8)$.
  + Find $display((d y)/(d x))$ for $y^3 + 2x = x^2$.
  + Find $display((d y)/(d x))$ for $x y = 6$ in two ways: implicitly, and by solving for $y$ first. Show that they agree.
  + Write the tangent line to $x^2 + 3x y + y^2 = 5$ at $(1, 1)$.
]

== Horizontal and vertical tangent lines

Implicit derivatives are usually fractions. Use the top and bottom separately.

#keybox(title: "Where is the tangent line horizontal or vertical?")[
  Write $display((d y)/(d x) = N/D)$.
  - *Horizontal tangent:* $N = 0$ and $D != 0$.
  - *Vertical tangent:* $D = 0$ and $N != 0$.
  Each condition gives a relation between $x$ and $y$. Solve it *together with the original equation* to find the points.
]

#example("6.4", [A tilted ellipse])[
  For $x^2 - x y + y^2 = 3$, find the points where the tangent line is horizontal and where it is vertical.

  #sol[ Differentiate: $display(2x - (y + x (d y)/(d x)) + 2y (d y)/(d x) = 0)$, so $display((d y)/(d x) = (y - 2x)/(2y - x))$.
  \
  *Horizontal:* $y - 2x = 0$, so $y = 2x$. Substitute into the curve: $x^2 - 2x^2 + 4x^2 = 3$, so $x^2 = 1$. The points are $(1, 2)$ and $(-1, -2)$. At both, the bottom $2y - x$ is not $0$.
  \
  *Vertical:* $2y - x = 0$, so $x = 2y$. Substitute: $4y^2 - 2y^2 + y^2 = 3$, so $y^2 = 1$. The points are $(2, 1)$ and $(-2, -1)$. At both, the top $y - 2x$ is not $0$.]
]

#fig("h07_ellipse", width: 52%, caption: [The curve $x^2 - x y + y^2 = 3$. Horizontal tangents at $(1, 2)$ and $(-1, -2)$; vertical tangents at $(2, 1)$ and $(-2, -1)$.])

#check("6.2")[
  + For $x^2 + y^2 = 25$, where is the tangent line horizontal? Where is it vertical?
  + For $y^2 = x^3 - 3x + 2$, find $display((d y)/(d x))$. Then find every point on the curve where the tangent line is horizontal. (Check the bottom of the fraction.)
  + For $x^2 + 4y^2 = 8$, find the points where the slope of the tangent line is $display(-1/2)$.
]

#warnbox[
  - *Forgetting $display((d y)/(d x))$.* $display(d/(d x)) [y^3] = 3y^2 display((d y)/(d x))$, not $3y^2$.
  - *Skipping the Product Rule.* $display(d/(d x)) [x y] = y + x display((d y)/(d x))$, not $display((d y)/(d x))$ alone.
  - *Forgetting a constant.* The derivative of the right side $25$ is $0$.
  - *Using a point that is not on the curve.* Check that the point satisfies the equation before you use it.
]

#practice(6)[
  #block(breakable: false)[Find $display((d y)/(d x))$ in Problems 1 to 6.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
  + $x^2 + y^2 = 16$
  + $y^2 = 4x$
  + $x^3 + y^3 = 9$
  ],
  [
  #set enum(start: 4)
  + $x^2 y = 4$
  + $y + sin y = x$
  + $e^(x y) = x + 1$
  ])]
  #set enum(start: 7)
  + Write the tangent line to $x^2 + y^2 = 13$ at $(2, -3)$.
  + Write the tangent line to $x^3 + y^3 = 6x y$ at $(3, 3)$.
  + Find the slope of $sqrt(x) + sqrt(y) = 5$ at $(4, 9)$.
  + For $x^2 + x y + y^2 = 3$, find all points where the tangent line is horizontal.
  + For the same curve, find all points where the tangent line is vertical.
  + Write the tangent line to $y^2 - x y = 6$ at $(1, 3)$. Where does this line cross the $y$-axis?
]
