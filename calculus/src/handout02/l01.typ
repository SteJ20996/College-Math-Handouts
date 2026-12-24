#import "tpl.typ": *

#lesson(1, [Average and Instantaneous Rate of Change], [Goal: tell the difference between a rate over an interval and a rate at one instant, and find an instantaneous rate with a limit.])

== Average rate of change

The *average rate of change* of a function $f$ on the interval $[a, b]$ is
$ "average rate of change" = (f(b) - f(a))/(b - a) = ("change in output")/("change in input"). $
On a graph, it is the slope of the *secant line* through the points $(a, f(a))$ and $(b, f(b))$. Its units are (output units) per (input unit).

#example("1.1", [A rate from a table])[
  A cup of coffee cools on a desk. Its temperature $H(t)$, in degrees Celsius, is measured $t$ minutes after it is poured.
  #vtable(([$t$ (minutes)], [$0$], [$2$], [$5$], [$9$], [$12$]), ([$H(t)$ ($degree$C)], [$92$], [$85$], [$76$], [$66$], [$61$]))
  Find the average rate of change of $H$ on $[2, 9]$ and explain what it means.

  #sol[ $ (H(9) - H(2))/(9 - 2) = (66 - 85)/7 = -19/7 approx -2.71 #h(4pt) degree"C per minute". $
  Between minute $2$ and minute $9$, the coffee cooled by about $2.71 degree$C per minute on average. The negative sign means the temperature went *down*.]
]

#check("1.1")[
  + Find the average rate of change of $f(x) = x^2 - 3x$ on $[1, 4]$.
  + Find the average rate of change of $g(t) = sqrt(t)$ on $[4, 9]$.
  + A tank holds $V(t)$ liters of water $t$ minutes after a valve opens: $V(0) = 100$, $V(2) = 88$, $V(5) = 70$. Find the average rate of change of $V$ on $[2, 5]$. Include units and say what the number means.
]

== From average to instantaneous

#block(breakable: false)[An average rate hides what happens inside the interval. To find the rate at *one instant* $t = a$, use a very short interval $[a, a + h]$ and let its length $h$ shrink to $0$:
$ "instantaneous rate of change at" a = lim_(h -> 0) (f(a + h) - f(a))/h. $]
The fraction $display((f(a + h) - f(a))/h)$ is called a *difference quotient*. We cannot set $h = 0$ in it (that gives $0/0$), so we simplify first and then take the limit, exactly as in Handout 1.

#fig("g01_secants", width: 64%, caption: [For $f(x) = x^2$, secant lines through $(1, 1)$ have slopes $4$, $3$, and $2.5$. As the second point slides toward $(1, 1)$, the slopes approach $2$, the slope of the tangent line.])

#example("1.2", [An instantaneous rate for $f(x) = x^2$])[
  Find the instantaneous rate of change of $f(x) = x^2$ at $x = 1$.

  #sol[ $ (f(1 + h) - f(1))/h = ((1 + h)^2 - 1)/h = (1 + 2h + h^2 - 1)/h = (2h + h^2)/h = 2 + h. $
  As $h -> 0$, this approaches $2$. The instantaneous rate of change at $x = 1$ is $2$, the slope of the tangent line in the figure above.]
]

#example("1.3", [Velocity at an instant])[
  An object moves along a line. Its position after $t$ seconds is $s(t) = t^2 + 3t$ meters. Find its velocity at $t = 2$.

  #sol[ $s(2) = 10$. The average velocity on $[2, 2 + h]$ is
  $ (s(2 + h) - s(2))/h = ((2 + h)^2 + 3(2 + h) - 10)/h = (4 + 4h + h^2 + 6 + 3h - 10)/h = (7h + h^2)/h = 7 + h. $
  As $h -> 0$ this approaches $7$. The velocity at $t = 2$ is $7$ meters per second.]
]

#check("1.2")[
  + Find the instantaneous rate of change of $f(x) = 3x^2$ at $x = 1$.
  + Find the instantaneous rate of change of $f(x) = x^2 + x$ at $x = -2$.
  + A stone's position is $s(t) = 5t^2$ meters after $t$ seconds. Find its velocity at $t = 3$.
]

#keybox(title: "Two kinds of rate")[
  - *Average* rate on $[a, b]$: one subtraction and one division. Slope of a *secant* line.
  - *Instantaneous* rate at $a$: the limit of average rates as the interval shrinks to $0$. Slope of the *tangent* line.
  Velocity at an instant, the slope of a curve at a point, and the rate of a reaction at a moment are all instantaneous rates.
]

#warnbox[
  - Writing $display((b - a)/(f(b) - f(a)))$. The change in *output* goes on top.
  - Expanding $(a + h)^2$ as $a^2 + h^2$. The middle term $2a h$ is the important one.
  - Forgetting to subtract $f(a)$ before dividing by $h$.
  - Leaving out units, or ignoring the sign. A negative rate means the quantity is decreasing.
]

#practice(1)[
  + Find the average rate of change of $f(x) = 2x^3$ on $[0, 2]$.
  + Find the average rate of change of $g(x) = display(1/x)$ on $[1, 4]$.
  + Find the average rate of change of $y = sin x$ on $[0, display(pi/2)]$.
  + #block(breakable: false)[A town's population $P(t)$, in thousands, is given for $t$ years after 2010.
    #vtable(([$t$ (years)], [$0$], [$5$], [$10$]), ([$P(t)$ (thousands)], [$20$], [$26$], [$35$]))
    (a) Find the average rate of change of $P$ on $[0, 10]$. #h(1em) (b) Find it on $[5, 10]$. #h(1em) (c) Which answer is the better estimate of the rate at $t = 7$? Why?]
  + Use a limit to find the instantaneous rate of change of $f(x) = x^2 - 4x$ at $x = 3$.
  + Use a limit to find the instantaneous rate of change of $f(x) = x^3$ at $x = 1$.
  + A ball is thrown upward. Its height is $s(t) = 64t - 16t^2$ feet after $t$ seconds. \
    (a) Find the average velocity on $[1, 2]$. #h(1em) (b) Find the velocity at $t = 1$. #h(1em) (c) Find the velocity at $t = 3$ and explain what its sign means.
  + The average rate of change of $f(x) = x^2$ on $[-1, 1]$ is $0$. Does this mean $f$ does not change on that interval? Explain.
]
