#import "tpl.typ": *

#part([Quick Reference: The Chain Rule and Its Uses], about: [Everything from Lessons 1 to 11 on two pages.])

#let qr(title, body) = block(width: 100%, stroke: 0.7pt + rgb("#b8c4d0"), radius: 3pt, inset: (x: 9pt, y: 7pt), breakable: false, below: 8pt)[#text(weight: "bold", fill: accent)[#title] #v(2pt) #body]

#set text(size: 10pt)
#set par(justify: false, leading: 0.7em)
#show math.equation.where(block: false): it => box(it)

#columns(2, gutter: 12pt)[
#qr([Composite functions])[
  $(f compose g)(x) = f(g(x))$: $g$ is inside, $f$ is outside. Work from the inside out. The *last operation* you would do is the outside function. $sin^2 x = (sin x)^2$, but $sin x^2 = sin(x^2)$.
]
#qr([The Chain Rule])[
  $ (d y)/(d x) = (d y)/(d u) dot (d u)/(d x) quad quad d/(d x) [f(g(x))] = f'(g(x)) dot g'(x) $
  Outside derivative (inside left alone) times inside derivative. Three layers: three factors.
  Power form: $display(d/(d x)) [u^n] = n u^(n - 1) u'$.
]
#qr([Chain Rule with numbers])[
  $h = f compose g$: #h(3pt) $h'(a) = f'(g(a)) dot g'(a)$. Find the inside value $g(a)$ first.
  On a graph made of segments, $f'$ is the slope of the segment.
  Units cancel like fractions: $display("dollars"/"gallon" dot "gallons"/"mile" = "dollars"/"mile")$.
]
#qr([Implicit differentiation])[
  Differentiate both sides; each $y$-term gets a factor $y'$ (for example $display(d/(d x)) [y^2] = 2y y'$ and $display(d/(d x)) [x y] = y + x y'$). Collect the $y'$ terms, factor, divide.
  With $y' = display(N/D)$: horizontal tangent where $N = 0$, $D != 0$; vertical tangent where $D = 0$, $N != 0$. Solve together with the original equation.
]
#qr([Second derivative implicitly])[
  Differentiate $y'$ again, replace $y'$ by its formula, simplify with the original equation. For one point, plug in numbers right after each step.
  Circle $x^2 + y^2 = r^2$: $display(y' = -x/y)$, $display(y'' = -r^2/y^3)$.
]
#qr([Top mistakes])[
  - Forgetting the inside derivative: $display(d/(d x)) [e^(3x)] = 3e^(3x)$.
  - Changing the inside: $display(d/(d x)) [cos(x^2)] = -2x sin(x^2)$, not $-sin(2x)$.
  - $h'(1) = f'(g(1)) g'(1)$, not $f'(1) g'(1)$.
  - $display(d/(d x)) [2^x] = 2^x ln 2$, not $x 2^(x - 1)$.
  - $(f^(-1))'(b) = display(1/(f'(a)))$ with $f(a) = b$; not $display(1/(f'(b)))$.
  - $arctan(-1) = display(-pi/4)$: answers must lie in the range.
  - $f''$ is not $(f')^2$, and $f^((4))$ is not $f^4$.
]
#qr([Exponentials and logarithms])[
  #table(
    columns: (auto, 1fr),
    inset: (x: 6pt, y: 6pt),
    stroke: 0.5pt + rgb("#9aa7b4"),
    fill: (x, y) => if y == 0 { accent-light } else { none },
    [*Function*], [*Derivative*],
    [$e^u$], [$e^u u'$],
    [$a^u$], [$a^u ln a dot u'$],
    [$ln u$], [$display((u')/u)$],
    [$log_a u$], [$display((u')/(u ln a))$],
  )
  Use log rules first: $ln(a b) = ln a + ln b$, $ln display(a/b) = ln a - ln b$, $ln(a^k) = k ln a$.
]
#qr([Trig and inverse trig with the Chain Rule])[
  #table(
    columns: (auto, 1fr),
    inset: (x: 6pt, y: 6pt),
    stroke: 0.5pt + rgb("#9aa7b4"),
    fill: (x, y) => if y == 0 { accent-light } else { none },
    [*Function*], [*Derivative*],
    [$sin u$, #h(3pt) $cos u$], [$cos u dot u'$, #h(3pt) $-sin u dot u'$],
    [$tan u$, #h(3pt) $sec u$], [$sec^2 u dot u'$, #h(3pt) $sec u tan u dot u'$],
    [$arcsin u$], [$display((u')/sqrt(1 - u^2))$],
    [$arccos u$], [$display(-(u')/sqrt(1 - u^2))$],
    [$arctan u$], [$display((u')/(1 + u^2))$],
  )
  Ranges: $arcsin$ in $display([-pi/2, pi/2])$, $arccos$ in $[0, pi]$, $arctan$ in $display((-pi/2, pi/2))$.
]
#colbreak()
#qr([Inverse functions])[
  If $f(a) = b$ and $g = f^(-1)$, then
  $ g'(b) = 1/(f'(a)). $
  Find $a$ first: try small integers or read the table. The tangent line to $f^(-1)$ at $x = b$ goes through $(b, a)$ with slope $display(1/(f'(a)))$.
]
#qr([Higher-order derivatives])[
  Notation: $f''$, $f'''$, $f^((4))$, $display((d^2 y)/(d x^2))$. Acceleration: $a(t) = v'(t) = s''(t)$.
  $f'' > 0$: the graph bends up. $f'' < 0$: it bends down.
  Patterns: $sin x$ repeats every $4$ derivatives, and
  $ (d^n)/(d x^n) [e^(k x)] = k^n e^(k x), quad (d^n)/(d x^n) [1/x] = ((-1)^n n!)/x^(n + 1). $
]
#qr([Choosing a method])[
  Simplify first. Then the last operation decides the first rule: sum, product, quotient, or composite. Equation not solved for $y$: implicit.
]
]
