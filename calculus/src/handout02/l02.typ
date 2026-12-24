#import "tpl.typ": *

#lesson(2, [The Derivative at a Point], [Goal: learn the definition of the derivative, compute derivatives at a point from the definition, and recognize a limit that is secretly a derivative.])

== The definition

The instantaneous rate of change from Lesson 1 is so important that it gets its own name and symbol.

#defbox(title: "Definition: the derivative at a point")[
  The *derivative of $f$ at $x = a$* is
  $ f'(a) = lim_(h -> 0) (f(a + h) - f(a))/h, $
  provided this limit exists. We read $f'(a)$ as "$f$ prime of $a$". If the limit exists, we say $f$ is *differentiable* at $a$.
]

The number $f'(a)$ has two meanings that are really the same idea:
- *Geometry:* $f'(a)$ is the slope of the tangent line to the graph of $f$ at the point $(a, f(a))$.
- *Rate:* $f'(a)$ is the instantaneous rate of change of $f$ at $x = a$.

#fig("g02_diffquot", width: 60%, caption: [The difference quotient is rise over run for the secant line. As $h -> 0$, the second point slides toward $(a, f(a))$.])

#keybox(title: [Four steps to find $f'(a)$ from the definition])[
  + Write $f(a + h)$ and simplify it.
  + Subtract $f(a)$.
  + Divide by $h$ and cancel the factor $h$.
  + Let $h -> 0$ by substituting $h = 0$.
]

#example("2.1", [A polynomial])[
  Let $f(x) = x^2 - 3x$. Find $f'(2)$.

  #sol[ $f(2) = 4 - 6 = -2$, and
  $ f(2 + h) = (2 + h)^2 - 3(2 + h) = 4 + 4h + h^2 - 6 - 3h = -2 + h + h^2. $
  So
  $ f'(2) = lim_(h -> 0) ((-2 + h + h^2) - (-2))/h = lim_(h -> 0) (h + h^2)/h = lim_(h -> 0) (1 + h) = 1. $]
]

#example("2.2", [A fraction: combine first])[
  Let $f(x) = display(1/x)$. Find $f'(2)$.

  #sol[ $ f'(2) = lim_(h -> 0) (display(1/(2 + h)) - display(1/2))/h = lim_(h -> 0) (2 - (2 + h))/(2h(2 + h)) = lim_(h -> 0) (-h)/(2h(2 + h)) = lim_(h -> 0) (-1)/(2(2 + h)) = -1/4. $]
]

#example("2.3", [A square root: use the conjugate])[
  Let $f(x) = sqrt(x)$. Find $f'(4)$.

  #sol[ $ f'(4) = lim_(h -> 0) (sqrt(4 + h) - 2)/h dot (sqrt(4 + h) + 2)/(sqrt(4 + h) + 2) = lim_(h -> 0) ((4 + h) - 4)/(h(sqrt(4 + h) + 2)) = lim_(h -> 0) 1/(sqrt(4 + h) + 2) = 1/4. $]
]

#check("2.1")[
  Use the definition to find each derivative.
  + $f(x) = 4x - 7$; #h(4pt) find $f'(5)$.
  + $f(x) = 2x^2 + 1$; #h(4pt) find $f'(-1)$.
  + $f(x) = display(1/(x + 1))$; #h(4pt) find $f'(1)$.
  + $f(x) = sqrt(x + 5)$; #h(4pt) find $f'(4)$.
]

== A second form of the definition

Instead of writing the second point as $a + h$, we can call it $x$. Then the run is $x - a$, and $h -> 0$ becomes $x -> a$:

#defbox(title: "Alternate form")[
  $ f'(a) = lim_(x -> a) (f(x) - f(a))/(x - a) $
]

This form is handy when $f(x) - f(a)$ factors easily.

#example("2.4", [Using the alternate form])[
  Let $f(x) = x^3$. Find $f'(2)$.

  #sol[ $ f'(2) = lim_(x -> 2) (x^3 - 8)/(x - 2) = lim_(x -> 2) ((x - 2)(x^2 + 2x + 4))/(x - 2) = lim_(x -> 2) (x^2 + 2x + 4) = 12. $]
]

== Recognizing a derivative in disguise

The AP exam often shows you a limit and asks for its value. If the limit has the shape of a difference quotient, it is a derivative. Name $f$ and $a$, then find $f'(a)$.

#example("2.5", [Reading a limit as a derivative])[
  (a) $lim_(h -> 0) display(((3 + h)^2 - 9)/h)$ #h(2em) (b) $lim_(x -> 1) display((x^4 - 1)/(x - 1))$

  #sol[ (a) This is $display((f(3 + h) - f(3))/h)$ with $f(x) = x^2$ and $a = 3$, since $f(3) = 9$. Expanding gives $display((6h + h^2)/h = 6 + h -> 6)$, so the limit is $f'(3) = 6$.

  (b) This is $display((f(x) - f(1))/(x - 1))$ with $f(x) = x^4$ and $a = 1$. Factor: $x^4 - 1 = (x - 1)(x^3 + x^2 + x + 1)$, so the limit is $1 + 1 + 1 + 1 = 4$. That is $f'(1) = 4$.]
]

#check("2.2")[
  + Use the alternate form to find $f'(3)$ for $f(x) = x^2 + 5$.
  + Use the alternate form to find $f'(3)$ for $f(x) = display(1/x)$.
  + The limit $lim_(h -> 0) display((sqrt(9 + h) - 3)/h)$ is $f'(a)$ for some $f$ and $a$. Name them, then find the value of the limit.
]

#warnbox[
  - Forgetting to subtract $f(a)$. Without it, the top does not go to $0$ and the $h$ never cancels.
  - Canceling $h$ before the top has been simplified. The $h$ must be a factor of the *whole* top.
  - Writing $(a + h)^2 = a^2 + h^2$.
  - Writing "$= 0/0$" as an answer. $0/0$ only means "simplify first".
]

#practice(2)[
  Use the definition (either form) for Problems 1 to 7.
  + $f(x) = 5 - 2x$; #h(4pt) find $f'(3)$.
  + $f(x) = x^2 + 4x$; #h(4pt) find $f'(1)$.
  + $f(x) = 3x^2 - x$; #h(4pt) find $f'(-2)$.
  + $f(x) = x^3$; #h(4pt) find $f'(-1)$.
  + $f(x) = display(2/x)$; #h(4pt) find $f'(1)$.
  + $f(x) = sqrt(2x + 1)$; #h(4pt) find $f'(4)$.
  + $f(x) = display(1/x^2)$; #h(4pt) find $f'(1)$.
  + Each limit is $f'(a)$ for some function $f$ and number $a$. Name $f$ and $a$, then find the limit. \
    (a) $lim_(h -> 0) display(((2 + h)^3 - 8)/h)$ #h(1.5em) (b) $lim_(x -> 5) display((x^2 - 25)/(x - 5))$ #h(1.5em) (c) $lim_(h -> 0) display((display(1/(4 + h)) - display(1/4))/h)$
  + A stone is dropped from a cliff. Its height is $y(t) = 80 - 16t^2$ feet after $t$ seconds. Find $y'(2)$ and explain what it means, with units.
]
