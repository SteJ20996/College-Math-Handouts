#import "tpl.typ": *

#part([Toolkit: What You Need Before You Start], about: [The rules from Handouts 1 to 8 that this handout uses again and again. Come back to these pages whenever a step looks unfamiliar.])

== Derivative rules

The new integration method in Lessons 1 and 2 runs the product rule backward, so know it well.

#align(center, table(
  columns: (auto, auto),
  align: (left + horizon, left + horizon),
  inset: (x: 9pt, y: 5pt),
  stroke: 0.5pt + rgb("#9aa7b4"),
  [Product rule: $display(dif/(dif x)) [u v] = u v' + v u'$], [Chain rule: $display(dif/(dif x)) [f(g(x))] = f'(g(x)) g'(x)$],
  [$display(dif/(dif x)) [ln x] = display(1/x)$], [$display(dif/(dif x)) [e^(k x)] = k e^(k x)$],
  [$display(dif/(dif x)) [arctan x] = display(1/(1 + x^2))$], [$display(dif/(dif x)) [arcsin x] = display(1/sqrt(1 - x^2))$],
))

== Antiderivatives from Handout 6

Every indefinite integral ends with $+ C$. For a definite integral the $C$ cancels, so you can leave it out.

#align(center, table(
  columns: (auto, auto),
  align: (left + horizon, left + horizon),
  inset: (x: 9pt, y: 5pt),
  stroke: 0.5pt + rgb("#9aa7b4"),
  [$integral x^n dif x = display(x^(n + 1)/(n + 1)) + C quad (n != -1)$], [$integral display(1/x) dif x = ln abs(x) + C$],
  [$integral e^(k x) dif x = display(1/k) e^(k x) + C quad (k != 0)$], [$integral display(1/(x - a)) dif x = ln abs(x - a) + C$],
  [$integral sin(k x) dif x = -display(1/k) cos(k x) + C$], [$integral cos(k x) dif x = display(1/k) sin(k x) + C$],
  [$integral sec^2 x dif x = tan x + C$], [$integral display(1/(1 + x^2)) dif x = arctan x + C$],
  [$integral display(1/(a^2 + x^2)) dif x = display(1/a) arctan(x/a) + C$], [$integral display(1/sqrt(1 - x^2)) dif x = arcsin x + C$],
))

*$u$-substitution* (Handout 6): choose $u$ = the inside function, find $dif u$, and change the limits to $u$-values:
$ integral_0^1 x e^(x^2) dif x, quad u = x^2, quad dif u = 2x dif x: quad 1/2 integral_0^1 e^u dif u = 1/2 (e - 1). $

*Long division* (Handout 6, Lesson 12): when the top of a fraction has degree at least the degree of the bottom, divide first. For example, $display((x^2 + 1)/(x - 1)) = x + 1 + display(2/(x - 1))$.

== Logarithm and exponent rules

Answers in Lessons 3 to 6 often come out as sums of logarithms. Combine them with these rules ($a, b > 0$):
$ ln a + ln b = ln(a b), quad ln a - ln b = ln(a/b), quad k ln a = ln(a^k), quad ln 1 = 0, quad ln e = 1, quad e^(ln a) = a. $
Use the absolute value inside $ln abs(x - a)$ in an antiderivative, because $x - a$ can be negative.

== Limits at infinity and growth rates

Improper integrals (Lessons 5 and 6) end with a limit. These facts from Handouts 1 and 4 come up most:

- $display(lim_(b -> oo) 1/b^p) = 0$ for $p > 0$, $display(lim_(b -> oo) e^(-b)) = 0$, and $display(lim_(b -> oo) arctan b = pi/2)$.
- $ln b -> oo$ as $b -> oo$, but very slowly. Also $ln a -> -oo$ as $a -> 0^+$.
- *Growth rates:* as $x -> oo$, $e^x$ grows faster than any power $x^n$, and any power $x^p$ ($p > 0$) grows faster than $ln x$. So $display(lim_(b -> oo) b/e^b) = 0$ and $display(lim_(b -> oo) (ln b)/b) = 0$.
- *L'Hôpital's rule* (Handout 4): if a limit has the form $display(0/0)$ or $display(oo/oo)$, then $display(lim f/g = lim f'/g')$. For example, $display(lim_(b -> oo) b/e^b = lim_(b -> oo) 1/e^b) = 0$.

== Differential equations from Handout 7

- A *differential equation* such as $display((dif y)/(dif x)) = x + y$ gives the slope of a solution curve at every point $(x, y)$.
- *Tangent line approximation* (Handout 4): near $x = a$, $y approx y(a) + y'(a) (x - a)$. Euler's method (Lessons 7 and 8) repeats this step again and again.
- *Second derivative from the equation* (Handout 7, Lesson 5): differentiate $display((dif y)/(dif x))$ with respect to $x$, treating $y$ as a function of $x$, then substitute the equation for $display((dif y)/(dif x))$. For $display((dif y)/(dif x)) = x + y$: $display((dif^2 y)/(dif x^2)) = 1 + display((dif y)/(dif x)) = 1 + x + y$.
- *Concavity:* if $display((dif^2 y)/(dif x^2)) > 0$, the curve is concave up and lies *above* its tangent lines; if it is negative, the curve is concave down and lies *below* them.
- *Separation of variables:* put all the $y$'s with $dif y$ and all the $x$'s with $dif x$, integrate both sides, add $+ C$ once, and use the initial condition to find $C$.
- *Exponential growth:* $display((dif y)/(dif t)) = k y$ has the solution $y = y(0) e^(k t)$.

#block(breakable: false)[
== Calculator steps

These steps work on any graphing calculator. Your calculator's menus may use other names.

#colorbox("Using the calculator on this handout", [
  + *Radian mode*, always.
  + *A definite integral:* use the numerical integral command. Enter the integrand, the variable, and the two limits. Example: $integral_0^1 sqrt(1 + 4x^2) dif x approx 1.479$.
  + *A derivative at a point:* use the numerical derivative command, for example to find $f'(x)$ inside an arc length integral.
  + *Solve an equation:* use the equation solver or the intersect feature, for example to find when a population reaches a level.
  + *Store values* at full accuracy and round only the final answer to three decimal places.
  + *Write first:* on the AP exam, write the integral or expression you evaluate on paper, then give the answer.
  + *Improper integrals are not calculator work.* The calculator cannot take a limit to $oo$ for you. Set up the limit and find it by hand.
], green-c, green-light, breakable: false)
]
