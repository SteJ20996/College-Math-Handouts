#import "tpl.typ": *

#[
#set par(justify: false)
#set text(hyphenate: false)
#part([Quick Reference: BC Topics in Integration and Differential Equations], about: [Everything from Lessons 1 to 12 on two pages.])
]

#let qr(title, body) = block(width: 100%, stroke: 0.7pt + rgb("#b8c4d0"), radius: 3pt, inset: (x: 9pt, y: 7pt), breakable: false, below: 8pt)[#text(weight: "bold", fill: accent)[#title] #v(2pt) #body]
#let qtable(cols, ..cells) = align(center, table(
  columns: cols,
  align: center + horizon,
  inset: (x: 5pt, y: 3pt),
  stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if y == 0 { accent-light } else { none },
  ..cells,
))

#set text(size: 9.5pt)
#set par(justify: false, leading: 0.6em)
#set list(spacing: 0.55em)
#set enum(spacing: 0.55em)
#show math.equation.where(block: false): it => box(it)
#show math.equation.where(block: true): set block(above: 6pt, below: 6pt)

#grid(columns: (1fr, 1fr), column-gutter: 12pt,
[
#qr([Integration by parts (Lesson 1)])[
  $ integral u dif v = u v - integral v dif u $
  - From the product rule $(u v)' = u v' + v u'$. List the parts: $u$, $dif v$ (chosen), $dif u$, $v$ (found).
  - *Choose $u$* to get simpler when differentiated; $dif v$ must be easy to integrate. Guide (LIATE): Log, Inverse trig, Algebraic, Trig, Exponential; the first on the list is usually $u$.
  - $inline(integral ln x dif x)$, $inline(integral arctan x dif x)$: $u = ln x$ (or $arctan x$), $dif v = dif x$.
  - *Definite:* $inline(integral_a^b u dif v = [u v]_a^b - integral_a^b v dif u)$. *Check* by differentiating.
  - *Not parts:* $inline(integral x e^(x^2) dif x)$ is a substitution ($w = x^2$).
]
#qr([Repeated parts and the tabular method (Lesson 2)])[
  #grid(columns: (1fr, auto), column-gutter: 8pt, align: (left + horizon, center + horizon),
  [For $x^n$ times $e^(a x)$, $sin(a x)$ or $cos(a x)$: column D differentiates $x^n$ down to $0$, column I integrates the other factor. Multiply along the diagonals with signs $+, -, +, dots$],
  qtable(3, [], [*D*], [*I*], [$+$], [$x^2$], [$e^x$], [$-$], [$2x$], [$e^x$], [$+$], [$2$], [$e^x$], [], [$0$], [$e^x$]))
  $ integral x^2 e^x dif x = x^2 e^x - 2x e^x + 2e^x + C $
  - $e^x sin x$, $e^x cos x$: parts twice, call the integral $I$, solve for $I$.
  - *Values from a table:* \ $inline(integral_a^b x f'(x) dif x = [x f(x)]_a^b - integral_a^b f(x) dif x)$ \ $inline(integral_a^b x f''(x) dif x = [x f'(x)]_a^b - (f(b) - f(a)))$
]
#qr([Which technique? Ask in this order (Lesson 4)])[
  + *Basic rule*, perhaps after rewriting?
  + *Substitution:* an inside function and its derivative?
  + Top degree $>=$ bottom degree? *Long division.*
  + Different linear factors? *Partial fractions.*
  + Quadratic bottom, no real roots? *Complete the square.*
  + Unlike product ($x e^x$, $x sin x$, $ln x$)? *Parts.*
]
],
[
#qr([Partial fractions (Lesson 3)])[
  For a proper fraction (degree of top $<$ degree of bottom) whose bottom is a product of *different* linear factors:
  $ (p x + q)/((x - a)(x - b)) = A/(x - a) + B/(x - b) $
  - *Fast way:* multiply by $(x - a)(x - b)$, then put $x = a$ (gives $A$) and $x = b$ (gives $B$). *Or* match coefficients and solve a $2 times 2$ system. Three factors: add $D/(x - d)$.
  - Integrate: $inline(integral display(A/(x - a)) dif x) = A ln abs(x - a) + C$.
  - Combine logs: $ln abs(x - 1) - ln abs(x + 2) = ln abs((x - 1)/(x + 2))$. *Check:* add the fractions back.
]
#qr([Long division first; bottoms that do not factor (Lesson 4)])[
  - Degree of top $>=$ degree of bottom: *divide first*, then split the remainder:
  $ (x^2 + 1)/(x^2 - 1) = 1 + 2/(x^2 - 1) = 1 + 1/(x - 1) - 1/(x + 1) $
  - Factor first: $x^2 - 5x + 6 = (x - 2)(x - 3)$.
  - $x^2 + 1$, $x^2 + 4x + 5$ (no real roots): *not* partial fractions. Complete the square and use arctan, or substitute when the top is the derivative of the bottom: $inline(integral display((2x)/(x^2 + 1)) dif x) = ln(x^2 + 1) + C$.
]
#qr([Top mistakes])[
  - Leaving out $+ C$, or the absolute value in a log.
  - Sign errors in repeated parts. Partial fractions before long division.
  - Using the FTC across a vertical asymptote.
  - Euler: reusing the old slope; judging over/under from one point.
  - Forgetting the $1$ in $sqrt(1 + (f')^2)$, or using $f$ for $f'$.
]
])
#pagebreak()
#grid(columns: (1fr, 1fr), column-gutter: 12pt,
[
#qr([Improper integrals (Lessons 5 and 6)])[
  An *improper integral* has an infinite limit, or an integrand that blows up on $[a, b]$. Replace the bad place by a letter and take a limit:
  $ integral_a^oo f(x) dif x = lim_(b -> oo) integral_a^b f(x) dif x $
  $ integral_a^b f(x) dif x = lim_(t -> a^+) integral_t^b f(x) dif x quad ("blows up at" a) $
  - *Converges:* the limit is a finite number. Otherwise it *diverges*.
  - For $inline(integral_(-oo)^oo)$ or a blow-up *inside* $[a, b]$, split in two. Both pieces must converge.
  - *Spot it first:* zeros of the bottom, $ln x$ at $0$, $tan x$ at $pi/2$. The FTC across an asymptote gives a wrong answer.
  #qtable(3, [*$p$-test*], [*converges*], [*diverges*], [$inline(integral_1^oo display(1/x^p) dif x)$], [$p > 1$], [$p <= 1$], [$inline(integral_0^1 display(1/x^p) dif x)$], [$p < 1$], [$p >= 1$])
  - $p = 1$, that is $1/x$, diverges on both.
  - Limits (L'Hôpital, Handout 4): $(ln b)/b -> 0$ and $b e^(-b) -> 0$ as $b -> oo$; $a ln a -> 0$ as $a -> 0^+$.
]
#qr([Euler's method (Lessons 7 and 8)])[
  From $(x_0, y_0)$ with step size $Delta x$, follow the tangent line one step, then use the slope at the new point:
  $ x_(n + 1) = x_n + Delta x, quad y_(n + 1) = y_n + m_n Delta x $
  where $m_n$ is the value of $(dif y)/(dif x)$ at $(x_n, y_n)$. Table columns: $n$, $x_n$, $y_n$, $m_n$, $Delta y = m_n Delta x$.
  - One step is the tangent line approximation (Handout 4). Steps to the left: $Delta x < 0$. Smaller steps: closer to the exact value.
  - *Over or under:* find $(dif^2 y)/(dif x^2)$ (differentiate, then substitute $(dif y)/(dif x)$). Concave up on the whole stretch: tangent lines lie *below* the curve, Euler *underestimates*. Concave down: Euler *overestimates*. If the sign changes, you cannot tell.
]
],
[
#qr([Logistic models (Lessons 9 and 10)])[
  $ (dif P)/(dif t) = k P (1 - P/L), quad k > 0, quad L > 0 $
  $k$ is the growth constant, $L$ the *carrying capacity*. Same equation: $k/L P (L - P)$, or $a P - b P^2$ with $k = a$ and $L = a/b$.
  - Equilibrium solutions $P = 0$ and $P = L$. $P$ increases for $0 < P < L$ and decreases for $P > L$.
  - $inline(lim_(t -> oo) P(t) = L)$ for every $P(0) > 0$, also when $P(0) > L$.
  - *Fastest growth* at $P = L/2$ (vertex of the parabola $(dif P)/(dif t)$ against $P$); the largest rate is $(k L)/4$.
  - $(dif^2 P)/(dif t^2) = k (1 - (2P)/L) (dif P)/(dif t)$: concave up for $0 < P < L/2$ and for $P > L$, concave down for $L/2 < P < L$; inflection point at $P = L/2$.
  $ P(t) = L/(1 + A e^(-k t)), quad A = (L - P(0))/P(0) $
  - $P = L/2$ when $t = (ln A)/k$.
  - Derivation: separate, then $1/(P (L - P)) = 1/L (1/P + 1/(L - P))$.
]
#qr([Arc length (Lessons 11 and 12)])[
  For a smooth curve (continuous derivative), use the letter $s$:
  $ s = integral_a^b sqrt(1 + (f'(x))^2) dif x quad "for" y = f(x) $
  $ s = integral_c^d sqrt(1 + (g'(y))^2) dif y quad "for" x = g(y) $
  - Use $dif y$ at a vertical tangent, or when $x = g(y)$ is simpler. The limits are then $y$-values.
  - *Arc length function:* $inline(s(x) = integral_a^x sqrt(1 + (f'(t))^2) dif t)$, so $(dif s)/(dif x) = sqrt(1 + (f'(x))^2)$ (FTC).
  - Exact by hand if $1 + (f')^2$ is linear or a perfect square; else use a calculator.
  - Length $>=$ the straight-line distance between the end points.
]
])
