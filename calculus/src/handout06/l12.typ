#import "tpl.typ": *

#lesson(12, [Long Division, Completing the Square, and Choosing a Method], [Goal: rewrite fractions by long division or by completing the square so that a basic rule or a substitution applies, and choose a method for any integral in this handout.], newpage: false)

== Divide first

A fraction of two polynomials, such as $display((x^2 + 1)/(x + 1))$, cannot be split term by term, because the bottom has two terms. If the *degree* (highest power) of the top is *at least* the degree of the bottom, divide first. Long division writes
$ "top"/"bottom" = "quotient" + "remainder"/"bottom", $
and the remainder has a smaller degree than the bottom. The quotient is a polynomial, and the last fraction usually gives a logarithm.

#example("12.1", [Dividing by a linear bottom])[
  Find $integral display((x^2 + 1)/(x + 1)) dif x$.

  #sol[ Divide $x^2 + 1$ by $x + 1$:
  + $x^2 div x = x$. Multiply: $x(x + 1) = x^2 + x$. Subtract: $(x^2 + 1) - (x^2 + x) = -x + 1$.
  + $-x div x = -1$. Multiply: $-1(x + 1) = -x - 1$. Subtract: $(-x + 1) - (-x - 1) = 2$.
  The quotient is $x - 1$ and the remainder is $2$, so $x^2 + 1 = (x + 1)(x - 1) + 2$. For the last term use $u = x + 1$, $dif u = dif x$:
  $ integral (x^2 + 1)/(x + 1) dif x = integral (x - 1 + 2/(x + 1)) dif x = x^2/2 - x + 2 ln abs(x + 1) + C. $]
]

#example("12.2", [A cubic on top])[
  Find $integral display((x^3 - x + 2)/(x - 1)) dif x$.

  #set par(justify: false)
  #sol[ Divide: $x^3 div x = x^2$, and $x^2 (x - 1) = x^3 - x^2$; subtracting leaves $x^2 - x + 2$. Next, $x^2 div x = x$, and $x(x - 1) = x^2 - x$; subtracting leaves $2$. *Check:* $(x - 1)(x^2 + x) + 2 = x^3 - x + 2$. #sym.checkmark So
  $ integral (x^3 - x + 2)/(x - 1) dif x = integral (x^2 + x + 2/(x - 1)) dif x = x^3/3 + x^2/2 + 2 ln abs(x - 1) + C. $]
]

#tipbox(title: "A shortcut: add and subtract")[
  When the top and bottom have the same degree, you can often split by adding and subtracting: $display(x/(x + 2) = (x + 2 - 2)/(x + 2) = 1 - 2/(x + 2))$.
]

#check("12.1")[
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $integral display(x/(x + 1)) dif x$
    + $integral display((2x + 5)/(x + 1)) dif x$
  ],
  [
    #set enum(start: 3)
    + $integral display((x^2 + 3x + 1)/(x + 2)) dif x$
    + $integral display(x^2/(x^2 + 1)) dif x$ #h(1em) (Hint: $x^2 = (x^2 + 1) - 1$.)
  ])
]

== Integrals that give an inverse tangent

In Lesson 8 you met $display(integral 1/(1 + x^2) dif x = arctan x + C)$ and $display(integral 1/sqrt(1 - x^2) dif x = arcsin x + C)$. With a number other than $1$, a substitution gives a more general rule.

*Where the rule comes from.* For $a > 0$, factor out $a^2$: $x^2 + a^2 = a^2 (u^2 + 1)$ with $u = display(x/a)$. Then $dif u = display(1/a) dif x$, so $dif x = a dif u$, and
$ integral 1/(x^2 + a^2) dif x = integral (a dif u)/(a^2 (u^2 + 1)) = 1/a arctan u + C = 1/a arctan(x/a) + C. $

#keybox(title: "Inverse tangent and inverse sine forms")[
  For a number $a > 0$:
  $ integral 1/(x^2 + a^2) dif x = 1/a arctan(x/a) + C, quad quad integral 1/sqrt(a^2 - x^2) dif x = arcsin(x/a) + C. $
  Note the $display(1/a)$ in front of the arctan. The arcsin form has no such factor.
]

#example("12.3", [Using the forms])[
  Find (a) $integral display(1/(x^2 + 9)) dif x$ #h(1.5em) (b) $integral display(1/(4x^2 + 1)) dif x$ #h(1.5em) (c) $integral display(1/sqrt(4 - x^2)) dif x$.

  #sol[ (a) $a = 3$: $display(integral 1/(x^2 + 9) dif x = 1/3 arctan(x/3) + C)$.
  \
  (b) Here $4x^2 = (2x)^2$. Let $u = 2x$, so $dif x = display(1/2) dif u$:
  $display(integral 1/(u^2 + 1) dot 1/2 dif u = 1/2 arctan(2x) + C)$.
  \
  (c) $a = 2$: $display(integral 1/sqrt(4 - x^2) dif x = arcsin(x/2) + C)$.]
]

#check("12.2")[
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $integral display(1/(x^2 + 16)) dif x$
    + $integral display(1/(9x^2 + 1)) dif x$
  ],
  [
    #set enum(start: 3)
    + $integral display(1/sqrt(25 - x^2)) dif x$
    + $integral_0^2 display(1/(x^2 + 4)) dif x$
  ])
]

== Completing the square

#grid(columns: (1fr, 36%), column-gutter: 16pt, align: horizon, [
The bottom of $display(1/(x^2 + 4x + 5))$ does not factor. *Completing the square* writes it as a square plus a number: take half of the #box[$x$-coefficient], square it, then add and subtract it.
$ x^2 + 4x + 5 = (x^2 + 4x + 4) - 4 + 5 = (x + 2)^2 + 1. $
Now $u = x + 2$ turns the bottom into $u^2 + 1$. The new graph is the graph of $display(1/(x^2 + 1))$ moved $2$ units left.
], fig("n12_shift", width: 100%, caption: [The dashed graph moved $2$ units left gives the blue graph.]))

#example("12.4", [Completing the square, arctan form])[
  Find (a) $integral display(1/(x^2 + 4x + 5)) dif x$ #h(2em) (b) $integral display(1/(x^2 - 6x + 13)) dif x$.

  #sol[ (a) $x^2 + 4x + 5 = (x + 2)^2 + 1$. Let $u = x + 2$, so $dif u = dif x$:
  $ integral 1/((x + 2)^2 + 1) dif x = integral 1/(u^2 + 1) dif u = arctan u + C = arctan(x + 2) + C. $
  (b) Half of $-6$ is $-3$, and $(-3)^2 = 9$: $x^2 - 6x + 13 = (x^2 - 6x + 9) - 9 + 13 = (x - 3)^2 + 4$. Let $u = x - 3$, and use the form with $a = 2$:
  $ integral 1/((x - 3)^2 + 4) dif x = integral 1/(u^2 + 4) dif u = 1/2 arctan(u/2) + C = 1/2 arctan((x - 3)/2) + C. $]
]

#example("12.5", [A minus sign on $x^2$: arcsin form])[
  Find $integral display(1/sqrt(-x^2 + 2x + 3)) dif x$.

  #sol[ Take out the minus sign from the $x$ terms, then complete the square inside:
  $ -x^2 + 2x + 3 = -(x^2 - 2x) + 3 = -(x^2 - 2x + 1) + 1 + 3 = 4 - (x - 1)^2. $
  (The minus sign in front makes the $+1$ inside a $-1$, so add $1$ outside.) Let $u = x - 1$, $a = 2$:
  $ integral 1/sqrt(4 - (x - 1)^2) dif x = integral 1/sqrt(4 - u^2) dif u = arcsin(u/2) + C = arcsin((x - 1)/2) + C. $]
]

#check("12.3")[
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + Complete the square: $x^2 + 2x + 10$.
    + $integral display(1/(x^2 + 2x + 2)) dif x$
    + $integral display(1/(x^2 - 4x + 8)) dif x$
  ],
  [
    #set enum(start: 4)
    + $integral display(1/sqrt(-x^2 + 4x - 3)) dif x$
    + $integral display((x + 2)/(x^2 + 4x + 5)) dif x$ #h(1em) (Look at the top.)
  ])
]

== Choosing a method

Many integrals look alike but need different methods. Before you start, ask the questions below in order.

#keybox(title: "Decision guide: which method?")[
  + *Is it a basic rule?* Powers, $display(1/x)$, $e^x$, the six trig forms, $display(1/(1 + x^2))$, $display(1/sqrt(1 - x^2))$ (Lesson 8). Use the rule.
  + *Can you rewrite it?* Expand a product, split a fraction with a *one-term* bottom, change roots to powers, or use an identity. Then use the rules.
  + *Is there an inside function whose derivative is also a factor* (up to a constant)? Use *substitution*. If the top is the derivative of the bottom, the answer is a $ln$.
  + *Is it a polynomial over a polynomial, with the degree of the top at least the degree of the bottom?* *Divide first*.
  + *Is it $1$ over a quadratic that does not factor, or $1$ over the square root of one?* *Complete the square*, then use the arctan or arcsin form.
]

#example("12.6", [Four look-alikes])[
  Find (a) $integral (x^2 + 1)^2 dif x$ #h(1em) (b) $integral display(x/(x^2 + 1)) dif x$ #h(1em) (c) $integral display(1/(x^2 + 1)) dif x$ #h(1em) (d) $integral display(x^3/(x^2 + 1)) dif x$.

  #sol[ (a) *Rewrite* (expand): $(x^2 + 1)^2 = x^4 + 2x^2 + 1$, so the integral is $display(x^5/5 + (2x^3)/3) + x + C$.
  \
  (b) *Substitution:* $u = x^2 + 1$, $x dif x = display(1/2) dif u$. The integral is $display(1/2) ln(x^2 + 1) + C$.
  \
  (c) *Basic rule:* $arctan x + C$.
  \
  (d) *Divide first:* $x^3 = x(x^2 + 1) - x$, so $display(x^3/(x^2 + 1) = x - x/(x^2 + 1))$. By part (b), the integral is $display(x^2/2) - display(1/2) ln(x^2 + 1) + C$.]
]

#example("12.7", [A definite integral])[
  Evaluate $integral_(-2)^(-1) display(1/(x^2 + 4x + 5)) dif x$.

  #sol[ From Example 12.4, $x^2 + 4x + 5 = (x + 2)^2 + 1$. Let $u = x + 2$. When $x = -2$, $u = 0$. When $x = -1$, $u = 1$.
  $ integral_(-2)^(-1) 1/((x + 2)^2 + 1) dif x = integral_0^1 1/(u^2 + 1) dif u = lr([arctan u])_0^1 = pi/4 - 0 = pi/4. $]
]

#check("12.4")[
  Name a method, then find the integral.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $integral display((x + 1)^2/x) dif x$
    + $integral display((2x + 1)/(x^2 + x + 1)) dif x$
  ],
  [
    #set enum(start: 3)
    + $integral display(1/(x^2 + 6x + 10)) dif x$
    + $integral_1^2 display(x^2/(x + 1)) dif x$
  ])
]

#warnbox[
  - *Arctan for the wrong fraction.* $integral display(x/(x^2 + 1)) dif x = display(1/2) ln(x^2 + 1) + C$, not an arctan. Look at the top first.
  - *Splitting over a sum in the bottom.* $display(1/(x^2 + 4))$ is not $display(1/x^2 + 1/4)$. A fraction can be split only over a one-term bottom.
  - *Dropping the remainder.* $display((x^2 + 1)/(x + 1))$ is $x - 1 + display(2/(x + 1))$, not $x - 1$.
  - *Forgetting the $display(1/a)$.* $integral display(1/(x^2 + 9)) dif x = display(1/3) arctan(display(x/3)) + C$, not $arctan(display(x/3)) + C$.
  - *Not balancing the square.* $x^2 - 6x + 13 = (x - 3)^2 + 4$, not $(x - 3)^2 + 13$. Subtract the $9$ that you added.
]

#practice(12)[
  #block(breakable: false)[Find each integral in Problems 1 to 10.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
  + $integral display((x + 3)/(x + 1)) dif x$
  + $integral display((x^2 - 4)/(x - 2)) dif x$
  ],
  [
  #set enum(start: 3)
  + $integral display((x^2 + x + 1)/(x - 1)) dif x$
  + $integral display(1/(x^2 + 25)) dif x$
  ])]
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
  #set enum(start: 5)
  + $integral display(1/sqrt(9 - x^2)) dif x$
  + $integral display(1/(x^2 + 2x + 5)) dif x$
  + $integral display(1/(x^2 - 8x + 17)) dif x$
  ],
  [
  #set enum(start: 8)
  + $integral display(1/sqrt(-x^2 - 2x + 8)) dif x$
  + $integral display((x^3 + 2x)/(x^2 + 1)) dif x$
  + $integral display((2x + 2)/(x^2 + 2x + 5)) dif x$
  ])
  #set enum(start: 11)
  + Evaluate $integral_0^1 display(x^2/(x^2 + 1)) dif x$.
  + Evaluate $integral_1^3 display(1/(x^2 - 2x + 5)) dif x$.
  + *AP style.* Evaluate $integral_0^1 display((x + 1)/(x^2 + 1)) dif x$. (Hint: split into two fractions with the same bottom.)
  + *AP style.* $integral display(1/(x^2 + 6x + 13)) dif x = $
    #choices2([$arctan(x + 3) + C$], [$display(1/2) arctan(display((x + 3)/2)) + C$], [$2 arctan(display((x + 3)/2)) + C$], [$ln abs(x^2 + 6x + 13) + C$])
]
