#import "tpl.typ": *

#lesson(8, [Derivatives of $sin x$, $cos x$, $e^x$, and $ln x$], [Goal: learn four new derivatives, see where they come from, and use them with the rules from Lesson 7.])

== The derivative of $sin x$

Look at the graph of $y = sin x$ and estimate its slopes. At $x = 0$ the curve rises with slope about $1$. At $x = display(pi/2)$ it is flat. At $x = pi$ it falls with slope about $-1$. Plotting these slopes gives the graph of $cos x$.

#fig("g09_sin_slopes", width: 66%, caption: [Top: tangent lines on $y = sin x$. Bottom: their slopes land exactly on $y = cos x$.])

The definition confirms it. Use the angle sum formula from the Toolkit:
$ (sin(x + h) - sin x)/h = (sin x cos h + cos x sin h - sin x)/h = sin x dot (cos h - 1)/h + cos x dot (sin h)/h. $
As $h -> 0$, the special limits give $(cos h - 1)/h -> 0$ and $(sin h)/h -> 1$, so the whole expression approaches $sin x dot 0 + cos x dot 1 = cos x$. The same method shows that the derivative of $cos x$ is $-sin x$ (Practice 8, Problem 12).

== The derivatives of $e^x$ and $ln x$

The number $e approx 2.718$ is special: it is the one base for which the graph of $y = e^x$ crosses the $y$-axis with slope exactly $1$. In limit form, $display(lim_(h -> 0) (e^h - 1)/h = 1)$. Then
$ (e^(x + h) - e^x)/h = e^x dot (e^h - 1)/h -> e^x dot 1 = e^x. $
So $e^x$ is its own derivative: *at every point of $y = e^x$, the slope equals the height.*

The graph of $y = ln x$ is the mirror image of $y = e^x$ across the line $y = x$. Mirroring swaps rise and run, so it turns each slope into its reciprocal. At the point $(a, e^a)$ the slope of $e^x$ is $e^a$, so at the mirror point $(e^a, a)$ the slope of $ln x$ is $display(1/e^a)$, that is, $1$ divided by the $x$-coordinate. So the slope of $ln x$ at any $x > 0$ is $display(1/x)$.

#fig("g10_exp_ln", width: 86%, caption: [Left: on $y = e^x$, slope equals height. Right: on $y = ln x$, the slope at $x$ is $display(1/x)$.])

#defbox(title: "Four new derivatives")[
  #grid(columns: (1fr, 1fr), row-gutter: 12pt,
    [$display(d/(d x)) [sin x] = cos x$], [$display(d/(d x)) [cos x] = -sin x$],
    [$display(d/(d x)) [e^x] = e^x$], [$display(d/(d x)) [ln x] = display(1/x)$ #h(6pt) $(x > 0)$],
  )
  The trig derivatives are true only when $x$ is measured in *radians*.
]

#example("8.1", [Combining with the sum rules])[
  Differentiate (a) $f(x) = 3 sin x - 2 cos x$ #h(1em) (b) $y = 5e^x - 4 ln x + x^2$.

  #sol[ (a) $f'(x) = 3 cos x - 2(-sin x) = 3 cos x + 2 sin x$.
  (b) $display((d y)/(d x) = 5e^x - 4/x + 2x)$.]
]

#example("8.2", [Tangent lines])[
  Find the tangent line to (a) $y = sin x$ at $x = display(pi/3)$ #h(1em) (b) $y = ln x$ at $x = e$.

  #sol[ (a) The point is $(display(pi/3), display(sqrt(3)/2))$ and the slope is $cos display(pi/3) = display(1/2)$:
  $ y - sqrt(3)/2 = 1/2 (x - pi/3). $
  (b) The point is $(e, 1)$ and the slope is $display(1/e)$: $display(y - 1 = 1/e (x - e))$, which simplifies to $display(y = x/e)$. This tangent line passes through the origin.]
]

#check("8.1")[
  + Differentiate $f(x) = 4 cos x + x$.
  + Differentiate $y = e^x - 3x^2$.
  + Differentiate $g(x) = 2 ln x + sqrt(x)$.
  + Find $f'(pi)$ for $f(x) = sin x + cos x$.
]

== Limits that are derivatives of these functions

#example("8.3", [Recognize the derivative])[
  (a) $lim_(h -> 0) display((sin(display(pi/2) + h) - 1)/h)$ #h(2em) (b) $lim_(x -> pi) display((cos x + 1)/(x - pi))$

  #sol[ (a) This is $f'(display(pi/2))$ for $f(x) = sin x$, since $sin display(pi/2) = 1$. So the limit is $cos display(pi/2) = 0$.
  (b) This is $display((f(x) - f(pi))/(x - pi))$ for $f(x) = cos x$, since $cos pi = -1$. So the limit is $f'(pi) = -sin pi = 0$.]
]

#check("8.2")[
  Find each limit by recognizing it as a derivative.
  + $lim_(h -> 0) display((cos(display(pi/3) + h) - display(1/2))/h)$
  + $lim_(x -> 1) display((ln x)/(x - 1))$
  + $lim_(h -> 0) display((e^(2 + h) - e^2)/h)$
]

#warnbox[
  - $display(d/(d x)) [cos x] = -sin x$. Do not drop the minus sign.
  - $display(d/(d x)) [e^x] != x e^(x - 1)$. The Power Rule needs the variable in the base; here it is in the exponent.
  - $e^2$, $sin display(pi/4)$, and $ln 5$ are *numbers*, so their derivatives are $0$.
  - Using degree mode. All calculus with trig functions uses radians.
]

#practice(8)[
  Differentiate in Problems 1 to 7.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
  + $y = 6 sin x$
  + $f(x) = x^3 - 2 cos x$
  + $g(t) = 4e^t + t^e$
  + $y = ln x - display(1/x)$
  ],
  [
  #set enum(start: 5)
  + $f(x) = e^(x + 2)$ #h(4pt) (Hint: $e^(x + 2) = e^2 e^x$.)
  + $f(x) = ln(x^3)$ #h(4pt) (Hint: use a log rule.)
  + $f(x) = 5 - sin x + pi^2$
  ])
  #set enum(start: 8)
  + Write the tangent line to $y = 2 cos x$ at $x = display(pi/2)$.
  + Find all $x$ in $[0, 2pi)$ where $y = x + 2 cos x$ has a horizontal tangent line.
  + Find the point on $y = e^x - 2x$ where the tangent line is horizontal.
  + Find each limit by recognizing a derivative. #h(1em) (a) $lim_(h -> 0) display((sin(pi + h))/h)$ #h(1.5em) (b) $lim_(x -> e) display((ln x - 1)/(x - e))$
  + Use the definition and the formula $cos(x + h) = cos x cos h - sin x sin h$ to show that #box[$display(d/(d x)) [cos x] = -sin x$].
]
