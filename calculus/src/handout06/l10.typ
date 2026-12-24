#import "tpl.typ": *

#lesson(10, [Integrating Using Substitution], [Goal: undo the chain rule by changing the variable from $x$ to $u$, so that a hard integral becomes one of the basic rules from Lesson 8.], newpage: false)

== Reversing the chain rule

The basic rules of Lesson 8 handle one function at a time, such as $x^5$ or $sin x$. They do not handle a function *inside* another function, such as $(x^2 + 1)^5$. To see what to do, start with a derivative. By the chain rule (Handout 3),
$ d/(d x) [(x^2 + 1)^6] = 6 (x^2 + 1)^5 dot 2x = 12x (x^2 + 1)^5. $
Read backward, this says
$ integral 12x (x^2 + 1)^5 dif x = (x^2 + 1)^6 + C. $
Look at the integrand. It has an *inside function*, $x^2 + 1$, and it also has the derivative of that inside function, $2x$, as a factor. That is the sign of a chain rule answer. The method that undoes the chain rule is called *substitution*: we give the inside function a new name, $u$.

#defbox(title: [Integration by substitution])[
  If $u = g(x)$, then $display((dif u)/(dif x)) = g'(x)$. We write this as $dif u = g'(x) dif x$ and call $dif u$ the *differential* of $u$. Read it as "a small change in $u$ is $g'(x)$ times a small change in $x$". For example, if $u = x^2 + 1$, then $dif u = 2x dif x$. With this notation,
  $ integral f(g(x)) g'(x) dif x = integral f(u) dif u. $
  The whole integral, including $dif x$, is rewritten in the new variable $u$.
]

#keybox(title: "Steps for substitution")[
  + *Choose $u$.* Pick an inside function whose derivative is also in the integrand (a constant factor may be missing).
  + *Find $dif u$.* Write $dif u = u'(x) dif x$.
  + *Rewrite everything in $u$.* Replace the inside by $u$ and replace $dif x$ (with the factor that goes with it) using $dif u$. No $x$ may be left.
  + *Integrate* in $u$ with a basic rule.
  + *Put $x$ back:* replace $u$ by $g(x)$. Add $+ C$.
  + *Check* by differentiating your answer.
]

#example("10.1", [The basic pattern])[
  Find $integral 2x (x^2 + 1)^5 dif x$.

  #sol[ The inside function is $x^2 + 1$, and its derivative $2x$ is also a factor. Let
  $ u = x^2 + 1, quad dif u = 2x dif x. $
  The factor $2x dif x$ is exactly $dif u$, and $(x^2 + 1)^5$ is $u^5$:
  $ integral 2x (x^2 + 1)^5 dif x = integral u^5 dif u = u^6/6 + C = (x^2 + 1)^6/6 + C. $
  *Check:* $display(d/(d x)) [display((x^2 + 1)^6/6)] = display(6/6) (x^2 + 1)^5 dot 2x = 2x (x^2 + 1)^5$. #sym.checkmark]
]

Often the derivative of the inside is there except for a *constant* factor. Constants can move in and out of an integral, so this is easy to fix: solve the $dif u$ line for the piece you have.

#example("10.2", [Fixing a constant factor])[
  Find (a) $integral x (x^2 + 1)^5 dif x$ #h(2em) (b) $integral x^2 sqrt(x^3 + 1) dif x$.

  #sol[ (a) Let $u = x^2 + 1$, so $dif u = 2x dif x$. The integrand has $x dif x$, not $2x dif x$. Divide by $2$: $x dif x = display(1/2) dif u$.
  $ integral x (x^2 + 1)^5 dif x = 1/2 integral u^5 dif u = 1/2 dot u^6/6 + C = (x^2 + 1)^6/12 + C. $
  (b) Let $u = x^3 + 1$, so $dif u = 3x^2 dif x$ and $x^2 dif x = display(1/3) dif u$. Write the root as a power, $sqrt(u) = u^(1/2)$:
  $ integral x^2 sqrt(x^3 + 1) dif x = 1/3 integral u^(1/2) dif u = 1/3 dot 2/3 u^(3/2) + C = 2/9 (x^3 + 1)^(3/2) + C. $
  *Check (b):* $display(d/(d x)) [display(2/9) (x^3 + 1)^(3/2)] = display(2/9 dot 3/2) (x^3 + 1)^(1/2) dot 3x^2 = x^2 sqrt(x^3 + 1)$. #sym.checkmark]
]

#check("10.1")[
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $integral 3x^2 (x^3 - 2)^4 dif x$
    + $integral x (x^2 + 4)^3 dif x$
    + $integral 4x sqrt(x^2 + 9) dif x$
  ],
  [
    #set enum(start: 4)
    + $integral (x + 1)(x^2 + 2x)^4 dif x$
    + $integral display(x^3/(x^4 + 1)^2) dif x$
  ])
]

== Exponential and trigonometric functions

The same steps work when the outside function is $e^u$, $sin u$, $cos u$, or $sec^2 u$. The inside is often in the exponent or in the trig function.

#example("10.3", [Exponentials])[
  Find (a) $integral e^(3x) dif x$ #h(2em) (b) $integral x e^(x^2) dif x$.

  #sol[ (a) Let $u = 3x$, so $dif u = 3 dif x$ and $dif x = display(1/3) dif u$:
  $ integral e^(3x) dif x = 1/3 integral e^u dif u = 1/3 e^u + C = 1/3 e^(3x) + C. $
  (b) Let $u = x^2$, so $dif u = 2x dif x$ and $x dif x = display(1/2) dif u$:
  $ integral x e^(x^2) dif x = 1/2 integral e^u dif u = 1/2 e^(x^2) + C. $]
]

#example("10.4", [Sines and cosines])[
  Find (a) $integral sin(5x) dif x$ #h(2em) (b) $integral cos x sin^4 x dif x$.

  #sol[ (a) Let $u = 5x$, so $dif u = 5 dif x$ and $dif x = display(1/5) dif u$:
  $ integral sin(5x) dif x = 1/5 integral sin u dif u = -1/5 cos u + C = -1/5 cos(5x) + C. $
  (b) $sin^4 x$ means $(sin x)^4$. The inside is $sin x$, and its derivative $cos x$ is a factor. Let $u = sin x$, so $dif u = cos x dif x$:
  $ integral cos x sin^4 x dif x = integral u^4 dif u = u^5/5 + C = (sin^5 x)/5 + C. $]
]

When the inside is a *linear* function $a x + b$, its derivative is the constant $a$. So the answer is the basic antiderivative, with $a x + b$ in place of $x$, divided by $a$. With practice you can do these in one step.

#keybox(title: "A linear inside function")[
  If $integral f(x) dif x = F(x) + C$ and $a != 0$, then
  $ integral f(a x + b) dif x = 1/a F(a x + b) + C. $
  Examples:
  $ integral (2x - 1)^7 dif x = (2x - 1)^8/16 + C, quad integral cos(4x) dif x = 1/4 sin(4x) + C, quad integral e^(-x) dif x = -e^(-x) + C. $
]

#check("10.2")[
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $integral e^(5x) dif x$
    + $integral cos(2x) dif x$
    + $integral (3x + 2)^5 dif x$
  ],
  [
    #set enum(start: 4)
    + $integral x^2 e^(x^3) dif x$
    + $integral sin x cos^3 x dif x$ #h(1em) (Hint: let $u = cos x$.)
  ])
]

== Fractions that give a logarithm

From Lesson 8, $display(integral 1/u dif u = ln abs(u) + C)$. So when the top of a fraction is the derivative of the bottom (up to a constant), let $u$ be the bottom:
$ integral (f'(x))/f(x) dif x = ln abs(f(x)) + C. $
If the bottom is always positive, such as $x^2 + 1$, the absolute value bars are not needed.

#example("10.5", [Logarithm patterns])[
  Find (a) $integral display((2x)/(x^2 + 1)) dif x$ #h(2em) (b) $integral display((ln x)/x) dif x$.

  #set par(justify: false)
  #sol[ (a) Let $u = x^2 + 1$, so $dif u = 2x dif x$:
  $display(integral 1/u dif u = ln abs(u) + C = ln(x^2 + 1) + C)$. ($x^2 + 1 > 0$, so no bars.)
  \
  (b) Here the derivative of $ln x$ is $display(1/x)$, which is a factor. Let $u = ln x$, so $dif u = display(1/x) dif x$:
  $display(integral u dif u = u^2/2 + C = (ln x)^2/2 + C)$.
  ]
]

The same idea gives the integral of $tan x$, a basic integral that is not in the table of Lesson 8.

#example("10.6", [The integral of $tan x$])[
  Find $integral tan x dif x$.

  #sol[ Write $tan x = display((sin x)/(cos x))$. Let $u = cos x$, so $dif u = -sin x dif x$ and $sin x dif x = -dif u$:
  $ integral (sin x)/(cos x) dif x = -integral 1/u dif u = -ln abs(u) + C = -ln abs(cos x) + C. $]
]

#check("10.3")[
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $integral display((3x^2)/(x^3 + 4)) dif x$
    + $integral display(1/(2x + 5)) dif x$
  ],
  [
    #set enum(start: 3)
    + $integral display((ln x)^3/x) dif x$
    + $integral cot x dif x$ #h(1em) (Hint: $cot x = display((cos x)/(sin x))$.)
  ])
]

== A leftover $x$

Sometimes the inside is linear, but there is an extra factor of $x$ outside, as in $integral x sqrt(x - 1) dif x$. Then $dif u$ takes care of $dif x$, but the extra $x$ is still there. Solve the $u$ equation for $x$ and replace it too.

#example("10.7", [Replacing a leftover $x$])[
  Find $integral x sqrt(x - 1) dif x$.

  #sol[ Let $u = x - 1$, so $dif u = dif x$. The leftover $x$ must be replaced too: $x = u + 1$.
  $ integral x sqrt(x - 1) dif x = integral (u + 1) u^(1/2) dif u = integral (u^(3/2) + u^(1/2)) dif u $
  $ = 2/5 u^(5/2) + 2/3 u^(3/2) + C = 2/5 (x - 1)^(5/2) + 2/3 (x - 1)^(3/2) + C. $
  *Check:* the derivative is $(x - 1)^(3/2) + (x - 1)^(1/2) = (x - 1)^(1/2) [(x - 1) + 1] = x sqrt(x - 1)$. #sym.checkmark]
]

#check("10.4")[
  #grid(columns: (1fr, 1fr, 1fr), column-gutter: 12pt,
  [
    + $integral x sqrt(x + 2) dif x$
  ],
  [
    #set enum(start: 2)
    + $integral x (x - 3)^4 dif x$
  ],
  [
    #set enum(start: 3)
    + $integral display(x/sqrt(x + 1)) dif x$
  ])
]

#warnbox[
  - *Forgetting to change $dif x$.* $integral (2x + 1)^3 dif x$ is not $display((2x + 1)^4/4) + C$. With $u = 2x + 1$, $dif x = display(1/2) dif u$, so the answer is $display((2x + 1)^4/8) + C$.
  - *Leaving some $x$ in the #box[$u$-integral].* An integral such as $integral x u^5 dif u$ mixes two variables and cannot be done with the rules. Every $x$, including $dif x$, must be rewritten.
  - *Fixing a factor that is not a constant.* Only constants can move outside an integral. For $integral (x^2 + 1)^5 dif x$, the choice $u = x^2 + 1$ needs a factor $x$ that is not there, and you may not divide by $2x$. (That integral is done by expanding.)
  - *Forgetting to put $x$ back*, or forgetting $+ C$. The final answer is in $x$.
  - *Dropping the absolute value.* $integral display(1/u) dif u = ln abs(u) + C$. Bars may be dropped only when $u$ is always positive.
]

#practice(10)[
  #block(breakable: false)[Find each integral in Problems 1 to 10. Check one or two answers by differentiating.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
  + $integral 2x (x^2 - 3)^4 dif x$
  + $integral (4x - 1)^5 dif x$
  ],
  [
  #set enum(start: 3)
  + $integral x^2 (x^3 + 2)^6 dif x$
  + $integral x sqrt(x^2 + 1) dif x$
  ])]
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
  #set enum(start: 5)
  + $integral e^(-2x) dif x$
  + $integral cos(3x) dif x$
  + $integral display(x/(x^2 + 5)) dif x$
  ],
  [
  #set enum(start: 8)
  + $integral sin^3 x cos x dif x$
  + $integral tan^2 x sec^2 x dif x$
  + $integral display(e^(sqrt(x))/sqrt(x)) dif x$
  ])
  #set enum(start: 11)
  + $integral display(1/(x ln x)) dif x$
  + $integral x^3 sqrt(x^2 + 1) dif x$ #h(1em) (Hint: $u = x^2 + 1$, and $x^3 dif x = x^2 dot x dif x$.)
  + *AP style.* Suppose $integral f(x) dif x = F(x) + C$. Write $integral x f(x^2) dif x$ in terms of $F$.
  + *AP style.* $integral display(x^2/sqrt(x^3 + 1)) dif x = $
    #choices2([$display(2/3) sqrt(x^3 + 1) + C$], [$display(1/3) sqrt(x^3 + 1) + C$], [$2 sqrt(x^3 + 1) + C$], [$display(2/9) (x^3 + 1)^(3/2) + C$])
]
