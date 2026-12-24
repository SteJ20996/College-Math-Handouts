#import "tpl.typ": *
#let bdefbox(title, body) = colorbox(title, body, accent, accent-light, breakable: true)
#let bkeybox(title, body) = colorbox(title, body, green-c, green-light, breakable: true)

#lesson(5, [Improper Integrals with Infinite Limits], [Goal: find integrals over intervals that go on forever by using limits, and decide whether each one converges or diverges.], newpage: false)

== A region that goes on forever

Every definite integral so far had two finite limits, like $integral_1^5$. Now we ask a new kind of question: the region under $y = display(1/x^2)$ to the right of $x = 1$ goes on forever to the right. Can such a region have a finite area?

Start with a finite piece. For any number $b > 1$, the area under the curve from $x = 1$ to $x = b$ is
$ integral_1^b 1/x^2 dif x = [-1/x]_1^b = -1/b + 1 = 1 - 1/b. $
Now let the right end $b$ move to the right:

#grid(columns: (1fr, 36%), column-gutter: 14pt, align: horizon, [
#set par(justify: false)
#vtable(
  ([$b$], [$2$], [$10$], [$100$], [$1000$]),
  ([area $1 - display(1/b)$], [$0.5$], [$0.9$], [$0.99$], [$0.999$]),
)
The areas grow, but they never pass $1$, and they get as close to $1$ as we like. So we say the whole infinite region has area $1$:
$ integral_1^oo 1/x^2 dif x = lim_(b -> oo) (1 - 1/b) = 1. $
], fig("p05_area", width: 100%, caption: [The region under $y = display(1/x^2)$ for $x >= 1$ is infinitely long, but its area is $1$.]))

#bdefbox([Improper integral (an infinite limit)])[
  An *improper integral* is an integral that the Fundamental Theorem of Calculus cannot handle directly, because a limit of integration is infinite (this lesson) or the function blows up somewhere on the interval (Lesson 6). If $f$ is continuous on $[a, oo)$, we define
  $ integral_a^oo f(x) dif x = lim_(b -> oo) integral_a^b f(x) dif x. $
  If this limit is a finite number, the improper integral *converges* (and that number is its value). If the limit is infinite or does not exist, the integral *diverges* (it has no value). In the same way, $integral_(-oo)^b f(x) dif x = lim_(a -> -oo) integral_a^b f(x) dif x$.
]

#keybox(title: "Steps for an infinite limit")[
  + *Replace* $oo$ by a letter, such as $b$, and write $lim_(b -> oo)$ in front.
  + *Integrate* from $a$ to $b$ as usual (Handout 6).
  + *Take the limit* as $b -> oo$ (Handout 1: limits at infinity). A finite number means the integral converges; $oo$, $-oo$, or no limit means it diverges.
]

#example("5.1", [The definition, step by step])[
  Evaluate $integral_2^oo display(4/x^3) dif x$, or show that it diverges.

  #sol[ Replace $oo$ by $b$. An antiderivative of $4x^(-3)$ is $display(4 x^(-2)/(-2)) = -display(2/x^2)$.
  $ integral_2^oo 4/x^3 dif x = lim_(b -> oo) integral_2^b 4/x^3 dif x = lim_(b -> oo) [-2/x^2]_2^b = lim_(b -> oo) (-2/b^2 + 2/4) = 0 + 1/2 = 1/2. $
  As $b -> oo$, $display(2/b^2) -> 0$. The limit is a finite number, so the integral *converges*, and its value is $display(1/2)$.]
]

#grid(columns: (1fr, 35%), column-gutter: 14pt, align: horizon, [
#set par(justify: false)
An improper integral can fail to have a value in two ways: the areas can grow without bound, or they can keep moving and never settle at one number.

The graphs of $y = display(1/x)$ and $y = display(1/x^2)$ look alike: both go down to $0$ as $x -> oo$. But $display(1/x)$ goes down more slowly, and Example 5.2(a) shows that this is enough to make the red region infinitely large. So a function that goes to $0$ is *not* enough for convergence. It must go to $0$ fast enough.
], fig("p05_compare", width: 100%, caption: [Both curves go down to $0$, but only the blue region has a finite area.]))

#example("5.2", [Two ways to diverge])[
  Evaluate each integral, or show that it diverges. #h(1em) (a) $integral_1^oo display(1/x) dif x$ #h(1.5em) (b) $integral_0^oo cos x dif x$

  #sol[ (a) For $x > 0$, $ln abs(x) = ln x$.
  $ integral_1^oo 1/x dif x = lim_(b -> oo) [ln x]_1^b = lim_(b -> oo) (ln b - 0) = oo. $
  The areas grow without bound, so the integral *diverges*.
  \
  (b) An antiderivative of $cos x$ is $sin x$.
  $ integral_0^oo cos x dif x = lim_(b -> oo) [sin x]_0^b = lim_(b -> oo) sin b. $
  As $b$ grows, $sin b$ keeps swinging between $-1$ and $1$, so the limit does not exist. The integral *diverges*, even though the values stay small.]
]

#check("5.1", breakable: false)[
  Evaluate each integral, or show that it diverges. Write the limit each time.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $integral_1^oo display(1/x^3) dif x$
    + $integral_3^oo display(6/x^2) dif x$
  ],
  [
    #set enum(start: 3)
    + $integral_4^oo display(1/x^(3/2)) dif x$
    + $integral_1^oo display(1/root(3, x)) dif x$
  ])
]

== The $p$-test for $integral_1^oo display(1/x^p) dif x$

Examples 5.1 and 5.2 suggest a pattern for powers of $x$. Let $p$ be a constant with $p != 1$. Then
$ integral_1^b 1/x^p dif x = [x^(1 - p)/(1 - p)]_1^b = (b^(1 - p) - 1)/(1 - p). $
- If $p > 1$, the power $1 - p$ is negative, so $b^(1 - p) = display(1/b^(p - 1)) -> 0$. The limit is $display((0 - 1)/(1 - p) = 1/(p - 1))$.
- If $p < 1$, the power $1 - p$ is positive, so $b^(1 - p) -> oo$, and the integral diverges.
- If $p = 1$, we saw in Example 5.2 that $integral_1^oo display(1/x) dif x$ diverges.

#keybox(title: [The $p$-test (infinite upper limit)])[
  $ integral_1^oo 1/x^p dif x quad "converges to" 1/(p - 1) "if" p > 1, quad "and diverges if" p <= 1. $
  In words: $display(1/x^p)$ must go to $0$ *faster* than $display(1/x)$. If the lower limit is a positive number other than $1$, the test still decides convergence, but the value is no longer $display(1/(p - 1))$: compute it.
]

#example("5.3", [Using the $p$-test])[
  Decide whether each integral converges. If it does, find its value.
  \
  (a) $integral_1^oo display(1/x^4) dif x$ #h(1.2em) (b) $integral_1^oo display(1/root(3, x^2)) dif x$ #h(1.2em) (c) $integral_1^oo display(5/x^(5/4)) dif x$ #h(1.2em) (d) $integral_3^oo display(1/x^2) dif x$

  #sol[ (a) $p = 4 > 1$, so it converges to $display(1/(4 - 1) = 1/3)$.
  \
  (b) $root(3, x^2) = x^(2/3)$, so $p = display(2/3) <= 1$. It diverges.
  \
  (c) $p = display(5/4) > 1$. A constant factor does not change convergence: the value is $5 dot display(1/(5/4 - 1)) = 5 dot 4 = 20$.
  \
  (d) $p = 2 > 1$, so it converges. But the lower limit is $3$, not $1$, so compute the value:
  $ lim_(b -> oo) [-1/x]_3^b = lim_(b -> oo) (-1/b + 1/3) = 1/3. $]
]

#check("5.2", breakable: false)[
  + Use the $p$-test: does $integral_1^oo display(1/x^6) dif x$ converge? If so, find its value.
  + Use the $p$-test: does $integral_1^oo display(1/sqrt(x)) dif x$ converge?
  + Find $integral_1^oo display(4/(x^2 sqrt(x))) dif x$. (Write the bottom as one power of $x$ first.)
  + For which numbers $k$ does $integral_1^oo x^k dif x$ converge? Give the value in terms of $k$.
]

== Exponentials, substitution, parts, and partial fractions

Any method from Handout 6 and Lessons 1 to 4 can be used in step 2. Three limits from Handout 1 come up again and again:
$ lim_(b -> oo) e^(-b) = 0, quad lim_(b -> oo) b e^(-b) = lim_(b -> oo) b/e^b = 0, quad lim_(b -> oo) arctan b = pi/2. $
The middle one holds because $e^b$ grows faster than any power of $b$ (Handout 1), or by L'Hôpital's rule (Handout 4): $display(lim_(b -> oo) b/e^b = lim_(b -> oo) 1/e^b = 0)$.

#example("5.4", [Exponentials, a substitution, and integration by parts])[
  Evaluate each integral, or show that it diverges.
  \
  (a) $integral_0^oo e^(-2x) dif x$ #h(1.5em) (b) $integral_0^oo x e^(-x^2) dif x$ #h(1.5em) (c) $integral_0^oo x e^(-x) dif x$

  #sol[ (a) $display(lim_(b -> oo) [-1/2 e^(-2x)]_0^b = lim_(b -> oo) (-1/2 e^(-2b) + 1/2) = 0 + 1/2 = 1/2)$. It converges to $display(1/2)$.
  \
  (b) Let $u = -x^2$, so $dif u = -2x dif x$ and $x dif x = -display(1/2) dif u$. An antiderivative is $-display(1/2) e^(-x^2)$.
  $ lim_(b -> oo) [-1/2 e^(-x^2)]_0^b = lim_(b -> oo) (-1/2 e^(-b^2) + 1/2) = 1/2. $
  (c) Integration by parts (Lesson 1): $u = x$, $dif v = e^(-x) dif x$, $dif u = dif x$, $v = -e^(-x)$.
  $ integral x e^(-x) dif x = -x e^(-x) - integral (-e^(-x)) dif x = -x e^(-x) - e^(-x) + C. $
  $ lim_(b -> oo) [-x e^(-x) - e^(-x)]_0^b = lim_(b -> oo) (-b e^(-b) - e^(-b)) - (0 - 1) = 0 - 0 + 1 = 1. $
  It converges to $1$. The limit $b e^(-b) -> 0$ is the middle limit above.]
]

#example("5.5", [Partial fractions: combine the logs first])[
  Evaluate $integral_2^oo display(1/(x^2 - 1)) dif x$.

  #sol[ Factor the bottom and use Lesson 3:
  $ 1/(x^2 - 1) = 1/((x - 1)(x + 1)) = A/(x - 1) + B/(x + 1). $
  Multiply through: $1 = A(x + 1) + B(x - 1)$. At $x = 1$: $A = display(1/2)$. At $x = -1$: $B = -display(1/2)$. So
  $ integral 1/(x^2 - 1) dif x = 1/2 ln abs(x - 1) - 1/2 ln abs(x + 1) + C = 1/2 ln abs((x - 1)/(x + 1)) + C. $
  Each log alone goes to $oo$, and $oo - oo$ tells us nothing. So *combine the logs before taking the limit*. As $b -> oo$, $display((b - 1)/(b + 1)) -> 1$ (divide top and bottom by $b$), and $ln 1 = 0$:
  $ lim_(b -> oo) [1/2 ln abs((x - 1)/(x + 1))]_2^b = 1/2 ln 1 - 1/2 ln 1/3 = 0 + 1/2 ln 3 = (ln 3)/2. $
  It converges to $display((ln 3)/2) approx 0.549$.]
]

#check("5.3", breakable: false)[
  Evaluate each integral, or show that it diverges.
  + $integral_0^oo e^(-x/3) dif x$
  + $integral_e^oo display(1/(x (ln x)^2)) dif x$ #h(0.5em) (Use $u = ln x$.)
  + $integral_0^oo x e^(-2x) dif x$ #h(0.5em) (Use integration by parts.)
  + $integral_1^oo display(1/(x(x + 1))) dif x$ #h(0.5em) (Use partial fractions.)
]

== Both limits infinite

For an integral over the whole number line, split it at any convenient number $c$ (often $0$):
$ integral_(-oo)^oo f(x) dif x = integral_(-oo)^c f(x) dif x + integral_c^oo f(x) dif x. $
The whole integral converges only if *both* pieces converge. If either piece diverges, the whole integral diverges.

#example("5.6", [The whole number line])[
  (a) Evaluate $integral_(-oo)^oo display(1/(1 + x^2)) dif x$. #h(1em) (b) Show that $integral_(-oo)^oo x dif x$ diverges.
  #fig("p05_arctan", width: 50%, caption: [The region under $y = display(1/(1 + x^2))$ goes on forever in both directions. Its area is $pi$.])

  #sol[ (a) Split at $0$. An antiderivative is $arctan x$ (Handout 6).
  $ integral_0^oo 1/(1 + x^2) dif x = lim_(b -> oo) (arctan b - arctan 0) = pi/2 - 0 = pi/2. $
  $ integral_(-oo)^0 1/(1 + x^2) dif x = lim_(a -> -oo) (arctan 0 - arctan a) = 0 - (-pi/2) = pi/2. $
  Both pieces converge, so the integral converges to $display(pi/2 + pi/2) = pi$.
  \
  (b) $display(integral_0^oo x dif x = lim_(b -> oo) b^2/2 = oo)$. One piece diverges, so the whole integral diverges. Do *not* compute $display(lim_(b -> oo) integral_(-b)^b x dif x = 0)$: the positive and negative parts are each infinite, and the definition does not let them cancel.]
]

#check("5.4", breakable: false)[
  Evaluate each integral, or show that it diverges.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $integral_(-oo)^0 e^(3x) dif x$
    + $integral_(-oo)^oo display(1/(x^2 + 4)) dif x$
  ],
  [
    #set enum(start: 3)
    + $integral_0^oo sin x dif x$
    + $integral_(-oo)^oo x^3 dif x$
  ])
]

#warnbox[
  - *Plugging in $oo$.* $oo$ is not a number. Write $lim_(b -> oo)$ and work with $b$.
  - *Thinking that $f(x) -> 0$ is enough.* $display(1/x) -> 0$, but $integral_1^oo display(1/x) dif x$ diverges. The function must go to $0$ fast enough.
  - *Getting the $p$-test backwards.* On $[1, oo)$ the integral of $display(1/x^p)$ converges when $p > 1$. The value $display(1/(p - 1))$ is for the lower limit $1$ only.
  - *Taking limits of logs one at a time.* $ln(b - 1) - ln(b + 1)$ is "$oo - oo$". Combine into $ln display((b - 1)/(b + 1))$ first.
  - *Letting two infinite pieces cancel.* For $integral_(-oo)^oo$, split the integral; each piece must converge on its own.
]

#practice(5)[
  #block(breakable: false)[In Problems 1 to 10, evaluate the integral, or show that it diverges.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
  + $integral_1^oo display(1/x^5) dif x$
  + $integral_1^oo display(1/x^(2/3)) dif x$
  + $integral_0^oo e^(-5x) dif x$
  + $integral_3^oo display(1/(x - 2)^2) dif x$
  + $integral_0^oo display(1/(x + 1)) dif x$
  ],
  [
  #set enum(start: 6)
  + $integral_0^oo display(1/(x^2 + 9)) dif x$
  + $integral_(-oo)^0 x e^x dif x$
  + $integral_2^oo display(1/(x^2 - x)) dif x$
  + $integral_0^oo x^2 e^(-x) dif x$
  + $integral_(-oo)^oo display(x/(x^2 + 1)) dif x$
  ])]
  #set enum(start: 11)
  + Find the positive number $k$ for which $integral_0^oo e^(-k x) dif x = 4$.
  + A tank leaks oil at the rate $r(t) = 50 e^(-t/5)$~#box[liters per hour], where $t$ is in hours. If the leak is never fixed, how much oil leaks out in all? Write the amount as an improper integral and evaluate it.
  + Let $R$ be the region under $y = display(1/x)$ for $x >= 1$. (a) Show that $R$ has infinite area. (b) Find the volume of the solid made by revolving $R$ about the $x$-axis (discs, Handout 8). Is it finite?
  + *AP style.* Which of these improper integrals converge? \
    I. $integral_1^oo display(1/x^(3/2)) dif x$ #h(1.5em) II. $integral_1^oo display(1/sqrt(x)) dif x$ #h(1.5em) III. $integral_0^oo e^(-x) dif x$
    #choices([I only], [III only], [I and III only], [I, II, and III])
]
