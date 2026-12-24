#import "tpl.typ": *

#part([Mixed Review: AP-Style Questions], about: [Questions in the style of the AP Calculus AB exam, mixing all nine lessons. No calculator unless a question carries the calculator label. Choose the best answer for each multiple-choice question.])

#tipbox(title: "Writing Free-Response Answers")[
  - Give *units* with every answer in context. If $T$ is in degrees Fahrenheit and $t$ is in minutes, then $(d T)/(d t)$ is in degrees Fahrenheit per minute.
  - In a separation of variables, show the separated form, then integrate *both* sides. Write $+ C$ *right after* you integrate. A solution with no constant of integration can earn only the separation and antiderivative points on that part.
  - Use the initial condition to find $C$ *before* you solve for $y$. It also tells you which sign to keep when you remove an absolute value or a square root.
  - For a slope field, draw a short segment with the correct slope at *each* given point. Slope $0$ means a flat segment.
  - For $(d^2 y)/(d x^2)$, differentiate $(d y)/(d x)$ with the chain rule, then *replace* $(d y)/(d x)$ by the differential equation.
  - To say a tangent line approximation is an overestimate or an underestimate, give the reason: "$(d^2 y)/(d x^2) < 0$ on the whole interval between the two $x$-values, so the graph is *concave down* there and the tangent line lies *above* the curve."
  - The domain of a particular solution is one open interval that contains the initial $x$-value.
]

== Section I: Multiple Choice

#set enum(numbering: "1.", spacing: 2.0em)
#let mc(q, a, b, c, d, wide: false, stack: false) = block(breakable: false)[#q #v(2pt) #if stack { grid(columns: 1, row-gutter: 6pt, [(A) #a], [(B) #b], [(C) #c], [(D) #d]) } else if wide { choices2(a, b, c, d) } else { choices(a, b, c, d) }]

+ #mc([The rate of change of a quantity $Q$ with respect to time $t$ is inversely proportional to the square root of $Q$. Which differential equation models this, where $k$ is a constant?], [$(d Q)/(d t) = k sqrt(Q)$], [$(d Q)/(d t) = k/sqrt(Q)$], [$(d Q)/(d t) = k/Q$], [$(d Q)/(d t) = k/Q^2$])
+ #mc([Which of the following functions is a solution of the differential equation $(d y)/(d x) = (2 y)/x$ for $x > 0$?], [$y = 2x$], [$y = x^2 + 1$], [$y = 5x^2$], [$y = e^(2x)$])
+ #mc([For which values of the constant $c$ is the constant function $y = c$ a solution of the differential equation $(d y)/(d x) = x (y^2 - 9)$?], [$-3$ and $3$], [$3$ only], [$0$ only], [$-3$, $0$, and $3$])
+ #mc([#grid(columns: (1fr, 36%), column-gutter: 14pt, align: (top, horizon),
    [The slope field for a differential equation is shown at the right, at the points with integer coordinates from $-2$ to $2$. Which of the following differential equations could the slope field represent?],
    fig("p10_mc4", width: 100%, caption: [Slope field for Question 4.]))],
  [$(d y)/(d x) = x - y$], [$(d y)/(d x) = x + y$], [$(d y)/(d x) = x y$], [$(d y)/(d x) = y - x$])
+ #mc([#grid(columns: (1fr, 42%), column-gutter: 14pt, align: (top, horizon),
    [The slope field for a differential equation is shown at the right. Let $y = f(x)$ be the solution of the differential equation whose graph passes through the point $(0, 1)$. What is $lim_(x -> oo) f(x)$?],
    fig("p10_mc5", width: 100%, caption: [Slope field for Question 5.]))],
  [$0$], [$1$], [$2$], [The limit is $oo$.])
+ #mc([Let $y = f(x)$ be the particular solution of the differential equation $(d y)/(d x) = x^2 - 2y$ with $f(1) = 3$. What is the approximation of $f(1.2)$ found with the line tangent to the graph of $f$ at $x = 1$?], [$4$], [$2$], [$-3$], [$2.6$])
+ #mc([Which of the following is the general solution of the differential equation $(d y)/(d x) = 3x^2 y$, where $C$ is any constant?], [$y = e^(x^3) + C$], [$y = C e^(6x)$], [$y = x^3 + C$], [$y = C e^(x^3)$])
+ #mc([A population $P$ grows at a rate proportional to its size, and it doubles every $10$ years. At the moment when $P = 5000$ people, how fast is the population growing, in people per year?], [$500 ln 2$], [$500$], [$display((ln 2)/10)$], [$5000 ln 2$])
+ #mc([If $(d y)/(d x) = x + y^2$, what is the value of $(d^2 y)/(d x^2)$ at the point $(1, 2)$?], [$5$], [$25$], [$21$], [$20$])
+ #mc([What is the solution of the differential equation $(d y)/(d x) = y cos x$ with the initial condition $y(0) = 4$?], [$y = 4 e^(sin x)$], [$y = e^(sin x) + 3$], [$y = e^(sin x + 4)$], [$y = 4 e^(-sin x)$])
+ #mc([Let $y = f(x)$ be the particular solution of the differential equation $(d y)/(d x) = 2 x y^2$ with $f(0) = display(1/4)$. What is the domain of $f$?], [all real numbers], [$-2 < x < 2$], [$x < 2$], [all $x$ except $plus.minus 2$])
+ #mc([Let $y = f(x)$ be the particular solution of the differential equation $(d y)/(d x) = y - 2x$ with $f(1) = 2$. Which of the following is true about $f$ at $x = 1$?], [$f$ has no critical point at $x = 1$.], [$f$ has a relative minimum at $x = 1$.], [The graph of $f$ has a point of inflection at $x = 1$.], [$f$ has a relative maximum at $x = 1$.], stack: true)
+ #mc([What is the solution of the differential equation $(d y)/(d x) = x (y - 2)$ with the initial condition $y(0) = 1$?], [$y = 2 + e^(inline(x^2/2))$], [$y = 2 - e^(inline(x^2/2))$], [$y = 2 - e^(x^2)$], [$y = e^(inline(x^2/2))$])
+ #mc([#calc #h(3pt) Let $y = f(x)$ be the particular solution of the differential equation $(d y)/(d x) = e^(-x^2)$ with $f(0) = 3$. What is the value of $f(2)$?], [$0.882$], [$3.018$], [$3.882$], [$5.000$])
+ #mc([#calc #h(3pt) A radioactive substance decays at a rate proportional to the amount present. Its half-life is $5$ years. A sample has $80$ grams now. To the nearest hundredth of a gram, how much of the sample remains after $12$ years?], [$15.16$ grams], [$7.26$ grams], [$59.93$ grams], [$422.24$ grams])
+ #mc([#calc #h(3pt) A colony of bacteria grows at a rate proportional to its size. There are $500$ bacteria at time $t = 0$ and $800$ bacteria at $t = 3$ hours. At what time will there be $2000$ bacteria?], [$7.50$ hours], [$8.85$ hours], [$15.00$ hours], [$48.52$ hours])
+ #mc([#calc #h(3pt) A pie at $350$ degrees Fahrenheit is placed in a room that stays at $70$ degrees Fahrenheit. Its temperature $T$, in degrees Fahrenheit, satisfies $(d T)/(d t) = -k (T - 70)$, where $t$ is in minutes and $k$ is a positive constant. After $10$ minutes the pie is at $250$ degrees. What is its temperature after $30$ minutes, in degrees Fahrenheit?], [$127.55$], [$172.04$], [$50.00$], [$144.39$])

#v(10pt)
#set enum(spacing: 1.3em)
== Section II: Free Response

#set enum(numbering: "(a)", spacing: 0.85em, start: 1)
#let frq(n, body) = block(width: 100%, above: 12pt, below: 8pt, breakable: true)[#block(sticky: true, below: 8pt, text(weight: "bold", fill: accent, size: 11.5pt)[Question #n]) #body]

#frq(1)[
  #grid(columns: (1fr, 30%), column-gutter: 16pt, align: (top, horizon),
  [Consider the differential equation
  $ (d y)/(d x) = 2(x - 1) sqrt(y), quad y >= 0. $
  + On the axes provided, sketch a slope field for the given differential equation at the twelve points indicated.
  + Find $(d^2 y)/(d x^2)$ in terms of $x$ and $y$ for $y > 0$. Explain why every solution curve is concave up wherever $y > 0$.],
  fig("p10_frq1grid", width: 100%, caption: [Dot grid for part (a).]))
  #set enum(start: 3)
  + Let $y = f(x)$ be the particular solution of the differential equation with the initial condition $f(2) = 1$. Write an equation for the line tangent to the graph of $f$ at $x = 2$, and use it to approximate $f(2.2)$. Is this approximation an overestimate or an underestimate of $f(2.2)$? Give a reason for your answer.
  + Find $y = f(x)$, the particular solution of the differential equation with $f(2) = 1$.
]

#frq(2)[
  #block(breakable: false)[A cup of tea is placed in a room where the temperature stays at $70$ degrees Fahrenheit. The temperature of the tea at time $t$ minutes is $T(t)$ degrees Fahrenheit, and it satisfies the differential equation $(d T)/(d t) = -k (T - 70)$, where $k$ is a positive constant. Selected values of $T(t)$ are given in the table.
  #vtable(([$t$ (minutes)], [$0$], [$5$], [$10$], [$15$]), ([$T(t)$ (degrees F)], [$198$], [$166$], [$142$], [$124$]))]
  + Use the data in the table to estimate $T'(5)$. Show the computation that leads to your answer, and give units. Then use your estimate and the differential equation to estimate the value of $k$.
  + Show that $T(t) = 70 + 128 e^(-k t)$ satisfies the differential equation and the condition $T(0) = 198$. Then use $T(5) = 166$ to find the exact value of $k$.
  + Find $(d^2 T)/(d t^2)$ in terms of $T$ and $k$. Is the graph of $T$ concave up or concave down for $T > 70$? What does this tell you about how fast the tea cools as time goes on?
  + Find $lim_(t -> oo) T(t)$, and explain its meaning in the context of the problem. #calc #h(3pt) Using the exact value of $k$ from part (b), find the time at which the temperature of the tea is $100$ degrees Fahrenheit.
]

#frq(3)[
  Consider the differential equation $(d y)/(d x) = 2 x e^y$. Let $y = f(x)$ be the particular solution of the differential equation with the initial condition $f(0) = 0$.
  + Find $(d^2 y)/(d x^2)$ in terms of $x$ and $y$. Does $f$ have a relative minimum, a relative maximum, or neither at $x = 0$? Justify your answer.
  + Use separation of variables to find $y = f(x)$, the particular solution with $f(0) = 0$.
  + Find the domain of the particular solution $f$ found in part (b). Explain your reasoning.
]

#frq(4)[
  The number of bacteria in a culture at time $t$ hours is $P(t)$. The population grows at a rate proportional to its size, so $(d P)/(d t) = k P$ for a positive constant $k$. There are $2000$ bacteria at time $t = 0$ and $5000$ bacteria at time $t = 4$.
  + Find an expression for $P(t)$. Give the exact value of $k$.
  + #calc #h(3pt) How long does it take the population to double? How many bacteria are in the culture at time $t = 10$?
  + #calc #h(3pt) At what rate is the population growing at the moment when $P = 10000$? Give units. At what time $t$ does this happen?
  + Find $(d^2 P)/(d t^2)$ in terms of $P$ and $k$. Explain why the graph of $P$ is concave up for all $t$.
]
