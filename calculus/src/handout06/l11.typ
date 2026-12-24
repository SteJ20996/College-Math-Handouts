#import "tpl.typ": *

#lesson(11, [Substitution in Definite Integrals], [Goal: use substitution to evaluate definite integrals, either by changing the limits to #box[$u$-values] or by going back to $x$, and use it with tables and given values.], newpage: false)

== Changing the limits

In a definite integral the limits are values of $x$. When we change the variable to $u = g(x)$, the limits must change too: as $x$ runs from $a$ to $b$, the new variable $u$ runs from $g(a)$ to $g(b)$.

#grid(columns: (1fr, 36%), column-gutter: 16pt, align: horizon, [
#keybox(title: "Substitution in a definite integral")[
  If $u = g(x)$, then
  $ integral_a^b f(g(x)) g'(x) dif x = integral_(g(a))^(g(b)) f(u) dif u. $
  The new limits are the #box[$u$-values] that match the old #box[$x$-limits]. Write them as lines such as "when $x = 0$, $u = 1$".
]
], fig("n11_limits", width: 100%, caption: [With $u = x^2 + 1$, the #box[$x$-interval] $[0, 2]$ becomes the #box[$u$-interval] $[1, 5]$.]))

After the substitution there are two correct ways to finish. *Method 1:* use the #box[$u$-limits] and stay in $u$. *Method 2:* put $x$ back and use the original #box[$x$-limits]. *Never mix them:* #box[$u$-limits] go with an answer in $u$, and #box[$x$-limits] go with an answer in $x$.

#example("11.1", [Changing the limits])[
  Evaluate $integral_0^(sqrt(pi)) x sin(x^2) dif x$.

  #sol[ Let $u = x^2$, so $dif u = 2x dif x$ and $x dif x = display(1/2) dif u$. When $x = 0$, $u = 0$. When $x = sqrt(pi)$, $u = pi$.
  $ integral_0^(sqrt(pi)) x sin(x^2) dif x = 1/2 integral_0^pi sin u dif u = 1/2 lr([-cos u])_0^pi = 1/2 (1 + 1) = 1. $
  ]
]

#example("11.2", [Both methods])[
  Evaluate $integral_0^2 x (x^2 + 1)^3 dif x$.

  #sol[ Let $u = x^2 + 1$, so $dif u = 2x dif x$ and $x dif x = display(1/2) dif u$.
  \
  *Method 1.* When $x = 0$, $u = 0^2 + 1 = 1$. When $x = 2$, $u = 2^2 + 1 = 5$.
  $ integral_0^2 x (x^2 + 1)^3 dif x = 1/2 integral_1^5 u^3 dif u = 1/2 lr([u^4/4])_1^5 = 1/8 (625 - 1) = 78. $
  *Method 2.* As in Lesson 10, an antiderivative is $display((x^2 + 1)^4/8)$. Use the #box[$x$-limits]:
  $ lr([(x^2 + 1)^4/8])_0^2 = 5^4/8 - 1^4/8 = 624/8 = 78. $
  Both methods give $78$. Method 1 is usually shorter, because you never rewrite $u$ in terms of $x$.]
]

The substitution turns one region into another region with a different shape but the *same area*. The figure shows both regions from Example 11.1. The #box[$u$-region] is wider and lower, and the factor $display(1/2)$ is part of its height.

#fig("n11_areas", width: 86%, caption: [Left: the area under $y = x sin(x^2)$ on $[0, sqrt(pi)]$. Right: the area under $y = display(1/2) sin u$ on $[0, pi]$. Both areas are $1$.])

#check("11.1")[
  Evaluate each integral by changing the limits.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $integral_0^1 2x (x^2 + 1)^2 dif x$
    + $integral_0^1 x^2 (x^3 + 1)^3 dif x$
  ],
  [
    #set enum(start: 3)
    + $integral_0^4 display(1/sqrt(2x + 1)) dif x$
    + $integral_1^e display((ln x)^2/x) dif x$
  ])
]

== When the new limits turn around

Sometimes the #box[$u$-limits] come out with the larger number on the bottom. That is fine. Evaluate the integral as it is, or flip the limits and change the sign (Lesson 7): $integral_2^1 f(u) dif u = -integral_1^2 f(u) dif u$. Do *not* swap the limits without the minus sign.

#example("11.3", [A minus sign and reversed limits])[
  Evaluate (a) $integral_0^(pi/2) display((sin x)/(1 + cos x)) dif x$ #h(2em) (b) $integral_0^1 x e^(-x^2) dif x$.

  #sol[ (a) Let $u = 1 + cos x$, so $dif u = -sin x dif x$ and $sin x dif x = -dif u$. When $x = 0$, $u = 1 + 1 = 2$. When $x = display(pi/2)$, $u = 1 + 0 = 1$.
  $ integral_0^(pi/2) (sin x)/(1 + cos x) dif x = -integral_2^1 1/u dif u = integral_1^2 1/u dif u = lr([ln u])_1^2 = ln 2. $
  (b) Let $u = -x^2$, so $dif u = -2x dif x$ and $x dif x = display(-1/2) dif u$. When $x = 0$, $u = 0$. When $x = 1$, $u = -1$.
  $ integral_0^1 x e^(-x^2) dif x = -1/2 integral_0^(-1) e^u dif u = 1/2 integral_(-1)^0 e^u dif u = 1/2 (1 - e^(-1)) approx 0.316. $
  Both answers are positive, as they should be: each integrand is positive on its interval.]
]

#check("11.2")[
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $integral_0^1 e^(2x) dif x$
    + $integral_1^(e^2) display((ln x)/x) dif x$
    + $integral_0^(pi/3) sin x cos^2 x dif x$ #h(1em) (Use $u = cos x$.)
  ],
  [
    #set enum(start: 4)
    + $integral_0^(pi/2) display((sin x)/(1 + cos x)^2) dif x$
    + $integral_1^2 x sqrt(x - 1) dif x$ #h(1em) (Hint: Example 10.7.)
  ])
]

== Which integral in $u$ is equal?

A common AP multiple-choice question gives a substitution and asks which #box[$u$-integral] equals the original. You do not evaluate anything. Check three things: the *constant factor*, the *new limits*, and the *integrand in $u$*.

#example("11.4", [AP multiple choice])[
  Using the substitution $u = x^2 + 1$, the integral $integral_0^2 x sqrt(x^2 + 1) dif x$ is equal to which of the following?
  #choices([$integral_0^2 sqrt(u) dif u$], [$display(1/2) integral_0^2 sqrt(u) dif u$], [$display(1/2) integral_1^5 sqrt(u) dif u$], [$2 integral_1^5 sqrt(u) dif u$])

  #sol[ $dif u = 2x dif x$, so $x dif x = display(1/2) dif u$: the factor is $display(1/2)$. When $x = 0$, $u = 1$; when $x = 2$, $u = 5$. The answer is *(C)*. Choices (A) and (B) keep the #box[$x$-limits], and (D) multiplies by $2$ instead of dividing.]
]

== Tables and given values

Substitution also works when the function has no formula. Recall from Lesson 9 that
$ integral_a^b f'(u) dif u = f(b) - f(a). $

#example("11.5", [An inside function with a table])[
  The function $f$ has a continuous derivative. Some values of $f$ are given.
  #vtable(([$x$], [$1$], [$2$], [$3$], [$4$]), ([$f(x)$], [$6$], [$3$], [$5$], [$9$]))
  Find (a) $integral_1^2 f'(2x) dif x$ #h(2em) (b) $integral_1^2 x f'(x^2) dif x$.

  #sol[ (a) Let $u = 2x$, so $dif u = 2 dif x$ and $dif x = display(1/2) dif u$. When $x = 1$, $u = 2$. When $x = 2$, $u = 4$.
  $ integral_1^2 f'(2x) dif x = 1/2 integral_2^4 f'(u) dif u = 1/2 [f(4) - f(2)] = 1/2 (9 - 3) = 3. $
  (b) Let $u = x^2$, so $x dif x = display(1/2) dif u$. When $x = 1$, $u = 1$. When $x = 2$, $u = 4$.
  $ integral_1^2 x f'(x^2) dif x = 1/2 integral_1^4 f'(u) dif u = 1/2 [f(4) - f(1)] = 1/2 (9 - 6) = 3/2. $]
]

#example("11.6", [Using a given integral])[
  Suppose $integral_0^6 f(x) dif x = 12$. Find (a) $integral_0^2 f(3x) dif x$ #h(2em) (b) $integral_1^4 f(2x - 2) dif x$.

  #sol[ (a) Let $u = 3x$, so $dif x = display(1/3) dif u$. When $x = 0$, $u = 0$. When $x = 2$, $u = 6$.
  $ integral_0^2 f(3x) dif x = 1/3 integral_0^6 f(u) dif u = 1/3 (12) = 4. $
  (b) Let $u = 2x - 2$, so $dif x = display(1/2) dif u$. When $x = 1$, $u = 0$. When $x = 4$, $u = 6$.
  $ integral_1^4 f(2x - 2) dif x = 1/2 integral_0^6 f(u) dif u = 1/2 (12) = 6. $
  The letter used for the variable does not matter: $integral_0^6 f(u) dif u = integral_0^6 f(x) dif x = 12$.]
]

#check("11.3")[
  + Using $u = x^3 + 1$, write $integral_0^2 x^2 (x^3 + 1)^4 dif x$ as an integral in $u$. Do not evaluate it.
  + Using $u = cos x$, write $integral_0^(pi/3) sin x e^(cos x) dif x$ as an integral in $u$. Then evaluate it.
  + The function $f$ has a continuous derivative, with the values below. Find $integral_1^3 f'(2x) dif x$.
    #vtable(([$x$], [$1$], [$2$], [$3$], [$4$], [$6$]), ([$f(x)$], [$5$], [$4$], [$8$], [$7$], [$2$]))
  + For the same $f$, find $integral_1^2 x f'(x^2) dif x$.
  + Suppose $integral_0^4 g(x) dif x = 10$. Find $integral_0^2 g(2x) dif x$ and $integral_1^3 g(2x - 2) dif x$.
]

#warnbox[
  - *Mixing the methods.* $integral_0^2 x (x^2 + 1)^3 dif x$ is not $display(1/2) integral_0^2 u^3 dif u$. Once the integrand is in $u$, the limits must be #box[$u$-values]: $1$ and $5$.
  - *Changing the limits and then going back to $x$.* If you put $x$ back, use the #box[$x$-limits]. If you keep $u$, use the #box[$u$-limits]. Doing both changes the answer.
  - *Losing the constant factor.* In $integral_1^2 f'(2x) dif x$ the answer is $display(1/2) [f(4) - f(2)]$, not $f(4) - f(2)$.
  - *Swapping reversed limits without a minus sign.* $integral_2^1 f(u) dif u$ is $-integral_1^2 f(u) dif u$. Either keep the order as it is, or flip it and change the sign.
  - *Finding the new limit with the wrong formula.* Plug each #box[$x$-limit] into the $u$ equation: for $u = 1 + cos x$ and $x = 0$, $u = 2$, not $1$.
]

#practice(11)[
  #block(breakable: false)[Evaluate each integral in Problems 1 to 10.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
  + $integral_0^1 3x^2 (x^3 + 1)^2 dif x$
  + $integral_0^3 x sqrt(x^2 + 16) dif x$
  ],
  [
  #set enum(start: 3)
  + $integral_0^1 (2x + 1)^3 dif x$
  + $integral_0^2 e^(x/2) dif x$
  ])]
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
  #set enum(start: 5)
  + $integral_0^(pi/6) cos(3x) dif x$
  + $integral_0^1 display(x/(x^2 + 1)) dif x$
  + $integral_1^e display((1 + ln x)/x) dif x$
  ],
  [
  #set enum(start: 8)
  + $integral_0^(pi/4) sec^2 x e^(tan x) dif x$
  + $integral_(-1)^0 x (x^2 - 1)^3 dif x$
  + $integral_2^5 display(x/sqrt(x - 1)) dif x$
  ])
  #set enum(start: 11)
  + Using $u = 2x + 1$, write $integral_0^1 x sqrt(2x + 1) dif x$ as an integral in $u$. Then evaluate it. (Hint: $x = display((u - 1)/2)$.)
  + A student wrote $integral_0^1 x (x^2 + 1)^3 dif x = display(1/2) integral_0^1 u^3 dif u = display(1/8)$. Find the error and give the correct value.
  + *AP style.* The function $f$ has a continuous derivative, with the values below.
    #vtable(([$x$], [$0$], [$1$], [$2$], [$3$], [$4$]), ([$f(x)$], [$2$], [$-1$], [$3$], [$6$], [$5$]))
    Find (a) $integral_0^2 f'(2x) dif x$ #h(1.5em) (b) $integral_1^2 x f'(x^2) dif x$.
  + *AP style.* If $integral_1^5 g(x) dif x = 8$, then $integral_0^2 g(2x + 1) dif x = $
    #choices([$2$], [$4$], [$8$], [$16$])
]
