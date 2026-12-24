#import "tpl.typ": *

#lesson(9, [The Fundamental Theorem of Calculus Part 2 and Definite Integrals], [Goal: evaluate definite integrals exactly with antiderivatives, and use them to find the net change of a quantity from its rate.], newpage: false)

== From antiderivatives to areas

#grid(columns: (1fr, 25%), column-gutter: 16pt, align: horizon, [
Until now we found definite integrals with geometry or estimated them with Riemann sums. Now we can find them exactly for curved graphs too.

In Lesson 5 you saw that, for a continuous $f$, $g(x) = integral_a^x f(t) dif t$ is an antiderivative of $f$, with $g(a) = 0$. If $F$ is any other antiderivative, then $F(x) = g(x) + C$ (Lesson 8). So
$ F(b) - F(a) = (g(b) + C) - (g(a) + C) = g(b) - 0 = integral_a^b f(t) dif t. $
], fig("n09_area", width: 100%, caption: [The exact area is $display(8/3)$.]))

#defbox(title: "The Fundamental Theorem of Calculus, Part 2")[
  If $f$ is continuous on $[a, b]$ and $F$ is any antiderivative of $f$ (so $F' = f$), then
  $ integral_a^b f(x) dif x = F(b) - F(a). $
  We write $F(b) - F(a)$ as $lr([F(x)])_a^b$. Find an antiderivative, plug in the top limit, plug in the bottom limit, and subtract. Any antiderivative works, because the $C$ cancels, so we use $C = 0$.
]

#example("9.1", [The first exact areas])[
  (a) Find $integral_0^2 x^2 dif x$. #h(2em) (b) Find $integral_1^3 (2x + 1) dif x$, and check it with geometry.

  #sol[ (a) An antiderivative of $x^2$ is $display(x^3/3)$, so $integral_0^2 x^2 dif x = lr([x^3/3])_0^2 = display(8/3) - 0 = display(8/3)$.
  \
  (b) An antiderivative of $2x + 1$ is $x^2 + x$, so $integral_1^3 (2x + 1) dif x = lr([x^2 + x])_1^3 = (9 + 3) - (1 + 1) = 10$.
  \
  With $+ C$: $(12 + C) - (2 + C) = 10$, the same. Geometry agrees: a trapezoid with heights $3$ and $7$ and width $2$ has area $display((3 + 7)/2) dot 2 = 10$.]
]

#example("9.2", [Polynomials and roots])[
  (a) $integral_(-1)^2 (3x^2 - 4x + 1) dif x$ #h(2em) (b) $integral_1^4 (2 sqrt(x) - display(1/x^2)) dif x$

  #sol[ (a) $lr([x^3 - 2x^2 + x])_(-1)^2 = (8 - 8 + 2) - (-1 - 2 - 1) = 2 - (-4) = 6$. Use parentheses around the bottom value: the minus sign applies to all of it.
  \
  (b) Rewrite: $2 x^(1/2) - x^(-2)$. An antiderivative is $display(4/3) x^(3/2) + x^(-1) = display(4/3) x^(3/2) + display(1/x)$. Since $4^(3/2) = 8$,
  $ lr([4/3 x^(3/2) + 1/x])_1^4 = (32/3 + 1/4) - (4/3 + 1) = 28/3 - 3/4 = 103/12. $]
]

#check("9.1")[
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, [
  + Find $integral_0^3 x^2 dif x$.
  + Find $integral_1^2 (4x^3 - 2x) dif x$.
  ], [
  #set enum(start: 3)
  + Find $integral_1^9 display(1/sqrt(x)) dif x$.
  + Find $integral_(-2)^1 (x^2 + 2x) dif x$.
  ])
]

== Exponential, logarithm, and trigonometric integrals

The rules from Lesson 8 work the same way. You will need these exact values.

#keybox(title: "Values to know")[
  $ln 1 = 0$, #h(0.4em) $ln e = 1$, #h(0.4em) $e^0 = 1$, #h(0.4em) $e^(ln a) = a$. #h(1em)
  $arctan 0 = 0$, #h(0.4em) $arctan 1 = display(pi/4)$, #h(0.4em) $arctan sqrt(3) = display(pi/3)$. \
  $arcsin 0 = 0$, #h(0.4em) $arcsin display(1/2) = display(pi/6)$, #h(0.4em) $arcsin display(sqrt(2)/2) = display(pi/4)$, #h(0.4em) $arcsin display(sqrt(3)/2) = display(pi/3)$, #h(0.4em) $arcsin 1 = display(pi/2)$.
]

#example("9.3", [Using the other rules])[
  (a) $integral_1^e display(2/x) dif x$ #h(1.2em) (b) $integral_0^(ln 3) e^x dif x$ #h(1.2em) (c) $integral_0^pi sin x dif x$ #h(1.2em) (d) $integral_0^1 display(4/(1 + x^2)) dif x$ #h(1.2em) (e) $integral_0^(1/2) display(1/sqrt(1 - x^2)) dif x$

  #sol[ (a) $lr([2 ln abs(x)])_1^e = 2 ln e - 2 ln 1 = 2 - 0 = 2$.
  \
  (b) $lr([e^x])_0^(ln 3) = e^(ln 3) - e^0 = 3 - 1 = 2$.
  \
  (c) $lr([-cos x])_0^pi = -cos pi - (-cos 0) = 1 + 1 = 2$. The arch of the sine curve has area exactly $2$.
  \
  (d) $lr([4 arctan x])_0^1 = 4 dot display(pi/4) - 0 = pi$.
  \
  (e) $lr([arcsin x])_0^(1/2) = display(pi/6) - 0 = display(pi/6)$.]
]

#check("9.2")[
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, [
  + Find $integral_1^(e^2) display(1/x) dif x$.
  + Find $integral_0^(pi/2) cos x dif x$.
  + Find $integral_0^(pi/4) sec^2 x dif x$.
  ], [
  #set enum(start: 4)
  + Find $integral_0^(sqrt(3)) display(1/(1 + x^2)) dif x$.
  + Find $integral_0^1 (e^x + 2x) dif x$.
  ])
]

== Negative answers, absolute values, and pieces

#grid(columns: (1fr, 28%), column-gutter: 16pt, align: horizon, [
A definite integral is a *signed* area (Lesson 4). A negative answer means there is more area below the $x$-axis than above it, or that the limits go from right to left.

For an absolute value or a function in pieces, *split the integral* where the formula changes. For $abs(h(x))$, split where $h(x) = 0$ and use $-h(x)$ on the parts where $h(x) < 0$ (Example 9.5).
], fig("n09_abs", width: 100%, caption: [The part of $x^2 - 1$ below the axis flips up.]))

#example("9.4", [Negative results])[
  (a) $integral_0^3 (x^2 - 4x) dif x$ #h(2em) (b) $integral_(pi/2)^pi cos x dif x$ #h(2em) (c) $integral_2^1 3x^2 dif x$

  #sol[ (a) $lr([x^3/3 - 2x^2])_0^3 = (9 - 18) - 0 = -9$. On $[0, 3]$, $x^2 - 4x = x(x - 4) <= 0$, so the whole region (area $9$) is below the axis.
  \
  (b) $lr([sin x])_(pi/2)^pi = sin pi - sin display(pi/2) = 0 - 1 = -1$. The cosine is negative on $(display(pi/2), pi)$.
  \
  (c) $lr([x^3])_2^1 = 1 - 8 = -7$. Here $3x^2 >= 0$, but the limits are reversed, so the answer is negative.]
]

#example("9.5", [Splitting the integral])[
  (a) $integral_0^2 abs(x^2 - 1) dif x$ #h(2em) (b) $integral_(-1)^3 f(x) dif x$, where $f(x) = cases(3x^2 & "if " x <= 1, 4 - x & "if " x > 1)$

  #sol[ (a) $x^2 - 1 < 0$ on $[0, 1)$ and $x^2 - 1 >= 0$ on $[1, 2]$. So
  $ integral_0^1 (1 - x^2) dif x + integral_1^2 (x^2 - 1) dif x = lr([x - x^3/3])_0^1 + lr([x^3/3 - x])_1^2 = 2/3 + (2/3 - (-2/3)) = 2/3 + 4/3 = 2. $
  (b) Split at $x = 1$:
  $ integral_(-1)^1 3x^2 dif x + integral_1^3 (4 - x) dif x = lr([x^3])_(-1)^1 + lr([4x - x^2/2])_1^3 = 2 + (15/2 - 7/2) = 6. $]
]

#check("9.3")[
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, [
  + Find $integral_0^2 (x - 2) dif x$. Why is it negative?
  + Find $integral_pi^(2pi) sin x dif x$.
  ], [
  #set enum(start: 3)
  + Find $integral_0^3 abs(x^2 - 1) dif x$.
  + Let $f(x) = cases(2x & "if " x < 2, x^2 & "if " x >= 2)$. Find $integral_0^3 f(x) dif x$.
  ])
]

== Net change from a rate

Apply the theorem to a continuous derivative $f'$. One antiderivative of $f'$ is $f$ itself, so
$ integral_a^b f'(x) dif x = f(b) - f(a). $
Solve this for $f(b)$:

#keybox(title: "Net change")[
  $ f(b) = f(a) + integral_a^b f'(x) dif x $
  *Final value = starting value + net change.* In context, if $R(t)$ is the rate at which an amount changes, then $integral_a^b R(t) dif t$ is the *net change in the amount* from $t = a$ to $t = b$. Its units are rate units times time units, for example (liters per minute) $times$ (minutes) $=$ liters.
]

This is exactly the idea of Lesson 1 (area under a rate graph = amount accumulated), now with a formula.

#grid(columns: (1fr, 42%), column-gutter: 16pt, align: horizon, [
#example("9.6", [Values of $f$ from the graph of $f'$])[
  The graph of $f'$ on $[0, 6]$ is made of line segments, as shown. Also $f(1) = 3$. Find $f(4)$, $f(6)$, and $f(0)$.

  #sol[ $integral_1^4 f'(x) dif x = 2 + 1 - 1 = 2$ (a rectangle $1$ by $2$, then two triangles). So $f(4) = 3 + 2 = 5$.
  \
  $f(6) = f(4) + integral_4^6 f'(x) dif x = 5 - 2 = 3$.
  \
  Going left: $f(0) = f(1) - integral_0^1 f'(x) dif x = 3 - 2 = 1$.]
]
], fig("n09_fprime", width: 100%, caption: [The graph of $f'$ for Example 9.6. Numbers are areas; red lies below the axis.]))

#example("9.7", [Net change from a table])[
  The function $f$ has a continuous derivative, and some of its values are in the table.
  #vtable(([$x$], [$1$], [$2$], [$4$], [$6$]), ([$f(x)$], [$3$], [$-1$], [$5$], [$8$]))
  Find (a) $integral_1^6 f'(x) dif x$, #h(0.5em) (b) $integral_2^4 (3 f'(x) + 1) dif x$, #h(0.5em) (c) $integral_6^2 f'(x) dif x$.

  #sol[ (a) $f(6) - f(1) = 8 - 3 = 5$.
  \
  (b) $3 (f(4) - f(2)) + 1 dot (4 - 2) = 3 dot 6 + 2 = 20$.
  \
  (c) $f(2) - f(6) = -1 - 8 = -9$.]
]

#example("9.8", [Water in a tank])[
  Water flows into a tank at the rate $R(t) = 20 + 6 sqrt(t)$ liters per minute, for $0 <= t <= 9$ ($t$ in minutes). At $t = 0$ the tank holds $100$ liters. \
  (a) Find $integral_0^4 R(t) dif t$ and explain its meaning. #h(1em) (b) How much water is in the tank at $t = 9$?

  #sol[ An antiderivative of $20 + 6 t^(1/2)$ is $20 t + 4 t^(3/2)$.
  \
  (a) $lr([20 t + 4 t^(3/2)])_0^4 = 80 + 4 dot 8 = 112$. During the first $4$ minutes, $112$ liters of water flow into the tank.
  \
  (b) $integral_0^9 R(t) dif t = 180 + 4 dot 27 = 288$ liters. So the tank holds $100 + 288 = 388$ liters at $t = 9$.]
]

#check("9.4", breakable: false)[
  + $f(2) = 7$ and $f'(x) = 3x^2$. Find $f(4)$.
  + Use the graph of $f'$ in Example 9.6, with $f(1) = 3$. Find $f(2)$ and $f(3)$.
  + $g$ has a continuous derivative, with $g(0) = 4$, $g(1) = 2$, $g(3) = 7$, and $g(5) = 10$. Find $integral_0^5 g'(x) dif x$ and $integral_1^3 2 g'(x) dif x$.
  + A colony of bacteria grows at the rate $P'(t) = 200 + 30t$ bacteria per hour. At $t = 0$ there are $1000$ bacteria. How many are there at $t = 4$ hours?
]

#warnbox[
  - *Subtracting in the wrong order.* $integral_a^b f(x) dif x = F(b) - F(a)$: the top limit comes first.
  - *Dropping parentheses.* $lr([x^3 - 2x^2 + x])_(-1)^2 = 2 - (-1 - 2 - 1)$. Put the whole bottom value in parentheses before you subtract.
  - *Assuming the bottom value is $0$.* Plugging in $0$ does not always give $0$: in $lr([-cos x])_0^pi$ the bottom value is $-cos 0 = -1$.
  - *Integrating $abs(h(x))$ without splitting.* First find where $h(x) = 0$, then integrate each piece with the correct sign.
  - *Net change is not the final amount.* $integral_0^9 R(t) dif t$ is the change. Add the starting amount to get the amount at $t = 9$, and give units.
]

#practice(9)[
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, [
  + Find $integral_0^2 (3x^2 + 1) dif x$.
  + Find $integral_1^3 (x^3 - 2x) dif x$.
  + Find $integral_1^8 root(3, x) dif x$.
  + Find $integral_1^2 display((x^2 + 1)/x^2) dif x$.
  + Find $integral_1^e display((x + 1)/x) dif x$.
  ], [
  #set enum(start: 6)
  + Find $integral_0^(ln 5) 2 e^x dif x$.
  + Find $integral_(pi/6)^(pi/2) csc^2 x dif x$.
  + Find $integral_(-1)^1 display(2/(1 + x^2)) dif x$.
  + Find $integral_(-1/2)^(sqrt(2)/2) display(1/sqrt(1 - x^2)) dif x$.
  ])
  #set enum(start: 10)
  + Find $integral_0^4 (x^2 - 4x + 3) dif x$ and $integral_0^4 abs(x^2 - 4x + 3) dif x$. Why are they different?
  + Let $f(x) = cases(e^x & "if " x < 0, cos x & "if " x >= 0)$. Find $integral_(-ln 2)^(pi/2) f(x) dif x$.
  + The function $g$ has a continuous derivative, and some of its values are in the table.
    #vtable(([$x$], [$1$], [$2$], [$4$], [$7$]), ([$g(x)$], [$2$], [$5$], [$-1$], [$4$]))
    Find $integral_2^7 g'(x) dif x$ and $integral_1^4 (g'(x) + 2) dif x$.
  + *AP style.* Water enters a tank at the rate $E(t) = 12 + 6t$ liters per hour and leaves at the rate $L(t) = 3t^2$ liters per hour, for $0 <= t <= 4$. At $t = 0$ the tank holds $50$ liters. \
    (a) How many liters enter the tank during $0 <= t <= 4$? \
    (b) How many liters are in the tank at $t = 4$? \
    (c) Is the amount of water increasing or decreasing at $t = 3$? Explain.
  + *AP style.* Use the graph of $f'$ in Example 9.6, but now $f(4) = 10$. \
    (a) Find $f(0)$, $f(3)$, and $f(6)$. \
    (b) Explain why the greatest value of $f$ on $[0, 6]$ is at $x = 3$.
]
