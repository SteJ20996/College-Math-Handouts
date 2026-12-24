#import "tpl.typ": *

#lesson(8, [Finding Antiderivatives and Indefinite Integrals: Basic Rules and Notation], [Goal: undo a derivative, write the answer with the indefinite integral sign and $+ C$, and use the basic rules.], newpage: false)

== Undoing a derivative

So far you started with a function and found its derivative. Now we go backward: we know the derivative and want the function.

#defbox(title: "Antiderivative")[
  A function $F$ is an *antiderivative* of $f$ on an interval if $F'(x) = f(x)$ for every $x$ in the interval.
]

#grid(columns: (1fr, 36%), column-gutter: 16pt, align: horizon, [
For example, $x^2$ is an antiderivative of $2x$, because $display(d/(d x)) [x^2] = 2x$. But $x^2 + 5$ and $x^2 - 3$ are antiderivatives of $2x$ too: a constant has derivative $0$.

Are there any others? No. In Handout 5 you saw (from the Mean Value Theorem) that two functions with the same derivative on an interval differ by a constant. So *every* antiderivative of $2x$ has the form $x^2 + C$, where $C$ is a constant.
], fig("n08_family", width: 100%, caption: [Five antiderivatives of $2x$. At $x = 1$ all have slope $2$: the tangent lines are parallel.]))

#keybox(title: "The family of antiderivatives")[
  If $F$ is one antiderivative of $f$ on an interval, then all antiderivatives are $F(x) + C$. Their graphs are vertical shifts of each other.
]

To check an antiderivative, differentiate it. If you get $f(x)$ back, it is correct.

#example("8.1", [Checking antiderivatives])[
  (a) Is $F(x) = x^3 + 2x$ an antiderivative of $f(x) = 3x^2 + 2$? \
  (b) Give three antiderivatives of $cos x$. \
  (c) Is $F(x) = x ln x - x$ an antiderivative of $ln x$ (for $x > 0$)?

  #sol[ (a) $F'(x) = 3x^2 + 2 = f(x)$. Yes.
  \
  (b) $display(d/(d x)) [sin x] = cos x$, so $sin x$, $sin x + 1$, and $sin x - 4$ all work (any $sin x + C$).
  \
  (c) By the product rule, $F'(x) = 1 dot ln x + x dot display(1/x) - 1 = ln x + 1 - 1 = ln x$. Yes.]
]

#check("8.1")[
  + Give two different antiderivatives of $2x$.
  + Is $F(x) = e^x + 7$ an antiderivative of $e^x$? Explain.
  + Is $F(x) = display(x^4/4)$ an antiderivative of $x^3$? Is it an antiderivative of $4x^3$?
  + Show that $F(x) = x e^x$ is an antiderivative of $f(x) = (x + 1) e^x$.
]

== Indefinite integral notation

We write the whole family of antiderivatives with an integral sign that has *no limits*.

#defbox(title: "Indefinite integral")[
  $ integral f(x) dif x = F(x) + C quad "means" quad F'(x) = f(x). $
  The sign $integral$ is the *integral sign*, $f(x)$ is the *integrand*, and $dif x$ says that $x$ is the variable. The constant $C$ is the *constant of integration*.
]

An indefinite integral gives a family of *functions*. A definite integral $integral_a^b f(x) dif x$ (with limits) gives a *number*. Lesson 9 shows how the two are connected.

*Always write $+ C$.* $integral 2x dif x = x^2$ is not complete: it names only one antiderivative. The correct answer is $integral 2x dif x = x^2 + C$.

== The power rule, constants, and sums

The derivative of $x^(n + 1)$ is $(n + 1) x^n$. Divide by $n + 1$ to undo it.

#keybox(title: "Power rule for integrals")[
  $ integral x^n dif x = x^(n + 1)/(n + 1) + C quad (n != -1) $
  In words: *add $1$ to the exponent, then divide by the new exponent.* \
  Constants and sums: $integral k f(x) dif x = k integral f(x) dif x$, #h(0.5em) $integral (f(x) plus.minus g(x)) dif x = integral f(x) dif x plus.minus integral g(x) dif x$, #h(0.5em) $integral k dif x = k x + C$. One $+ C$ at the end is enough.
]

The power rule fails for $n = -1$ (we would divide by $0$). That case, $integral display(1/x) dif x$, comes in the next section. Roots and fractions must be rewritten as powers first: $sqrt(x) = x^(1/2)$, $root(3, x) = x^(1/3)$, $display(1/x^3) = x^(-3)$.

#example("8.2", [Power rule])[
  (a) $integral x^5 dif x$ #h(1.5em) (b) $integral (6x^2 - 4x + 3) dif x$ #h(1.5em) (c) $integral sqrt(x) dif x$ #h(1.5em) (d) $integral display(5/x^3) dif x$

  #sol[ (a) $integral x^5 dif x = display(x^6/6) + C$.
  \
  (b) $6 dot display(x^3/3) - 4 dot display(x^2/2) + 3x + C = 2x^3 - 2x^2 + 3x + C$.
  \
  (c) $integral x^(1/2) dif x = display(x^(3/2)/(3/2)) + C = display(2/3) x^(3/2) + C$. Check: $display(d/(d x)) [display(2/3) x^(3/2)] = display(2/3) dot display(3/2) x^(1/2) = sqrt(x)$.
  \
  (d) $integral 5 x^(-3) dif x = 5 dot display(x^(-2)/(-2)) + C = display(-5/(2x^2)) + C$.
]
]

#check("8.2")[
  + Find $integral x^7 dif x$.
  + Find $integral (4x^3 - 6x + 1) dif x$.
  + Find $integral x^(2/3) dif x$.
  + Find $integral display(3/x^2) dif x$.
]

== Exponential, logarithm, and trigonometric rules

Each derivative rule from Handouts 2 and 3, read backward, gives an integration rule.

#align(center, block(breakable: false, table(
  columns: (auto, auto),
  align: (left + horizon, left + horizon),
  inset: (x: 10pt, y: 5pt),
  stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if y == 0 { accent-light } else { none },
  [*Derivative rule*], [*Integration rule*],
  [$display(d/(d x)) [display(x^(n + 1)/(n + 1))] = x^n$], [$integral x^n dif x = display(x^(n + 1)/(n + 1)) + C quad (n != -1)$],
  [$display(d/(d x)) [ln abs(x)] = display(1/x)$], [$integral display(1/x) dif x = ln abs(x) + C$],
  [$display(d/(d x)) [e^x] = e^x$], [$integral e^x dif x = e^x + C$],
  [$display(d/(d x)) [sin x] = cos x$], [$integral cos x dif x = sin x + C$],
  [$display(d/(d x)) [-cos x] = sin x$], [$integral sin x dif x = -cos x + C$],
  [$display(d/(d x)) [tan x] = sec^2 x$], [$integral sec^2 x dif x = tan x + C$],
  [$display(d/(d x)) [-cot x] = csc^2 x$], [$integral csc^2 x dif x = -cot x + C$],
  [$display(d/(d x)) [sec x] = sec x tan x$], [$integral sec x tan x dif x = sec x + C$],
  [$display(d/(d x)) [-csc x] = csc x cot x$], [$integral csc x cot x dif x = -csc x + C$],
  [$display(d/(d x)) [arctan x] = display(1/(1 + x^2))$], [$integral display(1/(1 + x^2)) dif x = arctan x + C$],
  [$display(d/(d x)) [arcsin x] = display(1/sqrt(1 - x^2))$], [$integral display(1/sqrt(1 - x^2)) dif x = arcsin x + C$],
)))

#block(breakable: false)[Three points need care.
- *Why $ln abs(x)$?* The function $display(1/x)$ is defined for $x < 0$ too, but $ln x$ is not. For $x < 0$, $display(d/(d x)) [ln(-x)] = display((-1)/(-x)) = display(1/x)$. The absolute value covers both sides.
- *Signs.* The derivative of $cos x$ is $-sin x$, so the integral of $sin x$ is $-cos x$. The same minus sign appears for $csc^2 x$ and $csc x cot x$.
- *Inverse trig.* These two rules turn a fraction into an angle. They are new answers, not powers.
]

#example("8.3", [Using the table])[
  (a) $integral (3e^x - display(2/x)) dif x$ #h(1.5em) (b) $integral (4 cos x + sin x) dif x$ #h(1.5em) (c) $integral (sec^2 x - csc x cot x) dif x$ \
  (d) $integral display(5/(1 + x^2)) dif x$ #h(1.5em) (e) $integral display(2/sqrt(1 - x^2)) dif x$

  #sol[ (a) $3e^x - 2 ln abs(x) + C$. #h(2em) (b) $4 sin x + (-cos x) + C = 4 sin x - cos x + C$.
  \
  (c) $tan x - (-csc x) + C = tan x + csc x + C$. #h(2em) (d) $5 arctan x + C$. #h(2em) (e) $2 arcsin x + C$.]
]

#check("8.3")[
  + Find $integral (e^x + 1) dif x$.
  + Find $integral display(6/x) dif x$.
  + Find $integral (2 sin x - 3 cos x) dif x$.
  + Find $integral (csc^2 x + sec x tan x) dif x$.
  + Find $integral (display(1/(1 + x^2)) - display(4/sqrt(1 - x^2))) dif x$.
]

== Rewrite first

There is *no* product rule and *no* quotient rule for integrals. When the integrand is a product, a fraction, or a power of a trig function, rewrite it until every term matches a row of the table.

#keybox(title: "Ways to rewrite")[
  #grid(columns: (1fr, 1fr), column-gutter: 14pt, row-gutter: 9pt,
  [*Roots to exponents:* $display(1/sqrt(x)) = x^(-1/2)$],
  [*Expand:* $(2x - 1)^2 = 4x^2 - 4x + 1$],
  [*Split a fraction with a one-term bottom:* $display((x^2 + 3)/x) = x + display(3/x)$],
  [*Trig identities:* $tan^2 x = sec^2 x - 1$, \ $cot^2 x = csc^2 x - 1$, #h(0.3em) $display((sin x)/(cos^2 x)) = sec x tan x$],
  )
]

#example("8.4", [Rewriting with algebra])[
  (a) $integral display((x^2 + 3)/x) dif x$ #h(1.5em) (b) $integral (2x - 1)^2 dif x$ #h(1.5em) (c) $integral display((x^3 - 2 sqrt(x))/x) dif x$

  #sol[ (a) Split: $integral (x + display(3/x)) dif x = display(x^2/2) + 3 ln abs(x) + C$.
  \
  (b) Expand: $integral (4x^2 - 4x + 1) dif x = display(4/3) x^3 - 2x^2 + x + C$.
  \
  (c) Split and use exponents: $display(x^3/x) = x^2$ and $display((2 x^(1/2))/x) = 2 x^(-1/2)$. So
  $ integral (x^2 - 2 x^(-1/2)) dif x = x^3/3 - 2 dot x^(1/2)/(1/2) + C = x^3/3 - 4 sqrt(x) + C. $]
]

#example("8.5", [Rewriting with trig identities])[
  (a) $integral tan^2 x dif x$ #h(1.5em) (b) $integral display((sin x)/(cos^2 x)) dif x$ #h(1.5em) (c) $integral display((1 + cos^2 x)/(cos^2 x)) dif x$

  #sol[ (a) $integral (sec^2 x - 1) dif x = tan x - x + C$. Check: $display(d/(d x)) [tan x - x] = sec^2 x - 1 = tan^2 x$.
  \
  (b) $display((sin x)/(cos^2 x)) = display(1/(cos x)) dot display((sin x)/(cos x)) = sec x tan x$, so the integral is $sec x + C$.
  \
  (c) Split: $display(1/(cos^2 x)) + display((cos^2 x)/(cos^2 x)) = sec^2 x + 1$. The integral is $tan x + x + C$.]
]

#check("8.4")[
  + Find $integral (x^2 + 1)^2 dif x$.
  + Find $integral display((x^3 + 2x - 5)/x^2) dif x$.
  + Find $integral sqrt(x) (x + 3) dif x$.
  + Find $integral cot^2 x dif x$.
]

#warnbox[
  - *Forgetting $+ C$.* Every indefinite integral needs it. Without $+ C$ the answer names only one antiderivative.
  - *Using the power rule on $display(1/x)$.* $x^(-1)$ would give $display(x^0/0)$. Use $integral display(1/x) dif x = ln abs(x) + C$.
  - *Integrating a product factor by factor.* $integral x (x^2 + 1) dif x$ is *not* $display(x^2/2) dot (display(x^3/3) + x)$. Expand first: $integral (x^3 + x) dif x$.
  - *Sign errors with trig.* $integral sin x dif x = -cos x + C$, not $cos x + C$. Differentiate your answer to check the sign.
  - *Dividing by the old exponent.* $integral x^4 dif x = display(x^5/5) + C$, not $display(x^5/4) + C$.
]

#practice(8)[
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, [
  + Find $integral (x^3 + 2) dif x$.
  + Find $integral (5x^4 - 8x^3 + 9) dif x$.
  + Find $integral display(1/x^5) dif x$.
  + Find $integral root(3, x^2) dif x$.
  ], [
  #set enum(start: 5)
  + Find $integral (display(4/x) + e^x) dif x$.
  + Find $integral (3 cos x - 5 sin x) dif x$.
  + Find $integral (sec^2 x + 2 csc^2 x) dif x$.
  + Find $integral (display(6/(1 + x^2)) - display(1/sqrt(1 - x^2))) dif x$.
  ])
  #set enum(start: 9)
  + Find $integral (x + 2)(x - 3) dif x$.
  + Find $integral display((x^2 - 3x + 2)/sqrt(x)) dif x$.
  + Find $integral (2 + tan^2 x) dif x$.
  + A student writes $integral x (x^2 + 1) dif x = display(x^2/2) (display(x^3/3) + x) + C$. Explain the mistake and find the correct answer.
  + *AP style.* Which of the following is an antiderivative of $f(x) = display(2/x) + sec^2 x$?
    #choices2([$display(-2/x^2) + tan x$], [$2 ln abs(x) + tan x + 7$], [$2 ln abs(x) + sec x tan x$], [$2 ln abs(x) - tan x$])
  + *AP style.* Given that $display(d/(d x)) [x sin x] = sin x + x cos x$, find $integral x cos x dif x$. Check your answer by differentiating.
]
