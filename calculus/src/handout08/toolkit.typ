#import "tpl.typ": *

#part([Toolkit: What You Need Before You Start], about: [The integral rules from Handout 6, the geometry formulas, and the calculator steps used in this handout. Come back to these pages whenever a step looks unfamiliar.])

== One plan for the whole handout

Every lesson in this handout uses the same plan. You met it in Handout 6, where thin rectangles under a curve added up to an integral.

#grid(columns: (1fr, 40%), column-gutter: 14pt, align: (top, horizon),
[
#keybox(title: "Slice, find the size of one piece, add")[
  + *Slice* the quantity into many thin pieces.
  + *Find the size of one piece.* A thin strip has area $("top" - "bottom") dif x$. A thin slab of a solid has volume $A(x) dif x$. A thin disc has volume $pi R^2 dif x$.
  + *Add the pieces* with a definite integral. As the pieces get thinner, the Riemann sum becomes the integral.
]
],
fig("p00_slices", width: 100%, caption: [Thin strips between two curves. One strip has width $dif x$.]))

== Antiderivatives from Handout 6

Every indefinite integral ends with $+ C$. For a definite integral the $C$ cancels, so you can leave it out.

#align(center, table(
  columns: (auto, auto),
  align: (left + horizon, left + horizon),
  inset: (x: 9pt, y: 5pt),
  stroke: 0.5pt + rgb("#9aa7b4"),
  [$integral x^n dif x = display(x^(n + 1)/(n + 1)) + C quad (n != -1)$], [$integral display(1/x) dif x = ln abs(x) + C$],
  [$integral sqrt(x) dif x = display(2/3) x^(3/2) + C$], [$integral e^x dif x = e^x + C$],
  [$integral e^(k x) dif x = display(1/k) e^(k x) + C quad (k != 0)$], [$integral cos x dif x = sin x + C$],
  [$integral sin x dif x = -cos x + C$], [$integral sec^2 x dif x = tan x + C$],
  [$integral display(1/(1 + x^2)) dif x = arctan x + C$], [$integral display(1/sqrt(1 - x^2)) dif x = arcsin x + C$],
))

== Definite integrals: FTC 2 and the properties

*Fundamental Theorem of Calculus (FTC 2):* if $F' = f$ and $f$ is continuous on $[a, b]$, then
$ integral_a^b f(x) dif x = F(b) - F(a). $
For example, $integral_1^4 sqrt(x) dif x = [display(2/3) x^(3/2)]_1^4 = display(16/3) - display(2/3) = display(14/3)$.

*Properties:* $integral_a^b (f + g) dif x = integral_a^b f dif x + integral_a^b g dif x$ and $integral_a^b k f dif x = k integral_a^b f dif x$. Also $integral_a^a f dif x = 0$, $integral_b^a f dif x = -integral_a^b f dif x$, and $integral_a^b f dif x = integral_a^c f dif x + integral_c^b f dif x$.

*Signed area and $abs(f)$:* a definite integral counts area below the $x$-axis as *negative*. To get the total area, or a total distance, integrate $abs(f)$: split the interval where $f$ changes sign and add the sizes of the pieces. For example, $integral_0^2 (x - 1) dif x = 0$, but $integral_0^2 abs(x - 1) dif x = display(1/2) + display(1/2) = 1$.

== $u$-substitution with changed limits

Choose $u$ = the inside function, find $dif u$, and change the limits to $u$-values. Then you never go back to $x$:
$ integral_0^1 x e^(x^2) dif x, quad u = x^2, quad dif u = 2x dif x: quad 1/2 integral_0^1 e^u dif u = 1/2 (e - 1). $

*Square before you integrate.* Volume formulas square a radius or a side. Expand first: $(4 - x^2)^2 = 16 - 8x^2 + x^4$, $(sqrt(x))^2 = x$, $(e^x)^2 = e^(2x)$, $(sec x)^2 = sec^2 x$. Never write $(a - b)^2 = a^2 - b^2$.

== Geometry formulas

Use these to find integrals from graphs (Lessons 1 and 2), to write the area of a cross section (Lessons 7 and 8), and to check a volume answer.

#grid(columns: (1fr, 1fr), column-gutter: 14pt, align: (top, top),
align(center, table(
  columns: (auto, auto),
  align: (left + horizon, left + horizon),
  inset: (x: 8pt, y: 2.5pt),
  stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if y == 0 { accent-light } else { none },
  [*Area of a*], [*Formula*],
  [rectangle], [$b h$],
  [triangle], [$display(1/2) b h$],
  [trapezoid], [$display(1/2) (b_1 + b_2) h$],
  [circle, radius $r$], [$pi r^2$],
  [semicircle, radius $r$], [$display(1/2) pi r^2$],
  [quarter circle, radius $r$], [$display(1/4) pi r^2$],
  [equilateral triangle, side $s$], [$display(sqrt(3)/4) s^2$],
  [isosceles right triangle, legs $s$], [$display(1/2) s^2$],
)),
[
#align(center, table(
  columns: (auto, auto),
  align: (left + horizon, left + horizon),
  inset: (x: 8pt, y: 2.5pt),
  stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if y == 0 { accent-light } else { none },
  [*Volume of a*], [*Formula*],
  [cylinder, radius $r$, height $h$], [$pi r^2 h$],
  [cone, radius $r$, height $h$], [$display(1/3) pi r^2 h$],
  [sphere, radius $r$], [$display(4/3) pi r^3$],
  [square pyramid, base side $s$, height $h$], [$display(1/3) s^2 h$],
))
#fig("p00_tri", width: 88%, caption: [Equilateral triangle: height $h = display(sqrt(3)/2) s$.])
])

The equilateral triangle formula comes from the picture: the height is $sqrt(s^2 - (s/2)^2) = display(sqrt(3)/2) s$, so the area is $display(1/2) dot s dot display(sqrt(3)/2) s = display(sqrt(3)/4) s^2$.

== Where do two curves meet?

Most area and volume problems start by finding where the curves cross. Set the two formulas equal and solve.

- *Factor:* $x^2 = x + 2$ gives $x^2 - x - 2 = 0$, so $(x - 2)(x + 1) = 0$ and $x = -1$ or $x = 2$.
- *Square both sides, then check:* $sqrt(x) = display(x/2)$ gives $x = display(x^2/4)$, so $x(x - 4) = 0$ and $x = 0$ or $x = 4$. Both work in the first equation. Squaring can add false answers, so always check.
- *Trigonometry:* $sin x = cos x$ on $[0, display(pi/2)]$ gives $tan x = 1$, so $x = display(pi/4)$.
- *Which curve is on top?* Test one $x$ between the crossing points. At $x = 0$ (between $-1$ and $2$): $x + 2 = 2$ and $x^2 = 0$, so the line $y = x + 2$ is on top there.

Some equations, like $cos x = x$, cannot be solved with algebra. Use the calculator (next section). It gives $x approx 0.739085$.

== Calculator steps

These steps work on any graphing calculator. Your calculator's menus may use other names.

#keybox(title: "Using the calculator on this handout")[
  + *Radian mode*, always.
  + *A definite integral:* use the numerical integral command. Enter the integrand, the variable, the lower limit, and the upper limit. Example: $integral_0^1 e^(-x^2) dif x approx 0.747$.
  + *An intersection point:* graph $y_1 = f(x)$ and $y_2 = g(x)$ and use the intersect feature, or solve $f(x) - g(x) = 0$ with the equation solver. Give a starting guess near the crossing you want.
  + *Store it:* save the $x$-value in a memory letter such as $A$ or $B$ at full accuracy. Then type $A$ as a limit of the integral. Do not round to $0.739$ first: early rounding can change the third decimal of the answer.
  + *Absolute value:* use the abs( ) command, for example to find $integral_0^3 abs(v(t)) dif t$ in one step.
  + *Write first:* on the AP exam, write the integral you are evaluating on paper, then give the answer to three decimal places.
]
