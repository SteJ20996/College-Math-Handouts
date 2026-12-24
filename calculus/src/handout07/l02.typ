#import "tpl.typ": *

#lesson(2, [Verifying Solutions for Differential Equations], [Goal: check whether a function is a solution of a differential equation, tell a general solution from a particular solution, and solve the simplest equations $(d y)/(d x) = f(x)$ with an initial condition.], newpage: false)

== What is a solution?

#defbox(title: "Solution of a differential equation")[
  A *solution* of a differential equation on an interval is a function $y = f(x)$ that makes the equation true for *every* $x$ in that interval. To check a solution, you do not need to know how it was found. You only need derivatives (Handouts 2 and 3).
]

#colorbox("How to check a solution", [
  + Find $y'$ (and $y''$ if the equation has it).
  + Put $y$, $y'$, $y''$ into the left side and into the right side of the equation.
  + Simplify. The two sides must agree for *every* $x$ in the interval, not just at a few values.
], green-c, green-light, breakable: true)

#example("2.1", [Checking a solution])[
  (a) Show that $y = 3e^(2x)$ is a solution of $(d y)/(d x) = 2y$.
  #h(1em) (b) Is $y = x^2$ a solution of $(d y)/(d x) = 2y$?

  #sol[ (a) Left side: $(d y)/(d x) = 3 dot 2e^(2x) = 6e^(2x)$. Right side: $2y = 2 dot 3e^(2x) = 6e^(2x)$. The two sides are equal for every $x$, so $y = 3e^(2x)$ is a solution.
  \
  (b) Left side: $(d y)/(d x) = 2x$. Right side: $2y = 2x^2$. These are equal only when $2x = 2x^2$, that is, at $x = 0$ and $x = 1$. They are not equal for every $x$ (at $x = 2$: $4 != 8$). So $y = x^2$ is *not* a solution.]
]

== General and particular solutions

In Example 2.1 the number $3$ played no special role. For any constant $C$, the function $y = C e^(2x)$ has $(d y)/(d x) = 2C e^(2x) = 2y$. So a differential equation usually has infinitely many solutions, one for each value of $C$. We call such a set of functions a *family* of solutions.

#defbox(title: "General solution, particular solution, initial condition")[
  - The *general solution* is a formula with an arbitrary constant $C$ that gives the solutions of the equation, such as $y = C e^(2x)$ for $(d y)/(d x) = 2y$.
  - A *particular solution* is one member of the family, with a number in place of $C$, such as $y = 5e^(2x)$.
  - An *initial condition* such as $y(0) = 5$ picks out one particular solution: the one whose graph passes through the point $(0, 5)$. A differential equation together with an initial condition is called an *initial value problem*.
]

#example("2.2", [A family and one member])[
  #grid(columns: (1fr, 34%), column-gutter: 14pt, align: horizon, [
    #set par(justify: false)
    (a) Show that $y = C e^(2x)$ is a solution of $(d y)/(d x) = 2y$ for any constant $C$.

    (b) Find the particular solution with $y(0) = 5$.

    #sol[ (a) $(d y)/(d x) = 2C e^(2x)$ and $2y = 2C e^(2x)$. They are equal for every $x$ and every $C$.]
  ], fig("p02_family_exp", width: 100%, caption: [Some members of $y = C e^(2x)$.]))
  (b) Put $x = 0$ and $y = 5$ into the family:
  $ 5 = C e^0 = C. $
  So $C = 5$, and the particular solution is $y = 5e^(2x)$. In the figure it is the red curve: the one member of the family that passes through $(0, 5)$. In Lesson 7 you will find $C$ in this way after solving an equation yourself.
]

#check("2.1")[
  + Show that $y = e^(5x)$ is a solution of $(d y)/(d x) = 5y$.
  + Is $y = x^2 + 1$ a solution of $(d y)/(d x) = 2x$? Is it a solution of $(d y)/(d x) = 2y$?
  + Show that $y = C e^(-3x)$ is a solution of $(d y)/(d x) = -3y$ for any constant $C$. Then find the particular solution with $y(0) = 4$.
  + The general solution of a differential equation is $y = C e^(2x)$. Find $C$ so that $y(ln 2) = 12$.
]

== Implicit solutions and second-order equations

Sometimes a solution is given by an equation in $x$ and $y$ instead of a formula $y = f(x)$. Such an equation is an *implicit solution*. To check it, differentiate implicitly (Handout 3) and solve for $(d y)/(d x)$.

#example("2.3", [Checking an implicit solution])[
  Show that $x^2 + y^2 = 25$ is an implicit solution of $(d y)/(d x) = -x/y$.

  #sol[ Differentiate both sides with respect to $x$. Remember that $y$ is a function of $x$, so the derivative of $y^2$ is $2y (d y)/(d x)$:
  $ 2x + 2y (d y)/(d x) = 0 quad => quad (d y)/(d x) = -(2x)/(2y) = -x/y. $
  This is the differential equation, so the circle $x^2 + y^2 = 25$ gives solutions wherever $y != 0$. (For example, the upper half $y = sqrt(25 - x^2)$ is a solution on $-5 < x < 5$.)]
]

For a second-order equation, find $y'$ and then $y''$, and put both into the equation.

#example("2.4", [Second-order equations])[
  (a) Show that $y = sin 3x$ is a solution of $y'' + 9y = 0$.

  (b) Find all values of $k$ for which $y = e^(k x)$ is a solution of $y'' - y' - 6y = 0$.

  #sol[ (a) $y' = 3 cos 3x$ and $y'' = -9 sin 3x$. So $y'' + 9y = -9 sin 3x + 9 sin 3x = 0$ for all $x$. #sym.checkmark
  \
  (b) $y' = k e^(k x)$ and $y'' = k^2 e^(k x)$. Put them in:
  $ k^2 e^(k x) - k e^(k x) - 6 e^(k x) = e^(k x) (k^2 - k - 6) = 0. $
  Since $e^(k x) > 0$ for every $x$, we need $k^2 - k - 6 = (k - 3)(k + 2) = 0$. So $k = 3$ or $k = -2$: both $y = e^(3x)$ and $y = e^(-2x)$ are solutions.]
]

#check("2.2")[
  + Show that $x^2 - y^2 = 4$ is an implicit solution of $(d y)/(d x) = x/y$.
  + Show that $y^2 = 4x$ is an implicit solution of $(d y)/(d x) = 2/y$.
  + Show that $y = cos 2x$ is a solution of $y'' + 4y = 0$.
  + Find all values of $k$ for which $y = e^(k x)$ is a solution of $y'' + y' - 2y = 0$.
]

== Constant solutions (equilibrium solutions)

A constant function $y = c$ has derivative $0$. So $y = c$ is a solution of $(d y)/(d t) = F(t, y)$ exactly when the right side is $0$ at $y = c$ for *every* $t$. These are the values we found in Lesson 1 where the rate is $0$.

#defbox(title: "Equilibrium solution")[
  A constant solution $y = c$ of a differential equation is called an *equilibrium solution*. To find them, set $y' = 0$: find the numbers $c$ that make the right side $0$ for all values of the independent variable.
]

#example("2.5", [Finding constant solutions])[
  Find all constant solutions of each equation.
  #block(width: 100%, above: 6pt)[#set par(leading: 1.0em)
  #box(width: 50%)[(a) $(d y)/(d t) = y (4 - y)$]#box(width: 50%)[(b) $(d P)/(d t) = 0.5 P - 10$]
  #box(width: 50%)[(c) $(d y)/(d x) = x (y - 3)$]#box(width: 50%)[(d) $(d y)/(d x) = x - y$]]
  #sol[ (a) $y (4 - y) = 0$ when $y = 0$ or $y = 4$. So $y = 0$ and $y = 4$ are equilibrium solutions.
  \
  (b) $0.5 P - 10 = 0$ when $P = 20$. So $P = 20$.
  \
  (c) If $y = 3$, the right side is $x dot 0 = 0$ for every $x$. So $y = 3$ is an equilibrium solution. (The right side is also $0$ when $x = 0$, but that is a value of $x$, not a constant function $y$.)
  \
  (d) $y = c$ would need $x - c = 0$ for every $x$. That is impossible, because $x - c$ changes as $x$ changes. There is no constant solution.]
]

#check("2.3")[
  + Find all constant solutions of $(d y)/(d t) = 3y - 12$.
  + Find all constant solutions of $(d y)/(d t) = y^2 - 9$.
  + Find all constant solutions of $(d y)/(d x) = (y - 1) cos x$.
  + Does $(d y)/(d x) = x + y$ have a constant solution? Explain.
]

== The simplest case: $(d y)/(d x) = f(x)$

When the right side depends on $x$ only, solving the equation means finding an antiderivative, which you did in Handout 6. Any two antiderivatives of $f$ differ by a constant, so
$ (d y)/(d x) = f(x) quad "has general solution" quad y = integral f(x) dif x = F(x) + C, $
where $F$ is any antiderivative of $f$. An initial condition $y(a) = b$ then fixes the value of $C$.

#example("2.6", [General and particular solutions of $(d y)/(d x) = f(x)$])[
  #grid(columns: (1fr, 34%), column-gutter: 14pt, align: horizon, [
    #set par(justify: false)
    (a) Find the general solution of $(d y)/(d x) = 2x$.

    (b) Find the general solution of $(d y)/(d t) = e^(3t) + 1/t$.

    (c) Solve the initial value problem $(d y)/(d x) = 2x$, $y(1) = 3$.

    #sol[ (a) $y = integral 2x dif x = x^2 + C$. Each member of this family is a vertical shift of $y = x^2$. The figure shows several of them.]
  ], fig("p02_family_par", width: 100%, caption: [The family $y = x^2 + C$. Red: $y = x^2 + 2$.]))
  (b) $y = integral (e^(3t) + 1/t) dif t = 1/3 e^(3t) + ln abs(t) + C$. The absolute value is needed because $1/t$ is defined for $t < 0$ as well.
  \
  (c) From (a), the general solution is $y = x^2 + C$. Put in $x = 1$ and $y = 3$:
  $ 3 = 1^2 + C, quad "so" quad C = 2. $
  The particular solution is $y = x^2 + 2$. It is the red curve in the figure: the one parabola of the family that passes through $(1, 3)$.
]

Sometimes $f$ has no antiderivative that we can write with the usual functions, for example $f(x) = sin(x^2)$. The Fundamental Theorem of Calculus (Handout 6) still gives a formula for the solution.

#keybox(title: "The solution as an accumulation function")[
  The solution of $(d y)/(d x) = f(x)$ with $y(a) = b$ is
  $ y(x) = b + integral_a^x f(t) dif t. $
  It works because $y(a) = b + 0 = b$, and by the Fundamental Theorem, Part 1, $y'(x) = f(x)$.
]

#example("2.7", [A value of the solution #calc])[
  Let $y = f(x)$ be the solution of $(d y)/(d x) = sin(x^2)$ with $y(0) = 2$. Find $y(3)$.

  #sol[ By the box, $y(x) = 2 + integral_0^x sin(t^2) dif t$. So
  $ y(3) = 2 + integral_0^3 sin(t^2) dif t approx 2 + 0.774 = 2.774. $
  The integral comes from the calculator. There is no need (and no way) to find an antiderivative of $sin(x^2)$ by hand.]
]

#check("2.4")[
  + Find the general solution of $(d y)/(d x) = 3x^2 + 2x$.
  + Find the general solution of $(d y)/(d t) = e^(-t) + 1/t$.
  + Solve the initial value problem $(d y)/(d x) = 4x - 3$, $y(0) = 7$.
  + Solve the initial value problem $(d y)/(d x) = 6 sqrt(x)$, $y(4) = 10$.
  + #calc Let $y$ be the solution of $(d y)/(d x) = e^(-x^2)$ with $y(0) = 1$. Write $y(x)$ as an accumulation function and find $y(2)$.
]

#warnbox[
  - *Checking at one point only.* A solution must make the equation true for every $x$ in an interval. Equal values at one $x$ prove nothing.
  - *Forgetting the chain rule.* For $y = C e^(-3x)$, $y' = -3C e^(-3x)$, not $C e^(-3x)$. In implicit checks, the derivative of $y^2$ is $2y y'$.
  - *Forgetting $+ C$.* The general solution of $(d y)/(d x) = f(x)$ is a whole family. Without $C$ you have only one member, and you cannot fit an initial condition.
  - *Finding $C$ with the wrong point.* For $y(1) = 3$, put $x = 1$ and $y = 3$, not $x = 3$.
  - *Calling a value of $x$ an equilibrium.* An equilibrium solution is a constant function $y = c$ that makes the right side $0$ for every $x$ (or every $t$).
]

#practice(2)[
  + Show that $y = 2e^(4x)$ is a solution of $(d y)/(d x) = 4y$.
  + Is $y = e^x + x$ a solution of $(d y)/(d x) = y - x + 1$?
  + Is $y = sin x$ a solution of $(d y)/(d x) = y + cos x$?
  + Show that $y = x^3 + C$ is a solution of $(d y)/(d x) = 3x^2$ for any $C$. Then find the particular solution with $y(2) = 5$.
  + Show that $y = C e^(-x/2)$ is a solution of $2y' + y = 0$ for any $C$. Then find the particular solution with $y(0) = -6$.
  + Show that $x y = 4$ is an implicit solution of $(d y)/(d x) = -y/x$.
  + Show that $y^2 - x^3 = 1$ is an implicit solution of $(d y)/(d x) = (3x^2)/(2y)$.
  + Show that $y = x e^x$ is a solution of $y'' - 2y' + y = 0$.
  + Find all values of $k$ for which $y = e^(k x)$ is a solution of (a) $y'' - 4y = 0$ #h(1em) (b) $y'' + 6y' + 9y = 0$.
  + Find all constant solutions of (a) $(d y)/(d t) = y^3 - 4y$ #h(1em) (b) $(d y)/(d x) = (x + 1)(y - 5)$.
  + Find the general solution of (a) $(d y)/(d x) = 4x^3 - 2/x^2$ #h(1em) (b) $(d y)/(d x) = 1/(x - 3)$.
  + Solve the initial value problem $(d y)/(d x) = cos x + e^x$, $y(0) = 4$.
  + *AP style.* #calc Let $y = f(x)$ be the solution of $(d y)/(d x) = sqrt(1 + x^3)$ with $f(1) = 2$. (a) Write $f(x)$ as an expression with an integral. (b) Find $f(3)$.
  + *AP style.* Which function is a solution of $(d y)/(d x) = -2y$ with $y(0) = 3$?
    #choices([$y = 3e^(-2x)$], [$y = -2e^(3x)$], [$y = 3 - 2x$], [$y = e^(-2x) + 2$])
]
