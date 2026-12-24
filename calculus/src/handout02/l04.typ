#import "tpl.typ": *

#lesson(4, [The Derivative as a Function], [Goal: find a formula for $f'(x)$ that works at every $x$, and learn the different ways to write a derivative.])

== One formula for every point

In Lessons 2 and 3 we found the derivative at one number at a time. That is slow. If we keep the input as a letter $x$, the same limit gives the slope at *every* point at once.

#defbox(title: "Definition: the derivative function")[
  $ f'(x) = lim_(h -> 0) (f(x + h) - f(x))/h $
  The domain of $f'$ is every $x$ where this limit exists. Finding $f'$ is called *differentiating* $f$.
]

#example("4.1", [The derivative of $x^2$])[
  Find $f'(x)$ for $f(x) = x^2$. Then find $f'(-1)$, $f'(0)$, and $f'(3)$.

  #sol[ $ f'(x) = lim_(h -> 0) ((x + h)^2 - x^2)/h = lim_(h -> 0) (2x h + h^2)/h = lim_(h -> 0) (2x + h) = 2x. $
  So $f'(-1) = -2$, $f'(0) = 0$, and $f'(3) = 6$. One formula gives every slope.]
]

#example("4.2", [The derivative of $x^3$])[
  Find $f'(x)$ for $f(x) = x^3$.

  #sol[ Using the expansion of $(x + h)^3$ from the Toolkit,
  $ f'(x) = lim_(h -> 0) (3x^2 h + 3x h^2 + h^3)/h = lim_(h -> 0) (3x^2 + 3x h + h^2) = 3x^2. $]
]

#example("4.3", [The derivative of $display(1/x)$])[
  Find $f'(x)$ for $f(x) = display(1/x)$.

  #sol[ $ f'(x) = lim_(h -> 0) (display(1/(x + h)) - display(1/x))/h = lim_(h -> 0) (x - (x + h))/(h x(x + h)) = lim_(h -> 0) (-1)/(x(x + h)) = -1/x^2. $]
]

#example("4.4", [The derivative of $sqrt(x)$])[
  Find $f'(x)$ for $f(x) = sqrt(x)$, and state the domain of $f'$.

  #sol[ $ f'(x) = lim_(h -> 0) (sqrt(x + h) - sqrt(x))/h dot (sqrt(x + h) + sqrt(x))/(sqrt(x + h) + sqrt(x)) = lim_(h -> 0) 1/(sqrt(x + h) + sqrt(x)) = 1/(2 sqrt(x)). $
  The domain of $f$ is $x >= 0$, but $f'(x)$ is defined only for $x > 0$. At $x = 0$ the graph of $sqrt(x)$ has a vertical tangent (Lesson 6).]
]

#check("4.1")[
  Use the definition to find $f'(x)$.
  + $f(x) = 5x^2$
  + $f(x) = x^2 - 4x + 1$
  + $f(x) = display(3/x)$
]

== Notation

Different books and different problems use different symbols for the same derivative. You must be able to read all of them.

#align(center, table(
  columns: (auto, auto),
  align: (left + horizon, left + horizon),
  inset: (x: 9pt, y: 7pt),
  stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if y == 0 { accent-light } else { none },
  [*If $y = f(x)$, the derivative can be written*], [*Read as*],
  [$f'(x)$], ["$f$ prime of $x$"],
  [$y'$], ["$y$ prime"],
  [$display((d y)/(d x))$], ["$d y$ by $d x$" or "the derivative of $y$ with respect to $x$"],
  [$display(d/(d x)) [f(x)]$], ["the derivative of $f(x)$ with respect to $x$"],
))

The notation $display((d y)/(d x))$ comes from the slope $display((Delta y)/(Delta x))$ of a secant line: as $Delta x -> 0$, the secant slope becomes the tangent slope. To show a derivative at one number we write
$ f'(3) quad "or" quad lr((d y)/(d x) |)_(x = 3). $
The letters can change. If position is $s(t)$, its derivative is $s'(t)$ or $display((d s)/(d t))$.

#check("4.2")[
  + If $y = x^3$, write $display((d y)/(d x))$ and find $lr((d y)/(d x) |)_(x = -2)$. (Use Example 4.2.)
  + Write this statement in words: $display(d/(d x)) [sqrt(x)] = display(1/(2 sqrt(x)))$.
  + For $f(x) = x^2$, $f'(x) = 2x$. Find the slope of the tangent line at $x = -3$, and the point where the slope is $5$.
]

#warnbox[
  - Mixing up $f'(x)$ (a function) with $f'(a)$ (one number). To get the slope at a point, substitute after you differentiate, not before.
  - Writing $f'(3)$ as the derivative of the number $f(3)$. The derivative of a number is $0$; $f'(3)$ means "find $f'(x)$, then put in $3$".
  - Forgetting that $f'$ can have a smaller domain than $f$, as with $sqrt(x)$ at $x = 0$.
]

#practice(4)[
  Use the definition to find $f'(x)$ in Problems 1 to 6.
  + $f(x) = 7x - 3$
  + $f(x) = x^2 + 6x$
  + $f(x) = 4 - x^2$
  + $f(x) = 2x^3$
  + $f(x) = display(1/(x - 2))$
  + $f(x) = sqrt(x + 3)$
  + For $f(x) = x^3$, $f'(x) = 3x^2$. Find every $x$ where $f'(x) = 12$. Then explain why no tangent line to $y = x^3$ has a negative slope.
  + For $f(x) = display(1/x)$, $f'(x) = display(-1/x^2)$. Explain why every tangent line to this graph has a negative slope, and find the points where the slope is $-4$.
]
