#import "tpl.typ": *

#lesson(9, [Derivatives of Inverse Trigonometric Functions], [Goal: know the values and graphs of $arcsin x$, $arccos x$, and $arctan x$, derive their derivatives, and use them with the Chain Rule.])

== The inverse trig functions

The sine function is not one-to-one, so we use only the part where $-pi/2 <= x <= pi/2$. On that part, sine has an inverse:
$ y = arcsin x quad "means" quad sin y = x "and" -pi/2 <= y <= pi/2. $
In the same way, $arctan x$ is the angle in $(-pi/2, pi/2)$ whose tangent is $x$, and $arccos x$ is the angle in $[0, pi]$ whose cosine is $x$.

#align(center, table(
  columns: (auto, auto, auto),
  align: (left + horizon, center + horizon, center + horizon),
  inset: (x: 10pt, y: 7pt),
  stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if y == 0 { accent-light } else { none },
  [*Function*], [*Domain* (inputs)], [*Range* (output angles)],
  [$arcsin x$], [$[-1, 1]$], [$display([-pi/2, pi/2])$],
  [$arccos x$], [$[-1, 1]$], [$[0, pi]$],
  [$arctan x$], [all real numbers], [$display((-pi/2, pi/2))$],
))

#fig("h09_arcsin_arctan", width: 88%)

The notation $sin^(-1) x$ also means $arcsin x$. It does *not* mean $display(1/(sin x))$.

#example("9.1", [Exact values])[
  Find (a) $arcsin display(1/2)$ #h(1em) (b) $arccos display(1/2)$ #h(1em) (c) $arctan(-1)$ #h(1em) (d) $arcsin(-1)$.

  #sol[ (a) $display(pi/6)$, since $sin display(pi/6) = display(1/2)$ and $display(pi/6)$ is in the range.
  (b) $display(pi/3)$.
  (c) $display(-pi/4)$, not $display((3pi)/4)$, because the range of arctan is $display((-pi/2, pi/2))$.
  (d) $display(-pi/2)$.]
]

#check("9.1")[
  Find each exact value.
  #grid(columns: (1fr, 1fr, 1fr), column-gutter: 12pt, row-gutter: 2pt,
  [
  + $arcsin display(sqrt(3)/2)$
  + $arccos 0$
  ],
  [
  #set enum(start: 3)
  + $arctan sqrt(3)$
  + $arcsin display((-1/2))$
  ],
  [
  #set enum(start: 5)
  + $arccos display((-1/2))$
  + $arctan 0$
  ])
]

== Deriving the derivatives

Use implicit differentiation, as in Lesson 6.

#example("9.2", [The derivative of $arcsin x$])[
  #sol[ Let $y = arcsin x$. Then $sin y = x$. Differentiate: $display(cos y (d y)/(d x) = 1)$, so $display((d y)/(d x) = 1/(cos y))$.
  \
  To write this in $x$: $cos y = sqrt(1 - sin^2 y) = sqrt(1 - x^2)$. The positive root is correct because $y$ is between $display(-pi/2)$ and $display(pi/2)$, where cosine is not negative. So
  $ d/(d x) [arcsin x] = 1/sqrt(1 - x^2). $]
]

#example("9.3", [The derivative of $arctan x$])[
  #sol[ Let $y = arctan x$. Then $tan y = x$, so $display(sec^2 y (d y)/(d x) = 1)$. Using $sec^2 y = 1 + tan^2 y = 1 + x^2$,
  $ d/(d x) [arctan x] = 1/(1 + x^2). $]
]

Since $arccos x = display(pi/2) - arcsin x$, the derivative of $arccos x$ is the negative of the derivative of $arcsin x$.

#defbox(title: "Inverse trig derivatives")[
  #grid(columns: (1fr, 1fr), row-gutter: 12pt,
    [$display(d/(d x)) [arcsin x] = display(1/sqrt(1 - x^2))$], [$display(d/(d x)) [arcsin u] = display((u')/sqrt(1 - u^2))$],
    [$display(d/(d x)) [arccos x] = display(-1/sqrt(1 - x^2))$], [$display(d/(d x)) [arccos u] = display(-(u')/sqrt(1 - u^2))$],
    [$display(d/(d x)) [arctan x] = display(1/(1 + x^2))$], [$display(d/(d x)) [arctan u] = display((u')/(1 + u^2))$],
  )
  *For reference:*
  #grid(columns: (1fr, 1fr, 1fr), column-gutter: 8pt,
    [$display(d/(d x)) [arccot x] = display(-1/(1 + x^2))$],
    [$display(d/(d x)) [arcsec x] = display(1/(|x| sqrt(x^2 - 1)))$],
    [$display(d/(d x)) [arccsc x] = display(-1/(|x| sqrt(x^2 - 1)))$])
]

#example("9.4", [With the Chain Rule])[
  Differentiate (a) $y = arctan(3x)$ #h(1em) (b) $y = arcsin(x^2)$ #h(1em) (c) $y = x arctan x$.

  #sol[ (a) $display((d y)/(d x) = 3/(1 + (3x)^2) = 3/(1 + 9x^2))$.
  \
  (b) $display((d y)/(d x) = (2x)/sqrt(1 - (x^2)^2) = (2x)/sqrt(1 - x^4))$.
  \
  (c) Product Rule: $display((d y)/(d x) = arctan x + x/(1 + x^2))$.]
]

#example("9.5", [A tangent line])[
  Write the tangent line to $y = arctan x$ at $x = 1$.

  #sol[ The point is $display((1, pi/4))$. The slope is $display(1/(1 + 1^2) = 1/2)$. The line is $display(y - pi/4 = 1/2 (x - 1))$.]
]

#check("9.2")[
  + Differentiate $y = arcsin(5x)$.
  + Differentiate $y = arctan(x^2)$.
  + Differentiate $y = arccos(2x)$.
  + Differentiate $y = x^2 arctan x$.
  + Write the tangent line to $y = arcsin x$ at $x = display(1/2)$.
]

#warnbox[
  - *Wrong range.* $arctan(-1) = display(-pi/4)$, not $display((3pi)/4)$. Answers must lie in the range.
  - *Mixing up formulas.* $display(d/(d x)) [arctan x] = display(1/(1 + x^2))$, not $sec^2 x$ (that is the derivative of $tan x$).
  - *Forgetting to square the inside.* $display(d/(d x)) [arctan(3x)] = display(3/(1 + 9x^2))$, not $display(3/(1 + 3x^2))$.
  - *Reading $sin^(-1) x$ as a reciprocal.* $sin^(-1) x = arcsin x$, but $(sin x)^(-1) = csc x$.
]

#practice(9)[
  #block(breakable: false)[Differentiate in Problems 1 to 8.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
  + $y = arcsin(3x)$
  + $y = arctan display(x/3)$
  + $y = arccos(x^3)$
  + $f(x) = arctan sqrt(x)$
  ],
  [
  #set enum(start: 5)
  + $y = arcsin(e^x)$
  + $y = (arctan x)^2$
  + $y = x arcsin x$
  + $y = arctan(ln x)$
  ])]
  #set enum(start: 9)
  + Find the exact values: (a) $arctan sqrt(3)$ #h(1em) (b) $arcsin display((-sqrt(2)/2))$ #h(1em) (c) $arccos(-1)$.
  + Let $f(x) = arctan(2x)$. Find $f'(display(1/2))$ and the tangent line at $x = display(1/2)$.
  + Show that $display(d/(d x)) [arcsin x + arccos x] = 0$. What does this tell you about $arcsin x + arccos x$?
  + Find all $x$ where $y = arctan x - display(x/2)$ has a horizontal tangent line.
  + The function $f(x) = tan x$ on $display((-pi/2, pi/2))$ has inverse $arctan x$. Use the inverse formula from Lesson 8 to find the slope of $y = arctan x$ at $x = 1$. Compare with Example 9.5.
]
