#import "tpl.typ": *

#lesson(3, [Integrating Rational Functions with Partial Fractions], [Goal: split a fraction whose bottom is a product of different linear factors into simpler fractions, and integrate each piece to a logarithm.], newpage: false)

== Adding fractions, and undoing it

A *rational function* is a fraction with a polynomial on top and a polynomial on the bottom, such as $display((5x + 1)/(x^2 + x - 2))$. In algebra you learned to add two fractions with a common bottom:
$ 2/(x - 1) + 3/(x + 2) = (2(x + 2) + 3(x - 1))/((x - 1)(x + 2)) = (5x + 1)/((x - 1)(x + 2)) = (5x + 1)/(x^2 + x - 2). $
Now read this line from right to left. The single fraction on the right is hard to integrate as it stands: the top is not the derivative of the bottom, and the bottom is not a square plus a number. But the two small fractions on the left are easy. Each one gives a logarithm (Handout 6):
$ integral (5x + 1)/(x^2 + x - 2) dif x = integral (2/(x - 1) + 3/(x + 2)) dif x = 2 ln abs(x - 1) + 3 ln abs(x + 2) + C. $
Splitting one fraction back into a sum of simpler fractions is called *partial fractions*. Each simple fraction is a *partial fraction*.

#defbox(title: "Words for this lesson")[
  - A *linear factor* is a factor of degree $1$, such as $x - 1$, $x + 2$, $x$, or $2x - 1$.
  - Factors are *distinct* when no factor appears twice. The bottom $(x - 1)(x + 2)$ has distinct linear factors. The bottom $(x - 2)^2$ does not: the factor $x - 2$ repeats.
  - The *degree* of a polynomial is its highest power. Partial fractions in this lesson need the degree of the top to be *less than* the degree of the bottom. (Lesson 4 shows what to do when it is not.)
]

#keybox(title: "The setup for partial fractions")[
  If the degree of the top is less than the degree of the bottom, and the bottom is a product of distinct linear factors, write one fraction for each factor, with an unknown number on top:
  $ (p(x))/((x - a)(x - b)) = A/(x - a) + B/(x - b) quad quad "and" quad quad (p(x))/((x - a)(x - b)(x - c)) = A/(x - a) + B/(x - b) + D/(x - c). $
  The numbers $A$, $B$, and $D$ are constants (not functions of $x$). We skip the letter $C$ because $C$ is saved for $+ C$.
]

On the AP exam, partial fractions only use bottoms like these: distinct linear factors. Repeated factors such as $(x - 2)^2$ and factors such as $x^2 + 1$ that do not split into linear factors are not part of this method here.

#check("3.1")[
  #grid(columns: (1fr, 1fr), column-gutter: 16pt,
  [
    #set enum(start: 1)
    + Add: $display(1/(x - 2) + 1/(x + 2))$.
  ],
  [
    #set enum(start: 2)
    + Add: $display(3/x - 1/(x + 1))$.
  ])
  #set enum(start: 3)
  + Write the form with $A$ and $B$ (do not find them): $display((2x + 1)/((x - 3)(x + 4)))$.
  + Factor the bottom, then write the form: $display(5/(x^2 - 9))$.
  + Which of these bottoms are products of *distinct linear factors*: $(x - 1)(x + 5)$, $(x - 2)^2$, $x^2 + 1$?
]

== Finding $A$ and $B$

To find the unknown numbers, first *multiply both sides by the bottom*. This clears every fraction. Then there are two ways to finish.

#keybox(title: "Two ways to find the constants")[
  + *Plug in the roots (the fast way).* The equation after clearing fractions is true for *every* $x$. Plug in the $x$ that makes each factor zero. Each time, all terms but one become $0$, and you can read off one constant.
  + *Match coefficients.* Expand the right side and collect powers of $x$. Two polynomials are equal for every $x$ only when the coefficients of $x$ match and the constant terms match. This gives a system of equations for $A$ and $B$.
]

#example("3.1", [Both ways on one fraction])[
  Find $A$ and $B$ so that $display(1/((x - 1)(x + 2)) = A/(x - 1) + B/(x + 2))$.

  #sol[ Multiply both sides by $(x - 1)(x + 2)$:
  $ 1 = A(x + 2) + B(x - 1). $
  *Way 1: plug in the roots.* The factor $x - 1$ is zero at $x = 1$, and $x + 2$ is zero at $x = -2$.
  - $x = 1$: $1 = A(3) + B(0)$, so $A = display(1/3)$.
  - $x = -2$: $1 = A(0) + B(-3)$, so $B = -display(1/3)$.
  *Way 2: match coefficients.* Expand: $1 = A x + 2A + B x - B = (A + B) x + (2A - B)$. The left side is $0 dot x + 1$. So
  $ A + B = 0 quad "and" quad 2A - B = 1. $
  Add the two equations: $3A = 1$, so $A = display(1/3)$, and then $B = -display(1/3)$. Both ways agree:
  $ 1/((x - 1)(x + 2)) = 1/3 dot 1/(x - 1) - 1/3 dot 1/(x + 2) = 1/3 (1/(x - 1) - 1/(x + 2)). $]
]

#example("3.2", [Factor first, then check by adding back])[
  Write $display((5x - 3)/(x^2 - 2x - 3))$ as a sum of partial fractions.

  #sol[ The top has degree $1$ and the bottom has degree $2$, so we can start. Factor the bottom: $x^2 - 2x - 3 = (x - 3)(x + 1)$.
  $ (5x - 3)/((x - 3)(x + 1)) = A/(x - 3) + B/(x + 1), quad "so" quad 5x - 3 = A(x + 1) + B(x - 3). $
  - $x = 3$: $15 - 3 = A(4)$, so $12 = 4A$ and $A = 3$.
  - $x = -1$: $-5 - 3 = B(-4)$, so $-8 = -4B$ and $B = 2$.
  *Check by adding back:* $display(3/(x - 3) + 2/(x + 1) = (3(x + 1) + 2(x - 3))/((x - 3)(x + 1)) = (5x - 3)/((x - 3)(x + 1)))$. #sym.checkmark So
  $ (5x - 3)/(x^2 - 2x - 3) = 3/(x - 3) + 2/(x + 1). $]
]

#tipbox(title: "Which way to use")[
  Plugging in the roots is almost always faster, because each root gives one constant directly. Matching coefficients is a good second check, and it is the way to use when you want to see *why* the constants are unique. Either way, adding the fractions back is the surest check.
]

#check("3.2")[
  #block(breakable: false)[
  Find $A$ and $B$. Check by adding the fractions back.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt,
  [
    #set enum(start: 1)
    + $display(1/((x - 2)(x + 3)) = A/(x - 2) + B/(x + 3))$
  ],
  [
    #set enum(start: 2)
    + $display((x + 7)/((x - 1)(x + 3)) = A/(x - 1) + B/(x + 3))$
  ])
  ]
  #grid(columns: (1fr, 1fr), column-gutter: 16pt,
  [
    #set enum(start: 3)
    + $display((4x)/(x^2 - 4) = A/(x - 2) + B/(x + 2))$
  ],
  [
    #set enum(start: 4)
    + Match coefficients: $display((3x + 4)/(x(x + 2)) = A/x + B/(x + 2))$
  ])
]

== Integrating each piece

Each partial fraction has the form $display(A/(x - a))$. With $u = x - a$ and $dif u = dif x$,
$ integral A/(x - a) dif x = A integral 1/u dif u = A ln abs(x - a) + C. $
Keep the absolute value bars: the logarithm needs a positive input, and $x - a$ can be negative. At the end you may combine the logs with the log rules from algebra:
$ ln abs(M) + ln abs(N) = ln abs(M N), quad ln abs(M) - ln abs(N) = ln abs(M/N), quad k ln abs(M) = ln abs(M^k). $

#keybox(title: "Steps: integrating with partial fractions")[
  + *Check the degrees.* The top must have a smaller degree than the bottom. (If not, divide first: Lesson 4.)
  + *Factor the bottom* into distinct linear factors.
  + *Set up* one fraction $display(A/(x - a))$ for each factor.
  + *Find the constants* (plug in the roots, or match coefficients).
  + *Integrate* each piece to $A ln abs(x - a)$, add $+ C$, and combine the logs if it helps.
]

#example("3.3", [First integrals])[
  Find (a) $integral display(1/((x - 1)(x + 2))) dif x$ #h(1em) (b) $integral display(1/(x^2 - 1)) dif x$ #h(1em) (c) $integral display((5x - 3)/(x^2 - 2x - 3)) dif x$.

  #sol[ (a) By Example 3.1, the integrand is $display(1/3 (1/(x - 1) - 1/(x + 2)))$. So
  $ integral 1/((x - 1)(x + 2)) dif x = 1/3 ln abs(x - 1) - 1/3 ln abs(x + 2) + C = 1/3 ln abs((x - 1)/(x + 2)) + C. $
  (b) Factor: $x^2 - 1 = (x - 1)(x + 1)$. Then $1 = A(x + 1) + B(x - 1)$.
  - $x = 1$: $1 = 2A$, so $A = display(1/2)$. #h(1em) $x = -1$: $1 = -2B$, so $B = -display(1/2)$.
  $ integral 1/(x^2 - 1) dif x = 1/2 ln abs(x - 1) - 1/2 ln abs(x + 1) + C = 1/2 ln abs((x - 1)/(x + 1)) + C. $
  (c) By Example 3.2, the integrand is $display(3/(x - 3) + 2/(x + 1))$. So
  $ integral (5x - 3)/(x^2 - 2x - 3) dif x = 3 ln abs(x - 3) + 2 ln abs(x + 1) + C. $]
]

You can always check an answer by differentiating it. In (b):
$ dif/(dif x) [1/2 ln abs(x - 1) - 1/2 ln abs(x + 1)] = 1/2 dot 1/(x - 1) - 1/2 dot 1/(x + 1) = 1/2 dot ((x + 1) - (x - 1))/(x^2 - 1) = 1/(x^2 - 1). #sym.checkmark $

#example("3.4", [Combining logs, and a constant in the problem])[
  Find (a) $integral display((x + 5)/(x^2 + x - 2)) dif x$ #h(1em) (b) $integral display(k/(x(x + k))) dif x$, where $k > 0$ is a constant.

  #sol[ (a) Factor: $x^2 + x - 2 = (x - 1)(x + 2)$. Then $x + 5 = A(x + 2) + B(x - 1)$.
  - $x = 1$: $6 = 3A$, so $A = 2$. #h(1em) $x = -2$: $3 = -3B$, so $B = -1$.
  $ integral (x + 5)/(x^2 + x - 2) dif x = integral (2/(x - 1) - 1/(x + 2)) dif x = 2 ln abs(x - 1) - ln abs(x + 2) + C = ln abs((x - 1)^2/(x + 2)) + C. $
  (b) The letter $k$ is a fixed number, so treat it like one. The roots of the bottom are $x = 0$ and $x = -k$. Write $display(k/(x(x + k)) = A/x + B/(x + k))$, so $k = A(x + k) + B x$.
  - $x = 0$: $k = A k$, so $A = 1$. #h(1em) $x = -k$: $k = B(-k)$, so $B = -1$.
  $ integral k/(x(x + k)) dif x = integral (1/x - 1/(x + k)) dif x = ln abs(x) - ln abs(x + k) + C = ln abs(x/(x + k)) + C. $]
]

#check("3.3")[
  #block(breakable: false)[
  Find each integral.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt,
  [
    #set enum(start: 1)
    + $integral display(1/((x - 2)(x + 3))) dif x$
  ],
  [
    #set enum(start: 2)
    + $integral display((x + 7)/(x^2 + 2x - 3)) dif x$
  ])
  ]
  #grid(columns: (1fr, 1fr), column-gutter: 16pt,
  [
    #set enum(start: 3)
    + $integral display(6/(x^2 - 9)) dif x$
  ],
  [
    #set enum(start: 4)
    + $integral display((4x)/(x^2 - 4)) dif x$ #h(0.5em) (Then try $u = x^2 - 4$.)
  ])
]

== Three factors, and definite integrals

With three distinct linear factors there are three constants. Plugging in the three roots still finds each one in a single step.

#example("3.5", [Three linear factors])[
  Find (a) $integral display((x^2 + 2x - 1)/(x^3 - x)) dif x$ #h(1em) (b) $integral display(1/(x(x - 1)(x + 2))) dif x$.

  #sol[ (a) The top has degree $2$, the bottom degree $3$. Factor the bottom: take out $x$, then use a difference of squares: $x^3 - x = x(x^2 - 1) = x(x - 1)(x + 1)$.
  $ (x^2 + 2x - 1)/(x(x - 1)(x + 1)) = A/x + B/(x - 1) + D/(x + 1), quad "so" $
  $ x^2 + 2x - 1 = A(x - 1)(x + 1) + B x(x + 1) + D x(x - 1). $
  - $x = 0$: $-1 = A(-1)(1)$, so $A = 1$.
  - $x = 1$: $2 = B(1)(2)$, so $B = 1$.
  - $x = -1$: $-2 = D(-1)(-2)$, so $D = -1$.
  $ integral (x^2 + 2x - 1)/(x^3 - x) dif x = ln abs(x) + ln abs(x - 1) - ln abs(x + 1) + C = ln abs((x(x - 1))/(x + 1)) + C. $
  (b) $1 = A(x - 1)(x + 2) + B x(x + 2) + D x(x - 1)$.
  - $x = 0$: $1 = A(-1)(2)$, so $A = -display(1/2)$. #h(1em) $x = 1$: $1 = B(1)(3)$, so $B = display(1/3)$.
  - $x = -2$: $1 = D(-2)(-3)$, so $D = display(1/6)$.
  $ integral 1/(x(x - 1)(x + 2)) dif x = -1/2 ln abs(x) + 1/3 ln abs(x - 1) + 1/6 ln abs(x + 2) + C. $]
]

For a definite integral, find the antiderivative, then use the Fundamental Theorem of Calculus (Handout 6). Simplify the answer with the log rules. One warning: the interval must not contain a zero of the bottom. At such a point the graph has a vertical asymptote, and the integral is a different kind of problem (Lesson 6).

#example("3.6", [Definite integrals with log answers])[
  Evaluate (a) $integral_2^3 display(1/(x^2 - 1)) dif x$ #h(1em) (b) $integral_2^4 display((x + 5)/(x^2 + x - 2)) dif x$.

  #sol[ (a) The bottom is zero at $x = plus.minus 1$, which are not in $[2, 3]$. By Example 3.3(b), on $[2, 3]$ (where both $x - 1$ and $x + 1$ are positive):
  $ integral_2^3 1/(x^2 - 1) dif x = 1/2 [ln((x - 1)/(x + 1))]_2^3 = 1/2 (ln(2/4) - ln(1/3)) = 1/2 ln(1/2 dot 3) = 1/2 ln(3/2) approx 0.203. $]
  #grid(columns: (1fr, 38%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  (b) The bottom is zero at $x = 1$ and $x = -2$, outside $[2, 4]$, and $x - 1$ and $x + 2$ are positive there. By Example 3.4(a),
  $ integral_2^4 (x + 5)/(x^2 + x - 2) dif x = [2 ln(x - 1) - ln(x + 2)]_2^4 $
  $ = (2 ln 3 - ln 6) - (2 ln 1 - ln 4) $
  $ = ln(9/6) + ln 4 = ln 6 approx 1.792. $
  The integrand is positive on $[2, 4]$, so this is the area of the shaded region.
  ], fig("p03_area", width: 100%, caption: [The shaded area is $ln 6$. The asymptotes are $x = -2$, $x = 1$, and $y = 0$.]))
]

#check("3.4")[
  + Find $A$, $B$, and $D$: $display(2/(x(x - 1)(x + 1)) = A/x + B/(x - 1) + D/(x + 1))$.
  + Find $integral display((x^2 + 4x - 2)/(x(x - 1)(x + 2))) dif x$.
  + Evaluate $integral_3^5 display(2/(x^2 - 1)) dif x$. Simplify to one logarithm.
  + Evaluate $integral_0^2 display(1/((x + 1)(x + 3))) dif x$.
]

#warnbox[
  - *Integrating the parts as a product.* $integral display(1/((x - 1)(x + 2))) dif x$ is not $ln abs(x - 1) dot ln abs(x + 2)$, and not $ln abs((x - 1)(x + 2))$. Split first; then each piece gives its own log.
  - *Losing the constant in front.* $integral display(3/(x - 3)) dif x = 3 ln abs(x - 3) + C$. The $3$ stays.
  - *Plugging in the wrong root.* The factor $x + 2$ is zero at $x = -2$, not at $x = 2$.
  - *Skipping the degree check.* If the top's degree is not smaller than the bottom's, the setup $display(A/(x - a) + B/(x - b))$ cannot work. Divide first (Lesson 4).
  - *Dropping the absolute value bars* in indefinite integrals, or integrating across a zero of the bottom in a definite integral.
]

#practice(3)[
  #block(breakable: false)[
  + Find $A$ and $B$: $display(3/((x - 1)(x + 2)) = A/(x - 1) + B/(x + 2))$.
  Find each integral in Problems 2 to 8.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
  #set enum(start: 2)
  + $integral display(1/(x(x + 1))) dif x$
  + $integral display(1/(x^2 - 4)) dif x$
  + $integral display((x + 1)/(x^2 - x - 6)) dif x$
  + $integral display((4x + 2)/(x^2 - 1)) dif x$
  ],
  [
  #set enum(start: 6)
  + $integral display((x - 9)/(x^2 + 3x)) dif x$
  + $integral display(5/(x^2 + x - 6)) dif x$
  + $integral display((x + 2)/(x^3 - x)) dif x$
  ])]
  #set enum(start: 9)
  + Evaluate $integral_1^3 display(1/(x(x + 1))) dif x$.
  + Evaluate $integral_3^4 display((4x + 2)/(x^2 - 1)) dif x$. Write the answer as one logarithm.
  + For a constant $k > 0$, find $integral display(1/(x^2 - k^2)) dif x$.
  + Find the area of the region between the graph of $y = display(2/(x^2 + 2x))$ and the $x$-axis from $x = 1$ to $x = 4$.
  + #block(breakable: false, width: 100%)[*AP style.* $integral display(1/((x - 2)(x + 5))) dif x = $
    #choices2([$display(1/7) ln abs(display((x - 2)/(x + 5))) + C$], [$ln abs(display((x - 2)/(x + 5))) + C$], [$display(1/3) ln abs(display((x - 2)/(x + 5))) + C$], [$display(1/7) ln abs((x - 2)(x + 5)) + C$])]
  + #block(breakable: false, width: 100%)[*AP style.* $integral_0^1 display(1/(x^2 + 3x + 2)) dif x = $
    #choices([$ln display(3/2)$], [$ln display(4/3)$], [$ln 6$], [$display(1/2) ln display(4/3)$])]
]
