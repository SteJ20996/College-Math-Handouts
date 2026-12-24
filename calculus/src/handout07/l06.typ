#import "tpl.typ": *

#lesson(6, [Separation of Variables: General Solutions], [Goal: recognize a separable differential equation and find its general solution by putting all the $y$'s on one side, all the $x$'s on the other, and integrating.], newpage: false)

== Separable equations

So far you have checked solutions and read facts from the equation. Now we *find* solutions. One method works for a large and important type of equation.

#defbox(title: "Separable differential equation")[
  A differential equation $display((d y)/(d x)) = F(x, y)$ is *separable* if the right side can be written as a product
  $ (d y)/(d x) = g(x) dot h(y), $
  where $g(x)$ contains only $x$ and $h(y)$ contains only $y$. (Either one may be a constant.) Then the variables can be *separated*: everything with $y$ goes with $dif y$ and everything with $x$ goes with $dif x$.
]

Sometimes you must rewrite the right side first, by factoring or by a rule of exponents, before you can see the product.

#example("6.1", [Separable or not?])[
  Decide whether each equation is separable. If it is, write the right side as $g(x) dot h(y)$.
  \
  (a) $display((d y)/(d x) = x/y)$ #h(1.2em) (b) $display((d y)/(d x)) = e^(x - y)$ #h(1.2em) (c) $display((d y)/(d x)) = x y + 2x$ #h(1.2em) (d) $display((d y)/(d x)) = x + y$ #h(1.2em) (e) $display((d y)/(d x)) = sin(x y)$

  #sol[ (a) Separable: $display(x/y) = x dot display(1/y)$.
  #h(1em) (b) Separable: $e^(x - y) = e^x dot e^(-y)$ by a rule of exponents.
  \
  (c) Separable after factoring: $x y + 2x = x(y + 2)$.
  \
  (d) Not separable. A *sum* $x + y$ cannot be written as a product of a function of $x$ and a function of $y$.
  #h(1em) (e) Not separable. $sin(x y)$ is not $sin x dot sin y$, and no rule splits it into such a product.]
]

#check("6.1", breakable: false)[
  Is the equation separable? If so, write the right side as $g(x) dot h(y)$.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $display((d y)/(d x)) = x^2 y$
    + $display((d y)/(d x)) = x - y$
  ],
  [
    #set enum(start: 3)
    + $display((d y)/(d x)) = 2x y - 6x$
    + $display((d y)/(d x)) = e^(2x + y)$
  ])
]

== The method of separation of variables

#keybox(title: "Separation of variables")[
  + *Separate.* Rewrite $display((d y)/(d x)) = g(x) h(y)$ as $display(1/h(y)) dif y = g(x) dif x$: all $y$'s with $dif y$ on the left, all $x$'s with $dif x$ on the right.
  + *Integrate both sides:* $display(integral 1/h(y) dif y = integral g(x) dif x)$.
  + *Add one constant* $C$, on the $x$ side.
  + *Solve for $y$* if you can. If you cannot, an implicit answer (an equation in $x$ and $y$) is fine.
  + *Check* by differentiating, as in Lesson 2.
]

*Why it works.* If $y$ is a solution, then $display(1/h(y) (d y)/(d x)) = g(x)$. Integrate both sides with respect to $x$. On the left, the substitution $u = y$ (Handout 6) turns $display((d y)/(d x)) dif x$ into $dif y$. This gives exactly step 2.

*Why only one constant.* Each integral gives a constant, say $C_1$ on the left and $C_2$ on the right. Move $C_1$ to the right: $C_2 - C_1$ is still just some constant. So we write one $C$, on the $x$ side.

#example("6.2", [A first example])[
  Find the general solution of $display((d y)/(d x) = x/y)$.

  #sol[ *Separate:* multiply both sides by $y$ and by $dif x$:
  $ y dif y = x dif x. $
  *Integrate:* $display(integral y dif y = integral x dif x)$, so
  $ y^2/2 = x^2/2 + C. $]
  #grid(columns: (1fr, 36%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  *Simplify:* multiply by $2$: $y^2 = x^2 + 2C$. Since $C$ can be any constant, $2C$ can be any constant too, so we call it $C$ again:
  $ y^2 = x^2 + C. $
  This is an *implicit* general solution. Solving for $y$ gives $y = plus.minus sqrt(x^2 + C)$: the top half or the bottom half of each curve. Which sign is right depends on an initial condition (Lesson 7).
  \
  *Check:* differentiate $y^2 = x^2 + C$ implicitly: $2y display((d y)/(d x)) = 2x$, so $display((d y)/(d x) = x/y)$. #sym.checkmark
  ], fig("p06_hyperbolas", width: 100%, caption: [Curves $y^2 - x^2 = C$ on the slope field of $display((d y)/(d x) = x/y)$: blue for $C = 1, 4$; orange for $C = -1, -4$.]))
]

When you divide by an expression in $y$, you assume it is not $0$. This can *lose* a constant solution, so always look for one.

#example("6.3", [Solving for $y$, and a lost solution])[
  Find the general solution of $display((d y)/(d x)) = 3x^2 y^2$.

  #sol[ *Separate:* divide by $y^2$ (this needs $y != 0$): $display(1/y^2) dif y = 3x^2 dif x$, that is, $y^(-2) dif y = 3x^2 dif x$.
  \
  *Integrate:* $display(integral y^(-2) dif y = integral 3x^2 dif x)$, so $display(-1/y) = x^3 + C$.
  \
  *Solve for $y$:* $display(1/y) = -(x^3 + C)$, so
  $ y = -1/(x^3 + C). $
  *Lost solution:* we divided by $y^2$, which is $0$ when $y = 0$. The constant function $y = 0$ is also a solution: both sides of the equation are $0$. No value of $C$ gives it, so we state it separately: the solutions are $y = display(-1/(x^3 + C))$ and $y = 0$.
  \
  *Check:* $display(d/(d x)) [-(x^3 + C)^(-1)] = (x^3 + C)^(-2) dot 3x^2 = 3x^2 dot display(1/(x^3 + C)^2) = 3x^2 y^2$. #sym.checkmark]
]

#check("6.2", breakable: false)[
  Find the general solution. Solve for $y$ when you can, and name any constant solution that is lost.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $display((d y)/(d x) = (2x)/y)$
    + $display((d y)/(d x)) = y^2$
  ],
  [
    #set enum(start: 3)
    + $display((d y)/(d x) = x/y^2)$
    + $display((d y)/(d x) = (x^2 + 1)/y^2)$
  ])
]

== When the $y$ side gives $ln abs(y)$

Very often the $y$ side is $display(integral 1/y dif y = ln abs(y) + C)$. Then we must undo the logarithm and remove the absolute value. Follow every step the first time.

#example("6.4", [The equation $display((d y)/(d x)) = 2x y$])[
  #grid(columns: (1fr, 35%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  Find the general solution of $display((d y)/(d x)) = 2x y$.

  #sol[ *Separate* (divide by $y$, so $y != 0$): $display(1/y) dif y = 2x dif x$.
  \
  *Integrate:* $display(integral 1/y dif y = integral 2x dif x)$:
  $ ln abs(y) = x^2 + C. $
  *Undo the logarithm:* raise $e$ to both sides:
  $ abs(y) = e^(x^2 + C) = e^C e^(x^2). $]
  ], fig("p06_family", width: 100%, caption: [$y = A e^(x^2)$ for $A = plus.minus 0.5, plus.minus 1, plus.minus 2$ (dots at $(0, A)$), and $A = 0$ (red).]))
  *Remove the absolute value:* $abs(y) = e^C e^(x^2)$ means $y = e^C e^(x^2)$ or $y = -e^C e^(x^2)$. Write $A = plus.minus e^C$. Then $y = A e^(x^2)$, where $A$ is any constant except $0$ (since $e^C > 0$).
  \
  *The lost solution:* we divided by $y$. The constant function $y = 0$ is also a solution, since both sides are $0$. It is exactly the case $A = 0$. So the general solution is
  $ y = A e^(x^2), quad "for any constant" A. $
  *Check:* $display(d/(d x)) [A e^(x^2)] = A e^(x^2) dot 2x = 2x y$. #sym.checkmark
]

#keybox(title: [Shortcut after $ln abs(y)$])[
  From $ln abs(y) = G(x) + C$ you get $y = A e^(G(x))$, where $A = plus.minus e^C$. If $y = 0$ is a solution, $A = 0$ is allowed too, so $A$ can be any constant. The same works for $ln abs(y - b)$: it gives $y = b + A e^(G(x))$. Note that $e^(G(x) + C)$ is $e^C e^(G(x))$, a *product*, not $e^(G(x)) + C$.
]

#example("6.5", [Two more with $ln abs(dots.h)$])[
  Find the general solution. (a) $display((d y)/(d x)) = y cos x$ #h(2em) (b) $display((d y)/(d x)) = x(y - 2)$

  #sol[ (a) Separate: $display(1/y) dif y = cos x dif x$. Integrate: $ln abs(y) = sin x + C$. Then $abs(y) = e^C e^(sin x)$, so $y = A e^(sin x)$ with $A = plus.minus e^C$. The lost solution $y = 0$ is $A = 0$. So $y = A e^(sin x)$ for any constant $A$.
  \
  (b) Separate: $display(1/(y - 2)) dif y = x dif x$. Integrate (the $y$ side is $ln abs(y - 2)$, by the substitution $u = y - 2$):
  $ ln abs(y - 2) = x^2/2 + C. $
  Then $abs(y - 2) = e^C e^(x^2/2)$, so $y - 2 = A e^(x^2/2)$ with $A = plus.minus e^C$. We divided by $y - 2$, so the constant solution $y = 2$ may be lost; it is the case $A = 0$. The general solution is
  $ y = 2 + A e^(x^2/2), quad "for any constant" A. $]
]

#check("6.3", breakable: false)[
  Find the general solution. Explain the absolute value step, and say what happens to any lost constant solution.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $display((d y)/(d x)) = 3y$
    + $display((d y)/(d x)) = x^2 y$
  ],
  [
    #set enum(start: 3)
    + $display((d y)/(d x)) = (y + 1) sin x$
    + $display((d y)/(d x)) = x y + 2x$
  ])
]

== Other $y$ sides: $e^y$ and $display(1/(1 + y^2))$

The $y$ side can give other basic integrals from Handout 6. Two common ones are $integral e^y dif y = e^y + C$ and $display(integral 1/(1 + y^2) dif y = arctan y + C)$.

#example("6.6", [Exponentials and arctangent])[
  Find the general solution. (a) $display((d y)/(d x)) = e^(x - y)$ #h(2em) (b) $display((d y)/(d x)) = x(1 + y^2)$

  #sol[ (a) Write $e^(x - y) = e^x e^(-y)$. Multiply both sides by $e^y$ and by $dif x$: $e^y dif y = e^x dif x$. Integrate:
  $ e^y = e^x + C. $
  Take $ln$ of both sides: $y = ln(e^x + C)$, for $x$ where $e^x + C > 0$. No solution is lost: we multiplied by $e^y$, which is never $0$.
  \
  (b) Divide by $1 + y^2$, which is never $0$, so nothing is lost: $display(1/(1 + y^2)) dif y = x dif x$. Integrate:
  $ arctan y = x^2/2 + C, quad "so" quad y = tan(x^2/2 + C). $
  *Check (a):* $display(d/(d x)) ln(e^x + C) = display(e^x/(e^x + C))$, and $e^(x - y) = display(e^x/e^y) = display(e^x/(e^x + C))$. #sym.checkmark]
]

#check("6.4", breakable: false)[
  Find the general solution. Solve for $y$ where you can.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $display((d y)/(d x)) = e^(2x - y)$
    + $display((d y)/(d x)) = x e^(-y)$
  ],
  [
    #set enum(start: 3)
    + $display((d y)/(d x)) = 1 + y^2$
    + $display((d y)/(d x) = (cos x)/(sin y))$ #h(0.5em) (leave it implicit)
  ])
]

#warnbox[
  - *Adding $C$ too late.* $ln abs(y) = x^2$, so $y = e^(x^2) + C$ is wrong. Put $+ C$ in when you integrate: $ln abs(y) = x^2 + C$ gives $y = A e^(x^2)$.
  - *Treating $e^(x^2 + C)$ as $e^(x^2) + C$.* By a rule of exponents, $e^(x^2 + C) = e^C e^(x^2)$, a constant *times* $e^(x^2)$.
  - *Splitting a sum.* $display((d y)/(d x)) = x + y$ is not separable. You cannot move $y$ to the left as "$dif y - y = x dif x$".
  - *Dropping the absolute value* in $integral display(1/y) dif y = ln abs(y) + C$, or forgetting the $plus.minus$ when it is removed.
  - *Losing a constant solution.* After dividing by $h(y)$, check each $y = c$ with $h(c) = 0$. Say whether it is in the family or must be added.
  - *Square roots.* $y^2 = x^2 + C$ does not give $y = x + sqrt(C)$. It gives $y = plus.minus sqrt(x^2 + C)$.
]

#practice(6)[
  + Which equations are separable? Write each separable one as $g(x) dot h(y)$. \
    (a) $display((d y)/(d x)) = x y^3$ #h(1em) (b) $display((d y)/(d x)) = x^2 + y$ #h(1em) (c) $display((d y)/(d x)) = y e^x + e^x$ #h(1em) (d) $display((d y)/(d x)) = cos(x + y)$
  #block(breakable: false)[In Problems 2 to 11, find the general solution. Solve for $y$ when you can, and name any lost constant solution.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
  #set enum(start: 2)
  + $display((d y)/(d x) = x^2/y)$
  + $display((d y)/(d x)) = 5y$
  + $display((d y)/(d x)) = -2x y^2$
  + $display((d y)/(d x) = y/x)$
  + $display((d y)/(d x)) = 4 - y$
  ],
  [
  #set enum(start: 7)
  + $display((d y)/(d x)) = e^(x + y)$
  + $display((d y)/(d x) = (sec^2 x)/y)$
  + $display((d y)/(d x)) = 2x(1 + y^2)$
  + $display((d y)/(d x) = (1 + y^2)/x)$
  + $display((d y)/(d x)) = x y - x$
  ])]
  #set enum(start: 12)
  + #block(breakable: false)[*AP style.* Which is the general solution of $display((d y)/(d x)) = y^2 cos x$ for $y != 0$?
    #choices2([$y = display(-1/(sin x + C))$], [$y = display(-1/(sin x)) + C$], [$y = A e^(sin x)$], [$y = display(1/(cos x + C))$])]
  + Find the general solution of $display((d y)/(d x)) = x sqrt(y)$ for $y > 0$. (Hint: $integral y^(-1/2) dif y = 2 y^(1/2) + C$.) The constant function $y = 0$ also solves the equation. Why does the method miss it?
  + *Find the error.* A student solves $display((d y)/(d x)) = 2x y$ like this: "$ln abs(y) = x^2$, so $y = e^(x^2) + C$." Explain the two errors and give the correct general solution.
]
