#import "tpl.typ": *

#lesson(7, [#text(hyphenate: false)[Particular Solutions Using Initial Conditions and Separation of Variables]], [Goal: solve an initial value problem by separation of variables, use the initial condition to find the constant and to choose signs, and state the domain of the particular solution.], newpage: false)

== Initial value problems: find $C$ right after integrating

In Lesson 6 you found *general solutions*: a whole family of functions with a constant $C$. Most problems give one more fact, a point that the solution must pass through, such as $y(0) = 2$. This fact is called an *initial condition*. A differential equation together with an initial condition is called an *initial value problem*. Its answer is one function from the family, the *particular solution*.

#keybox(title: "Steps for an initial value problem")[
  + *Separate:* all $y$'s with $dif y$ on one side, all $x$'s with $dif x$ on the other side.
  + *Integrate* both sides. Write one constant $C$ on the $x$ side.
  + *Use the initial condition at once:* put in the given $x$ and $y$ and find $C$.
  + *Solve for $y$.* Use the initial point again to choose any sign ($plus.minus$ or an absolute value).
  + *Check:* the answer passes through the initial point and satisfies the equation.
]

Why find $C$ in Step 3 and not at the end? Right after integrating, the equation is still simple, so finding $C$ is easy arithmetic. After you solve for $y$, the constant can sit inside a logarithm, a root, or a fraction, and the algebra is longer. The early $C$ also tells you which sign to choose in Step 4. AP graders expect to see this order.

#example("7.1", [The basic pattern])[
  Solve the initial value problem $display((d y)/(d x) = x e^(-y))$, $y(0) = 0$.

  #sol[ *Separate.* Multiply both sides by $e^y$ and by $dif x$:
  $ e^y dif y = x dif x. $
  *Integrate.*
  $ integral e^y dif y = integral x dif x quad => quad e^y = x^2/2 + C. $
  *Find $C$ now.* Put in $x = 0$ and $y = 0$: $e^0 = 0 + C$, so $C = 1$. Then $e^y = display(x^2/2) + 1$.
  \
  *Solve for $y$.* Take $ln$ of both sides: $y = ln(display(x^2/2) + 1)$. The inside is always positive, so this works for every $x$.
  \
  *Check:* $y(0) = ln 1 = 0$. #sym.checkmark Differentiate $e^y = display(x^2/2) + 1$ implicitly: $e^y display((d y)/(d x)) = x$, so $display((d y)/(d x)) = x e^(-y)$. #sym.checkmark]
]

#check("7.1")[
  Solve each initial value problem. Find $C$ right after you integrate.
  + $display((d y)/(d x) = e^(x - y))$, $y(0) = 0$. #h(1em) (Hint: $e^(x - y) = display(e^x/e^y)$.)
  + $display((d y)/(d x) = (2x + 1)/(3y^2))$, $y(0) = 2$.
  + $display((d y)/(d x) = e^(-y) cos x)$, $y(0) = ln 2$.
  + $display((d y)/(d x) = e^y sin x)$, $y(0) = 0$. Then find $y(display(pi/3))$.
]

== Using the initial condition to pick a sign

Two steps in Lesson 6 left a choice of sign: taking a square root ($y^2 = dots$ gives $y = plus.minus sqrt(dots)$) and removing an absolute value ($abs(y - 2) = dots$). A general solution keeps both signs. A particular solution keeps only *one*: the sign that matches the initial point.

#grid(columns: (1fr, 37%), column-gutter: 14pt, align: horizon, [
#set par(justify: false)
#example("7.2", [Choosing the sign of a square root])[
  Solve $display((d y)/(d x) = x/y)$, $y(0) = -3$.

  #sol[ Separate and integrate:
  $ integral y dif y = integral x dif x quad => quad y^2/2 = x^2/2 + C. $
  At $(0, -3)$: $display(9/2) = 0 + C$, so $C = display(9/2)$. Multiply by $2$: $y^2 = x^2 + 9$.
  \
  So $y = sqrt(x^2 + 9)$ or $y = -sqrt(x^2 + 9)$. The initial value $y(0) = -3$ is negative, so take the minus sign:
  $ y = -sqrt(x^2 + 9). $
  The upper curve $y = sqrt(x^2 + 9)$ passes through $(0, 3)$, not $(0, -3)$.]
]
], fig("p07_branches", width: 100%, caption: [The two curves $y = plus.minus sqrt(x^2 + 9)$. Only the lower one passes through $(0, -3)$.]))

For an absolute value, look at the sign of the inside *at the initial point*. For the equations in this lesson, a solution never jumps across a constant solution (such as $y = 2$ below), so the inside keeps that sign.

#example("7.3", [Removing an absolute value])[
  Solve (a) $display((d y)/(d x) = x (y - 2))$, $y(0) = 1$ #h(1.5em) (b) $display((d y)/(d x) = 2x y)$, $y(0) = -3$.

  #sol[ (a) Separate: $display(1/(y - 2)) dif y = x dif x$. Integrate:
  $ ln abs(y - 2) = x^2/2 + C. $
  At $(0, 1)$: $ln abs(1 - 2) = ln 1 = 0$, so $C = 0$. Then $abs(y - 2) = e^(x^2/2)$.
  \
  *The absolute value.* At the initial point, $y - 2 = 1 - 2 = -1$ is *negative*. So $abs(y - 2) = -(y - 2)$, and
  $ -(y - 2) = e^(x^2/2) quad => quad y = 2 - e^(x^2/2). $
  *Check:* $y(0) = 2 - 1 = 1$. #sym.checkmark
  \
  (b) Separate: $display(1/y) dif y = 2x dif x$, so $ln abs(y) = x^2 + C$. At $(0, -3)$: $ln 3 = C$. Then
  $ abs(y) = e^(x^2 + ln 3) = e^(ln 3) e^(x^2) = 3 e^(x^2). $
  At the initial point $y = -3 < 0$, so $abs(y) = -y$ and $y = -3 e^(x^2)$.]
]

#check("7.2")[
  Solve each initial value problem. Say which sign you chose and why.
  + $display((d y)/(d x) = x/y)$, $y(0) = 4$.
  + $display((d y)/(d x) = -x/y)$, $y(0) = -2$.
  + $display((d y)/(d x) = (2x (y + 3))/(x^2 + 1))$, $y(0) = 1$.
  + $display((d y)/(d x) = (y + 2) cos x)$, $y(0) = -5$.
]

== The domain of a particular solution

A solution must be differentiable, and a graph with a break is not one solution. So the answer to an initial value problem comes with an interval.

#defbox(title: "Domain of a particular solution")[
  The *domain* of a particular solution is the largest open interval that *contains the initial $x$* on which the formula is defined and differentiable. Also leave out any $x$ where the differential equation itself is undefined.
]

#block(breakable: false)[How to find it:
- *Fraction:* the bottom cannot be $0$. Find where it is $0$, and keep the piece that contains the initial $x$.
- *Square root:* the inside must be *greater than* $0$. At a point where the inside is $0$ the root is defined, but its derivative is not.
- *Logarithm:* the inside must be greater than $0$.
]

#grid(columns: (1fr, 37%), column-gutter: 14pt, align: horizon, [
#set par(justify: false)
#example("7.4", [A solution that cannot cross an asymptote])[
  Solve $display((d y)/(d x) = y^2)$, $y(0) = 1$, and give the domain.

  #sol[ Separate: $y^(-2) dif y = dif x$. Integrate:
  $ -1/y = x + C. $
  At $(0, 1)$: $-1 = 0 + C$, so $C = -1$. Then $display(-1/y) = x - 1$, so $display(1/y) = 1 - x$ and
  $ y = 1/(1 - x). $
  The bottom is $0$ at $x = 1$. The formula breaks the real line into $x < 1$ and $x > 1$. The initial $x = 0$ is in the first piece, so the domain is $x < 1$.]
]
], fig("p07_asym", width: 100%, caption: [$y = display(1/(1 - x))$. The particular solution is the blue piece, $x < 1$. It cannot cross the asymptote $x = 1$.]))

The dashed piece in the figure, for $x > 1$, also satisfies $y' = y^2$, but it is not connected to the initial point. It is not part of this particular solution.

#example("7.5", [Two more domains])[
  Solve each problem and give the domain. (a) $display((d y)/(d x) = 2x y^2)$, $y(0) = 1$ #h(1.5em) (b) $display((d y)/(d x) = -x/y)$, $y(3) = 4$

  #sol[ (a) $y^(-2) dif y = 2x dif x$, so $display(-1/y) = x^2 + C$. At $(0, 1)$: $C = -1$. Then $display(1/y) = 1 - x^2$ and
  $ y = 1/(1 - x^2). $
  The bottom is $0$ at $x = -1$ and $x = 1$. The piece that contains $x = 0$ is $-1 < x < 1$. That is the domain.
  \
  (b) $y dif y = -x dif x$, so $display(y^2/2 = -x^2/2) + C$. At $(3, 4)$: $8 = display(-9/2) + C$, so $C = display(25/2)$ and $y^2 = 25 - x^2$. Since $y(3) = 4 > 0$,
  $ y = sqrt(25 - x^2). $
  The inside must be greater than $0$: $x^2 < 25$, so the domain is $-5 < x < 5$. At $x = plus.minus 5$, $y = 0$, the equation $display((d y)/(d x) = -x/y)$ divides by $0$, and the graph has a vertical tangent.]
]

#check("7.3")[
  Solve each initial value problem and give the domain of the particular solution.
  + $display((d y)/(d x) = y^2)$, $y(0) = -display(1/2)$.
  + $display((d y)/(d x) = y^2 sin x)$, $y(0) = 1$.
  + $display((d y)/(d x) = x/y)$, $y(5) = 4$.
  + $display((d y)/(d x) = 3x^2 y^2)$, $y(1) = display(1/2)$.
]

== A full free-response solution

On the AP exam, a separable initial value problem is usually one part of a free-response question, worth about $5$ points. Here is a complete solution, with the work that earns each point.

#example("7.6", [AP style, with the scoring])[
  Let $y = f(x)$ be the particular solution to $display((d y)/(d x) = (y + 2)^2 e^(-3x))$ with $f(0) = -1$. Find $y = f(x)$.

  #sol[
  *Point 1: separate the variables.*
  $ 1/(y + 2)^2 dif y = e^(-3x) dif x $
  *Points 2 and 3: one antiderivative on each side.* With $u = y + 2$ on the left and $u = -3x$ on the right (Handout 6):
  $ integral (y + 2)^(-2) dif y = integral e^(-3x) dif x quad => quad -1/(y + 2) = -1/3 e^(-3x) + C. $
  *Point 4: the constant of integration and the initial condition.* Put in $x = 0$, $y = -1$: $display(-1/(-1 + 2)) = -1$ and $e^0 = 1$, so $-1 = display(-1/3) + C$ and $C = display(-2/3)$.
  \
  *Point 5: solve for $y$.*
  $ -1/(y + 2) = -1/3 e^(-3x) - 2/3 = -(e^(-3x) + 2)/3 quad => quad y + 2 = 3/(e^(-3x) + 2), $
  $ f(x) = 3/(e^(-3x) + 2) - 2. $
  *Check:* $f(0) = display(3/(1 + 2)) - 2 = -1$. #sym.checkmark Since $e^(-3x) > 0$, the bottom is always greater than $2$, so $f$ is defined for every $x$.]
]

#tipbox(title: "How a separation problem is scored")[
  - If the variables are not separated, the part usually earns no points at all.
  - If the $+ C$ is missing, only the separation and antiderivative points can be earned. The points for using the initial condition and for solving for $y$ are lost, even if the rest is right. Write $+ C$ the moment you integrate.
  - Show the value of $C$ and the final $y = dots$. Simplifying further is not required.
]

== Harder initial value problems

The same steps work with any antiderivatives from Handout 6. Two patterns come up often:
- $display(1/(cos^2 y)) = sec^2 y$, and $integral sec^2 y dif y = tan y + C$.
- $integral display(1/(1 + y^2)) dif y = arctan y + C$.

#example("7.7", [Tangent and arctangent])[
  (a) Solve $display((d y)/(d x) = 2x cos^2 y)$, $y(0) = display(pi/4)$. #h(1.5em) (b) Solve $display((d y)/(d x) = (1 + y^2) e^x)$, $y(0) = 0$, and give the domain.

  #sol[ (a) Divide by $cos^2 y$: $sec^2 y dif y = 2x dif x$. Integrate: $tan y = x^2 + C$. At $(0, display(pi/4))$: $tan display(pi/4) = 1$, so $C = 1$ and $tan y = x^2 + 1$. The initial $y = display(pi/4)$ is between $-display(pi/2)$ and $display(pi/2)$, where arctangent undoes tangent, so
  $ y = arctan(x^2 + 1). $
  (b) Divide by $1 + y^2$: $display(1/(1 + y^2)) dif y = e^x dif x$. Integrate: $arctan y = e^x + C$. At $(0, 0)$: $0 = 1 + C$, so $C = -1$ and
  $ arctan y = e^x - 1 quad => quad y = tan(e^x - 1). $
  *Domain.* $tan u$ is defined and differentiable for $-display(pi/2) < u < display(pi/2)$ (the piece that contains $u = 0$). We need $-display(pi/2) < e^x - 1 < display(pi/2)$. The left side always holds, because $e^x - 1 > -1 > -display(pi/2)$. The right side gives $e^x < 1 + display(pi/2)$, so the domain is $x < ln(1 + display(pi/2))$.]
]

#check("7.4")[
  + Solve $display((d y)/(d x) = cos^2 y)$, $y(0) = 0$.
  + Solve $display((d y)/(d x) = x (1 + y^2))$, $y(0) = 1$, and give the domain.
  + Solve $display((d y)/(d x) = e^(x + y))$, $y(0) = 0$, and give the domain. #h(1em) (Hint: $e^(x + y) = e^x e^y$.)
]

#warnbox[
  - *Finding $C$ too late, or not at all.* $ln abs(y) = x^2 + C$ does not become $abs(y) = e^(x^2) + C$. Exponentiating gives $abs(y) = e^C e^(x^2)$. Find $C$ right after integrating, and this mistake cannot happen.
  - *Keeping both signs.* $y = plus.minus sqrt(x^2 + 9)$ is not a particular solution. The initial value decides the sign.
  - *Dropping the absolute value without a reason.* Write which sign the inside has at the initial point, then remove the bars.
  - *Giving a domain with a gap.* $y = display(1/(1 - x^2))$ with $y(0) = 1$ has domain $-1 < x < 1$, not "all $x$ except $plus.minus 1$". A particular solution lives on one interval.
  - *Including the endpoint of a root.* For $y = sqrt(25 - x^2)$ the domain is $-5 < x < 5$, not $-5 <= x <= 5$: the derivative does not exist at $x = plus.minus 5$.
]

#practice(7)[
  Solve each initial value problem in Problems 1 to 11. Give the domain when it is asked for.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
  + $display((d y)/(d x) = 4x^3 e^(-y))$, $y(0) = 0$
  + $display((d y)/(d x) = (2x)/y)$, $y(0) = 3$
  + $display((d y)/(d x) = 2x (y + 1))$, $y(0) = 0$
  + $display((d y)/(d x) = (y - 5)/x)$, $x > 0$, $y(1) = 3$
  ],
  [
  #set enum(start: 5)
  + $display((d y)/(d x) = (2x)/y)$, $y(1) = -1$; domain
  + $display((d y)/(d x) = 2y^2)$, $y(0) = 1$; domain
  + $display((d y)/(d x) = x y^2)$, $y(0) = 2$; domain
  + $display((d y)/(d x) = 1 + y^2)$, $y(0) = 0$; domain
  ])
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
  #set enum(start: 9)
  + $display((d y)/(d x) = x e^y)$, $y(0) = 0$; domain
  + $display((d y)/(d x) = sin x cos^2 y)$, $y(0) = 0$
  ],
  [
  #set enum(start: 11)
  + $display((d y)/(d x) = y^2 cos x)$, $y(0) = 1$; domain
  ])
  #set enum(start: 12)
  + A student solved $display((d y)/(d x) = 2x y)$, $y(0) = 4$, like this: "$ln abs(y) = x^2$, so $abs(y) = e^(x^2) + C$. Then $4 = 1 + C$, so $y = e^(x^2) + 3$." Find the mistakes and give the correct particular solution. Check that $y = e^(x^2) + 3$ does not satisfy the equation.
  + #block(breakable: false)[*AP style.* If $display((d y)/(d x) = y/(1 + x^2))$ and $y = 3$ when $x = 0$, then $y =$
    #choices([$e^(arctan x) + 2$], [$e^(arctan x) + 3$], [$3 e^(arctan x)$], [$arctan x + 3$])]
  + *AP style.* Let $y = f(x)$ be the particular solution to $display((d y)/(d x) = e^y (2x - 1))$ with $f(1) = 0$. \
    (a) Write an equation of the tangent line to the graph of $f$ at $x = 1$, and use it to approximate $f(1.2)$. \
    (b) Find $y = f(x)$ by separation of variables. \
    (c) Give the domain of $f$.
]
