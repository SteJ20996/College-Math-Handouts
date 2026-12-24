#import "tpl.typ": *
#let bdefbox(title, body) = colorbox(title, body, accent, accent-light, breakable: true)
#let bkeybox(title, body) = colorbox(title, body, green-c, green-light, breakable: true)

#lesson(6, [Improper Integrals with Infinite Discontinuities], [Goal: find integrals of functions that blow up at an endpoint or inside the interval, spot such integrals before you integrate, and decide whether they converge or diverge.], newpage: false)

== When the function blows up at an endpoint

The Fundamental Theorem of Calculus works for a function that is continuous on the *closed* interval $[a, b]$. The function $display(1/sqrt(x))$ is not even defined at $x = 0$: as $x -> 0^+$, $display(1/sqrt(x)) -> oo$, so the $y$-axis is a vertical asymptote. Such a point, where the function goes to $oo$ or $-oo$, is called an *infinite discontinuity*.

The region under $y = display(1/sqrt(x))$ on $(0, 1]$ goes on forever *upward*. We use the same idea as in Lesson 5: stop a little short of the bad point, at $x = a$, integrate, and then let $a$ move toward the bad point.

#bdefbox([Improper integral (an infinite discontinuity)])[
  If $f$ is continuous on $(a, b]$ and blows up at $x = a$, then
  $ integral_a^b f(x) dif x = lim_(t -> a^+) integral_t^b f(x) dif x. $
  If $f$ is continuous on $[a, b)$ and blows up at $x = b$, then $integral_a^b f(x) dif x = lim_(t -> b^-) integral_a^t f(x) dif x$.
  \
  As in Lesson 5, the integral *converges* if the limit is a finite number, and *diverges* otherwise. The one-sided limit always comes from *inside* the interval.
]

#example("6.1", [Three integrals on $[0, 1]$])[
  #grid(columns: (1fr, 30%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  Evaluate each integral, or show that it diverges.
  \
  (a) $integral_0^1 display(1/sqrt(x)) dif x$ #h(1em) (b) $integral_0^1 display(1/x) dif x$ #h(1em) (c) $integral_0^1 display(1/x^2) dif x$

  #sol[ (a) Write $display(1/sqrt(x)) = x^(-1/2)$. An antiderivative is $2 x^(1/2) = 2 sqrt(x)$.
  $ lim_(a -> 0^+) [2 sqrt(x)]_a^1 = lim_(a -> 0^+) (2 - 2 sqrt(a)) = 2. $
  It *converges* to $2$.]
  ], fig("p06_sqrt", width: 100%, caption: [The region under $y = display(1/sqrt(x))$ on $(0, 1]$ has area $2$.]))
  #sol[ (b) $display(lim_(a -> 0^+) [ln x]_a^1 = lim_(a -> 0^+) (0 - ln a) = oo)$, because $ln a -> -oo$ as $a -> 0^+$. It *diverges*.
  \
  (c) $display(lim_(a -> 0^+) [-1/x]_a^1 = lim_(a -> 0^+) (-1 + 1/a) = oo)$. It *diverges*.]
]

Compare with Lesson 5: on $[1, oo)$, $display(1/x^2)$ gave a finite area and $display(1/sqrt(x))$ did not. On $(0, 1]$ it is the other way around. The same computation as in Lesson 5 shows the pattern. For $p != 1$,
$ integral_a^1 1/x^p dif x = [x^(1 - p)/(1 - p)]_a^1 = (1 - a^(1 - p))/(1 - p). $
If $p < 1$, then $a^(1 - p) -> 0$ as $a -> 0^+$, and the limit is $display(1/(1 - p))$. If $p > 1$, then $a^(1 - p) = display(1/a^(p - 1)) -> oo$, and the integral diverges. And $p = 1$ diverges, by Example 6.1(b).

#grid(columns: (1fr, 37%), column-gutter: 14pt, align: horizon, [
#keybox(title: [Two $p$-tests side by side])[
  #set par(justify: false)
  #table(columns: 3, align: center + horizon, inset: (x: 5pt, y: 5pt), stroke: 0.5pt + rgb("#9aa7b4"),
    [], [$integral_1^oo display(1/x^p) dif x$], [$integral_0^1 display(1/x^p) dif x$],
    [converges if], [$p > 1$], [$p < 1$],
    [value], [$display(1/(p - 1))$], [$display(1/(1 - p))$],
    [$p = 1$], [diverges], [diverges],
  )
  On $[0, c]$ for any $c > 0$, convergence is decided the same way. Near $0$, a bigger $p$ makes the graph *taller*; far out, it makes it *smaller*.
]
], fig("p06_ptest", width: 100%, caption: [All three curves pass through $(1, 1)$. Left of $1$, $display(1/x^2)$ is on top; right of $1$, it is at the bottom.]))

#check("6.1", breakable: false)[
  Evaluate each integral, or show that it diverges.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $integral_0^1 display(1/root(3, x)) dif x$
    + $integral_0^1 display(1/x^3) dif x$
  ],
  [
    #set enum(start: 3)
    + $integral_0^1 display(1/x^(3/4)) dif x$
    + $integral_0^4 display(1/(x sqrt(x))) dif x$
  ])
]

== An asymptote at the right endpoint

When the function blows up at the *right* end $b$, stop at $t < b$ and let $t -> b^-$. A common case is a square root in the denominator that becomes $0$ at the right end.

#example("6.2", [Square roots that reach $0$])[
  Evaluate (a) $integral_0^4 display(1/sqrt(4 - x)) dif x$ #h(1em) and #h(1em) (b) $integral_0^1 display(1/sqrt(1 - x^2)) dif x$.

  #sol[ (a) At $x = 4$ the bottom is $0$, so the integral is improper at its right end. Let $u = 4 - x$, $dif u = -dif x$. Then $integral (4 - x)^(-1/2) dif x = -2 sqrt(4 - x) + C$.
  $ lim_(t -> 4^-) [-2 sqrt(4 - x)]_0^t = lim_(t -> 4^-) (-2 sqrt(4 - t)) + 2 sqrt(4) = 0 + 4 = 4. $
  (b) At $x = 1$ the bottom is $0$. An antiderivative is $arcsin x$ (Handout 6).
  $ lim_(t -> 1^-) [arcsin x]_0^t = lim_(t -> 1^-) arcsin t - arcsin 0 = pi/2 - 0 = pi/2. $
  Both integrals converge.]
]

The function $ln x$ also blows up: $ln x -> -oo$ as $x -> 0^+$. So $integral_0^1 ln x dif x$ is improper at $0$. To find it we need integration by parts and one limit of the form $0 dot oo$.

#example("6.3", [The integral of $ln x$ on $(0, 1]$])[
  Evaluate $integral_0^1 ln x dif x$.

  #sol[ By Lesson 1 ($u = ln x$, $dif v = dif x$), $integral ln x dif x = x ln x - x + C$. So
  $ integral_0^1 ln x dif x = lim_(a -> 0^+) [x ln x - x]_a^1 = (0 - 1) - lim_(a -> 0^+) (a ln a - a). $
  As $a -> 0^+$, $a ln a$ has the form $0 dot (-oo)$, which is not decided yet. Rewrite it as a quotient and use L'Hôpital's rule (Handout 4):
  $ lim_(a -> 0^+) a ln a = lim_(a -> 0^+) (ln a)/(1/a) = lim_(a -> 0^+) (1/a)/(-1/a^2) = lim_(a -> 0^+) (-a) = 0. $
  So the integral is $-1 - (0 - 0) = -1$. It converges. The answer is negative because $ln x < 0$ on $(0, 1)$: the region lies *below* the $x$-axis, and its area is $1$~#box[square unit].]
]

#check("6.2", breakable: false)[
  Evaluate each integral, or show that it diverges.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $integral_0^9 display(1/sqrt(9 - x)) dif x$
    + $integral_0^3 display(1/sqrt(9 - x^2)) dif x$
  ],
  [
    #set enum(start: 3)
    + $integral_0^(pi/2) tan x dif x$
    + $integral_0^1 x ln x dif x$
  ])
]

== An asymptote inside the interval

This is the most dangerous case, because nothing in the limits of integration warns you. Look at $y = display(1/x^2)$ on $[-1, 1]$. Both limits are ordinary numbers, but the graph shoots up to $oo$ at $x = 0$, in the *middle* of the interval. The Fundamental Theorem needs a function that is continuous on the whole closed interval, so it cannot be used here.

#example("6.4", [The trap])[
  Evaluate $integral_(-1)^1 display(1/x^2) dif x$.

  #sol[ *Wrong:* $display([-1/x]_(-1)^1 = -1 - 1 = -2)$. This cannot be right: $display(1/x^2) > 0$, so the integral of a positive function cannot be negative. The Fundamental Theorem does not apply, because $display(1/x^2)$ blows up at $x = 0$, *inside* $[-1, 1]$.
  \
  *Right:* split at $0$:
  $ integral_(-1)^1 1/x^2 dif x = integral_(-1)^0 1/x^2 dif x + integral_0^1 1/x^2 dif x. $
  By Example 6.1(c), $integral_0^1 display(1/x^2) dif x$ diverges. So the whole integral *diverges*. (The left piece diverges too.)]
]

#grid(columns: (1fr, 27%), column-gutter: 14pt, align: horizon,
keybox(title: "An infinite discontinuity inside the interval")[
  If $f$ blows up at $x = c$ with $a < c < b$, split the integral at $c$:
  $ integral_a^b f(x) dif x = integral_a^c f(x) dif x + integral_c^b f(x) dif x. $
  Find each piece with a one-sided limit. The integral converges only if *both* pieces converge.
],
fig("p06_trap", width: 100%, caption: [$y = display(1/x^2)$ has an asymptote at $x = 0$, inside $[-1, 1]$.]))

#grid(columns: (1fr, 32%), column-gutter: 14pt, align: horizon, [
#set par(justify: false)
A split integral can also converge. Look at $y = display(1/(x - 1)^(2/3))$ on $[0, 3]$. The bottom is $0$ at $x = 1$, inside $[0, 3]$. Since $(x - 1)^(2/3) = (root(3, x - 1))^2$, the function is positive on both sides of $1$, and the region has two infinitely tall parts, one on each side of the asymptote.
], fig("p06_cusp", width: 100%, caption: [The asymptote $x = 1$ splits $[0, 3]$ into two pieces.]))

#example("6.5", [A split integral that converges])[
  Evaluate $integral_0^3 display(1/(x - 1)^(2/3)) dif x$.

  #sol[ Split at $x = 1$. With $u = x - 1$, an antiderivative is $3 (x - 1)^(1/3) = 3 root(3, x - 1)$.
  \
  Left piece: $display(lim_(t -> 1^-) [3 root(3, x - 1)]_0^t = 0 - 3 root(3, -1) = 0 - (-3) = 3)$.
  \
  Right piece: $display(lim_(t -> 1^+) [3 root(3, x - 1)]_t^3 = 3 root(3, 2) - 0 = 3 root(3, 2))$.
  \
  Both pieces converge, so $integral_0^3 display(1/(x - 1)^(2/3)) dif x = 3 + 3 root(3, 2) approx 6.780$.]
]

#check("6.3", breakable: false)[
  Evaluate each integral, or show that it diverges. First find where the function blows up.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $integral_0^2 display(1/(x - 1)^2) dif x$
    + $integral_(-8)^1 display(1/root(3, x)) dif x$
  ],
  [
    #set enum(start: 3)
    + $integral_0^4 display(1/(x - 2)^(2/3)) dif x$
    + $integral_0^3 display(1/(x - 1)) dif x$
  ])
]

== Spotting improper integrals, and two problems at once

An improper integral can look exactly like an ordinary one. Look before you integrate.

#bkeybox([Is the integral improper? Check before you integrate])[
  + Is a limit of integration $oo$ or $-oo$? (Lesson 5)
  + Is the denominator $0$ anywhere in $[a, b]$, ends included? Factor it and find its zeros.
  + Is there a $ln$ of something that is $0$ somewhere in $[a, b]$? For example, $ln x$ at $x = 0$.
  + Is there $tan x$ or $sec x$ at $x = display(pi/2)$ (or $display(-pi/2)$), or $cot x$ or $csc x$ at $x = 0$?
  If any answer is yes, split the integral at each bad point so that every piece has exactly *one* problem, at one end. Then use a limit for each piece. The integral converges only if every piece converges.
]

#example("6.6", [Improper at both ends])[
  (a) Evaluate $integral_0^oo display(1/(sqrt(x) (1 + x))) dif x$. #h(1em) (b) Does $integral_0^oo display(1/x^2) dif x$ converge?

  #sol[ (a) Two problems: the limit $oo$, and the bottom is $0$ at $x = 0$. Split at $1$ (any positive number works). Let $u = sqrt(x)$, so $dif u = display(1/(2 sqrt(x))) dif x$ and $display(1/sqrt(x)) dif x = 2 dif u$:
  $ integral 1/(sqrt(x) (1 + x)) dif x = integral 2/(1 + u^2) dif u = 2 arctan sqrt(x) + C. $
  $ integral_0^1 1/(sqrt(x) (1 + x)) dif x = lim_(a -> 0^+) (2 arctan 1 - 2 arctan sqrt(a)) = 2 dot pi/4 - 0 = pi/2, $
  $ integral_1^oo 1/(sqrt(x) (1 + x)) dif x = lim_(b -> oo) (2 arctan sqrt(b) - 2 arctan 1) = 2 dot pi/2 - pi/2 = pi/2. $
  Both pieces converge, so the integral converges to $display(pi/2 + pi/2) = pi$.
  \
  (b) Split at $1$. By the $p$-test of Lesson 5, $integral_1^oo display(1/x^2) dif x$ converges, but by Example 6.1(c), $integral_0^1 display(1/x^2) dif x$ diverges. One piece diverges, so the integral *diverges*.]
]

#check("6.4", breakable: false)[
  Is the integral improper? If it is, say where, and evaluate it or show that it diverges. If it is not, evaluate it.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $integral_1^e display((ln x)/x) dif x$
    + $integral_0^2 display(1/(x^2 - 4x + 3)) dif x$
  ],
  [
    #set enum(start: 3)
    + $integral_0^oo display(e^(-sqrt(x))/sqrt(x)) dif x$
    + $integral_0^(pi/4) tan x dif x$
  ])
]

#warnbox[
  - *Using the Fundamental Theorem across an asymptote.* $integral_(-1)^1 display(1/x^2) dif x$ is not $-2$; it diverges. Always look for zeros of the denominator inside the interval.
  - *Mixing up the two $p$-tests.* On $[1, oo)$ you need $p > 1$; on $(0, 1]$ you need $p < 1$. For $p = 1$, both diverge.
  - *Approaching from the wrong side.* The one-sided limit comes from inside the interval: $a -> 0^+$ for $integral_0^1$, $t -> 4^-$ for $integral_0^4$.
  - *Saying $0 dot (-oo) = 0$ without work.* A limit like $a ln a$ needs L'Hôpital's rule (Handout 4).
  - *Letting a convergent piece rescue a divergent one.* If one piece diverges, the whole integral diverges.
]

#practice(6)[
  #block(breakable: false)[In Problems 1 to 11, evaluate the integral, or show that it diverges. Problems 9 and 10 review Lesson 5.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
  + $integral_0^1 display(1/x^(2/5)) dif x$
  + $integral_0^1 display(1/x^(5/2)) dif x$
  + $integral_0^2 display(1/sqrt(2 - x)) dif x$
  + $integral_2^6 display(1/sqrt(x - 2)) dif x$
  + $integral_0^3 display(x/sqrt(9 - x^2)) dif x$
  + $integral_0^1 x^2 ln x dif x$
  ],
  [
  #set enum(start: 7)
  + $integral_(-1)^8 display(1/root(3, x)) dif x$
  + $integral_0^4 display(1/(x - 3)^2) dif x$
  + $integral_3^oo display(1/(x^2 - 4)) dif x$
  + $integral_0^oo x e^(-3x) dif x$
  + $integral_0^(pi/2) display((cos x)/sqrt(sin x)) dif x$
  ])]
  #set enum(start: 12)
  + Explain why $integral_0^oo display(1/x^p) dif x$ diverges for *every* number $p$. (Split at $1$ and use both $p$-tests.)
  + *AP style.* Which of the following integrals is *not* improper?
    #choices2([$integral_0^1 ln x dif x$], [$integral_0^2 display(1/(x^2 - 1)) dif x$], [$integral_0^1 display(1/(x^2 + 1)) dif x$], [$integral_0^pi sec x dif x$])
  + Let $R$ be the region under $y = display(1/sqrt(x))$ for $0 < x <= 1$. (a) Find the area of $R$. (b) Show that the solid made by revolving $R$ about the $x$-axis has infinite volume. (c) Now let $S$ be the region under $y = display(1/root(3, x))$ for $0 < x <= 1$. Find the volume of the solid made by revolving $S$ about the $x$-axis.
]
