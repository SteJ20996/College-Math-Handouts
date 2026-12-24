#import "tpl.typ": *

#lesson(7, [Second Derivatives by Implicit Differentiation], [Goal: find $display((d^2 y)/(d x^2))$ for a curve given by an equation, as a formula and as a number at a point.])

== Differentiate the first derivative

The *second derivative* $display((d^2 y)/(d x^2))$ is the derivative of $display((d y)/(d x))$. (Lesson 11 covers higher derivatives in general.) For a curve given by an equation, $display((d y)/(d x))$ usually contains both $x$ and $y$. Differentiate it again with respect to $x$, remembering that $y$ is still a function of $x$.

#keybox(title: "Steps for the second derivative")[
  + Find $display((d y)/(d x))$ implicitly.
  + Differentiate that result with respect to $x$ (often with the Quotient Rule). Each $y$ gives a factor $y'$.
  + Replace every $y'$ by your formula from Step 1.
  + Simplify. Often the original equation turns the top into a constant.
]

#example("7.1", [The circle again])[
  For $x^2 + y^2 = 25$, find $display((d^2 y)/(d x^2))$ in terms of $y$.

  #sol[ From Example 6.1, $display(y' = -x/y)$. Quotient Rule:
  $ y'' = -(1 dot y - x dot y')/y^2 = -(y - x display((-x/y)))/y^2 = -(y + display(x^2/y))/y^2. $
  Multiply the top and bottom by $y$: $display(y'' = -(y^2 + x^2)/y^3)$. On the circle, $x^2 + y^2 = 25$, so
  $ (d^2 y)/(d x^2) = -25/y^3. $]
]

#example("7.2", [A hyperbola])[
  For $x^2 - y^2 = 1$, find $display((d^2 y)/(d x^2))$.

  #sol[ $2x - 2y y' = 0$, so $display(y' = x/y)$. Then
  $ y'' = (y - x y')/y^2 = (y - x display((x/y)))/y^2 = (y^2 - x^2)/y^3 = -1/y^3, $
  because $y^2 - x^2 = -(x^2 - y^2) = -1$.]
]

#check("7.1")[
  + For $x^2 + y^2 = 4$, find $display((d^2 y)/(d x^2))$ in terms of $y$.
  + For $y^2 = 2x$, find $display((d y)/(d x))$ and $display((d^2 y)/(d x^2))$ in terms of $y$.
  + For $x y = 1$, find $display((d^2 y)/(d x^2))$ implicitly. Check by using $display(y = 1/x)$.
]

== A number at one point: plug in early

If you only need $y''$ at one point, you do not need a general formula. Find $y'$ at the point, differentiate the equation a second time, and plug in numbers right away.

#example("7.3", [Numbers instead of formulas])[
  The point $(2, 1)$ lies on $x^3 + y^3 = 9$. Find $y'$ and $y''$ at this point.

  #sol[ Differentiate and divide by $3$: $x^2 + y^2 y' = 0$. At $(2, 1)$: $4 + y' = 0$, so $y' = -4$.
  \
  Differentiate $x^2 + y^2 y' = 0$ again (Product Rule on $y^2 y'$):
  $ 2x + 2y (y')^2 + y^2 y'' = 0. $
  At $(2, 1)$ with $y' = -4$: $4 + 2(16) + y'' = 0$, so $y'' = -36$.]
]

#check("7.2")[
  + The point $(1, 2)$ lies on $x^2 + y^2 = 5$. Find $y'$ and $y''$ there.
  + The point $(1, 2)$ lies on $x y^2 = 4$. Find $y'$ and $y''$ there. Then check your answers with $display(y = 2/sqrt(x))$.
]

#warnbox[
  - *Leaving $y'$ in the answer.* After Step 2, replace $y'$ with its formula.
  - *Treating $y$ as a constant in Step 2.* $display(d/(d x)) [x/y]$ needs the Quotient Rule with $y'$ in it.
  - *Missing the simplification.* Look for the original equation inside your answer, such as $x^2 + y^2 = 25$.
]

#practice(7)[
  #block(breakable: false)[Find $display((d^2 y)/(d x^2))$ in terms of $x$ and $y$ in Problems 1 to 4. Simplify with the original equation when you can.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
  + $x^2 + y^2 = 9$
  + $y^2 = x$
  ],
  [
  #set enum(start: 3)
  + $4x^2 + y^2 = 4$
  + $y^2 - x^2 = 4$
  ])]
  #set enum(start: 5)
  + The point $(1, 1)$ lies on $x^3 + y^3 = 2$. Find $y'$ and $y''$ there.
  + The point $(3, 4)$ lies on $x^2 + y^2 = 25$. Find $y''$ there. Is the circle bending up or down at that point?
  + The point $(1, 2)$ lies on $x y + y^2 = 6$. Find $y'$ and $y''$ there.
  + For $x + sin y = 1$, show that $display(y' = -1/(cos y))$, then find $y''$ in terms of $y$.
]
