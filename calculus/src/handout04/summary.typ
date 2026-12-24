#import "tpl.typ": *

#part([Quick Reference: Derivatives in Context], about: [Everything from Lessons 1 to 10 on two pages.])

#let qr(title, body) = block(width: 100%, stroke: 0.7pt + rgb("#b8c4d0"), radius: 3pt, inset: (x: 10pt, y: 9pt), breakable: false, below: 11pt)[#text(weight: "bold", fill: accent)[#title] #v(2pt) #body]

#set text(size: 10.8pt)
#set par(justify: false, leading: 0.78em)
#show math.equation.where(block: false): it => box(it)

#columns(2, gutter: 12pt)[
#qr([Rates and units])[
  Average rate on $[a, b]$: $display((f(b) - f(a))/(b - a))$. Instantaneous rate: $f'(a)$.
  Units of $f'$: output units per input unit. Units of $f''$: output units per input unit per input unit.
]
#qr([Interpretation sentence])[
  "At $t = 5$ minutes, the amount of water in the tank is *decreasing* at a rate of $3$ gallons per minute."
  Say: the input value with units, the quantity, increasing or decreasing, the rate with units.
]
#qr([Estimating from a table])[
  Use the two closest data points around $a$: $display(f'(a) approx (f(b) - f(c))/(b - c))$ with $c < a < b$. At an endpoint, use the nearest neighbor. Show the quotient, not only the number.
  If $f$ is differentiable on $[a, b]$ and $display((f(b) - f(a))/(b - a) = m)$, then $f'(c) = m$ for some $c$ in $(a, b)$.
]
#qr([Straight-line motion])[
  Velocity $v(t) = s'(t)$; acceleration $a(t) = v'(t) = s''(t)$; speed $= |v(t)|$.
  - $v > 0$: moving right (up). $v < 0$: moving left (down).
  - At rest: $v = 0$. Changes direction: $v$ *changes sign*.
  - Speeding up: $v$ and $a$ have the *same* sign. Slowing down: opposite signs.
  - Total distance: split at turning points, add $|s(b) - s(a)|$ for each piece.
  - Vertical motion: $h(t) = -16t^2 + v_0 t + h_0$ (feet) or $-4.9t^2 + v_0 t + h_0$ (meters). Highest point where $v = 0$.
]
#qr([Other contexts])[
  Marginal cost $C'(x) approx C(x + 1) - C(x)$, the cost of one more item (dollars per item).
  Amount with rate in $R$ and rate out $D$: $A'(t) = R(t) - D(t)$. Positive: amount increasing.
]
#qr([Common related-rates equations])[
  Ladder: $x^2 + y^2 = L^2$. Sphere: $V = display(4/3) pi r^3$. Cone: $V = display(1/3) pi r^2 h$.
  Angle of elevation: $tan theta = display(h/d)$; $display(d/(d t)) [tan theta] = sec^2 theta display((d theta)/(d t))$, in radians per unit time.
]
#qr([Related rates plan])[
  + Draw and label. Constants get numbers; changing quantities get letters.
  + List the given rate and the wanted rate with units. Decreasing means negative.
  + Write an equation linking the variables (Pythagoras, similar triangles, area, volume, trig).
  + Remove extra variables (for a cone, $r = display(R/H) h$) *before* differentiating.
  + Differentiate with respect to $t$. Then substitute the numbers.
  + Answer in a sentence with units.
]
#qr([Linear approximation])[
  $ L(x) = f(a) + f'(a)(x - a) $
  Use $f(x) approx L(x)$ for $x$ near $a$.
  $f'' > 0$ (bends up): tangent line is below, so the estimate is too *small*. $f'' < 0$ (bends down): too *big*.
]
#qr([L'Hôpital's Rule])[
  If $display(lim_(x -> a) f(x) = lim_(x -> a) g(x) = 0)$ (or both $plus.minus oo$), then
  $ lim_(x -> a) f(x)/g(x) = lim_(x -> a) (f'(x))/(g'(x)) $
  when the right side exists. Check the form first. Differentiate top and bottom separately (no Quotient Rule). Repeat if still $display(0/0)$.
  Growth: $ln x$ is slower than $x^n$, which is slower than $e^x$, as $x -> oo$.
]
#qr([Top mistakes])[
  - Units of $f$ given for $f'$.
  - Plugging in numbers before differentiating.
  - A decreasing quantity given a positive rate.
  - "At rest" called a change of direction without a sign change.
  - Speeding up judged by the sign of $a$ alone.
  - L'Hôpital used on a form that is not $display(0/0)$ or $display(oo/oo)$.
]
]
