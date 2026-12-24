#import "tpl.typ": *

#part([Quick Reference: The Derivative], about: [Everything from Lessons 1 to 11 on two pages.])

#let qr(title, body) = block(width: 100%, stroke: 0.7pt + rgb("#b8c4d0"), radius: 3pt, inset: (x: 9pt, y: 7pt), breakable: false, below: 8pt)[#text(weight: "bold", fill: accent)[#title] #v(2pt) #body]

#set text(size: 10pt)
#set par(justify: false, leading: 0.7em)

#columns(2, gutter: 12pt)[
#qr([Rates of change])[
  Average on $[a, b]$: $display((f(b) - f(a))/(b - a))$, the slope of a secant line.
  Instantaneous at $a$: the limit of average rates as the interval shrinks; the slope of the tangent line.
]
#qr([Definition of the derivative])[
  $ f'(a) = lim_(h -> 0) (f(a + h) - f(a))/h = lim_(x -> a) (f(x) - f(a))/(x - a) $
  $ f'(x) = lim_(h -> 0) (f(x + h) - f(x))/h $
  Steps: find $f(a + h)$, subtract $f(a)$, divide by $h$ and cancel, let $h -> 0$.
]
#qr([Notation])[
  $f'(x)$, #h(3pt) $y'$, #h(3pt) $display((d y)/(d x))$, #h(3pt) $display(d/(d x)) [f(x)]$. #h(3pt) At a number: $f'(3)$ or $lr((d y)/(d x) |)_(x = 3)$.
]
#qr([A limit that is a derivative])[
  $lim_(h -> 0) display((f(a + h) - f(a))/h)$ or $lim_(x -> a) display((f(x) - f(a))/(x - a))$: name $f$ and $a$, then the limit equals $f'(a)$.
]
#qr([Tangent and normal lines at $x = a$])[
  Tangent: $y - f(a) = f'(a)(x - a)$. #h(4pt) Normal slope: $display(-1/(f'(a)))$.
  Horizontal tangent where $f'(x) = 0$.
  Local linearity: $f(x) approx f(a) + f'(a)(x - a)$ for $x$ near $a$.
]
#qr([Estimating $f'(a)$])[
  *Table:* slope between the closest data points on each side of $a$. Give units.
  *Graph:* slope of the tangent line (rise over run of two points on it).
  *Calculator:* $display((f(a + h) - f(a - h))/(2h))$ with tiny $h$.
]
#qr([Graph of $f'$ from the graph of $f$])[
  $f$ rising $=> f' > 0$. #h(4pt) $f$ falling $=> f' < 0$. #h(4pt) Horizontal tangent $=> f' = 0$. Steeper $f$ means $f'$ farther from $0$.
]
#qr([Differentiability])[
  Differentiable at $a$ $=>$ continuous at $a$. Not the other way around.
  $f'(a)$ fails to exist at a *corner*, a *cusp*, a *vertical tangent*, or a *discontinuity*.
  Piecewise at a break point: (1) the pieces must meet; (2) the slopes of the pieces must match.
]
#qr([Top mistakes])[
  - $(f g)' != f' g'$ and $(f/g)' != f'/g'$.
  - Quotient Rule: top's derivative comes first, and square the bottom.
  - $display(d/(d x)) [cos x] = -sin x$; all "co" functions get a minus sign.
  - The derivative of a constant (like $e^2$ or $pi$) is $0$.
  - $f'(a)$ is a slope, not a height.
]
#colbreak()
#qr([Basic rules])[
  #table(
    columns: (auto, 1fr),
    inset: (x: 6pt, y: 6pt),
    stroke: 0.5pt + rgb("#9aa7b4"),
    fill: (x, y) => if y == 0 { accent-light } else { none },
    [*Function*], [*Derivative*],
    [$c$ (constant)], [$0$],
    [$x^n$], [$n x^(n - 1)$],
    [$c f(x)$], [$c f'(x)$],
    [$f(x) plus.minus g(x)$], [$f'(x) plus.minus g'(x)$],
    [$f(x) g(x)$], [$f'(x) g(x) + f(x) g'(x)$],
    [$display(f(x)/g(x))$], [$display((f'(x) g(x) - f(x) g'(x))/[g(x)]^2)$],
  )
]
#qr([Special functions])[
  #table(
    columns: (auto, 1fr),
    inset: (x: 6pt, y: 6pt),
    stroke: 0.5pt + rgb("#9aa7b4"),
    fill: (x, y) => if y == 0 { accent-light } else { none },
    [*Function*], [*Derivative*],
    [$sin x$], [$cos x$],
    [$cos x$], [$-sin x$],
    [$tan x$], [$sec^2 x$],
    [$cot x$], [$-csc^2 x$],
    [$sec x$], [$sec x tan x$],
    [$csc x$], [$-csc x cot x$],
    [$e^x$], [$e^x$],
    [$ln x$], [$display(1/x)$ #h(3pt) $(x > 0)$],
  )
  Trig derivatives need radians.
]
#colbreak()
#qr([Rewrite before you differentiate])[
  #box[$sqrt(x) = x^(1/2)$], #h(3pt) #box[$display(1/x^n) = x^(-n)$], #h(3pt) #box[$display((x^2 + 3)/x = x + 3x^(-1))$], #h(3pt) #box[$(x + 1)^2 = x^2 + 2x + 1$], #h(3pt) #box[$ln(x^3) = 3 ln x$], #h(3pt) #box[$e^(x + 2) = e^2 e^x$].
]
#qr([Velocity])[
  If $s(t)$ is position, then velocity is $v(t) = s'(t)$. At rest when $v(t) = 0$. Moving in the positive direction when $v(t) > 0$.
]
]
