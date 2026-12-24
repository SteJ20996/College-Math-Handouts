#import "tpl.typ": *

#lesson(3, [Tangent Lines and Local Linearity], [Goal: write the equation of a tangent line, use it to estimate values, and find where a tangent line is horizontal.])

== The equation of a tangent line

The tangent line to $y = f(x)$ at $x = a$ passes through the point $(a, f(a))$ and has slope $f'(a)$. Point-slope form gives its equation right away.

#keybox(title: [Tangent line at $x = a$])[
  $ y - f(a) = f'(a)(x - a) $
  You need two numbers: the *point* $f(a)$ and the *slope* $f'(a)$.
]

#example("3.1", [Tangent line to a parabola])[
  Find the tangent line to $f(x) = x^2$ at $x = 1$.

  #sol[ The point is $(1, f(1)) = (1, 1)$. From Example 1.2, the slope is $f'(1) = 2$. So
  $ y - 1 = 2(x - 1), quad "or" quad y = 2x - 1. $]
]

== Local linearity

Zoom in on the graph of $f(x) = x^2$ near $(1, 1)$. The more you zoom in, the more the curve looks like a straight line, and that line is the tangent line $y = 2x - 1$.

#fig("g03_zoom", width: 92%, caption: [Zooming in on $y = x^2$ (solid) and its tangent line $y = 2x - 1$ (dashed) at $(1, 1)$. In the last window you cannot tell them apart.])

This property is called *local linearity*. It means that near $x = a$, the tangent line is a good approximation of the function:
$ f(x) approx f(a) + f'(a)(x - a) quad "for" x "close to" a. $

#example("3.2", [Estimating a square root])[
  Find the tangent line to $f(x) = sqrt(x)$ at $x = 4$, and use it to estimate $sqrt(4.2)$.

  #sol[ The point is $(4, 2)$. From Example 2.3, $f'(4) = display(1/4)$. The tangent line is
  $ y - 2 = 1/4 (x - 4), quad "or" quad y = 1/4 x + 1. $
  At $x = 4.2$: $display(y = 1/4 (4.2) + 1 = 2.05)$. So $sqrt(4.2) approx 2.05$. (A calculator gives $2.04939$, very close.)]
]

#fig("g13_tangent_sqrt", width: 52%, caption: [The tangent line to $y = sqrt(x)$ at $(4, 2)$. Near $x = 4$ the line and the curve are almost the same.])

#check("3.1")[
  + Example 2.1 found $f'(2) = 1$ for $f(x) = x^2 - 3x$. Write the tangent line at $x = 2$.
  + Example 2.2 found $f'(2) = display(-1/4)$ for $f(x) = display(1/x)$. Write the tangent line at $x = 2$.
  + Suppose $f(5) = 3$ and $f'(5) = -2$. Write the tangent line at $x = 5$, then use it to estimate $f(5.1)$.
]

== Horizontal tangents and normal lines

The tangent line is *horizontal* exactly where $f'(a) = 0$. To find such points, we need $f'(a)$ for a general number $a$.

#example("3.3", [Where is the tangent horizontal?])[
  Let $f(x) = x^2 - 6x + 1$. Find $f'(a)$ for any number $a$, then find the point where the tangent line is horizontal.

  #sol[ $ f(a + h) - f(a) = (a + h)^2 - 6(a + h) + 1 - (a^2 - 6a + 1) = 2a h + h^2 - 6h. $
  Divide by $h$: $2a + h - 6$. Let $h -> 0$: $f'(a) = 2a - 6$. The tangent is horizontal when $2a - 6 = 0$, so $a = 3$. The point is $(3, f(3)) = (3, -8)$, the bottom of the parabola.]
]

The *normal line* at a point is the line perpendicular to the tangent line there. If $f'(a) != 0$, its slope is $display(-1/(f'(a)))$.

#example("3.4", [A normal line])[
  Find the normal line to $f(x) = x^2$ at $(1, 1)$.

  #sol[ The tangent slope is $2$, so the normal slope is $display(-1/2)$. The normal line is
  $ y - 1 = -1/2 (x - 1), quad "or" quad y = -1/2 x + 3/2. $]
]

#check("3.2")[
  + Let $f(x) = x^2 + 4x$. Use the definition to show that $f'(a) = 2a + 4$. Then find the point where the tangent line is horizontal.
  + Write the normal line to $f(x) = x^2 - 3x$ at $x = 2$. (Use $f'(2) = 1$.)
  + Given $f(x) = sqrt(x)$ and $f'(9) = display(1/6)$, use the tangent line at $x = 9$ to estimate $sqrt(9.6)$.
]

#warnbox[
  - Using $f'(a)$ as the $y$-coordinate of the point. The point is $(a, f(a))$; the slope is $f'(a)$.
  - Putting a formula with $x$ in it, such as $2x - 6$, in place of the slope. The slope of one line is one number: substitute $x = a$ first.
  - Using the tangent slope for a normal line. The normal slope is the *negative reciprocal*.
  - Trusting a tangent-line estimate far from $x = a$. It is only good close to $a$.
]

#practice(3)[
  + Example 2.4 found $f'(2) = 12$ for $f(x) = x^3$. Write the tangent line at $x = 2$.
  + Suppose $f(1) = 4$ and $f'(1) = 3$. Write the tangent line at $x = 1$ and use it to estimate $f(1.2)$.
  + Practice 2, Problem 3 found $f'(-2) = -13$ for $f(x) = 3x^2 - x$. Write the tangent line at $x = -2$.
  + For $f(x) = display(2/x)$, $f'(1) = -2$. Write the tangent line at $x = 1$ and find where it crosses the $x$-axis.
  + Let $f(x) = x^2 - 2x$. \
    (a) Use the definition to find $f'(a)$. #h(1em) (b) Find the point where the tangent line is horizontal. #h(1em) (c) Write the tangent line at $x = 3$.
  + Write the normal line to $f(x) = sqrt(x)$ at $x = 4$. (Use $f'(4) = display(1/4)$.)
  + For $f(x) = x^2$, $f'(a) = 2a$. Find the point on the graph where the tangent line is parallel to the line $y = 6x - 1$.
  + For $f(x) = display(1/x)$, $f'(1) = -1$. Use the tangent line at $x = 1$ to estimate $display(1/1.05)$. Is your estimate too large or too small? (Hint: compare with a calculator, or sketch the curve and the line.)
]
