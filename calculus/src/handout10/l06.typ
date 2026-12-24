#import "tpl.typ": *

#lesson(6, [Integrating Vector-Valued Functions], [Goal: integrate a vector-valued function one component at a time, find $bold(r)(t)$ from $bold(r)'(t)$ and a starting value, and use a calculator when a component has no antiderivative we can write down.], newpage: false)

== Antiderivatives, one component at a time

In Lesson 5 we differentiated $bold(r)(t) = vt(x(t), y(t))$ one component at a time. So we also *undo* a derivative one component at a time. Each component is its own antiderivative problem from Handout 6, and each one gets its own constant:
$ integral vt(f(t), g(t)) dif t = vt(F(t) + C_1, G(t) + C_2) = vt(F(t), G(t)) + bold(C), $
where $F' = f$, $G' = g$, and $bold(C) = vt(C_1, C_2)$ is a *constant vector*. One constant vector holds both constants. Every indefinite integral of a vector ends with $+ bold(C)$.

#example("6.1", [Integrating each component])[
  #set par(justify: false)
  Find (a) $integral vt(3t^2, 4t - 1) dif t$, #h(0.3em) (b) $integral vt(cos t, e^(2t)) dif t$, #h(0.3em) (c) $integral vt(display(1/t), display(1/(1 + t^2))) dif t$.

  #sol[ (a) $integral 3t^2 dif t = t^3 + C_1$ and $integral (4t - 1) dif t = 2t^2 - t + C_2$, so
  $ integral vt(3t^2, 4t - 1) dif t = vt(t^3, 2t^2 - t) + bold(C). $
  *Check by differentiating:* $display(dif/(dif t)) vt(t^3, 2t^2 - t) = vt(3t^2, 4t - 1)$. #sym.checkmark
  \
  (b) $integral vt(cos t, e^(2t)) dif t = vt(sin t, display(1/2) e^(2t)) + bold(C)$.
  \
  (c) $integral vt(display(1/t), display(1/(1 + t^2))) dif t = vt(ln abs(t), arctan t) + bold(C)$.]
]

Some components need $u$-substitution (Handout 6) or integration by parts (Handout 9). Do each component by itself with the method that fits it, then put the answers back together.

#example("6.2", [Substitution and parts inside the components])[
  #set par(justify: false)
  Find (a) $integral vt(t e^t, 2t cos(t^2)) dif t$, #h(0.4em) (b) $integral vt(t cos t, display(t/(t^2 + 1))) dif t$.

  #sol[ (a) *First component, by parts.* With $u = t$ and $dif v = e^t dif t$, we get $dif u = dif t$ and $v = e^t$:
  $ integral t e^t dif t = t e^t - integral e^t dif t = t e^t - e^t + C_1. $
  *Second component, by substitution.* Let $u = t^2$, $dif u = 2t dif t$: $integral cos u dif u = sin u + C_2 = sin(t^2) + C_2$. Together:
  $ integral vt(t e^t, 2t cos(t^2)) dif t = vt(t e^t - e^t, sin(t^2)) + bold(C). $
  (b) *By parts*, with $u = t$ and $dif v = cos t dif t$: $integral t cos t dif t = t sin t - integral sin t dif t = t sin t + cos t + C_1$.
  \
  *By substitution*, with $u = t^2 + 1$, $dif u = 2t dif t$: $integral display(t/(t^2 + 1)) dif t = display(1/2) integral display(1/u) dif u = display(1/2) ln(t^2 + 1) + C_2$. (No absolute value is needed, since $t^2 + 1 > 0$.)
  $ integral vt(t cos t, t/(t^2 + 1)) dif t = vt(t sin t + cos t, 1/2 ln(t^2 + 1)) + bold(C). $]
]

#check("6.1")[
  Find each integral.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $integral vt(6t, 5) dif t$
    + $integral vt(sqrt(t), display(1/t^2)) dif t$
    + $integral vt(sin(3t), e^(-t)) dif t$
  ],
  [
    #set enum(start: 4)
    + $integral vt(2t (t^2 + 1)^3, cos(5t)) dif t$
    + $integral vt(t sin t, display(1/(2t + 1))) dif t$
  ])
]

== Definite integrals and the net change

A definite integral of a vector-valued function is also done one component at a time:
$ integral_a^b vt(f(t), g(t)) dif t = vt(integral_a^b f(t) dif t, integral_a^b g(t) dif t). $
The answer is a *vector*, not a number. There is no $+ bold(C)$, because the constants cancel, just as in Handout 6.

The Fundamental Theorem of Calculus works in each component: $integral_a^b x'(t) dif t = x(b) - x(a)$, and the same for $y$. Together these say
$ integral_a^b bold(r)'(t) dif t = bold(r)(b) - bold(r)(a), quad "so" quad bold(r)(b) = bold(r)(a) + integral_a^b bold(r)'(t) dif t. $
The vector $bold(r)(b) - bold(r)(a)$ is the *net change* of $bold(r)$. It goes from the point $bold(r)(a)$ to the point $bold(r)(b)$. To find where the tip of $bold(r)$ is at $t = b$, start at $bold(r)(a)$ and add the net change.

#example("6.3", [Definite integrals of vectors])[
  #set par(justify: false)
  (a) Find $integral_0^2 vt(3t^2, 2t + 1) dif t$. #h(0.4em) (b) Find $integral_0^(pi/2) vt(cos t, sin(2t)) dif t$.

  #sol[ (a) $integral_0^2 3t^2 dif t = [t^3]_0^2 = 8$ and $integral_0^2 (2t + 1) dif t = [t^2 + t]_0^2 = 6$. The answer is the vector $vt(8, 6)$.
  \
  (b) $integral_0^(pi/2) cos t dif t = [sin t]_0^(pi/2) = 1$, and
  $ integral_0^(pi/2) sin(2t) dif t = [-1/2 cos(2t)]_0^(pi/2) = -1/2 (-1) + 1/2 (1) = 1. $
  The answer is the vector $vt(1, 1)$.]

  #grid(columns: (1fr, 34%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  (c) We know that $bold(r)(0) = vt(1, 0)$ and $bold(r)'(t) = vt(3t^2 - 3, 2t)$. Find $bold(r)(2)$.

  #sol[ (c) The net change from $t = 0$ to $t = 2$ is
  $ integral_0^2 vt(3t^2 - 3, 2t) dif t = vt([t^3 - 3t]_0^2, [t^2]_0^2) = vt(2, 4). $
  So $bold(r)(2) = vt(1, 0) + vt(2, 4) = vt(3, 4)$. The tip of $bold(r)$ is at the point $(3, 4)$ when $t = 2$.]
  ], fig("p06_netchange", width: 100%, caption: [The curve swings to the left first, but the net change $vt(2, 4)$ goes straight from $bold(r)(0)$ to $bold(r)(2)$.]))
]

#check("6.2")[
  + Find $integral_0^1 vt(4t^3, 6t) dif t$.
  + Find $integral_0^pi vt(sin t, cos t) dif t$.
  + Find $integral_1^e vt(display(1/t), 2t) dif t$.
  + Given $bold(r)(0) = vt(1, 4)$ and $bold(r)'(t) = vt(3t^2, e^t)$, find $bold(r)(2)$.
]

== Initial value problems

In Handout 7 you solved *initial value problems*: find a function from its derivative and one known value. With vectors there are two constants, and you find each one from its own component. Use the starting vector $bold(r)(0) = vt(x(0), y(0))$ to get one equation for $C_1$ and one for $C_2$.

#example("6.4", [Finding $bold(r)(t)$ from $bold(r)'(t)$ and $bold(r)(0)$])[
  #set par(justify: false)
  #grid(columns: (1fr, 41%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  (a) Find $bold(r)(t)$ if $bold(r)'(t) = vt(-3 sin t, 2 cos t)$ and $bold(r)(0) = vt(4, -1)$.

  #sol[ (a) Integrate: $bold(r)(t) = vt(3 cos t + C_1, 2 sin t + C_2)$. Now use $t = 0$:
  \
  $3 cos 0 + C_1 = 4$, so $C_1 = 1$.
  \
  $2 sin 0 + C_2 = -1$, so $C_2 = -1$.
  \
  So $bold(r)(t) = vt(3 cos t + 1, 2 sin t - 1)$.]
  ], fig("p06_family", width: 100%, caption: [Every $bold(C)$ gives the same ellipse, moved. The dashed one has $bold(C) = vt(0, 0)$. The condition $bold(r)(0) = vt(4, -1)$ picks $bold(C) = vt(1, -1)$.]))
  Notice that $C_1 = 1$, not $4$: the constant equals the starting value only when the antiderivative is $0$ at $t = 0$. *Check:* $bold(r)(0) = vt(3 + 1, 0 - 1) = vt(4, -1)$. #sym.checkmark
  \
  (b) Find $bold(r)(t)$ if $bold(r)'(t) = vt(e^(2t), display(1/(t + 1)))$ for $t > -1$ and $bold(r)(0) = vt(3, 2)$.

  #sol[ (b) $bold(r)(t) = vt(display(1/2) e^(2t) + C_1, ln(t + 1) + C_2)$. At $t = 0$: $display(1/2) + C_1 = 3$, so $C_1 = display(5/2)$, and $0 + C_2 = 2$, so $C_2 = 2$.
  $ bold(r)(t) = vt(1/2 e^(2t) + 5/2, ln(t + 1) + 2). $]
]

When you are given the *second* derivative $bold(r)''(t)$, integrate twice. Each step brings a new constant vector, so you need two known values: $bold(r)'(0)$ for the first step and $bold(r)(0)$ for the second. In Lesson 7, $bold(r)'$ will be called the velocity and $bold(r)''$ the acceleration, so this is how you get a position from an acceleration.

#example("6.5", [Integrating twice])[
  #set par(justify: false)
  Find $bold(r)(t)$ if $bold(r)''(t) = vt(6t, 2)$, $bold(r)'(0) = vt(1, -3)$, and $bold(r)(0) = vt(0, 5)$.

  #sol[ *Step 1.* $bold(r)'(t) = vt(3t^2 + C_1, 2t + C_2)$. At $t = 0$: $C_1 = 1$ and $C_2 = -3$. So $bold(r)'(t) = vt(3t^2 + 1, 2t - 3)$.
  \
  *Step 2.* $bold(r)(t) = vt(t^3 + t + D_1, t^2 - 3t + D_2)$, with new constants $D_1$ and $D_2$. At $t = 0$: $D_1 = 0$ and $D_2 = 5$.
  $ bold(r)(t) = vt(t^3 + t, t^2 - 3t + 5). $
  *Check:* $bold(r)''(t) = vt(6t, 2)$, $bold(r)'(0) = vt(1, -3)$, and $bold(r)(0) = vt(0, 5)$. #sym.checkmark]
]

#check("6.3")[
  + Find $bold(r)(t)$ if $bold(r)'(t) = vt(4t^3, 2)$ and $bold(r)(0) = vt(5, -1)$.
  + Find $bold(r)(t)$ if $bold(r)'(t) = vt(cos t, 2 e^(2t))$ and $bold(r)(0) = vt(2, 0)$.
  + Find $bold(r)(t)$ if $bold(r)'(t) = vt(display(1/(1 + t^2)), t e^t)$ and $bold(r)(0) = vt(0, 0)$.
  + Find $bold(r)(t)$ if $bold(r)''(t) = vt(12t^2, -9 sin(3t))$, $bold(r)'(0) = vt(0, 3)$, and $bold(r)(0) = vt(1, 0)$.
]

== When a component has no antiderivative

Some simple-looking functions, such as $sin(t^2)$, $cos(t^2)$, $e^(-t^2)$, and $sqrt(1 + t^3)$, have no antiderivative that can be written with the functions we know. Then we cannot write $bold(r)(t)$ as a formula. We can still find the point at a given $t$: the net change formula needs only a definite integral, and a calculator can find its value.
$ x(b) = x(a) + integral_a^b x'(t) dif t, #h(2em) y(b) = y(a) + integral_a^b y'(t) dif t. $
Do each component by hand if you can, and use the calculator only for the one that needs it. Give the answers to three decimal places.

#example("6.6", [One component by hand, one by calculator])[
  #set par(justify: false)
  #calc Let $bold(r)'(t) = vt(2t - 2, sin(t^2))$ and $bold(r)(0) = vt(1, 3)$. Find $bold(r)(2)$.

  #sol[ *First component, by hand.* $x(2) = 1 + integral_0^2 (2t - 2) dif t = 1 + [t^2 - 2t]_0^2 = 1 + 0 = 1$.
  \
  *Second component, by calculator.* $sin(t^2)$ has no antiderivative we can write, so
  $ y(2) = 3 + integral_0^2 sin(t^2) dif t approx 3 + 0.805 = 3.805. $
  So $bold(r)(2) approx vt(1, 3.805)$, and the tip of $bold(r)$ is at about the point $(1, 3.805)$. Lesson 8 uses exactly this step to find where a moving object is.]
]

#tipbox(title: [Write the integral, then the number])[
  #set par(justify: false)
  On a calculator question, show the setup: write $y(2) = 3 + integral_0^2 sin(t^2) dif t$ before the decimal. The setup earns credit on the AP exam even if a number is mistyped. Keep all the digits until the last step, and round only the final answer.
]

#check("6.4")[
  + #calc Let $bold(r)'(t) = vt(cos(t^2), t)$ and $bold(r)(0) = vt(1, 1)$. Find $bold(r)(2)$.
  + #calc Let $bold(r)'(t) = vt(ln(1 + t^2), e^(-t^2))$ and $bold(r)(1) = vt(3, 0)$. Find $bold(r)(3)$.
  + Let $x'(t) = sqrt(t^4 + 1)$ and $x(2) = 7$. Write, but do not evaluate, an expression for $x(5)$.
]

#warnbox[
  - *One constant instead of two.* Each component has its own constant. Write $+ bold(C)$ with $bold(C) = vt(C_1, C_2)$, and in an initial value problem solve for $C_1$ and $C_2$ separately.
  - *Taking the constant to be the starting value.* In $bold(r)(t) = vt(display(1/2) e^(2t) + C_1, dots)$ with $x(0) = 3$, $C_1$ is $display(5/2)$, not $3$, because $display(1/2) e^0 = display(1/2)$. Always put $t = 0$ into the whole component.
  - *Turning a definite integral into one number.* $integral_0^2 vt(3t^2, 2t + 1) dif t$ is the vector $vt(8, 6)$. Do not add the components, and do not take the length unless the question asks for it.
  - *Using the wrong starting value when integrating twice.* After the first integration you have $bold(r)'(t)$, so use $bold(r)'(0)$ there. Use $bold(r)(0)$ only after the second integration.
  - *Leaving out the starting value.* $integral_0^3 x'(t) dif t$ is the change in $x$, not $x(3)$. The position is $x(3) = x(0) + integral_0^3 x'(t) dif t$.
]

#practice(6)[
  + Find $integral vt(8t^3, 3) dif t$.
  + Find $integral vt(e^(4t), display(1/t^2)) dif t$.
  + Find $integral vt(sec^2 t, display(1/(1 + t^2))) dif t$.
  + Find $integral_0^1 vt(e^t, 3t^2 + 1) dif t$.
  + Find $integral_0^(pi/3) vt(cos t, sin t) dif t$.
  + Find $integral vt(t e^(3t), t sqrt(t^2 + 4)) dif t$.
  + Find $integral vt(cos^2 t, sin t cos t) dif t$. (Hint: use a power-reducing identity from the Toolkit for the first component.)
  + Find $bold(r)(t)$ if $bold(r)'(t) = vt(6t^2, display(1/(t + 1)))$ for $t > -1$ and $bold(r)(0) = vt(-2, 4)$.
  + Find $bold(r)(t)$ if $bold(r)'(t) = vt(-sin t, 2 cos(2t))$ and $bold(r)(pi) = vt(3, 1)$.
  + Find $bold(r)(t)$ if $bold(r)''(t) = vt(2, 6t)$, $bold(r)'(0) = vt(-1, 0)$, and $bold(r)(0) = vt(3, 1)$. Then find $bold(r)(2)$.
  + Find $bold(r)(t)$ if $bold(r)''(t) = vt(e^t, -cos t)$, $bold(r)'(0) = vt(0, 1)$, and $bold(r)(0) = vt(2, 0)$.
  + Given $bold(r)(2) = vt(1, -3)$ and $bold(r)'(t) = vt(t^3, display(4/t))$ for $t > 0$, find $bold(r)(4)$.
  + #block(breakable: false)[*AP style.* Let $bold(r)'(t) = vt(2t, cos(pi t))$ and $bold(r)(0) = vt(1, 3)$. What is $bold(r)(1)$?
    #choices([$vt(1, 3)$], [$vt(2, 3)$], [$vt(2, 3 + display(1/pi))$], [$vt(3, 2)$])]
  + #calc *AP style.* Let $bold(r)'(t) = vt(e^(-t^2), 3t^2)$ and $bold(r)(0) = vt(0, 2)$. (a) Write, but do not evaluate, an integral expression for $x(1.5)$. (b) Find $bold(r)(1.5)$.
]
