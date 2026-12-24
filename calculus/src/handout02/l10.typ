#import "tpl.typ": *

#lesson(10, [The Quotient Rule], [Goal: differentiate a quotient of two functions, and know when a quotient is easier to rewrite first.])

== The rule

#defbox(title: "The Quotient Rule")[
  If $f$ and $g$ are differentiable and $g(x) != 0$, then
  $ d/(d x) [f(x)/g(x)] = (f'(x) g(x) - f(x) g'(x))/[g(x)]^2. $
  In words: *(derivative of the top times the bottom, minus the top times the derivative of the bottom), all over the bottom squared.*
]

*Why it works.* Call the quotient $q = display(f/g)$. Then $f = q g$. By the Product Rule, $f' = q' g + q g'$. Solve for $q'$:
$ q' = (f' - q g')/g = (f' - display(f/g) g')/g = (f' g - f g')/g^2. $

Because of the minus sign, the *order* in the numerator matters: the derivative of the top comes first.

#example("10.1", [A rational function])[
  Differentiate $y = display((2x + 1)/(x - 3))$.

  #sol[ Top $= 2x + 1$ (derivative $2$); bottom $= x - 3$ (derivative $1$).
  $ (d y)/(d x) = (2(x - 3) - (2x + 1)(1))/(x - 3)^2 = (2x - 6 - 2x - 1)/(x - 3)^2 = (-7)/(x - 3)^2. $]
]

#example("10.2", [With $e^x$ and with trig])[
  Differentiate (a) $f(x) = display(e^x/x)$ #h(1em) (b) $g(x) = display((sin x)/(1 + cos x))$.

  #sol[ (a) $display(f'(x) = (e^x dot x - e^x dot 1)/x^2 = (e^x (x - 1))/x^2)$.
  \
  (b)
  $ g'(x) = (cos x (1 + cos x) - sin x (-sin x))/(1 + cos x)^2 = (cos x + cos^2 x + sin^2 x)/(1 + cos x)^2 = (cos x + 1)/(1 + cos x)^2 = 1/(1 + cos x). $]
]

#example("10.3", [With a table of values])[
  Let $q(x) = display(f(x)/g(x))$, where $f(2) = 3$, $f'(2) = -1$, $g(2) = 4$, and $g'(2) = 5$. Find $q'(2)$.

  #sol[ $display(q'(2) = (f'(2) g(2) - f(2) g'(2))/[g(2)]^2 = ((-1)(4) - (3)(5))/4^2 = -19/16)$.]
]

#check("10.1")[
  + Differentiate $y = display(x/(x + 1))$.
  + Differentiate $f(x) = display(x^2/(x - 2))$.
  + Differentiate $g(x) = display((ln x)/x)$.
  + Let $q(x) = display(f(x)/g(x))$ with $f(1) = 2$, $f'(1) = 3$, $g(1) = -1$, $g'(1) = 4$. Find $q'(1)$.
]

== Before you reach for the Quotient Rule

#keybox(title: "Rewrite first when you can")[
  - *Constant on the bottom:* $display((x^2 + 3)/5 = 1/5 (x^2 + 3))$, so the derivative is $display((2x)/5)$.
  - *Single power on the bottom:* $display(3/x^2 = 3x^(-2))$, so the derivative is $display(-6/x^3)$.
  - *Bottom divides into each term:* $display((x^3 - 2x)/x^2 = x - 2/x)$, so the derivative is $display(1 + 2/x^2)$.
  Use the Quotient Rule when the bottom is a sum or a function such as $sin x$ or $e^x$.
]

#check("10.2")[
  Choose the easiest method, then differentiate.
  + $y = display((x^4 - 3x)/x^2)$
  + $y = display(7/(x^2 + 1))$
  + $y = display(sqrt(x)/4)$
]

#warnbox[
  - Reversing the numerator: $f g' - f' g$ has the wrong sign.
  - Forgetting to square the bottom.
  - Differentiating top and bottom separately: $(f/g)' != f'/g'$.
  - Expanding $[g(x)]^2$. Leave the denominator as a square; simplify only the top.
]

#practice(10)[
  Differentiate in Problems 1 to 7.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 4pt,
  [
  + $y = display((x - 1)/(x + 1))$
  + $f(x) = display((3x^2 + 1)/(2x))$
  + $y = display(x^2/e^x)$
  + $g(t) = display(t/(sin t))$
  ],
  [
  #set enum(start: 5)
  + $y = display((cos x)/x)$
  + $f(x) = display((1 + ln x)/x)$
  + $y = display(sqrt(x)/(x + 1))$
  ])
  #set enum(start: 8)
  + Write the tangent line to $y = display(x/(x^2 + 1))$ at $x = 1$.
  + Use the table in Practice 9, Problem 7. Find the derivative of $display(f(x)/g(x))$ at $x = 1$ and the derivative of $display(g(x)/f(x))$ at $x = 1$.
  + Find the points where $y = display(x^2/(x - 1))$ has a horizontal tangent line.
]
