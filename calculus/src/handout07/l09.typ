#import "tpl.typ": *
#let breakdef(title: "Definition", body) = colorbox(title, body, accent, accent-light, breakable: true)

#lesson(9, [More Models and Putting It All Together], [Goal: solve Newton's Law of Cooling and other models of the form $(d y)/(d t) = k(M - y)$, read their long-run behavior, and use every tool of this handout on one AP free-response problem.], newpage: false)

== Newton's Law of Cooling

A cup of hot coffee cools fast at first and then more and more slowly. It never gets colder than the room. Newton's Law of Cooling turns this into a differential equation.

#breakdef(title: [Newton's Law of Cooling])[
  The rate of change of the temperature $T$ of an object is proportional to the difference between $T$ and the temperature $A$ of the surroundings (the *ambient temperature*):
  $ (d T)/(d t) = -k (T - A), quad "where" k > 0 "is a constant." $
  If the object is hotter than the room, $T - A > 0$, so $display((d T)/(d t)) < 0$ and the object cools. If it is colder, $T - A < 0$, so $display((d T)/(d t)) > 0$ and it warms up. The same law covers heating and cooling.
]

The bigger the difference $T - A$, the faster the temperature changes. As $T$ gets close to $A$, the change slows down. Let us solve the equation once in full.

#example("9.1", [Solving Newton's Law of Cooling])[
  Solve $display((d T)/(d t)) = -k(T - A)$ with $T(0) = T_0$. Here $k$, $A$, and $T_0$ are constants.

  #sol[ The equation is separable. Put $T$ with $dif T$ and $t$ with $dif t$, then integrate:
  $ integral 1/(T - A) dif T = integral -k dif t quad => quad ln abs(T - A) = -k t + C. $
  Use the initial condition right away: at $t = 0$, $ln abs(T_0 - A) = C$. So
  $ ln abs(T - A) = -k t + ln abs(T_0 - A) quad => quad abs(T - A) = abs(T_0 - A) e^(-k t). $
  *The absolute value.* $T - A$ keeps the sign it has at $t = 0$ (the solution never crosses the constant solution $T = A$), so we may drop both sets of bars: $T - A = (T_0 - A) e^(-k t)$. This also covers $T_0 = A$. Solve for $T$:
  $ T = A + (T_0 - A) e^(-k t). $]
]

#grid(columns: (1fr, 40%), column-gutter: 14pt, align: horizon, [
#keybox(title: [Solution of Newton's Law of Cooling])[
  #set par(justify: false)
  $ (d T)/(d t) = -k (T - A), quad T(0) = T_0 $
  $ => quad T(t) = A + (T_0 - A) e^(-k t). $
  The *difference* $T - A$ decays exponentially, exactly like the model $y = y_0 e^(k t)$ of Lesson 8. As $t -> oo$, $e^(-k t) -> 0$, so $T -> A$: the object approaches room temperature (figure).
]
], fig("p09_cool", width: 100%, caption: [Coffee cooling from $190$°F (Example 9.2) and a cold drink warming from $40$°F. Both curves approach room temperature, $70$°F.]))

#example("9.2", [Coffee cooling in a room])[
  Coffee at $190$°F is poured in a room at $70$°F. After $10$ minutes it is $150$°F.
  (a) Find $k$. #h(1em) (b) Find the temperature at $t = 20$. #h(1em) (c) #calc When is the coffee $100$°F?

  #sol[ $T = 70 + 120 e^(-k t)$, since $T_0 - A = 190 - 70 = 120$.
  \
  (a) $150 = 70 + 120 e^(-10 k)$ gives $e^(-10 k) = display(80/120 = 2/3)$, so $k = display(1/10) ln display(3/2) approx 0.0405$ per minute.
  \
  (b) $e^(-20 k) = (e^(-10 k))^2 = display(4/9)$, so $T(20) = 70 + 120 dot display(4/9) approx 123.3$°F.
  \
  (c) $120 e^(-k t) = 30$ gives $e^(-k t) = display(1/4)$, so $t = display((ln 4)/k) approx 34.2$ minutes.]
]

The figure above also shows a cold drink that starts at $40$°F in the same room. Now $T_0 - A = -30$, so $T = 70 - 30 e^(-k t)$. This curve rises toward $70$°F. Heating needs no new formula.

#check("9.1")[
  + A pie at $350$°F is set on a counter in a $70$°F kitchen. Write the differential equation and its solution $T(t)$, in terms of $k$.
  + A cooling object satisfies $display((d T)/(d t)) = -0.1(T - 20)$ with $T(0) = 80$, where $T$ is in degrees Celsius and $t$ is in minutes. Find $T(t)$ and $T(10)$.
  + For the object in Problem 2, find the rate of change of $T$ at $t = 0$ and at the moment when $T = 50$. Include units.
  + Soup at $190$°F is set in a $70$°F room. After $5$ minutes it is $130$°F. Without a calculator, find when the soup is $85$°F. (Hint: how many times does the difference $T - 70$ halve?)
]

== Models of the form $(d y)/(d t) = k(M - y)$

Many quantities grow toward a level $M$ and slow down as they get close to it:

- *Learning:* the number of words a student can recall grows quickly at first, then levels off.
- *Filling:* water flows into a tank faster when the level is far below the top.
- *Drug infusion:* a drug drips into the blood at a fixed rate, and the body removes a fixed fraction of it each hour.

In each case the rate is proportional to how far $y$ is from $M$:
$ (d y)/(d t) = k (M - y), quad k > 0. $
When $y < M$, the rate is positive and $y$ goes up. When $y > M$, the rate is negative and $y$ goes down. Either way $y$ moves toward $M$. Newton's Law of Cooling is this model with $M = A$, because $-k(T - A) = k(A - T)$.

#example("9.3", [A learning curve])[
  A worker in training can assemble $N$ parts per hour after $t$ days, where
  $ (d N)/(d t) = 0.2 (40 - N), quad N(0) = 10. $
  Find $N(t)$, then find $N(5)$ and the long-run rate.

  #sol[ Separate: $display(integral 1/(40 - N) dif N = integral 0.2 dif t)$. For the left side let $u = 40 - N$, so $dif u = -dif N$ and the integral is $-ln abs(40 - N)$:
  $ -ln abs(40 - N) = 0.2 t + C. $
  Initial condition: $-ln 30 = C$. So $ln abs(40 - N) = ln 30 - 0.2 t$, and $abs(40 - N) = 30 e^(-0.2 t)$.
  \
  *The absolute value.* At $t = 0$, $40 - N = 30 > 0$, so $40 - N$ stays positive and the bars can go: $40 - N = 30 e^(-0.2 t)$, and
  $ N(t) = 40 - 30 e^(-0.2 t). $
  $N(5) = 40 - 30 e^(-1) approx 29.0$ parts per hour. As $t -> oo$, $e^(-0.2 t) -> 0$, so $N -> 40$ parts per hour.]
]

#keybox(title: [Solution of $(d y)/(d t) = k(M - y)$])[
  $ (d y)/(d t) = k (M - y), quad y(0) = y_0 quad => quad y(t) = M - (M - y_0) e^(-k t). $
  As $t -> oo$, $y -> M$. If $y_0 < M$, $y$ increases toward $M$. If $y_0 > M$, $y$ decreases toward $M$.
]

An equation such as $display((d A)/(d t)) = 5 - 0.2 A$ (an inflow of $5$ units per hour and an outflow of $0.2 A$) has this form too. Factor out the coefficient of $A$: $5 - 0.2 A = 0.2(25 - A)$, so $k = 0.2$ and $M = 25$.

#example("9.4", [A drug drip])[
  A drug enters the blood at $6$ mg per hour, and the body removes $30%$ of the amount present per hour. With $Q$ in mg and $t$ in hours, $display((d Q)/(d t)) = 6 - 0.3 Q$ and $Q(0) = 0$. (a) Find $Q(t)$. (b) What amount does $Q$ approach? (c) #calc When is $Q = 15$ mg?

  #sol[ (a) $6 - 0.3 Q = 0.3(20 - Q)$, so $k = 0.3$, $M = 20$, $y_0 = 0$:
  $ Q(t) = 20 - (20 - 0) e^(-0.3 t) = 20 - 20 e^(-0.3 t). $
  (b) As $t -> oo$, $Q -> 20$ mg.
  \
  (c) $20 - 20 e^(-0.3 t) = 15$ gives $e^(-0.3 t) = display(1/4)$, so $t = display((ln 4)/0.3) approx 4.62$ hours.]
]

#check("9.2")[
  + Write $display((d A)/(d t)) = 12 - 0.4 A$ in the form $k(M - A)$. What are $k$ and $M$?
  + Solve $display((d y)/(d t)) = 0.5(100 - y)$ with $y(0) = 20$.
  + Water fills a tank so that the depth $h$ (in feet) after $t$ minutes satisfies $display((d h)/(d t)) = 0.1(12 - h)$ with $h(0) = 2$. Find $h(t)$ and $h(10)$.
  + Solve $display((d y)/(d t)) = 3 - y$ with $y(0) = 5$. Is $y$ increasing or decreasing?
  + Solve $display((d W)/(d t)) = 0.25(60 - W)$ with $W(0) = 0$ by separation of variables. Show the absolute value step.
]

== Equilibrium and long-run behavior

Recall from Lesson 2 that an *equilibrium solution* is a constant solution $y = c$. It occurs where the right side of $display((d y)/(d t)) = F(y)$ is $0$. For $k(M - y)$ the only equilibrium is $y = M$, and every other solution approaches it, because $e^(-k t) -> 0$. Long-run behavior can also be read straight from the equation, without solving it: find the equilibria, then the sign of $display((d y)/(d t))$ between them.

#example("9.5", [Long run from the equation])[
  Let $display((d y)/(d t)) = (y - 1)(y - 5)$. Find the equilibrium solutions and $display(lim_(t -> oo) y(t))$ for $y(0) = 0$, $y(0) = 3$, and $y(0) = 6$.

  #sol[ The right side is $0$ at $y = 1$ and $y = 5$, so $y = 1$ and $y = 5$ are equilibrium solutions. Test a value in each interval:
  - $y < 1$ (try $0$): $(-1)(-5) = 5 > 0$, so $y$ increases, toward $1$.
  - $1 < y < 5$ (try $3$): $(2)(-2) = -4 < 0$, so $y$ decreases, toward $1$.
  - $y > 5$ (try $6$): $(5)(1) = 5 > 0$, so $y$ increases, away from $5$.
  A solution of this equation can never cross an equilibrium line (Lesson 4). So with $y(0) = 0$ or $y(0) = 3$, $y -> 1$. With $y(0) = 6$, $y$ increases without bound (in fact it becomes infinite after a finite time), so there is no limit.]
]

The tools of Lesson 5 work in context too. The equation gives the rate at once, and differentiating the equation gives the concavity.

#example("9.6", [Rates and concavity for cooling])[
  A roast at $190$°F cools so that $display((d T)/(d t)) = -0.05(T - 70)$, $T(0) = 190$, with $t$ in minutes.
  (a) How fast is it cooling when $T = 150$? (b) Find $display((d^2 T)/(d t^2))$ and explain what its sign means. (c) Use the tangent line at $t = 0$ to estimate $T(2)$. Is the estimate too high or too low?

  #sol[ (a) $display((d T)/(d t)) = -0.05(150 - 70) = -4$. The temperature is falling at $4$ degrees Fahrenheit per minute.
  \
  (b) Differentiate the equation with respect to $t$:
  $ (d^2 T)/(d t^2) = -0.05 (d T)/(d t) = -0.05 dot (-0.05)(T - 70) = 0.0025 (T - 70). $
  Since $T > 70$, $display((d^2 T)/(d t^2)) > 0$, so the graph is concave up: the cooling slows down as time goes on.
  \
  (c) At $t = 0$ the slope is $-0.05(120) = -6$, so $T(2) approx 190 - 6(2) = 178$°F. The graph is concave up, so the tangent line lies below it. The estimate is *too low* (an underestimate).]
]

#check("9.3")[
  + For $display((d y)/(d t)) = 0.4(50 - y)$, find the equilibrium solution and $display(lim_(t -> oo) y(t))$ when $y(0) = 10$ and when $y(0) = 80$.
  + For $display((d y)/(d t)) = 2(y - 3)$, find the equilibrium solution and describe the long-run behavior when $y(0) = 4$, $y(0) = 3$, and $y(0) = 1$.
  + For $display((d y)/(d t)) = (2 - y)(y + 1)$, find the equilibrium solutions and $display(lim_(t -> oo) y(t))$ when $y(0) = 0$, $y(0) = 5$, and $y(0) = -3$.
  + A pot of water at $200$°F cools so that $display((d T)/(d t)) = -0.1(T - 68)$, with $t$ in minutes. Find the rate at $t = 0$, use the tangent line at $t = 0$ to estimate $T(1)$, and decide whether the estimate is too high or too low.
]

== Putting it all together: an AP free-response problem

An AP free-response question on differential equations usually combines four skills: a slope field (Lessons 3 and 4), a tangent line approximation and the second derivative (Lesson 5), and a particular solution by separation of variables (Lessons 6 and 7). Here is a complete problem, worked the way a grader wants to see it.

#breakdef(title: "The problem")[
  #set enum(numbering: "(a)")
  Consider the differential equation $display((d y)/(d x)) = (1 - x) y^2$. Let $y = f(x)$ be the particular solution with $f(0) = 2$.
  + On axes, sketch a slope field for the equation at the nine points with $x = -1, 0, 1$ and $y = -1, 0, 1$.
  + Write an equation for the line tangent to the graph of $f$ at $x = 0$, and use it to approximate $f(0.1)$.
  + Find $display((d^2 y)/(d x^2))$ in terms of $x$ and $y$. Is the approximation in (b) an overestimate or an underestimate? Explain.
  + Find $y = f(x)$, and state its domain.
]

#grid(columns: (1fr, 29%), column-gutter: 16pt, align: horizon, [
#example("9.7", [Parts (a) and (b)])[
  #set par(justify: false)
  #sol[ (a) Compute $(1 - x) y^2$ at each point. Every point with $y = 0$ has slope $0$, and so does every point with $x = 1$. At $(0, plus.minus 1)$ the slope is $1$, and at $(-1, plus.minus 1)$ it is $2$. Draw a short segment with that slope at each dot (figure).
  \
  (b) At $(0, 2)$: $lr((d y)/(d x)|)_((0, 2)) = (1 - 0)(2)^2 = 4$. The tangent line is $y = 2 + 4x$, so $f(0.1) approx 2 + 4(0.1) = 2.4$.]
]
], fig("p09_frq9", width: 92%, caption: [Part (a): the slope field at the nine points.]))

#example("9.8", [Parts (c) and (d)])[
  #sol[ (c) Differentiate $(1 - x) y^2$ with the product rule. The derivative of $y^2$ is $2y display((d y)/(d x))$ (implicit differentiation):
  $ (d^2 y)/(d x^2) = -y^2 + (1 - x) dot 2y (d y)/(d x) = -y^2 + 2(1 - x)^2 y^3 = y^2 (2(1 - x)^2 y - 1), $
  after replacing $display((d y)/(d x))$ by $(1 - x) y^2$. On $[0, 0.1]$ this slope is positive, so $y >= 2$ and $2(1 - x)^2 y >= 2(0.9)^2 (2) = 3.24 > 1$. So $f''(x) > 0$: the graph of $f$ is concave up on $[0, 0.1]$, the tangent line lies below the curve there, and $2.4$ is an *underestimate*.
  \
  (d) Separate and integrate:
  $ integral 1/y^2 dif y = integral (1 - x) dif x quad => quad -1/y = x - x^2/2 + C. $
  Use $f(0) = 2$ at once: $display(-1/2) = 0 - 0 + C$, so $C = display(-1/2)$. Then
  $ -1/y = x - x^2/2 - 1/2 = -(x - 1)^2/2 quad => quad y = 2/(x - 1)^2. $
  *Domain.* The formula fails at $x = 1$. The solution must live on one open interval that contains the initial value $x = 0$, so the domain is $x < 1$.]
]

#grid(columns: (1fr, 31%), column-gutter: 16pt, align: horizon, [
#tipbox(title: "How the points are earned")[
  #set par(justify: false)
  - (a) Slopes at all nine points, with zero slopes drawn flat.
  - (b) The slope $4$ and the tangent line, then the estimate $2.4$.
  - (c) The product rule *and* the chain rule step $2y display((d y)/(d x))$; then a reason: "concave up on $[0, 0.1]$, so the tangent line is below the curve."
  - (d) Separate, antidifferentiate, include $+ C$, use $f(0) = 2$, solve for $y$, and state the domain. An answer with no constant of integration can earn only the separation and antiderivative points on (d).
]
The figure puts the four parts together. The blue solution curve follows the slope segments. The red tangent line at $(0, 2)$ lies below the curve, as part (c) said. As $x -> 1$ the curve rises without bound, so it never reaches the dashed line $x = 1$. That is why the domain stops at $x < 1$.
], fig("p09_frqsol", width: 100%, caption: [The solution $y = display(2/(x - 1)^2)$ (blue) and its tangent line at $(0, 2)$ (red).]))

#check("9.4")[
  Consider $display((d y)/(d x)) = x(4 - y)$, and let $y = f(x)$ be the particular solution with $f(0) = 1$.
  + Find the slope of the solution curve at $(0, 1)$ and at $(2, 1)$.
  + Find $display((d^2 y)/(d x^2))$ in terms of $x$ and $y$.
  + Does $f$ have a relative minimum, a relative maximum, or neither at $x = 0$? Justify your answer.
  + Find $y = f(x)$, state its domain, and find $display(lim_(x -> oo) f(x))$.
]

#warnbox[
  #set par(justify: false)
  - *The wrong sign.* In $display((d T)/(d t)) = -k(T - A)$ with $k > 0$, a hot object has $T - A > 0$, so its rate is negative. A model with a positive rate for a hot object would heat it forever.
  - *Forgetting the room.* The solution is $T = A + (T_0 - A) e^(-k t)$, not $T = T_0 e^(-k t)$. The second formula cools the coffee all the way down to $0$°F.
  - *A missing minus sign.* With $u = M - y$ we get $dif u = -dif y$, so $integral display(1/(M - y)) dif y = -ln abs(M - y) + C$.
  - *The wrong long-run value.* Solutions of $k(M - y)$ models approach $M$, not $0$.
  - *Concavity without substitution.* When you differentiate $display((d y)/(d x))$, the derivative of any $y$ brings a factor $display((d y)/(d x))$, which must then be replaced by the equation. Then use the sign of $display((d^2 y)/(d x^2))$ on the whole interval between the two $x$-values: concave up means an underestimate.
  - *A domain that is not one interval.* The domain of a particular solution is one open interval that contains the initial $x$, such as $x < 1$, not "all $x != 1$."
]

#tipbox(title: "BC note (not on the AB exam)")[
  *Euler's method* approximates a solution by taking many short tangent line steps. From the point $(x_0, y_0)$, step to $x_1 = x_0 + Delta x$ and $y_1 = y_0 + F(x_0, y_0) Delta x$, then repeat from the new point. It is the tangent line approximation of Lesson 5, used again and again.

  The *logistic equation* $display((d P)/(d t)) = k P (1 - P/L)$ models a population that grows almost exponentially while it is small and slows down as it nears the limit $L$, called the *carrying capacity*. Solutions with $P(0) > 0$ approach $L$, and $P$ grows fastest when $P = display(L/2)$.
]

#practice(9)[
  + A thermometer reading $20$°C is carried outdoors, where the temperature is $5$°C. Its reading changes at a rate proportional to the difference between the reading and the outdoor temperature. Write the differential equation with its initial condition, and say whether the constant is positive or negative.
  + Solve $display((d T)/(d t)) = -0.2(T - 25)$ with $T(0) = 85$.
  + Solve $display((d y)/(d t)) = 0.3(80 - y)$ with $y(0) = 0$, and find $display(lim_(t -> oo) y(t))$.
  + Write $display((d Q)/(d t)) = 9 - 0.3 Q$ as $k(M - Q)$, find the equilibrium solution, and solve with $Q(0) = 50$.
  + A metal bar at $300$°F is placed in a room at $60$°F. After $20$ minutes it is $180$°F. Without a calculator, find its temperature after $40$ minutes and the time when it is $90$°F.
  + #calc A bottle of water at $38$°F is taken out of a refrigerator into a room at $78$°F. After $12$ minutes it is $48$°F. Find $k$, and find when the water reaches $70$°F.
  + #calc A typing student's speed $S$ (in words per minute) after $t$ weeks satisfies $display((d S)/(d t)) = 0.5(80 - S)$ with $S(0) = 30$. Find $S(t)$ and $S(4)$. What does the number $80$ mean?
  + For $display((d y)/(d t)) = 0.2(50 - y)$ with $y(0) = 10$, use the tangent line at $t = 0$ to approximate $y(1)$. Is it an overestimate or an underestimate? Then #calc compare with the exact value.
  + For $display((d y)/(d t)) = y^2 (4 - y)$, find the equilibrium solutions and $display(lim_(t -> oo) y(t))$ for $y(0) = -2$, $y(0) = 1$, and $y(0) = 7$.
  + A roast cools so that $display((d T)/(d t)) = -0.08(T - 72)$, $T(0) = 200$, with $T$ in °F and $t$ in minutes. Find the rate of change when $T = 122$. Find $display((d^2 T)/(d t^2))$ in terms of $T$, and explain why the roast cools more slowly as time goes on.
  + Let $display((d y)/(d t)) = k(M - y)$ with $k > 0$. Show that $display((d^2 y)/(d t^2)) = -k^2 (M - y)$. Use it to explain why a solution with $y_0 < M$ is concave down, and one with $y_0 > M$ is concave up.
  + #calc A drug enters the blood at $4$ mg per hour, and the body removes $25%$ of the amount present per hour, so $display((d Q)/(d t)) = 4 - 0.25 Q$ with $Q(0) = 0$. Find $Q(t)$, the long-run amount, and the time when $Q$ reaches $90%$ of the long-run amount.
  + *AP style.* Consider $display((d y)/(d x)) = display((y + 4)/(2x + 1))$, and let $y = f(x)$ be the particular solution with $f(0) = -1$. \
    (a) Write the tangent line at $x = 0$ and approximate $f(0.1)$. \
    (b) Find $display((d^2 y)/(d x^2))$ in terms of $x$ and $y$, and decide whether the estimate in (a) is an overestimate or an underestimate. \
    (c) Find $y = f(x)$ and its domain.
  + *AP style.* #calc Tea at $95$°C is poured in a room at $20$°C. Its temperature satisfies $display((d T)/(d t)) = -0.04(T - 20)$, with $t$ in minutes. \
    (a) Find $display((d T)/(d t))$ at $t = 0$, with units. \
    (b) Use the tangent line at $t = 0$ to approximate $T(5)$, and explain whether it is too high or too low. \
    (c) Solve for $T(t)$, and find $T(5)$ and the time when the tea is $50$°C. \
    (d) Find $display(lim_(t -> oo) T(t))$ and explain it in context.
]
