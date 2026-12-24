#import "tpl.typ": *

#lesson(5, [Estimating Derivatives from Tables and Graphs], [Goal: estimate a derivative when you have only data or a picture, and sketch the graph of $f'$ from the graph of $f$.])

== From a table

When a function is given only by a table, we cannot take a limit. Instead we estimate $f'(a)$ with the slope of a secant line through two nearby data points.

#keybox(title: [Estimating $f'(a)$ from a table])[
  - If $a$ lies between two table values, use the two values that are *closest on each side*:
    $ f'(a) approx (f(x_2) - f(x_1))/(x_2 - x_1). $
  - If $a$ is itself in the table, the best choice is usually the two neighbors on *opposite sides* of $a$.
  - Always give units: (output units) per (input unit).
]

#example("5.1", [The cooling coffee again])[
  Use the coffee table from Example 1.1 to estimate $H'(7)$, and explain its meaning.
  #vtable(([$t$ (minutes)], [$0$], [$2$], [$5$], [$9$], [$12$]), ([$H(t)$ ($degree$C)], [$92$], [$85$], [$76$], [$66$], [$61$]))

  #sol[ The closest times on each side of $7$ are $5$ and $9$:
  $ H'(7) approx (H(9) - H(5))/(9 - 5) = (66 - 76)/4 = -2.5 #h(4pt) degree"C per minute". $
  At $t = 7$ minutes, the temperature is falling at about $2.5 degree$C per minute.]
]

#check("5.1")[
  The amount of water $W(t)$ in a tank, in gallons, is given at time $t$ in minutes.
  #vtable(([$t$ (minutes)], [$0$], [$4$], [$6$], [$10$], [$15$]), ([$W(t)$ (gallons)], [$50$], [$58$], [$63$], [$70$], [$72$]))
  + Estimate $W'(5)$.
  + Estimate $W'(12)$.
  + Explain what your answer to Problem 1 means, with units.
]

== From a graph

On a graph, $f'(a)$ is the slope of the tangent line at $x = a$. If the tangent line is drawn, read two points on it and compute rise over run. If it is not drawn, imagine it: a steep rise means a large positive slope, a flat spot means slope $0$, and a fall means a negative slope.

#example("5.2", [Reading slopes from a graph])[
  The graph of $f$ and its tangent line at $x = 3$ are shown. Find $f'(3)$ and $f'(1)$.

  #fig("g04_estimate", width: 54%)

  #sol[ The tangent line at $x = 3$ passes through $(3, 2)$ and $(5, 4)$, so $display(f'(3) = (4 - 2)/(5 - 3) = 1)$. At $x = 1$ the graph has its lowest point and the tangent line is horizontal, so $f'(1) = 0$.]
]

#tipbox(title: "With a calculator")[
  A graphing calculator can estimate a derivative numerically. It computes a *symmetric difference quotient* with a tiny $h$:
  $ f'(a) approx (f(a + h) - f(a - h))/(2h). $
  For example, for $f(x) = 2^x$ and $h = 0.001$, $display((2^(1.001) - 2^(0.999))/0.002 approx 1.3863)$, so $f'(1) approx 1.386$. On the AP exam, a calculator answer must be correct to three decimal places.
]

== Sketching the graph of $f'$

Every point on the graph of $f'$ records a slope of $f$. You can sketch $f'$ without any formula by reading slopes.

#keybox(title: [Reading $f'$ from $f$])[
  - Where $f$ is *rising*, $f' > 0$ (the graph of $f'$ is above the $x$-axis).
  - Where $f$ is *falling*, $f' < 0$ (the graph of $f'$ is below the $x$-axis).
  - Where $f$ has a *horizontal tangent* (a peak, a valley, or a flat spot), $f' = 0$.
  - The *steeper* $f$ is, the *farther* $f'$ is from the $x$-axis.
]

#example("5.3", [From $f$ to $f'$])[
  The top graph shows $f(x) = x^3 - 3x$. Sketch the graph of $f'$.

  #fig("g05_f_fprime", width: 56%)

  #sol[ The tangent is horizontal at $x = -1$ and $x = 1$, so $f'(-1) = f'(1) = 0$. For $x < -1$ and $x > 1$, $f$ is rising, so $f' > 0$. For $-1 < x < 1$, $f$ is falling, so $f' < 0$, and it falls fastest at $x = 0$ where $f'(0) = -3$. These facts give the bottom graph, a parabola. (In Lesson 7 you will see that $f'(x) = 3x^2 - 3$ exactly.)]
]

#check("5.2")[
  Use the graph in Example 5.2.
  + Is $f'(0)$ positive, negative, or zero? What about $f'(4)$?
  + Put these in order from smallest to largest: $f'(-1)$, $f'(1)$, $f'(3)$, $f'(5)$.
  + In Example 5.3, on which interval is $f'(x) < 0$? How can you see this on the graph of $f$?
]

#warnbox[
  - Reading the *height* of $f$ when the question asks for the *slope*. $f'(a)$ is never "the $y$-value at $a$".
  - Using two table points far from $a$ when closer points exist.
  - Mixing up the graphs: the zeros of $f'$ are where $f$ has horizontal tangents, not where $f$ crosses the $x$-axis.
]

#practice(5)[
  + Use the table to estimate $f'(2)$ and $f'(2.75)$.
    #vtable(([$x$], [$1$], [$1.5$], [$2$], [$2.5$], [$3$]), ([$f(x)$], [$4$], [$5.5$], [$7.5$], [$10$], [$13$]))
  + A runner's distance from the start, $s(t)$ in meters, is recorded every $10$ seconds.
    #vtable(([$t$ (seconds)], [$0$], [$10$], [$20$], [$30$], [$40$]), ([$s(t)$ (meters)], [$0$], [$48$], [$95$], [$150$], [$200$]))
    (a) Estimate the runner's velocity at $t = 25$. #h(1em) (b) Estimate it at $t = 30$. Include units.
  + #block(breakable: false)[The graph of $f$ is made of line segments.
    #fig("g12_graphE", width: 50%)
    Find (a) $f'(-2)$, #h(4pt) (b) $f'(0)$, #h(4pt) (c) $f'(2)$, #h(4pt) (d) $f'(3.5)$. #h(4pt) (e) At which values of $x$ in $(-3, 4)$ does $f'(x)$ not exist?]
  + Match each graph of a function (A, B, C) with the graph of its derivative (I, II, III).
    #fig("g06_match", width: 84%)
  + #calc #h(3pt) Use a symmetric difference quotient with $h = 0.001$ to estimate $f'(0)$ for $f(x) = 3^x$. Give three decimal places.
  + Suppose $f(2) = 5$ and $f'(2) = -3$. Describe the graph of $f$ near $x = 2$, and estimate $f(2.1)$.
  + Describe the graph of $f'$ in each case: (a) the graph of $f$ is a line with slope $3$; #h(4pt) (b) $f(x) = |x|$.
]
