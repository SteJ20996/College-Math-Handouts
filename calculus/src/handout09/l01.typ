#import "tpl.typ": *

// two-by-two layout for the parts: u, dv on top; du, v below
#let uv(a, b, c, d) = align(center, table(
  columns: (auto, auto), align: left + horizon, inset: (x: 10pt, y: 5pt),
  stroke: 0.5pt + rgb("#9aa7b4"),
  a, b, c, d,
))

#lesson(1, [Integration by Parts], [Goal: turn the product rule into a rule for integrals, choose the two parts well, and use the rule for indefinite integrals, definite integrals, and areas.])

== Where the rule comes from

In Handout 6 you learned many ways to find an antiderivative, and substitution (Lesson 10 of Handout 6) was the strongest of them. But some simple-looking products, such as $x cos x$ or $x e^x$, cannot be done by any of those methods. This lesson gives a new method for products.

Look back at Problem 14 of Practice 8 in Handout 6. It said: given that $display(dif/(dif x)) [x sin x] = sin x + x cos x$, find $integral x cos x dif x$. Integrate both sides of the given fact:
$ x sin x = integral sin x dif x + integral x cos x dif x. $
Now move the known integral to the other side:
$ integral x cos x dif x = x sin x - integral sin x dif x = x sin x + cos x + C. $
The trick was to *start from the product rule* and integrate it. We now do the same thing for any product.

Let $u$ and $v$ be functions of $x$ with continuous derivatives. The product rule says
$ dif/(dif x) [u v] = u v' + v u'. $
Integrate both sides. The integral of a derivative gives back the function, so
$ u v = integral u v' dif x + integral v u' dif x. $
Move the last integral to the left side:
$ integral u v' dif x = u v - integral v u' dif x. $
To make this shorter, write $dif v = v' dif x$ and $dif u = u' dif x$, as in a substitution.

#defbox(title: "Integration by parts")[
  #set par(justify: false)
  $ integral u dif v = u v - integral v dif u. $
  *Integration by parts* splits the integrand into two *parts*: a part $u$ that you will differentiate, and a part $dif v$ that you will integrate. The rule trades the integral of $u dif v$ for the integral of $v dif u$. It helps when the new integral is easier than the old one.
]

To use the rule, write the four pieces in a small table. The left column goes *down by differentiating* ($u$ to $dif u$). The right column goes *down by integrating* ($dif v$ to $v$).

#example("1.1", [The first two integrals by parts])[
  Find (a) $integral x cos x dif x$ #h(2em) (b) $integral x e^x dif x$.

  #sol[ (a) Let $u = x$, the part that gets simpler when we differentiate it.
  #uv([$u = x$], [$dif v = cos x dif x$], [$dif u = dif x$], [$v = sin x$])
  $ integral x cos x dif x = x sin x - integral sin x dif x = x sin x + cos x + C. $
  This is the answer we found above from the product rule.
  \
  (b) Again let $u = x$.
  #uv([$u = x$], [$dif v = e^x dif x$], [$dif u = dif x$], [$v = e^x$])
  $ integral x e^x dif x = x e^x - integral e^x dif x = x e^x - e^x + C. $
  *Check by differentiating.* Use the product rule: $display(dif/(dif x)) [x e^x - e^x] = (e^x + x e^x) - e^x = x e^x$. #sym.checkmark]
]

#tipbox(title: "No + C when you find v")[
  When you integrate $dif v$ to get $v$, leave out the constant. Any choice of $v$ works, so take the simplest one. Add one $+ C$ at the very end.
]

#check("1.1")[
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $integral x sin x dif x$
    + $integral 4x e^x dif x$
  ],
  [
    #set enum(start: 3)
    + $integral (x - 1) e^x dif x$
  ])
  #set enum(start: 4)
  + For $integral x e^x dif x$, try the other choice: $u = e^x$ and $dif v = x dif x$. Write $u v - integral v dif u$. Is the new integral easier or harder than the one you started with?
]

== Choosing $u$ and $dif v$

Check 1.1, Problem 4 shows that the choice matters. A good choice makes the new integral $integral v dif u$ *easier* than the old one. Two things should be true:

- $u$ gets *simpler* when you differentiate it. For example, $x$ becomes $1$, and $ln x$ becomes $display(1/x)$.
- $dif v$ is something you *can integrate*, such as $e^x dif x$, $cos x dif x$, or $x^2 dif x$.

When you are not sure, the order below is a good first guess.

#keybox(title: [Choosing $u$: the LIATE guide])[
  #set par(justify: false)
  Pick $u$ from the kind of function that comes *first* in this list. The rest of the integrand, with $dif x$, is $dif v$.
  #align(center)[#strong[L]ogarithms #h(0.6em) $->$ #h(0.6em) #strong[I]nverse trig #h(0.6em) $->$ #h(0.6em) #strong[A]lgebraic (powers of $x$) #h(0.6em) $->$ #h(0.6em) #strong[T]rig #h(0.6em) $->$ #h(0.6em) #strong[E]xponentials]
  For $x e^x$: $x$ is algebraic and $e^x$ is exponential, so $u = x$. For $x^2 ln x$: the log comes first, so $u = ln x$. LIATE is a guide, not a law. If a choice makes the integral harder, try the other choice.
]

Sometimes finding $v$ needs a small substitution, such as $integral sin(3x) dif x = -display(1/3) cos(3x)$ or $integral e^(-2x) dif x = -display(1/2) e^(-2x)$. Keep these numbers in $v$ and carry them through.

#example("1.2", [Inside numbers and a linear $u$])[
  Find (a) $integral x sin(3x) dif x$ #h(1.2em) (b) $integral x e^(-2x) dif x$ #h(1.2em) (c) $integral (2x + 1) e^x dif x$.

  #sol[ (a) $u = x$ (algebraic before trig).
  #uv([$u = x$], [$dif v = sin(3x) dif x$], [$dif u = dif x$], [$v = -display(1/3) cos(3x)$])
  $ integral x sin(3x) dif x = -x/3 cos(3x) - integral (-1/3 cos(3x)) dif x = -x/3 cos(3x) + 1/9 sin(3x) + C. $
  (b) $u = x$, $dif v = e^(-2x) dif x$, so $dif u = dif x$ and $v = -display(1/2) e^(-2x)$.
  $ integral x e^(-2x) dif x = -x/2 e^(-2x) + 1/2 integral e^(-2x) dif x = -x/2 e^(-2x) - 1/4 e^(-2x) + C. $
  (c) $u = 2x + 1$ is algebraic and gets simpler: $dif u = 2 dif x$. Let $dif v = e^x dif x$, so $v = e^x$.
  $ integral (2x + 1) e^x dif x = (2x + 1) e^x - integral 2 e^x dif x = (2x + 1) e^x - 2 e^x + C = (2x - 1) e^x + C. $]
]

#check("1.2")[
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $integral x cos(2x) dif x$
    + $integral x e^(3x) dif x$
  ],
  [
    #set enum(start: 3)
    + $integral (x + 2) sin x dif x$
    + $integral (3x - 1) e^(-x) dif x$
  ])
]

== Logarithms and inverse trig functions: let $dif v = dif x$

We know the *derivative* of $ln x$, but we have no basic rule for its *integral*. The same is true for $arctan x$ and $arcsin x$. Integration by parts handles them with a surprising choice: let $u$ be the whole function and let $dif v = dif x$, so $v = x$. Then $dif u$ is a simple fraction, and the new integral can be done.

When $ln x$ is multiplied by a power of $x$, LIATE still says $u = ln x$, because a log is hard to integrate but easy to differentiate.

#example("1.3", [Integrals with $ln x$])[
  Find (a) $integral ln x dif x$ #h(1.5em) (b) $integral x ln x dif x$ #h(1.5em) (c) $integral x^2 ln x dif x$.

  #sol[ In all three, $x > 0$, so we write $ln x$ without absolute values.
  \
  (a) Let $u = ln x$ and $dif v = dif x$.
  #uv([$u = ln x$], [$dif v = dif x$], [$dif u = display(1/x) dif x$], [$v = x$])
  $ integral ln x dif x = x ln x - integral x dot 1/x dif x = x ln x - integral 1 dif x = x ln x - x + C. $
  (b) Let $u = ln x$ and $dif v = x dif x$, so $dif u = display(1/x) dif x$ and $v = display(x^2/2)$.
  $ integral x ln x dif x = x^2/2 ln x - integral x^2/2 dot 1/x dif x = x^2/2 ln x - integral x/2 dif x = x^2/2 ln x - x^2/4 + C. $
  (c) Let $u = ln x$ and $dif v = x^2 dif x$, so $v = display(x^3/3)$.
  $ integral x^2 ln x dif x = x^3/3 ln x - integral x^2/3 dif x = x^3/3 ln x - x^3/9 + C. $]
]

#example("1.4", [Inverse trig: parts, then a substitution])[
  Find (a) $integral arctan x dif x$ #h(2em) (b) $integral arcsin x dif x$.

  #sol[ (a) Let $u = arctan x$ and $dif v = dif x$. From Handout 3, $display(dif/(dif x)) arctan x = display(1/(1 + x^2))$.
  #uv([$u = arctan x$], [$dif v = dif x$], [$dif u = display(1/(1 + x^2)) dif x$], [$v = x$])
  $ integral arctan x dif x = x arctan x - integral x/(1 + x^2) dif x. $
  The new integral is a substitution. We already use the letter $u$, so call the new variable $w$: let $w = 1 + x^2$, so $dif w = 2x dif x$ and $x dif x = display(1/2) dif w$.
  $ integral x/(1 + x^2) dif x = 1/2 integral 1/w dif w = 1/2 ln abs(w) + C = 1/2 ln(1 + x^2) + C. $
  (No absolute value is needed, since $1 + x^2 > 0$.) So
  $ integral arctan x dif x = x arctan x - 1/2 ln(1 + x^2) + C. $
  (b) Let $u = arcsin x$, so $dif u = display(1/sqrt(1 - x^2)) dif x$, and $dif v = dif x$, so $v = x$.
  $ integral arcsin x dif x = x arcsin x - integral x/sqrt(1 - x^2) dif x. $
  Let $w = 1 - x^2$, so $dif w = -2x dif x$ and $x dif x = -display(1/2) dif w$:
  $ integral x/sqrt(1 - x^2) dif x = -1/2 integral w^(-1/2) dif w = -w^(1/2) + C = -sqrt(1 - x^2) + C. $
  Subtracting this gives $integral arcsin x dif x = x arcsin x + sqrt(1 - x^2) + C$.]
]

#check("1.3")[
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $integral x^3 ln x dif x$
    + $integral sqrt(x) ln x dif x$
  ],
  [
    #set enum(start: 3)
    + $integral display((ln x)/x^2) dif x$
    + $integral arctan(2x) dif x$
  ])
]

== Definite integrals by parts

For a definite integral, evaluate the $u v$ part at the limits, and keep the same limits on the new integral.

#keybox(title: "Integration by parts with limits")[
  $ integral_a^b u dif v = [u v]_a^b - integral_a^b v dif u. $
  You can also find the antiderivative first (with no limits) and then use the Fundamental Theorem of Calculus. Both ways give the same number.
]

#example("1.5", [Three definite integrals])[
  Evaluate (a) $integral_0^1 x e^x dif x$ #h(1.2em) (b) $integral_1^e ln x dif x$ #h(1.2em) (c) $integral_0^pi x sin x dif x$.

  #sol[ (a) $u = x$, $dif v = e^x dif x$, $dif u = dif x$, $v = e^x$:
  $ integral_0^1 x e^x dif x = [x e^x]_0^1 - integral_0^1 e^x dif x = (e - 0) - (e - 1) = 1. $
  (b) $u = ln x$, $dif v = dif x$, $dif u = display(1/x) dif x$, $v = x$:
  $ integral_1^e ln x dif x = [x ln x]_1^e - integral_1^e 1 dif x = (e dot 1 - 1 dot 0) - (e - 1) = 1. $
  (c) $u = x$, $dif v = sin x dif x$, $dif u = dif x$, $v = -cos x$:
  $ integral_0^pi x sin x dif x = [-x cos x]_0^pi + integral_0^pi cos x dif x = (-pi dot (-1) - 0) + [sin x]_0^pi = pi + 0 = pi. $]
]

#example("1.6", [An area])[
  #grid(columns: (1fr, 40%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  Find the area of the region under the graph of $y = x e^(-x)$ and above the #box[$x$-axis], from $x = 0$ to $x = 2$.

  #sol[ On $[0, 2]$, $x >= 0$ and $e^(-x) > 0$, so $y >= 0$ and the area is $integral_0^2 x e^(-x) dif x$. Let $u = x$ and $dif v = e^(-x) dif x$, so $dif u = dif x$ and $v = -e^(-x)$.]
  ], fig("p01_area", width: 100%, caption: [The region under $y = x e^(-x)$ on $[0, 2]$.]))
  $ integral_0^2 x e^(-x) dif x = [-x e^(-x)]_0^2 + integral_0^2 e^(-x) dif x = -2 e^(-2) + [-e^(-x)]_0^2 $
  $ = -2 e^(-2) - e^(-2) + 1 = 1 - 3/e^2 approx 0.594. $
  The area is $1 - display(3/e^2) approx 0.594$~#box[square units].
]

You can always *check* an antiderivative found by parts: differentiate it with the product rule, and you should get the integrand back.

Also, not every product needs parts. Look at $integral x e^(x^2) dif x$. The inside function $x^2$ has derivative $2x$, and $x$ is a factor. So this is a *substitution*: with $w = x^2$, $integral x e^(x^2) dif x = display(1/2) e^(x^2) + C$. Parts would fail here: with $u = x$ we would need $v = integral e^(x^2) dif x$, which has no formula.

#keybox(title: "Substitution first, then parts")[
  #set par(justify: false)
  Before you use parts, ask: is there an inside function whose derivative is also a factor (up to a constant)? If yes, use substitution. Use parts for a product of two different kinds of functions (a power times an exponential, a trig function, or a log), or for a single $ln x$, $arctan x$, or $arcsin x$.
]

#check("1.4")[
  + Evaluate $integral_0^1 x e^(-x) dif x$.
  + Evaluate $integral_0^(pi/2) x cos x dif x$.
  + Evaluate $integral_1^e x ln x dif x$.
  + Decide: parts or substitution? Then find (a) $integral x cos(x^2) dif x$ #h(1.5em) (b) $integral display((ln x)/x) dif x$.
]

#warnbox[
  - *A sign error in the minus.* The rule is $u v$ *minus* $integral v dif u$. If $v = -cos x$, then $-integral (-cos x) dif x$ becomes $+integral cos x dif x$.
  - *Integrating $u$ instead of differentiating it.* $u$ goes down by differentiating, $dif v$ goes down by integrating. Write the four pieces in the small table every time.
  - *Losing the inside number in $v$.* If $dif v = e^(3x) dif x$, then $v = display(1/3) e^(3x)$, not $e^(3x)$.
  - *Wrong limits in a definite integral.* Evaluate $[u v]_a^b$ at *both* limits, and use the same limits on $integral_a^b v dif u$. Always work out the lower limit too. In $[x ln x]_1^e$ the lower limit gives $1 dot ln 1 = 0$, but in $[-e^(-x)]_0^2$ it gives $-e^0 = -1$, which is not $0$.
  - *Using parts when a substitution works.* $integral x e^(x^2) dif x$ and $integral x cos(x^2) dif x$ are substitutions, not parts.
]

#practice(1)[
  #block(breakable: false)[Find each integral in Problems 1 to 8.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt,
  [
  #set enum(start: 1)
  + $integral x e^(4x) dif x$
  ],
  [
  #set enum(start: 2)
  + $integral x sin(x/2) dif x$
  ])]
  #grid(columns: (1fr, 1fr), column-gutter: 16pt,
  [
  #set enum(start: 3)
  + $integral (x + 3) cos x dif x$
  ],
  [
  #set enum(start: 4)
  + $integral x^4 ln x dif x$
  ])
  #grid(columns: (1fr, 1fr), column-gutter: 16pt,
  [
  #set enum(start: 5)
  + $integral x sec^2 x dif x$
  ],
  [
  #set enum(start: 6)
  + $integral ln(x + 1) dif x$
  ])
  #grid(columns: (1fr, 1fr), column-gutter: 16pt,
  [
  #set enum(start: 7)
  + $integral x arctan x dif x$
  ],
  [
  #set enum(start: 8)
  + $integral x^3 e^(x^2) dif x$
  ])
  #h(1.6em) (Hint for Problem 8: let $u = x^2$ and $dif v = x e^(x^2) dif x$.)
  #set enum(start: 9)
  + Evaluate $integral_0^1 arctan x dif x$.
  + Evaluate $integral_0^(1/2) arcsin x dif x$.
  + Find the average value of $f(x) = ln x$ on $[1, e]$ (Lesson 1 of Handout 8).
  + *AP style.* A particle moves along the #box[$x$-axis] with velocity $v(t) = t e^(-t/2)$ meters per second for $t >= 0$. At time $t = 0$ the particle is at $x = 3$. (a) Find the displacement of the particle from $t = 0$ to $t = 2$. (b) Find the position of the particle at $t = 2$.
  + #block(breakable: false)[*AP style.* $integral_0^1 x e^(2x) dif x =$
    #choices([$display((e^2 + 1)/4)$], [$display((e^2 - 1)/4)$], [$display(e^2/2)$], [$display((3e^2 + 1)/4)$])]
]
