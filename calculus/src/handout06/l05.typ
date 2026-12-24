#import "tpl.typ": *

#lesson(5, [The Fundamental Theorem of Calculus and Accumulation Functions], [Goal: find values of an accumulation function from a graph, and find its derivative with the Fundamental Theorem of Calculus, Part 1.], newpage: false)

== Accumulation functions

So far the limits of an integral were fixed numbers, and the integral was one number. Now let the upper limit move. Then the integral changes as the upper limit changes, so it is a function.

#defbox(title: "Accumulation function")[
  Let $f$ be continuous and let $a$ be a fixed number. The function
  $ g(x) = integral_a^x f(t) dif t $
  is called an *accumulation function*. Its input $x$ is the upper limit. Its output is the signed area between the graph of $f$ and the $t$-axis from $t = a$ to $t = x$. In particular, $g(a) = integral_a^a f(t) dif t = 0$, since there is no width.
]

#example("5.1", [Two simple accumulation functions])[
  Find a formula for (a) $g(x) = integral_0^x 2 dif t$ #h(1em) (b) $A(x) = integral_0^x t dif t$, for $x >= 0$. Then compare $g'$ with $2$ and $A'$ with $t$.

  #sol[ (a) The region from $0$ to $x$ under $y = 2$ is a rectangle with width $x$ and height $2$: $g(x) = 2x$.
  \
  (b) The region under $y = t$ from $0$ to $x$ is a triangle with base $x$ and height $x$: $A(x) = display(1/2) x dot x = display(x^2/2)$.
  \
  Now $g'(x) = 2$ and $A'(x) = x$. In both cases *the derivative of the accumulation function is the integrand, evaluated at $x$*. This is not luck, as we will see next.]
]

#grid(columns: (1fr, 41%), column-gutter: 16pt, align: horizon, [
#example("5.2", [Values from a graph])[
  #set par(justify: false)
  The graph of $f$ on $[0, 6]$ is made of line segments, as shown. Let $g(x) = integral_0^x f(t) dif t$. Make a table of $g(x)$ for $x = 0, 1, 2, 3, 4, 5, 6$.

  #sol[ Add the signed areas from $0$ to $x$. The pieces are: a $2$ by $2$ rectangle on $[0, 2]$ (area $4$), a triangle on $[2, 3]$ (area $1$), a triangle below the axis on $[3, 5]$ (area $2$), and a rectangle below the axis on $[5, 6]$ (area $2$). So $g(2) = 4$, $g(3) = 5$, $g(5) = 5 - 2 = 3$, $g(6) = 3 - 2 = 1$.]
]
], fig("n05_acc", width: 100%, caption: [The graph of $y = f(t)$ for Examples 5.2 and 5.4. The numbers are the areas of the pieces.]))

#block(breakable: false)[For the other points: $g(1) = 1 dot 2 = 2$, and $g(4) = 5 - display(1/2) dot 1 dot 1 = 4.5$, since on $[3, 4]$ the triangle below the axis has base $1$ and height $1$.
#vtable(([$x$], [$0$], [$1$], [$2$], [$3$], [$4$], [$5$], [$6$]), ([$g(x)$], [$0$], [$2$], [$4$], [$5$], [$4.5$], [$3$], [$1$]))
$g$ goes up while $f > 0$ (until $x = 3$) and goes down while $f < 0$. Its largest value is $g(3) = 5$.]

#tipbox(title: [Why the letter $t$?])[
  The letter $x$ is already used as the upper limit, so the variable inside needs another name. We use $t$. It is a *dummy variable*: it only labels the horizontal axis, and the answer does not depend on it. $integral_0^x f(t) dif t$, $integral_0^x f(u) dif u$, and $integral_0^x f(s) dif s$ are the same function of $x$. Writing $integral_0^x f(x) dif x$ would mix up the two jobs, so avoid it.
]

#check("5.1")[
  + Let $g(x) = integral_1^x 3 dif t$. Find $g(1)$, $g(4)$, and a formula for $g(x)$ when $x >= 1$.
  + Let $h(x) = integral_0^x t/2 dif t$. Find $h(4)$ and $h(6)$.
  + For $g$ in Example 5.2, find $g(2.5)$ and $g(5.5)$.
  + Use the graph in Example 5.2, but start at $2$: $k(x) = integral_2^x f(t) dif t$. Find $k(2)$, $k(3)$, and $k(6)$.
]

== The Fundamental Theorem of Calculus, Part 1

#grid(columns: (1fr, 33%), column-gutter: 16pt, align: horizon, [
Why is $g' = f$? Let $g(x) = integral_a^x f(t) dif t$ and move from $x$ to $x + h$, with $h$ small. The area grows by a thin strip. The strip has width $h$ and height close to $f(x)$, so
$ g(x + h) - g(x) approx f(x) dot h quad => quad (g(x + h) - g(x))/h approx f(x). $
As $h -> 0$ the strip gets thinner and the error goes to $0$. The left side becomes $g'(x)$.
], fig("n05_strip", width: 100%, caption: [The extra area from $x$ to $x + h$ is a thin strip.]))

#defbox(title: "The Fundamental Theorem of Calculus, Part 1")[
  If $f$ is continuous on an interval that contains $a$, then $g(x) = integral_a^x f(t) dif t$ is differentiable there, and
  $ g'(x) = d/(d x) integral_a^x f(t) dif t = f(x). $
  In words: the rate at which the area grows is the height of the graph at the moving edge.
]

This theorem links derivatives (rates) and integrals (accumulation). The lower limit $a$ does not matter for the derivative.

#example("5.3", [Using Part 1 with formulas])[
  Find: (a) $display(d/(d x)) integral_1^x (t^3 + 1) dif t$ #h(1em) (b) $display(d/(d x)) integral_0^x cos(t^2) dif t$ #h(1em) (c) $g'(2)$ if $g(x) = integral_5^x sqrt(1 + t^4) dif t$.

  #sol[ In each case replace $t$ by $x$ in the integrand.
  \
  (a) $x^3 + 1$. #h(2em) (b) $cos(x^2)$. We could never find (b) with geometry, but the derivative is easy.
  \
  (c) $g'(x) = sqrt(1 + x^4)$, so $g'(2) = sqrt(1 + 16) = sqrt(17)$.]
]

#example("5.4", [Derivatives from a graph])[
  Use $g(x) = integral_0^x f(t) dif t$ from Example 5.2. Find $g'(1)$, $g'(3)$, and $g'(4)$. Then write the tangent line to the graph of $g$ at $x = 4$.

  #sol[ By Part 1, $g'(x) = f(x)$, so read heights from the graph: $g'(1) = f(1) = 2$, $g'(3) = f(3) = 0$, $g'(4) = f(4) = -1$.
  \
  From the table, $g(4) = 4.5$. The tangent line through $(4, 4.5)$ with slope $-1$ is $y = 4.5 - (x - 4)$.]
]

#check("5.2")[
  + Find $display(d/(d x)) integral_2^x (t^2 - 5t) dif t$.
  + Find $display(d/(d x)) integral_0^x e^(-t^2) dif t$.
  + Let $g(x) = integral_pi^x (sin t)/t dif t$. Find $g'(display(pi/2))$.
  + For $g$ in Example 5.2, find $g'(2)$ and $g'(5)$, and write the tangent line to the graph of $g$ at $x = 2$.
]

== Part 1 with the chain rule

If the upper limit is a function $u(x)$, think of the integral as a composite: $G(u) = integral_a^u f(t) dif t$ with $u = u(x)$. By Part 1, $G'(u) = f(u)$. The chain rule (Handout 3) then multiplies by $u'(x)$.

#keybox(title: "Part 1 with a function as the upper limit")[
  If $f$ is continuous and $u$ is differentiable, then
  $ d/(d x) integral_a^(u(x)) f(t) dif t = f(u(x)) dot u'(x). $
  Put the upper limit into the integrand, then multiply by the derivative of the upper limit.
]

#example("5.5", [The chain rule version])[
  Find: (a) $display(d/(d x)) integral_2^(x^2) cos t dif t$ #h(1em) (b) $display(d/(d x)) integral_1^(3x) ln t dif t$ #h(1em) (c) $display(d/(d x)) integral_0^(sin x) sqrt(1 + t^3) dif t$.

  #sol[ (a) $u = x^2$ and $u' = 2x$: $cos(x^2) dot 2x = 2x cos(x^2)$.
  \
  (b) $u = 3x$ and $u' = 3$: $ln(3x) dot 3 = 3 ln(3x)$.
  \
  (c) $u = sin x$ and $u' = cos x$: $sqrt(1 + sin^3 x) dot cos x$.]
]

#check("5.3")[
  + Find $display(d/(d x)) integral_0^(5x) sin(t^2) dif t$.
  + Find $display(d/(d x)) integral_0^(x^3) sqrt(1 + t^2) dif t$.
  + Find $display(d/(d x)) integral_1^(e^x) ln t dif t$. Simplify.
  + Find $display(d/(d x)) integral_4^(sqrt(x)) t^2/(1 + t) dif t$. Simplify.
]

== A variable lower limit

If the variable is at the bottom, flip the limits first. Going from $b$ to $x$ covers the same region as going from $x$ to $b$, but in the other direction, so the sign changes (Lesson 7 shows this rule again):
$ integral_x^b f(t) dif t = - integral_b^x f(t) dif t, quad "so" quad d/(d x) integral_x^b f(t) dif t = -f(x). $
If *both* limits have $x$, split the integral at a fixed number $c$ where $f$ is continuous, then use the chain rule on each part:
$ integral_(v(x))^(u(x)) f(t) dif t = integral_c^(u(x)) f(t) dif t - integral_c^(v(x)) f(t) dif t. $

#example("5.6", [Lower limits and two variable limits])[
  Find: (a) $display(d/(d x)) integral_x^3 t^4 dif t$ #h(1em) (b) $display(d/(d x)) integral_(x^2)^5 e^t dif t$ #h(1em) (c) $display(d/(d x)) integral_(2x)^(x^3) 1/(1 + t^2) dif t$.

  #sol[ (a) $integral_x^3 t^4 dif t = - integral_3^x t^4 dif t$, so the derivative is $-x^4$.
  \
  (b) $- integral_5^(x^2) e^t dif t$ has derivative $-e^(x^2) dot 2x = -2x e^(x^2)$.
  \
  (c) Split at $0$: $integral_0^(x^3) 1/(1 + t^2) dif t - integral_0^(2x) 1/(1 + t^2) dif t$. The derivative is
  $ 1/(1 + (x^3)^2) dot 3x^2 - 1/(1 + (2x)^2) dot 2 = (3x^2)/(1 + x^6) - 2/(1 + 4x^2). $]
]

#check("5.4")[
  + Find $display(d/(d x)) integral_x^7 sqrt(t + 2) dif t$.
  + Find $display(d/(d x)) integral_(3x)^0 cos t dif t$.
  + Let $F(x) = integral_(x^2)^1 t e^t dif t$. Find $F'(x)$.
  + Find $display(d/(d x)) integral_x^(2x) t^3 dif t$. Simplify.
]

#warnbox[
  - *Forgetting the chain rule.* $display(d/(d x)) integral_0^(x^2) cos t dif t$ is $2x cos(x^2)$, not $cos(x^2)$.
  - *Plugging in the lower limit.* $display(d/(d x)) integral_1^x f(t) dif t = f(x)$, not $f(x) - f(1)$. The lower limit only matters for the values of $g$, not for $g'$.
  - *Losing the minus sign.* When $x$ is the lower limit, flip the limits first: the derivative is $-f(x)$.
  - *Forgetting that $g(a) = 0$.* The accumulation starts at $0$ at the lower limit $a$, even if $f(a) != 0$.
  - *Mixing up $g$ and $f$.* $g(x)$ is an *area*; $g'(x) = f(x)$ is a *height* on the graph of $f$.
]

#practice(5)[
  #set enum(numbering: n => box(width: 1.3em, align(right)[#n.]))
  + Let $g(x) = integral_0^x 4 dif t$. Find $g(3)$ and $g'(x)$.
  + Let $g(x) = integral_2^x (t - 2) dif t$. Find $g(6)$ with geometry, and find $g'(6)$.
  + Find $display(d/(d x)) integral_1^x (t^5 - 2t) dif t$.
  + Let $F(x) = integral_(-2)^x sqrt(t^2 + 5) dif t$. Find $F(-2)$ and $F'(2)$.
  + Let $G(x) = integral_1^x ln(t^2 + 1) dif t$. Find $G(1)$ and $G'(1)$.
  + Find $display(d/(d x)) integral_0^(x^2) sin t dif t$.
  + Find $display(d/(d x)) integral_1^(sqrt(x)) e^(t^2) dif t$. Simplify.
  + Find $display(d/(d x)) integral_x^10 cos^2 t dif t$.
  + Find $display(d/(d x)) integral_(tan x)^3 1/(1 + t^2) dif t$ for $-display(pi/2) < x < display(pi/2)$. Simplify as far as you can.
  + Find $display(d/(d x)) integral_x^(x^3) ln t dif t$ for $x > 0$. Simplify.
  #grid(columns: (1fr, 40%), column-gutter: 16pt, align: horizon, [
  #set enum(start: 11)
  #set par(justify: false)
  + The graph of $f$ is shown at the right. Let $g(x) = integral_0^x f(t) dif t$. Find $g(2)$, $g(4)$, $g(6)$, and $g(7)$.
  + For $g$ in Problem 11, find $g'(3)$ and $g'(7)$, and write the tangent line to the graph of $g$ at $x = 4$.
  + *AP style.* With $f$ as in Problem 11, let $h(x) = integral_0^(2x) f(t) dif t$. Find $h(2)$, $h'(1)$, and $h'(3)$.
  ], fig("n05_prac", width: 100%, caption: [The graph of $y = f(t)$ for Problems 11 to 13.]))
  #set enum(start: 14)
  + *AP style.* Find $display(d/(d x)) integral_(-x)^x e^(t^2) dif t$.
]
