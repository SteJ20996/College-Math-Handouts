#import "tpl.typ": *

#lesson(4, [Partial Fractions, Long Division, and Choosing a Technique], [Goal: divide first when the top's degree is too big, factor the bottom before splitting, spot bottoms that do not factor, and choose a technique for any integral in Handout 6 and this handout.], newpage: false)

== When the top is too big: divide first

Partial fractions need the degree of the top to be *less than* the degree of the bottom. The reason: a sum such as $display(A/(x - 1) + B/(x + 1))$ always adds up to a fraction whose top has degree at most $1$ over a bottom of degree $2$. So a fraction like $display((x^2 + 1)/(x^2 - 1))$ can never be written this way.

#grid(columns: (1fr, 34%), column-gutter: 14pt, align: horizon, [
#set par(justify: false)
In Lesson 12 of Handout 6 you met the cure: *long division*. It writes
$ "top"/"bottom" = "quotient" + "remainder"/"bottom", $
and the remainder always has a smaller degree than the bottom. The quotient is a polynomial, which is easy to integrate. Then use partial fractions on the last fraction.

The graph shows what the division means for $display((x^2 + 1)/(x^2 - 1) = 1 + 2/(x^2 - 1))$ (Example 4.1). Far from the origin the graph is close to the quotient, the line $y = 1$. The shaded gap is the remainder part.
], fig("p04_divide", width: 100%, caption: [The graph of $y = display((x^2 + 1)/(x^2 - 1))$ and the line $y = 1$.]))

#example("4.1", [Same degree on top and bottom])[
  Find $integral display((x^2 + 1)/(x^2 - 1)) dif x$.

  #sol[ Both degrees are $2$, so divide: $x^2 div x^2 = 1$, and $1 dot (x^2 - 1) = x^2 - 1$. Subtract: $(x^2 + 1) - (x^2 - 1) = 2$. So
  $ (x^2 + 1)/(x^2 - 1) = 1 + 2/(x^2 - 1). $
  Next, $2 = A(x + 1) + B(x - 1)$. At $x = 1$: $2 = 2A$, so $A = 1$. At $x = -1$: $2 = -2B$, so $B = -1$.
  $ integral (x^2 + 1)/(x^2 - 1) dif x = integral (1 + 1/(x - 1) - 1/(x + 1)) dif x = x + ln abs((x - 1)/(x + 1)) + C. $]
]

#example("4.2", [A cubic on top])[
  Find (a) $integral display(x^3/(x^2 - 4)) dif x$ #h(1em) (b) $integral display((2x^2 + x)/(x^2 - 1)) dif x$.

  #sol[ (a) Divide: $x^3 div x^2 = x$, and $x(x^2 - 4) = x^3 - 4x$. Subtract: $x^3 - (x^3 - 4x) = 4x$. The remainder $4x$ has degree $1 < 2$, so stop:
  $ x^3/(x^2 - 4) = x + (4x)/(x^2 - 4). $
  Then $4x = A(x + 2) + B(x - 2)$. At $x = 2$: $8 = 4A$, so $A = 2$. At $x = -2$: $-8 = -4B$, so $B = 2$.
  $ integral x^3/(x^2 - 4) dif x = integral (x + 2/(x - 2) + 2/(x + 2)) dif x = x^2/2 + 2 ln abs(x - 2) + 2 ln abs(x + 2) + C. $
  (b) Divide: $2x^2 div x^2 = 2$, and $2(x^2 - 1) = 2x^2 - 2$. Subtract: $(2x^2 + x) - (2x^2 - 2) = x + 2$. So
  $ (2x^2 + x)/(x^2 - 1) = 2 + (x + 2)/(x^2 - 1). $
  Then $x + 2 = A(x + 1) + B(x - 1)$. At $x = 1$: $3 = 2A$, so $A = display(3/2)$. At $x = -1$: $1 = -2B$, so $B = -display(1/2)$.
  $ integral (2x^2 + x)/(x^2 - 1) dif x = 2x + 3/2 ln abs(x - 1) - 1/2 ln abs(x + 1) + C. $]
]

#check("4.1")[
  #block(breakable: false)[
  Divide first, then use partial fractions.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt,
  [
    #set enum(start: 1)
    + $integral display(x^2/(x^2 - 1)) dif x$
  ],
  [
    #set enum(start: 2)
    + $integral display((x^2 + x + 1)/(x^2 + x)) dif x$
  ])
  ]
  #grid(columns: (1fr, 1fr), column-gutter: 16pt,
  [
    #set enum(start: 3)
    + $integral display((x^3 + x)/(x^2 - 1)) dif x$
  ],
  [
    #set enum(start: 4)
    + $integral display((x^3 - 3x + 1)/(x^2 - x)) dif x$
  ])
]

== Factor the bottom first

Before you set up partial fractions, the bottom must be written as a product of linear factors. Three habits help:
- *Take out a common factor first.* $x^3 - 4x = x(x^2 - 4) = x(x - 2)(x + 2)$.
- *Factor a quadratic* $x^2 + b x + c$ by finding two numbers that multiply to $c$ and add to $b$: $x^2 - 5x + 6 = (x - 2)(x - 3)$.
- *When the $x^2$ term has a number in front,* try factors like $(2x - 1)(x + 1)$, and check by expanding: $2x^2 + 2x - x - 1 = 2x^2 + x - 1$. #sym.checkmark

A factor such as $2x - 1$ is still linear. Its root is $x = display(1/2)$, and with $u = 2x - 1$, $dif u = 2 dif x$:
$ integral A/(2x - 1) dif x = A/2 ln abs(2x - 1) + C. $

#example("4.3", [Bottoms that need factoring])[
  Find (a) $integral display(1/(x^2 - 5x + 6)) dif x$ #h(0.8em) (b) $integral display(3/(2x^2 + x - 1)) dif x$ #h(0.8em) (c) $integral display(8/(x^3 - 4x)) dif x$.

  #sol[ (a) $x^2 - 5x + 6 = (x - 2)(x - 3)$, and $1 = A(x - 3) + B(x - 2)$. At $x = 2$: $1 = -A$, so $A = -1$. At $x = 3$: $B = 1$.
  $ integral 1/(x^2 - 5x + 6) dif x = -ln abs(x - 2) + ln abs(x - 3) + C = ln abs((x - 3)/(x - 2)) + C. $
  (b) $2x^2 + x - 1 = (2x - 1)(x + 1)$, and $3 = A(x + 1) + B(2x - 1)$. At $x = display(1/2)$: $3 = display(3/2) A$, so $A = 2$. At $x = -1$: $3 = -3B$, so $B = -1$.
  $ integral (2/(2x - 1) - 1/(x + 1)) dif x = 2/2 ln abs(2x - 1) - ln abs(x + 1) + C = ln abs(2x - 1) - ln abs(x + 1) + C. $
  (c) $x^3 - 4x = x(x - 2)(x + 2)$, and $8 = A(x - 2)(x + 2) + B x(x + 2) + D x(x - 2)$.
  - $x = 0$: $8 = -4A$, so $A = -2$. #h(0.8em) $x = 2$: $8 = 8B$, so $B = 1$. #h(0.8em) $x = -2$: $8 = 8D$, so $D = 1$.
  $ integral 8/(x^3 - 4x) dif x = -2 ln abs(x) + ln abs(x - 2) + ln abs(x + 2) + C = ln abs((x^2 - 4)/x^2) + C. $]
]

#check("4.2")[
  #block(breakable: false)[
  Factor the bottom, then find the integral.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt,
  [
    #set enum(start: 1)
    + $integral display(1/(x^2 + 3x + 2)) dif x$
  ],
  [
    #set enum(start: 2)
    + $integral display(x/(x^2 - 5x + 6)) dif x$
  ])
  ]
  #grid(columns: (1fr, 1fr), column-gutter: 16pt,
  [
    #set enum(start: 3)
    + $integral display(5/(2x^2 - x - 3)) dif x$
  ],
  [
    #set enum(start: 4)
    + $integral display((x + 6)/(x^3 - x^2 - 6x)) dif x$
  ])
]

== When the bottom does not factor

Some quadratics have no real roots, so they do not split into linear factors. Examples are $x^2 + 1$, $x^2 + 4$, and $x^2 + 4x + 5$. A quick test for $a x^2 + b x + c$: if $b^2 - 4 a c < 0$, there are no real roots and no linear factors. For such a bottom, partial fractions is the wrong tool. Use what you learned in Handout 6:
- If the *top is the derivative of the bottom* (or a constant times it), use $u = "bottom"$. The answer is a logarithm.
- If the top is a number, *complete the square* (Lesson 12 of Handout 6) and use the arctan form $display(integral 1/(u^2 + a^2) dif u = 1/a arctan(u/a) + C)$.

#example("4.4", [Does the bottom factor? Then look at the top])[
  #set par(justify: false)
  Find (a) $integral display(1/(x^2 + 4x + 3)) dif x$ #h(0.8em) (b) $integral display(1/(x^2 + 4x + 5)) dif x$ #h(0.8em) (c) $integral display((2x + 4)/(x^2 + 4x + 5)) dif x$ \ (d) $integral display((x + 3)/(x^2 + 1)) dif x$.

  #sol[ (a) $x^2 + 4x + 3 = (x + 1)(x + 3)$ factors, so use partial fractions: $1 = A(x + 3) + B(x + 1)$. At $x = -1$: $A = display(1/2)$. At $x = -3$: $B = -display(1/2)$.
  $ integral 1/(x^2 + 4x + 3) dif x = 1/2 ln abs(x + 1) - 1/2 ln abs(x + 3) + C = 1/2 ln abs((x + 1)/(x + 3)) + C. $
  (b) Here $b^2 - 4 a c = 16 - 20 < 0$, so it does not factor. Complete the square: $x^2 + 4x + 5 = (x + 2)^2 + 1$. With $u = x + 2$:
  $ integral 1/((x + 2)^2 + 1) dif x = arctan(x + 2) + C. $
  (c) The top is the derivative of the bottom: $display(dif/(dif x)) (x^2 + 4x + 5) = 2x + 4$. With $u = x^2 + 4x + 5$:
  $ integral (2x + 4)/(x^2 + 4x + 5) dif x = ln(x^2 + 4x + 5) + C. $
  No absolute value is needed, because $(x + 2)^2 + 1 > 0$ for every $x$.
  \
  (d) The bottom $x^2 + 1$ does not factor. But a fraction can always be split over its *top*, keeping the same bottom in each piece: $display((x + 3)/(x^2 + 1) = x/(x^2 + 1) + 3/(x^2 + 1))$. The first piece is a substitution with $u = x^2 + 1$, $x dif x = display(1/2) dif u$. The second piece is a basic arctan rule.
  $ integral (x + 3)/(x^2 + 1) dif x = 1/2 ln(x^2 + 1) + 3 arctan x + C. $]
]

#check("4.3")[
  #block(breakable: false)[
  Decide whether the bottom factors, then find the integral.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt,
  [
    #set enum(start: 1)
    + $integral display(1/(x^2 + 9)) dif x$
  ],
  [
    #set enum(start: 2)
    + $integral display((4x)/(x^2 + 9)) dif x$
  ])
  ]
  #grid(columns: (1fr, 1fr), column-gutter: 16pt,
  [
    #set enum(start: 3)
    + $integral display(1/(x^2 + 2x - 15)) dif x$
  ],
  [
    #set enum(start: 4)
    + $integral display(1/(x^2 + 2x + 2)) dif x$
  ])
]

== Choosing a technique

You now have many tools for integrals. Before you start, ask these questions in order. The first *yes* usually gives the fastest method.

#keybox(title: "Decision chart: which technique?")[
  + *Basic rule?* Powers, $display(1/x)$, $e^x$, the trig forms, $display(1/(1 + x^2))$, $display(1/sqrt(1 - x^2))$, or a short rewrite (expand, split over a one-term bottom). #h(0.3em) $->$ Use the rule.
  + *An inside function whose derivative is also a factor?* (One case: the top is the derivative of the bottom.) #h(0.3em) $->$ *$u$-substitution* (Handout 6).
  + *A polynomial over a polynomial, with degree of top $>=$ degree of bottom?* #h(0.3em) $->$ *Long division* first, then come back to this list for the remainder.
  + *A polynomial over a polynomial whose bottom factors into distinct linear factors?* #h(0.3em) $->$ *Partial fractions* (Lesson 3).
  + *A number over a quadratic that does not factor* (or over its square root)? #h(0.3em) $->$ *Complete the square*, then arctan or arcsin (Handout 6).
  + *A product of two different kinds of functions,* such as $x e^x$, $x sin x$, $x^2 ln x$, or a lone $ln x$ or $arctan x$? #h(0.3em) $->$ *Integration by parts* (Lessons 1 and 2).
]

#example("4.5", [Look-alikes, sorted])[
  #set par(justify: false)
  Name a technique, then find the integral.
  \
  (a) $integral display(x/(x^2 - 1)) dif x$ #h(1em) (b) $integral display(1/(x^2 - 1)) dif x$ #h(1em) (c) $integral display(1/(x^2 + 1)) dif x$ #h(1em) (d) $integral display(x^2/(x^2 + 1)) dif x$ #h(1em) (e) $integral x e^x dif x$

  #sol[ (a) *Substitution:* $u = x^2 - 1$, $x dif x = display(1/2) dif u$. The answer is $display(1/2) ln abs(x^2 - 1) + C$. (Partial fractions also works, but takes longer.)
  \
  (b) *Partial fractions* (Example 3.3(b)): $display(1/2) ln abs(display((x - 1)/(x + 1))) + C$.
  \
  (c) *Basic rule:* $arctan x + C$.
  \
  (d) *Long division:* $x^2 = (x^2 + 1) - 1$, so the integrand is $1 - display(1/(x^2 + 1))$, and the answer is $x - arctan x + C$.
  \
  (e) *Integration by parts* with $u = x$, $dif v = e^x dif x$: the answer is $x e^x - e^x + C$.]
]

The next example shows where this lesson meets differential equations (Handout 7). When the right side of $display((dif y)/(dif t))$ has *only* $t$ in it, solving the equation is just finding an antiderivative and then using the initial condition.

#example("4.6", [A differential equation that is just an integral])[
  Find the solution $y = f(t)$ of $display((dif y)/(dif t) = 1/((t + 1)(t + 2)))$ with $y(0) = 0$, for $t >= 0$. What happens to $y$ as $t -> oo$?

  #sol[ Split: $1 = A(t + 2) + B(t + 1)$. At $t = -1$: $A = 1$. At $t = -2$: $B = -1$. So
  $ y = integral (1/(t + 1) - 1/(t + 2)) dif t = ln abs(t + 1) - ln abs(t + 2) + C. $
  Use $y(0) = 0$: $0 = ln 1 - ln 2 + C$, so $C = ln 2$. For $t >= 0$ both $t + 1$ and $t + 2$ are positive, so
  $ y = ln(t + 1) - ln(t + 2) + ln 2 = ln((2(t + 1))/(t + 2)). $
  As $t -> oo$, $display((2(t + 1))/(t + 2) -> 2)$ (Handout 1, limits at infinity), so $y -> ln 2 approx 0.693$.]
]

#check("4.4")[
  #block(breakable: false)[
  Name a technique, then find the integral or solve.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt,
  [
    + $integral display((x + 1)/(x^2 + 2x + 5)) dif x$
  ],
  [
    #set enum(start: 2)
    + $integral display(3/(x^2 + x - 2)) dif x$
  ])
  ]
  #grid(columns: (1fr, 1fr), column-gutter: 16pt,
  [
    #set enum(start: 3)
    + $integral display(x^2/(x + 1)) dif x$
  ],
  [
    #set enum(start: 4)
    + $integral x ln x dif x$
  ])
  #set enum(start: 5)
  + Solve $display((dif y)/(dif x) = 2/(x^2 - 1))$ with $y(2) = 0$, for $x > 1$.
]

#warnbox[
  - *Splitting before dividing.* $display((x^2 + 1)/(x^2 - 1))$ is not $display(A/(x - 1) + B/(x + 1))$ for any numbers $A$ and $B$. When the top's degree is not smaller, divide first.
  - *Dropping the quotient.* After the division, the quotient (such as the $1$ in $1 + display(2/(x^2 - 1))$) must be integrated too.
  - *Partial fractions on a bottom that does not factor.* $x^2 + 1$ has no linear factors; use arctan or a substitution.
  - *The factor $2x - 1$.* $integral display(2/(2x - 1)) dif x = ln abs(2x - 1) + C$, not $2 ln abs(2x - 1) + C$. Divide by the $2$ from $dif u = 2 dif x$.
  - *Doing it the long way.* When the top is the derivative of the bottom, a substitution gives the log at once: $integral display((2x)/(x^2 - 1)) dif x = ln abs(x^2 - 1) + C$.
]

#practice(4)[
  #block(breakable: false)[Find each integral in Problems 1 to 9.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
  + $integral display((x^2 + 3)/(x^2 - 1)) dif x$
  + $integral display(x^2/(x^2 - 4)) dif x$
  + $integral display((x^3 + 2)/(x^2 - 1)) dif x$
  + $integral display(1/(x^2 - 7x + 12)) dif x$
  + $integral display((6x)/(2x^2 + x - 1)) dif x$
  ],
  [
  #set enum(start: 6)
  + $integral display((x^2 + 2x + 4)/(x^3 - 4x)) dif x$
  + $integral display(1/(x^2 + 6x + 10)) dif x$
  + $integral display((x + 3)/(x^2 + 6x + 10)) dif x$
  + $integral display((x + 3)/(x^2 + 6x + 8)) dif x$ #h(0.3em) (Two ways.)
  ])]
  #set enum(start: 10)
  + Evaluate $integral_2^3 display(x^2/(x^2 - 1)) dif x$.
  + Evaluate $integral_1^2 display((3x + 2)/(x^2 + 2x)) dif x$. Write the answer as one logarithm.
  + Solve $display((dif y)/(dif t) = 2/(t^2 + 4t + 3))$ with $y(0) = 0$, for $t >= 0$. Then find $display(lim_(t -> oo) y(t))$.
  + #block(breakable: false, width: 100%)[*AP style.* Which integral is best found with partial fractions?
    #choices2([$integral display((2x)/(x^2 + 4)) dif x$], [$integral display(1/(x^2 + 4)) dif x$], [$integral display(1/(x^2 - 4)) dif x$], [$integral x e^(2x) dif x$])]
  + #block(breakable: false, width: 100%)[*AP style.* $integral_3^5 display(x^2/(x^2 - 4)) dif x = $
    #choices2([$2 + ln display(15/7)$], [$2 + ln display(7/15)$], [$ln display(15/7)$], [$2 + 4 ln display(15/7)$])]
]
