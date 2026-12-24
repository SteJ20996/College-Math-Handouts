#import "tpl.typ": *

#lesson(11, [Derivatives of $tan x$, $cot x$, $sec x$, and $csc x$], [Goal: derive and remember the other four trig derivatives, and choose a good strategy for any derivative in this handout.])

== Four derivatives from the Quotient Rule

Each of the other trig functions is a quotient of $sin x$ and $cos x$, so the Quotient Rule gives its derivative.

#example("11.1", [The derivative of $tan x$])[
  #sol[ $ d/(d x) [(sin x)/(cos x)] = (cos x dot cos x - sin x dot (-sin x))/(cos^2 x) = (cos^2 x + sin^2 x)/(cos^2 x) = 1/(cos^2 x) = sec^2 x. $]
]

#example("11.2", [The derivative of $sec x$])[
  #sol[ $ d/(d x) [1/(cos x)] = (0 dot cos x - 1 dot (-sin x))/(cos^2 x) = (sin x)/(cos^2 x) = 1/(cos x) dot (sin x)/(cos x) = sec x tan x. $]
]

The same steps with $display(cot x = (cos x)/(sin x))$ and $display(csc x = 1/(sin x))$ give the other two (Check 11.1, Problem 4).

#defbox(title: "All six trig derivatives")[
  #grid(columns: (1fr, 1fr), row-gutter: 12pt,
    [$display(d/(d x)) [sin x] = cos x$], [$display(d/(d x)) [cos x] = -sin x$],
    [$display(d/(d x)) [tan x] = sec^2 x$], [$display(d/(d x)) [cot x] = -csc^2 x$],
    [$display(d/(d x)) [sec x] = sec x tan x$], [$display(d/(d x)) [csc x] = -csc x cot x$],
  )
  *Memory tip:* the right column is the "co" version of the left column, and every "co" derivative gets a *minus sign*.
]

#example("11.3", [Using the new derivatives])[
  Differentiate (a) $y = x tan x$ #h(1em) (b) $f(x) = display((sec x)/x)$. #h(1em) (c) Write the tangent line to $y = tan x$ at $x = display(pi/4)$.

  #sol[ (a) Product Rule: $display((d y)/(d x)) = tan x + x sec^2 x$.
  (b) Quotient Rule: $display(f'(x) = (x sec x tan x - sec x)/x^2)$.
  (c) The point is $(display(pi/4), 1)$. The slope is $sec^2 display(pi/4) = (sqrt(2))^2 = 2$. The tangent line is $display(y - 1 = 2(x - pi/4))$.]
]

#check("11.1")[
  + Differentiate $y = 3 tan x - 2 sec x$.
  + Differentiate $f(x) = x^2 csc x$.
  + Find $f'(display(pi/3))$ for $f(x) = sec x$.
  + Use the Quotient Rule to show that $display(d/(d x)) [cot x] = -csc^2 x$.
]

== Choosing a strategy

You now have every rule for this unit. Most mistakes come from choosing a harder path than needed.

#keybox(title: "A plan for any derivative")[
  + *Simplify first.* Expand, divide each term by a single-term bottom, use exponent rules, log rules, or trig identities.
  + *Find the main structure.* Is the whole expression a sum, a product, or a quotient?
  + *Apply the rule for that structure*, then the basic derivatives for each piece.
  + *Clean up.* Factor or simplify, especially if you must solve $f'(x) = 0$.
]

#example("11.4", [Simplify before you differentiate])[
  Differentiate (a) $y = tan x cos x$ #h(1em) (b) $y = display((x^2 + 1)/sqrt(x))$.

  #sol[ (a) $tan x cos x = display((sin x)/(cos x)) dot cos x = sin x$ (where $cos x != 0$), so $display((d y)/(d x)) = cos x$.
  \
  (b) $y = x^(3/2) + x^(-1/2)$, so $display((d y)/(d x) = 3/2 x^(1/2) - 1/2 x^(-3/2))$.]
]

#check("11.2")[
  Simplify first where you can, then differentiate.
  + $y = display((1 - cos^2 x)/(sin x))$
  + $y = e^x (x^2 - 2x + 2)$
  + $y = display((x^3 + x)/x)$
  + $y = sec x cos x$
]

#warnbox[
  - Losing the minus sign on the "co" functions: $cot x$, $csc x$ (and $cos x$).
  - Writing $display(d/(d x)) [tan x] = sec x$. It is $sec^2 x$, which means $(sec x)^2$.
  - Writing $display(d/(d x)) [sec x] = tan^2 x$ or $sec x$. It is $sec x tan x$.
  - Using degrees. Radians only.
]

#practice(11)[
  Differentiate in Problems 1 to 7.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 4pt,
  [
  + $y = tan x + cot x$
  + $f(x) = 4 csc x$
  + $y = x sec x$
  + $g(x) = e^x tan x$
  ],
  [
  #set enum(start: 5)
  + $y = display((tan x)/x)$
  + $f(x) = sin x tan x$
  + $y = display((sin x)/(1 - cos x))$
  ])
  #set enum(start: 8)
  + Write the tangent line to $y = sec x$ at $x = display(pi/4)$.
  + Explain why $tan x$ has a positive derivative at every $x$ in its domain.
  + Find all $x$ in $(display(-pi/2), display(pi/2))$ where $y = 2x - tan x$ has a horizontal tangent line.
  + Mixed. Differentiate: \
    (a) $y = 3x^4 - display(2/x) + e^x$ #h(1.5em) (b) $y = x^2 ln x - display(x^2/2)$ #h(1.5em) (c) $y = display(e^x/(1 + e^x))$
]
