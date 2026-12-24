#import "tpl.typ": *

// two-by-two layout for the parts: u, dv on top; du, v below
#let uv(a, b, c, d) = align(center, table(
  columns: (auto, auto), align: left + horizon, inset: (x: 10pt, y: 5pt),
  stroke: 0.5pt + rgb("#9aa7b4"),
  a, b, c, d,
))

// table for the tabular method: header row, then rows of (sign, D entry, I entry)
#let tab(..rows) = align(center, table(
  columns: 3, align: center + horizon, inset: (x: 10pt, y: 4pt),
  stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if y == 0 { accent-light } else { none },
  table.header([*Sign*], [*D* (differentiate)], [*I* (integrate)]),
  ..rows.pos().flatten(),
))

#lesson(2, [Repeated Integration by Parts and the Tabular Method], [Goal: use integration by parts two or more times, organize the work with the tabular method, solve for an integral that comes back, and use parts on functions given by a table of values.], newpage: false)

== Using parts twice

Sometimes one step of integration by parts leaves an integral that still needs parts. For $integral x^2 e^x dif x$, the choice $u = x^2$ lowers the power from $2$ to $1$. One more step lowers it from $1$ to $0$, and then the integral is easy.

#example("2.1", [Parts twice])[
  Find $integral x^2 e^x dif x$.

  #sol[ *First step.* Let $u = x^2$ (algebraic before exponential).
  #uv([$u = x^2$], [$dif v = e^x dif x$], [$dif u = 2x dif x$], [$v = e^x$])
  $ integral x^2 e^x dif x = x^2 e^x - integral 2x e^x dif x = x^2 e^x - 2 integral x e^x dif x. $
  *Second step.* $integral x e^x dif x$ also needs parts. In Example 1.1 we found $integral x e^x dif x = x e^x - e^x + C$. Put $x e^x - e^x$ *inside brackets*, so the $-2$ multiplies every term (one $+ C$ at the end is enough):
  $ integral x^2 e^x dif x = x^2 e^x - 2 [x e^x - e^x] + C = x^2 e^x - 2x e^x + 2e^x + C. $
  We can also write the answer as $e^x (x^2 - 2x + 2) + C$.
  \
  *Check.* $display(dif/(dif x)) [e^x (x^2 - 2x + 2)] = e^x (x^2 - 2x + 2) + e^x (2x - 2) = x^2 e^x$. #sym.checkmark]
]

#keybox(title: "Parts again: keep the brackets")[
  #set par(justify: false)
  When the new integral needs parts again, write its result in brackets and only then multiply out. The minus sign in $u v - integral v dif u$ changes the sign of *every* term inside, so the signs of the terms alternate. In the second step, choose $u$ the same way as in the first step (here, the power of $x$ again). If you switch to $u = e^x$, the second step simply undoes the first one.
]

#check("2.1")[
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $integral x^2 cos x dif x$
    + $integral x^2 e^(-x) dif x$
  ],
  [
    #set enum(start: 3)
    + $integral (ln x)^2 dif x$
    + $integral x (ln x)^2 dif x$
  ])
]

== The tabular method

For a power of $x$ times $e^(a x)$, $sin(a x)$, or $cos(a x)$, every step of parts looks the same: $u$ is the power of $x$, and $dif v$ is the exponential or trig part. The *tabular method* (also called the *table method*) does all the steps at once in a table.

Here is the idea. In each step of parts, $u$ is differentiated once and $dif v$ is integrated once. The step gives one product $u v$, and the minus sign in $u v - integral v dif u$ flips the sign of everything after it. So the answer is a sum of such products with signs $+, -, +, -, dots$ The table keeps track of them. When the derivative of $u$ reaches $0$, the last integral is $integral 0 dif x$, so nothing is left.

#keybox(title: "The tabular method")[
  #set par(justify: false)
  For $integral u dif v$, where $u$ is a polynomial and $dif v$ is $e^(a x)$, $sin(a x)$, or $cos(a x)$ times $dif x$:
  + Column *D*: write $u$, then differentiate again and again, until you reach $0$.
  + Column *I*: write the function in $dif v$, then integrate again and again, one row for each row of D.
  + Column *Sign*: write $+, -, +, -, dots$, starting with $+$.
  + Multiply each D entry by the I entry *one row lower* (along a diagonal), with the sign of the D entry's row. Add these products and $+ C$.
]

#example("2.2", [The tabular method for $x^2 sin x$])[
  Find $integral x^2 sin x dif x$.

  #grid(columns: (1fr, auto), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  #sol[ D starts with $x^2$, and I starts with $sin x$. The diagonals are:
  - $x^2$ with $-cos x$, sign $+$
  - $2x$ with $-sin x$, sign $-$
  - $2$ with $cos x$, sign $+$.]
  ], tab(([$+$], [$x^2$], [$sin x$]), ([$-$], [$2x$], [$-cos x$]), ([$+$], [$2$], [$-sin x$]), ([$-$], [$0$], [$cos x$])))
  So
  $ integral x^2 sin x dif x = (+) x^2 (-cos x) + (-) 2x (-sin x) + (+) 2 cos x + C $
  $ = -x^2 cos x + 2x sin x + 2 cos x + C. $
]

For a definite integral, find the antiderivative with the table, then use the Fundamental Theorem of Calculus.

#example("2.3", [An area with the tabular method])[
  #grid(columns: (1fr, 40%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  Find the area of the region under $y = x^2 sin x$ and above the #box[$x$-axis] for $0 <= x <= pi$.

  #sol[ On $[0, pi]$, $x^2 >= 0$ and $sin x >= 0$, so the area is $integral_0^pi x^2 sin x dif x$. Example 2.2 gives the antiderivative
  $ F(x) = -x^2 cos x + 2x sin x + 2 cos x. $]
  ], fig("p02_area", width: 100%, caption: [The region under $y = x^2 sin x$ on $[0, pi]$.]))
  Since $cos pi = -1$ and $sin pi = 0$: #h(0.5em) $F(pi) = pi^2 + 0 - 2 = pi^2 - 2$ #h(0.5em) and #h(0.5em) $F(0) = 0 + 0 + 2 = 2$. So
  $ integral_0^pi x^2 sin x dif x = F(pi) - F(0) = (pi^2 - 2) - 2 = pi^2 - 4 approx 5.870. $
  The area is $pi^2 - 4 approx 5.870$~#box[square units].
]

#example("2.4", [Longer tables])[
  Find (a) $integral x^3 e^(2x) dif x$ #h(2em) (b) $integral (x^2 + 1) cos x dif x$.

  #sol[ (a) To integrate $e^(2x)$, multiply by $display(1/2)$ each time. #h(0.5em) (b) D starts with the whole polynomial $x^2 + 1$.
  #grid(columns: (1fr, 1fr), column-gutter: 10pt, align: top,
    [#align(center)[(a)] #tab(([$+$], [$x^3$], [$e^(2x)$]), ([$-$], [$3x^2$], [$display(1/2) e^(2x)$]), ([$+$], [$6x$], [$display(1/4) e^(2x)$]), ([$-$], [$6$], [$display(1/8) e^(2x)$]), ([$+$], [$0$], [$display(1/16) e^(2x)$]))],
    [#align(center)[(b)] #tab(([$+$], [$x^2 + 1$], [$cos x$]), ([$-$], [$2x$], [$sin x$]), ([$+$], [$2$], [$-cos x$]), ([$-$], [$0$], [$-sin x$]))],
  )
  (a) Add the diagonal products:
  $ integral x^3 e^(2x) dif x = 1/2 x^3 e^(2x) - 3/4 x^2 e^(2x) + 6/8 x e^(2x) - 6/16 e^(2x) + C $
  $ = e^(2x) (x^3/2 - (3x^2)/4 + (3x)/4 - 3/8) + C. $
  (b) Add the diagonal products:
  $ integral (x^2 + 1) cos x dif x = (x^2 + 1) sin x + 2x cos x - 2 sin x + C = (x^2 - 1) sin x + 2x cos x + C. $]
]

#check("2.2")[
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $integral x^2 e^(3x) dif x$
    + $integral x^3 sin x dif x$
  ],
  [
    #set enum(start: 3)
    + $integral (x^2 - 2x) e^x dif x$
    + $integral_0^1 x^2 e^(-x) dif x$
  ])
  #set enum(start: 5)
  + Explain why the tabular method does not work well for $integral x ln x dif x$. How should you find this integral instead?
]

== Going further: an integral that comes back

_This idea is useful, but it is less common on the AP exam than the rest of this lesson._

For $integral e^x sin x dif x$, neither part ever becomes $0$: the derivatives of $sin x$ go around in a circle ($sin x$, $cos x$, $-sin x$, $-cos x$, $sin x$, ...), and the integral of $e^x$ is $e^x$ again. After two steps of parts, the *same integral comes back*. Give it a name, $I$, and solve for $I$ like an unknown in an equation.

#example("2.5", [Solving for the integral])[
  Find $integral e^x sin x dif x$.

  #sol[ Call the integral $I$. *First step:* $u = sin x$, $dif v = e^x dif x$, so $dif u = cos x dif x$ and $v = e^x$:
  $ I = e^x sin x - integral e^x cos x dif x. $
  *Second step,* with the same kind of choice (the trig function is $u$ again): $u = cos x$, $dif v = e^x dif x$, so $dif u = -sin x dif x$ and $v = e^x$:
  $ integral e^x cos x dif x = e^x cos x - integral e^x (-sin x) dif x = e^x cos x + I. $
  Put this into the first line, with brackets:
  $ I = e^x sin x - [e^x cos x + I] = e^x sin x - e^x cos x - I. $
  Add $I$ to both sides: $2I = e^x sin x - e^x cos x$. Divide by $2$ and add the constant:
  $ integral e^x sin x dif x = e^x/2 (sin x - cos x) + C. $]
]

#check("2.3")[
  + Find $integral e^x cos x dif x$.
  + Evaluate $integral_0^pi e^x sin x dif x$. (Use Example 2.5.)
  + Find $integral e^(2x) cos x dif x$.
]

== Parts with a table of values

On the AP exam, integration by parts also appears with a function that is given only by a *table of values*. You cannot find a formula, but parts moves the derivative off $f'$, and then the given numbers are enough. With $u = x$ and $dif v = f'(x) dif x$, we get $dif u = dif x$ and $v = f(x)$:

#keybox(title: [Parts with $f'$ and $f''$])[
  $ integral_a^b x f'(x) dif x = [x f(x)]_a^b - integral_a^b f(x) dif x = b f(b) - a f(a) - integral_a^b f(x) dif x. $
  With $u = x$ and $dif v = f''(x) dif x$, we get $v = f'(x)$, and the last integral is done by the Fundamental Theorem:
  $ integral_a^b x f''(x) dif x = [x f'(x)]_a^b - integral_a^b f'(x) dif x = b f'(b) - a f'(a) - (f(b) - f(a)). $
]

#example("2.6", [A function given by a table])[
  #grid(columns: (1fr, auto), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  The function $f$ is twice differentiable, and $f''$ is continuous. The table gives some values of $f$ and $f'$. Also, $integral_1^4 f(x) dif x = 27$.
  ], vtable(([$x$], [$1$], [$2$], [$4$]), ([$f(x)$], [$6$], [$9$], [$9$]), ([$f'(x)$], [$4$], [$2$], [$-2$])))
  Find (a) $integral_1^4 x f'(x) dif x$ #h(2em) (b) $integral_1^4 x f''(x) dif x$.

  #sol[ (a) $u = x$, $dif v = f'(x) dif x$, $dif u = dif x$, $v = f(x)$:
  $ integral_1^4 x f'(x) dif x = [x f(x)]_1^4 - integral_1^4 f(x) dif x = (4 dot 9 - 1 dot 6) - 27 = 30 - 27 = 3. $
  (b) $u = x$, $dif v = f''(x) dif x$, $dif u = dif x$, $v = f'(x)$:
  $ integral_1^4 x f''(x) dif x = [x f'(x)]_1^4 - integral_1^4 f'(x) dif x = (4 dot (-2) - 1 dot 4) - (f(4) - f(1)) $
  $ = -12 - (9 - 6) = -15. $
  The values at $x = 2$ were not needed. Only the end points $a$ and $b$ matter.]
]

To finish, here is how to decide between the two methods for a product, the question you met at the end of Lesson 1.

#keybox(title: "Parts or substitution?")[
  #set par(justify: false)
  - *Substitution:* one factor is (a constant times) the derivative of an inside function. Examples: $x e^(x^2)$, $x^2 cos(x^3)$, $display((ln x)/x)$.
  - *Parts:* a product of two different kinds of functions where neither is the derivative of the other's inside, such as $x^2 e^x$ or $x sin(2x)$; or a single $ln x$, $arctan x$, or $arcsin x$; or $x f'(x)$ with $f$ from a table.
]

#check("2.4")[
  #grid(columns: (1fr, auto), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  The function $g$ is twice differentiable, and $g''$ is continuous. Also, $integral_0^2 g(x) dif x = 8$ and $integral_0^4 g(x) dif x = 28$.
  ], vtable(([$x$], [$0$], [$2$], [$4$]), ([$g(x)$], [$7$], [$3$], [$23$]), ([$g'(x)$], [$-4$], [$2$], [$20$])))
  + Find $integral_0^2 x g'(x) dif x$.
  + Find $integral_0^4 x g'(x) dif x$.
  + Find $integral_0^2 x g''(x) dif x$.
  + Parts or substitution? Decide, but do not integrate.
    #grid(columns: (1fr, 1fr, 1fr), column-gutter: 10pt, row-gutter: 10pt,
      [(a) $integral x e^(x^2) dif x$], [(b) $integral x^2 e^x dif x$], [(c) $integral x sqrt(x^2 + 1) dif x$],
      [(d) $integral x^5 ln x dif x$], [(e) $integral display(e^(sqrt(x))/sqrt(x)) dif x$], [(f) $integral x cos(3x) dif x$])
]

#warnbox[
  - *Losing the brackets.* $x^2 e^x - 2 [x e^x - e^x]$ is $x^2 e^x - 2x e^x + 2e^x$. Writing $- 2x e^x - e^x$ at the end is a sign error.
  - *Signs in the table.* The signs $+, -, +, -$ belong to the rows of the D column. The I column has its own signs from integrating $sin$ and $cos$, such as $-cos x$. Keep both kinds of signs when you multiply.
  - *Stopping too early.* Keep differentiating until the D column reaches $0$. Each nonzero D entry gives one term of the answer.
  - *Multiplying across instead of along the diagonal.* A D entry goes with the I entry *one row lower*, not with the I entry in its own row.
  - *Using the values in the middle of a table.* In $integral_a^b x f'(x) dif x = [x f(x)]_a^b - integral_a^b f(x) dif x$, only the values at $a$ and $b$ are used.
]

#practice(2)[
  #block(breakable: false)[Find each integral in Problems 1 to 5.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt,
  [
  #set enum(start: 1)
  + $integral x^2 e^(2x) dif x$
  ],
  [
  #set enum(start: 2)
  + $integral x^2 cos(3x) dif x$
  ])]
  #grid(columns: (1fr, 1fr), column-gutter: 16pt,
  [
  #set enum(start: 3)
  + $integral x^3 e^x dif x$
  ],
  [
  #set enum(start: 4)
  + $integral (x^2 + 3x) sin x dif x$
  ])
  #grid(columns: (1fr, 1fr), column-gutter: 16pt,
  [
  #set enum(start: 5)
  + $integral x^4 e^(-x) dif x$
  ],
  [
  ])
  #block(breakable: false)[In Problems 6 to 9, decide whether to use parts or substitution, then find the integral.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt,
  [
  #set enum(start: 6)
  + $integral x^2 e^(x^3) dif x$
  ],
  [
  #set enum(start: 7)
  + $integral x e^(-3x) dif x$
  ])]
  #grid(columns: (1fr, 1fr), column-gutter: 16pt,
  [
  #set enum(start: 8)
  + $integral display((ln x)^3/x) dif x$
  ],
  [
  #set enum(start: 9)
  + $integral x^3 cos(x^4) dif x$
  ])
  #set enum(start: 10)
  + Evaluate $integral_0^1 x^2 e^x dif x$.
  + Evaluate $integral_0^(pi/2) x^2 cos x dif x$.
  + *Going further.* Find $integral e^(-x) cos x dif x$.
  + *AP style.* The function $h$ is twice differentiable, and $h''$ is continuous. The table gives some values of $h$ and $h'$. Also, $integral_0^2 h(x) dif x = 16$ and $integral_0^4 h(x) dif x = 36$.
    #vtable(([$x$], [$0$], [$2$], [$4$]), ([$h(x)$], [$1$], [$13$], [$1$]), ([$h'(x)$], [$8$], [$2$], [$-16$]))
    (a) Find $integral_0^4 x h'(x) dif x$. #h(0.8em) (b) Find $integral_0^4 x h''(x) dif x$. #h(0.8em) (c) Find $integral_0^2 (x + 2) h'(x) dif x$.
  + #block(breakable: false)[*AP style.* $integral (x^2 + 1) e^x dif x =$
    #choices2([$e^x (x^2 - 2x + 3) + C$], [$e^x (x^2 + 2x + 3) + C$], [$e^x (x^2 - 2x + 1) + C$], [$e^x (x^2 + 1) + 2x e^x + C$])]
]
