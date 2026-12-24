#import "tpl.typ": *

#part([Quick Reference: Analyzing Functions], about: [Everything from Lessons 1 to 12 on two pages.])

#let qr(title, body) = block(width: 100%, stroke: 0.7pt + rgb("#b8c4d0"), radius: 3pt, inset: (x: 10pt, y: 9pt), breakable: false, below: 11pt)[#text(weight: "bold", fill: accent)[#title] #v(2pt) #body]

#set text(size: 10.8pt)
#set par(justify: false, leading: 0.78em)
#show math.equation.where(block: false): it => box(it)

#columns(2, gutter: 12pt)[
#qr([Mean Value Theorem])[
  If $f$ is continuous on $[a, b]$ and differentiable on $(a, b)$, then for some $c$ in $(a, b)$:
  $ f'(c) = (f(b) - f(a))/(b - a). $
  Rolle's Theorem: if also $f(a) = f(b)$, then $f'(c) = 0$. Name both conditions in a justification.
]
#qr([Extreme Value Theorem])[
  If $f$ is continuous on a *closed* interval $[a, b]$, then $f$ has an absolute maximum and an absolute minimum on $[a, b]$.
]
#qr([Critical points])[
  $c$ is a critical point if $c$ is in the domain of $f$ and $f'(c) = 0$ or $f'(c)$ does not exist. A local extremum inside an interval happens only at a critical point, but a critical point need not be an extremum ($x^3$ at $0$).
]
#qr([Increasing and decreasing])[
  $f' > 0$ on an interval: $f$ increasing. $f' < 0$: $f$ decreasing. Use a sign chart of $f'$ with all critical points.
]
#qr([First Derivative Test])[
  At a critical point $c$:
  - $f'$ changes from $+$ to $-$: local maximum.
  - $f'$ changes from $-$ to $+$: local minimum.
  - no sign change: neither.
]
#qr([Candidates Test (closed interval)])[
  + Find the critical points inside $[a, b]$.
  + Evaluate $f$ at them and at $a$ and $b$.
  + Largest value: absolute max. Smallest: absolute min.
]
#qr([Concavity and inflection])[
  $f'' > 0$ (or $f'$ increasing): concave up. $f'' < 0$ (or $f'$ decreasing): concave down.
  Inflection point: $f$ is continuous there and concavity *changes* ($f''$ changes sign). $f'' = 0$ alone is not enough ($x^4$ at $0$).
]
#qr([Second Derivative Test])[
  If $f'(c) = 0$ and $f''(c) > 0$: local min. If $f''(c) < 0$: local max. If $f''(c) = 0$: no conclusion; use the First Derivative Test.
  Only one critical point on an interval: a local extremum there is the absolute one.
]
#qr([Reading the graph of $f'$])[
  - $f'$ above the axis: $f$ increasing. Below: decreasing.
  - $f'$ crosses the axis from above to below: local max of $f$. From below to above: local min.
  - $f'$ rising: $f$ concave up. Falling: concave down.
  - Peaks and valleys of $f'$: inflection points of $f$.
]
#qr([Curve-sketching checklist])[
  Domain; intercepts; asymptotes; sign chart of $f'$ (increasing, decreasing, extrema); sign chart of $f''$ (concavity, inflection); plot the key points; join them with the right shape.
]
#qr([Optimization plan])[
  + Name the quantity to make largest or smallest.
  + Draw, label, and write the constraint.
  + Write the quantity as a function of one variable, with its domain.
  + Find critical points.
  + Justify the absolute max or min (Candidates Test, or one critical point with a derivative test).
  + Answer the question asked, with units.
]
#qr([Implicit relations])[
  Write $display((d y)/(d x) = N/D)$.
  - Horizontal tangent: $N = 0$ and $D != 0$.
  - Vertical tangent: $D = 0$ and $N != 0$.
  - Use the curve's equation to find the actual points.
  At a point with $y' = 0$: $y'' > 0$ gives a local min of $y$, $y'' < 0$ a local max.
]
#qr([Justification sentences])[
  - "$f$ has a relative maximum at $x = 2$ because $f'$ changes from positive to negative there."
  - "The graph of $f$ is concave up on $(1, 3)$ because $f''(x) > 0$ there."
  - "By the Mean Value Theorem, since $f$ is differentiable (so continuous) on $[1, 5]$, there is a $c$ in $(1, 5)$ with $f'(c) = 2$."
]
#qr([Top mistakes])[
  - Calling every critical point a max or min.
  - Forgetting the endpoints in the Candidates Test.
  - Saying "inflection" where $f'' = 0$ but does not change sign.
  - Reading the graph of $f'$ as if it were the graph of $f$.
  - Giving the location when the question asks for the value.
]
]
