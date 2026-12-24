#import "tpl.typ": *

#lesson(1, [Why Limits? Average and Instantaneous Change], [Goal: see the question that calculus was invented to answer, and why that question leads to limits.])

== The question

Drop a ball from a tall building. Physics tells us that after $t$ seconds the ball has fallen
$ s(t) = 16 t^2 "feet". $
*How fast is the ball moving at exactly $t = 1$ second?*

A speedometer reading is a speed at one instant. But speed is usually computed as distance divided by time, and at one instant no time passes. This puzzle is the starting point of calculus.

== Average rate of change

Over a time interval we *can* compute speed. The *average rate of change* of a function $f$ on the interval $[a, b]$ is
$ "average rate of change" = (f(b) - f(a))/(b - a). $
On a graph, this is the *slope of the secant line*: the straight line through the two points $(a, f(a))$ and $(b, f(b))$.

#example("1.1", [Average speed of the ball])[
  Find the average speed of the ball from $t = 1$ to $t = 2$.

  #sol[ $s(1) = 16$ and $s(2) = 16 dot 4 = 64$. So the average speed is
  $ (s(2) - s(1))/(2 - 1) = (64 - 16)/1 = 48 "feet per second". $]
]

#check("1.1")[
  + Find the average rate of change of $f(x) = 5x - 2$ on $[1, 3]$.
  + Find the average rate of change of $f(x) = x^2 + 1$ on $[0, 3]$.
  + For the falling ball $s(t) = 16t^2$, find the average speed from $t = 0$ to $t = 2$. Include units.
  + A plant is $4$ cm tall on day $2$ and $10$ cm tall on day $5$. Find its average rate of growth.
]

== Shrinking the interval

The average speed on $[1, 2]$ is only a rough answer, because the ball speeds up during that second. To get closer to the speed *at* $t = 1$, we use shorter and shorter intervals $[1, 1 + h]$, where $h$ is a small positive number:
$ (s(1 + h) - s(1))/h = (16(1 + h)^2 - 16)/h = (16 + 32 h + 16 h^2 - 16)/h = (32 h + 16 h^2)/h = 32 + 16 h. $

#vtable(
  ([length of interval, $h$], [$1$], [$0.5$], [$0.2$], [$0.1$], [$0.01$], [$0.001$]),
  ([average speed, $32 + 16h$], [$48$], [$40$], [$35.2$], [$33.6$], [$32.16$], [$32.016$]),
)

As $h$ gets closer to $0$, the average speed gets closer and closer to $32$. We say the speed at the instant $t = 1$ is *32 feet per second*. On the graph, the secant lines turn into the *tangent line*: the line that just touches the curve at $(1, 16)$.

#fig("f01_secants", width: 68%, caption: [Secant lines from $(1, 16)$ get closer to the tangent line as the second point slides toward $t = 1$.])

#keybox[
  We could not simply put $h = 0$ into $(s(1 + h) - s(1))/h$, because that gives $0/0$, which has no meaning. Instead we asked: *what number do the values approach as $h$ gets close to $0$?* That number is called a *limit*. Limits let calculus talk about "instantaneous" change.
]

#example("1.2", [Slopes of secant lines on a parabola])[
  Let $f(x) = x^2$. Find the slope of the secant line through $(2, 4)$ and $(x, x^2)$ for $x$ near $2$, and guess the slope of the tangent line at $x = 2$.

  #sol[ The secant slope is
  $ (x^2 - 4)/(x - 2) = ((x - 2)(x + 2))/(x - 2) = x + 2 quad (x != 2). $
  #vtable(
    ([$x$], [$1.9$], [$1.99$], [$1.999$], [$2.001$], [$2.01$], [$2.1$]),
    ([secant slope], [$3.9$], [$3.99$], [$3.999$], [$4.001$], [$4.01$], [$4.1$]),
  )
  From both sides the slopes approach $4$, so the tangent line at $x = 2$ has slope $4$.]
]

#check("1.2")[
  + For $s(t) = 16t^2$, show that the average speed on $[3, 3 + h]$ simplifies to $96 + 16h$. What is the speed at the instant $t = 3$?
  + For $f(x) = x^2$, simplify the secant slope $display((x^2 - 1)/(x - 1))$ for $x != 1$. Then give the slope of the tangent line at $x = 1$.
  + For $f(x) = x^3$, the secant slope through $(1, 1)$ and $(x, x^3)$ is $display((x^3 - 1)/(x - 1))$. Use $x^3 - 1 = (x - 1)(x^2 + x + 1)$ to complete the table, then guess the slope of the tangent line at $x = 1$.
    #vtable(([$x$], [$0.9$], [$0.99$], [$1.01$], [$1.1$]), ([secant slope], [], [], [], []))
]

#warnbox[
  - Writing the average rate of change as $(b - a)/(f(b) - f(a))$. The change in *output* goes on top.
  - Forgetting units. A rate of change has units of (output units) per (input unit), such as feet per second.
  - Thinking "$h = 0$" is allowed. The whole point is that $h$ gets close to $0$ but is never equal to $0$.
]

#practice(1)[
  + Find the average rate of change of $f(x) = 3x + 1$ on $[0, 4]$.
  + Find the average rate of change of $g(x) = x^2$ on $[-1, 2]$.
  + Find the average rate of change of $h(t) = t^3$ on $[1, 2]$.
  + A car's distance from home, $s(t)$, in miles, is shown in the table ($t$ in hours).
    #vtable(([$t$], [$0$], [$1$], [$2$], [$3$]), ([$s(t)$], [$0$], [$45$], [$110$], [$150$]))
    (a) Find the average speed for the first 2 hours. #h(1em) (b) Find the average speed from $t = 1$ to $t = 3$.
  + For $f(x) = x^2$, simplify the secant slope $display(((3 + h)^2 - 9)/h)$ for $h != 0$. What number does it approach as $h$ gets close to $0$?
  + For the falling ball $s(t) = 16t^2$, find the average speed on $[2, 2 + h]$ for $h = 0.1$, $0.01$, and $0.001$. Then estimate the speed at the instant $t = 2$.
  + Explain in one or two sentences why we cannot find the speed at $t = 1$ by substituting $h = 0$ into $display((s(1 + h) - s(1))/h)$.
]
