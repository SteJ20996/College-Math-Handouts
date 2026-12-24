#import "tpl.typ": *

#lesson(5, [Exponential and Logarithmic Functions with Any Base], [Goal: differentiate $a^x$ and $log_a x$, with and without the Chain Rule, and use log rules to simplify first.])

== The derivative of $a^x$

You know that $display(d/(d x)) [e^x] = e^x$. For another positive base $a$, rewrite $a$ as a power of $e$. Since $a = e^(ln a)$,
$ a^x = (e^(ln a))^x = e^(x ln a). $
Now use the Chain Rule. The inside is $x ln a$, and $ln a$ is just a constant:
$ d/(d x) [a^x] = e^(x ln a) dot ln a = a^x ln a. $

#fig("h05_bases", width: 62%, caption: [At $x = 0$ the slope of $y = a^x$ is $ln a$: about $0.69$ for $2^x$, exactly $1$ for $e^x$, about $1.10$ for $3^x$.])

#defbox(title: "Exponential functions")[
  For $a > 0$, $a != 1$:
  $ d/(d x) [a^x] = a^x ln a, quad quad d/(d x) [a^u] = a^u ln a dot u'. $
  When $a = e$, the factor is $ln e = 1$, which is why $e^x$ is its own derivative.
]

#example("5.1", [Exponentials with other bases])[
  Differentiate (a) $y = 2^x$ #h(1em) (b) $y = 5^(3x)$ #h(1em) (c) $y = 10^(x^2)$.

  #sol[ (a) $display((d y)/(d x)) = 2^x ln 2$.
  \
  (b) $display((d y)/(d x)) = 5^(3x) ln 5 dot 3 = 3 ln 5 dot 5^(3x)$.
  \
  (c) $display((d y)/(d x)) = 10^(x^2) ln 10 dot 2x = 2x ln 10 dot 10^(x^2)$.]
]

#check("5.1")[
  + Differentiate $y = 4^x$.
  + Differentiate $y = 3^(2x + 1)$.
  + Differentiate $f(x) = x^2 2^x$.
  + Find the slope of $y = 2^x$ at $x = 3$. Give an exact answer.
]

== The derivative of $log_a x$

The change-of-base rule writes any logarithm with the natural log:
$ log_a x = (ln x)/(ln a). $
The bottom is a constant, so
$ d/(d x) [log_a x] = 1/(ln a) dot 1/x = 1/(x ln a). $

#defbox(title: "Logarithmic functions")[
  For $a > 0$, $a != 1$, and $x > 0$:
  $ d/(d x) [log_a x] = 1/(x ln a), quad quad d/(d x) [log_a u] = 1/(u ln a) dot u'. $
  Also, for $x != 0$: $display(d/(d x)) [ln abs(x)] = display(1/x)$.
]

#example("5.2", [Logarithms with other bases])[
  Differentiate (a) $y = log_2 x$ #h(1em) (b) $y = log_(10)(x^2 + 1)$ #h(1em) (c) $y = log_3(x^4)$.

  #sol[ (a) $display((d y)/(d x) = 1/(x ln 2))$.
  \
  (b) $display((d y)/(d x) = 1/((x^2 + 1) ln 10) dot 2x = (2x)/((x^2 + 1) ln 10))$.
  \
  (c) For $x > 0$, first use a log rule: $y = 4 log_3 x$. So $display((d y)/(d x) = 4/(x ln 3))$.]
]

#check("5.2")[
  + Differentiate $y = log_5 x$.
  + Differentiate $y = log_2(3x - 1)$.
  + Differentiate $y = x log_(10) x$.
  + Find $f'(8)$ for $f(x) = log_2 x$.
]

== Simplify with log and exponent rules

#example("5.3", [Rewrite first])[
  Differentiate (a) $y = ln(x^3 e^x)$ #h(1em) (b) $y = e^(2 ln x)$ #h(1em) (c) $y = 2^x dot 2^(3x)$.

  #sol[ (a) $y = 3 ln x + x$, so $display((d y)/(d x) = 3/x + 1)$.
  \
  (b) $e^(2 ln x) = e^(ln(x^2)) = x^2$ for $x > 0$, so $display((d y)/(d x)) = 2x$.
  \
  (c) $y = 2^(4x)$, so $display((d y)/(d x)) = 4 ln 2 dot 2^(4x)$.]
]

#warnbox[
  - *Using the power rule on $a^x$.* $display(d/(d x)) [2^x] != x dot 2^(x - 1)$. The power rule is for $x^n$ (variable base, constant exponent). For $a^x$ (constant base, variable exponent), use $a^x ln a$.
  - *Differentiating $ln a$.* $ln 5$ and $ln 10$ are constants. They stay as factors.
  - *Dropping $ln a$.* $display(d/(d x)) [log_2 x] = display(1/(x ln 2))$, not $display(1/x)$.
]

#practice(5)[
  #block(breakable: false)[Differentiate in Problems 1 to 8.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
  + $y = 7^x$
  + $y = 2^(-x)$
  + $f(x) = 3^(x^2)$
  + $y = log_4 x$
  ],
  [
  #set enum(start: 5)
  + $y = log_3(2x + 5)$
  + $y = x^3 3^x$
  + $g(t) = 100 (1.05)^t$
  + $y = log_(10)(sin x)$
  ])]
  #set enum(start: 9)
  + Use log rules first: $y = ln display(sqrt(x)/(x^2 + 1))$.
  + Write the tangent line to $y = 2^x$ at $x = 1$.
  + Compare $display(d/(d x)) [x^3]$ and $display(d/(d x)) [3^x]$ at $x = 2$. Which is larger? #calc
  + A bacteria count is $N(t) = 500 dot 2^(t/3)$ after $t$ hours. Find $N'(6)$ and explain its meaning with units.
  + Find $display(d/(d x)) [log_2(x^2) - 2 log_2 x]$ for $x > 0$. Explain the answer.
]
