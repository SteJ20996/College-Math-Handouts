#import "tpl.typ": *

#part([Toolkit: What You Need Before You Start], about: [The derivative and integral rules from Handouts 2, 3, and 6, and the algebra with exponentials and logarithms used in this handout. Come back to this page whenever a step looks unfamiliar.])

== Derivative rules from Handouts 2 and 3

A differential equation is a statement about a derivative, so the rules below are used to check solutions and to find second derivatives.

#align(center, table(
  columns: (auto, auto, auto, auto),
  align: (left + horizon, left + horizon, left + horizon, left + horizon),
  inset: (x: 9pt, y: 4.5pt),
  stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if y == 0 { accent-light } else { none },
  [*Function*], [*Derivative*], [*Function*], [*Derivative*],
  [$x^n$], [$n x^(n - 1)$], [$sin x$], [$cos x$],
  [$e^x$], [$e^x$], [$cos x$], [$-sin x$],
  [$e^(k x)$], [$k e^(k x)$], [$tan x$], [$sec^2 x$],
  [$ln x$], [$display(1/x)$], [$arctan x$], [$display(1/(1 + x^2))$],
  [$f(x) g(x)$], [$f' g + f g'$], [$display(f(x)/g(x))$], [$display((f' g - f g')/g^2)$],
))

*Chain rule:* $display(d/(d x)) f(g(x)) = f'(g(x)) dot g'(x)$. For example, $display(d/(d x)) e^(x^2) = 2x e^(x^2)$ and $display(d/(d x)) sqrt(x^2 + 9) = display(x/sqrt(x^2 + 9))$.

*Implicit differentiation:* when $y$ is a function of $x$, each time you differentiate an expression in $y$, multiply by $display((d y)/(d x))$:
$ d/(d x) y^2 = 2y (d y)/(d x), quad d/(d x) e^y = e^y (d y)/(d x), quad d/(d x) (x y) = y + x (d y)/(d x). $

== Basic antiderivatives from Handout 6

Every indefinite integral ends with $+ C$, because the derivative of any constant is $0$.

#align(center, table(
  columns: (auto, auto),
  align: (left + horizon, left + horizon),
  inset: (x: 9pt, y: 5pt),
  stroke: 0.5pt + rgb("#9aa7b4"),
  [$integral y^n dif y = display(y^(n + 1)/(n + 1)) + C quad (n != -1)$], [$integral display(1/y) dif y = ln abs(y) + C$],
  [$integral e^(k t) dif t = display(1/k) e^(k t) + C quad (k != 0)$], [$integral e^y dif y = e^y + C$],
  [$integral cos x dif x = sin x + C$], [$integral sin x dif x = -cos x + C$],
  [$integral sec^2 y dif y = tan y + C$], [$integral display(1/(1 + y^2)) dif y = arctan y + C$],
))

The letter does not matter: $integral display(1/y) dif y = ln abs(y) + C$ is the same rule as $integral display(1/x) dif x = ln abs(x) + C$. The absolute value is needed because $y$ may be negative.

== $u$-substitution reminder

If the integrand has an inside function $u$ and, up to a constant factor, its derivative, rewrite everything in $u$. Two patterns come up again and again in this handout:
$ integral 1/(y - 2) dif y = ln abs(y - 2) + C, quad integral 1/(M - y) dif y = -ln abs(M - y) + C. $
In the second one, $u = M - y$ gives $dif u = -dif y$. That is where the minus sign comes from. Another example: $integral x e^(x^2) dif x = display(1/2) e^(x^2) + C$ (let $u = x^2$).

== Exponentials and logarithms

These rules let you solve for $y$ after you integrate.

$e^0 = 1$, $ln 1 = 0$, $ln e = 1$, $e^(ln a) = a$ (for $a > 0$), $ln(e^b) = b$.
\
$e^(a + b) = e^a e^b$, $e^(a - b) = display(e^a/e^b)$, $(e^a)^b = e^(a b)$, $ln(a b) = ln a + ln b$, $ln display(a/b) = ln a - ln b$, $ln a^k = k ln a$.

#keybox(title: [Solving $ln abs(y) = G(x) + C$ for $y$])[
  + Raise $e$ to both sides: $abs(y) = e^(G(x) + C) = e^C e^(G(x))$.
  + Remove the absolute value: $y = plus.minus e^C e^(G(x))$.
  + Call the constant $A = plus.minus e^C$, so $y = A e^(G(x))$. The value $A = 0$ gives the constant solution $y = 0$.
  Example: $ln abs(y) = 3t + C$ gives $y = A e^(3t)$.
]

To solve $e^(-k t) = display(1/4)$ for $t$, take $ln$ of both sides: $-k t = ln display(1/4) = -ln 4$, so $t = display((ln 4)/k)$.

== What "proportional" means

"$y$ is proportional to $x$" means $y = k x$ for some constant $k$, called the *constant of proportionality*. "$y$ is inversely proportional to $x$" means $y = display(k/x)$. So "the rate of change of $P$ is proportional to $P$" means $display((d P)/(d t)) = k P$.

== Units of a rate

The units of $display((d y)/(d t))$ are (units of $y$) per (unit of $t$). If $T$ is in degrees Fahrenheit and $t$ is in minutes, then $display((d T)/(d t))$ is in #box[degrees Fahrenheit per minute].
