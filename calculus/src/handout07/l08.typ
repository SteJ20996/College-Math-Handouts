#import "tpl.typ": *

#lesson(8, [Exponential Models with Differential Equations], [Goal: solve $display((d y)/(d t) = k y)$, find $k$ from data, and use doubling time and half-life to answer questions about growth and decay.], newpage: false)

== Rate proportional to the amount

In Lesson 1 you turned the sentence "the rate of change of $y$ is proportional to $y$" into the equation
$ (d y)/(d t) = k y, $
where $k$ is the constant of proportionality. This is the most important differential equation in this handout. Populations, bacteria, money in a bank, radioactive material, and medicine in the blood all follow it, at least for a while. The more there is, the faster it changes. We solve it once, in full, by separation of variables.

#example("8.1", [Solving $display((d y)/(d t) = k y)$])[
  Find the solution of $display((d y)/(d t) = k y)$ with $y(0) = y_0$. Here $k$ and $y_0$ are constants.

  #sol[ *Separate and integrate* (for $y != 0$):
  $ integral 1/y dif y = integral k dif t quad => quad ln abs(y) = k t + C. $
  *Remove the logarithm.* Raise $e$ to each side:
  $ abs(y) = e^(k t + C) = e^C e^(k t). $
  *Remove the absolute value.* $abs(y) = e^C e^(k t)$ means $y = e^C e^(k t)$ or $y = -e^C e^(k t)$. Write $A = plus.minus e^C$, so $y = A e^(k t)$. The constant solution $y = 0$ (lost when we divided by $y$) is the case $A = 0$.
  \
  *Use the initial condition.* At $t = 0$: $y_0 = A e^0 = A$. So $A$ is the starting amount $y_0$, and
  $ y = y_0 e^(k t). $]
]

#grid(columns: (1fr, 40%), column-gutter: 14pt, align: horizon, [
#keybox(title: "The exponential model")[
  #set par(justify: false)
  The solution of $display((d y)/(d t) = k y)$ with $y(0) = y_0$ is
  $ y = y_0 e^(k t). $
  - $k > 0$: *exponential growth*. The amount grows faster and faster.
  - $k < 0$: *exponential decay*. The amount shrinks toward $0$ but never reaches it.
  - $y_0$ is the amount at time $t = 0$.
]
], fig("p08_growdecay", width: 100%, caption: [Growth $y = 2 e^(0.5 t)$ and decay $y = 6 e^(-0.5 t)$.]))

Divide the equation by $y$: $display(1/y (d y)/(d t)) = k$. The left side is the rate of change *compared to the size*, called the *relative growth rate*. So $k = 0.03$ means "at each moment, $y$ grows at $3$% of its current size per unit of time". You can also read rates straight from the equation, with no solving: if $display((d P)/(d t) = 0.03 P)$, then when $P = 600$ the rate is $0.03 dot 600 = 18$.

#example("8.2", [A population])[
  A town's population $P$ satisfies $display((d P)/(d t) = 0.03 P)$, where $t$ is in years, and $P(0) = 500$.
  (a) Write $P(t)$. #h(1em) (b) #calc Find $P(10)$. #h(1em) (c) How fast is the population growing when $P = 600$?

  #sol[ (a) Here $k = 0.03$ and $y_0 = 500$, so $P(t) = 500 e^(0.03 t)$.
  \
  (b) $P(10) = 500 e^(0.3) approx 674.93$, so about $675$ people.
  \
  (c) Use the equation directly: $display((d P)/(d t)) = 0.03 dot 600 = 18$. The population is growing at $18$ #box[people per year]. No formula for $P(t)$ is needed.]
]

#check("8.1")[
  + Solve $display((d y)/(d t) = 0.4 y)$, $y(0) = 3$.
  + Solve $display((d A)/(d t) = -0.1 A)$, $A(0) = 50$. Is this growth or decay?
  + A population satisfies $display((d P)/(d t) = 0.05 P)$, with $t$ in years. How fast is it growing when $P = 400$? What is its relative growth rate?
  + Solve $display((d y)/(d t) = 2 y)$, $y(1) = 5$. #h(1em) (Hint: start from $y = A e^(2 t)$ and find $A$.)
]

== Finding $k$ from two values

Often $k$ is not given. Instead you know the amount at two times. Suppose $y(0) = y_0$ and $y(T) = y_1$. Put $t = T$ into $y = y_0 e^(k t)$:
$ y_1 = y_0 e^(k T) quad => quad e^(k T) = y_1/y_0 quad => quad k = 1/T ln(y_1/y_0). $
So $k$ is the logarithm of the growth factor, divided by the time it took.

#example("8.3", [Bacteria])[
  A culture has $200$ bacteria at $t = 0$ and $600$ bacteria after $3$ hours. The rate of growth is proportional to the number $N$ of bacteria.
  (a) Find $k$ and $N(t)$. #h(1em) (b) When will there be $5400$ bacteria? #h(1em) (c) #calc How many are there after $5$ hours?

  #sol[ (a) $N = 200 e^(k t)$. At $t = 3$: $600 = 200 e^(3 k)$, so $e^(3 k) = 3$ and $k = display((ln 3)/3)$ per hour. Then
  $ N(t) = 200 e^(k t) = 200 (e^(3 k))^(t/3) = 200 dot 3^(t/3), $
  because $e^(k t) = e^(3 k dot t/3) = (e^(3 k))^(t/3)$ and $e^(3 k) = 3$. The number triples every $3$ hours.
  \
  (b) $200 dot 3^(t/3) = 5400$ gives $3^(t/3) = 27 = 3^3$. So $display(t/3) = 3$ and $t = 9$ hours.
  \
  (c) $N(5) = 200 dot 3^(5/3) approx 1248.05$, so about $1248$ bacteria.]
]

If neither value is at $t = 0$, write both equations and divide. For example, if $y(2) = 100$ and $y(5) = 800$, then
$ (y_0 e^(5 k))/(y_0 e^(2 k)) = 800/100 quad => quad e^(3 k) = 8 quad => quad k = (ln 8)/3 = ln 2, $
and then $y_0 = 100 e^(-2 k) = 100 dot display(1/4) = 25$.

#check("8.2")[
  For each problem, $y$ satisfies $display((d y)/(d t) = k y)$.
  + $y(0) = 40$ and $y(2) = 360$. Find $k$ (exactly) and write $y(t)$.
  + A population is $1000$ at $t = 0$ and $1500$ at $t = 4$ years. Find $k$ exactly. #calc Then find $k$ to four decimal places and the population at $t = 10$.
  + An amount decays from $80$ grams to $20$ grams in $6$ hours. Find $k$, and find when only $5$ grams are left.
  + $y(1) = 6$ and $y(3) = 54$. Find $k$ and $y_0 = y(0)$.
]

== Doubling time and half-life

In exponential growth the amount doubles in equal steps of time. In exponential decay it halves in equal steps. The step does not depend on the starting amount.

#grid(columns: (1fr, 40%), column-gutter: 14pt, align: horizon, [
#keybox(title: "Doubling time and half-life")[
  #set par(justify: false)
  *Doubling time* ($k > 0$): solve $y_0 e^(k T) = 2 y_0$. Then $e^(k T) = 2$ and
  $ T = (ln 2)/k. $
  *Half-life* ($k < 0$): solve $y_0 e^(k T) = display(1/2) y_0$. Then $k T = ln display(1/2) = -ln 2$ and
  $ T = (ln 2)/abs(k). $
  After $n$ half-lives, $(display(1/2))^n$ of the amount is left.
]
], fig("p08_halflife", width: 100%, caption: [Half-life $3$: the amount halves every $3$ time units.]))

#example("8.4", [Carbon-14])[
  Carbon-14 decays at a rate proportional to the amount present. Its half-life is $5730$ years.
  (a) Find $k$. #h(1em) (b) #calc How much of a $10$ gram sample is left after $2000$ years? #h(1em) (c) #calc A bone has $30$% of the carbon-14 it had when the animal died. How old is it?

  #sol[ (a) The half-life is $display((ln 2)/abs(k)) = 5730$, and $k < 0$, so $k = -display((ln 2)/5730) approx -0.000121$ per year.
  \
  (b) $y = 10 e^(k t)$ with $t = 2000$: $2000 k = -display((2000 ln 2)/5730) approx -0.2419$, so $y approx 10 e^(-0.2419) approx 7.85$ grams.
  \
  (c) We need $e^(k t) = 0.3$. Take $ln$: $k t = ln 0.3$, so
  $ t = (ln 0.3)/k = (5730 ln(10/3))/(ln 2) approx 9953 "years". $
  ($ln 0.3 = -ln display(10/3)$, and the two minus signs cancel.)]
]

#check("8.3")[
  + A population has $k = 0.07$ per year. Find its doubling time exactly. #calc Then give it to two decimal places.
  + Iodine-131 has a half-life of $8$ days. Find $k$. How much of a $40$ mg sample is left after $24$ days? (No calculator.)
  + A substance satisfies $display((d A)/(d t) = -0.02 A)$, $t$ in years. Find its half-life exactly.
  + A sample has a half-life of $1600$ years. When is $25$% of it left? #calc When is $60$% of it left?
]

== Money and medicine

Two more contexts follow the same model.

*Continuous compounding.* Money in an account that earns interest at an annual rate $r$, *compounded continuously*, grows at a rate proportional to the balance: $display((d A)/(d t) = r A)$. So $A = P e^(r t)$, where $P$ is the starting deposit.

*Medicine in the blood.* The body often removes a drug at a rate proportional to the amount $A$ in the blood: $display((d A)/(d t) = -k A)$ with $k > 0$, a decay model.

#example("8.5", [Continuous compounding])[
  You deposit $5000$ dollars at $4$% per year, compounded continuously.
  (a) Write $A(t)$. #h(1em) (b) #calc How long until the money doubles? #h(1em) (c) How fast is the balance growing when it is $6000$ dollars?

  #sol[ (a) $r = 0.04$, so $A(t) = 5000 e^(0.04 t)$ dollars, $t$ in years.
  \
  (b) Doubling time $= display((ln 2)/0.04) = 25 ln 2 approx 17.33$ years.
  \
  (c) $display((d A)/(d t)) = 0.04 dot 6000 = 240$ #box[dollars per year].]
]

#example("8.6", [A drug in the bloodstream])[
  A patient receives $300$ mg of a drug. The amount $A$ in the blood decreases at a rate proportional to $A$. After $4$ hours, $75$ mg remain.
  (a) Find $k$ and the half-life. #h(1em) (b) At what rate is the amount changing at $t = 4$? #h(1em) (c) #calc When will $10$ mg remain?

  #sol[ (a) $A = 300 e^(k t)$. At $t = 4$: $75 = 300 e^(4 k)$, so $e^(4 k) = display(1/4)$ and $k = display((ln(1/4))/4) = -display((ln 4)/4) = -display((ln 2)/2)$ per hour. Half-life $= display((ln 2)/abs(k)) = 2$ hours. (Check: $300 -> 150 -> 75$ in two half-lives, $4$ hours.)
  \
  (b) $display((d A)/(d t)) = k A = -display((ln 2)/2) dot 75 = -display((75 ln 2)/2) approx -26.0$ mg per hour. The amount is decreasing at about $26$ #box[mg per hour].
  \
  (c) $300 e^(k t) = 10$ gives $e^(k t) = display(1/30)$, so $t = display((ln(1/30))/k = (2 ln 30)/(ln 2)) approx 9.81$ hours.]
]

#check("8.4")[
  + You deposit $2000$ dollars at $5$% per year, compounded continuously. Find the doubling time exactly. #calc Then find the balance after $10$ years.
  + A drug has a half-life of $6$ hours. A patient receives $200$ mg. How much is left after $18$ hours? #calc At what rate is the amount changing at $t = 18$?
  + A town of $8000$ people has a relative growth rate of $2$% per year. How fast is it growing now? #calc When will it reach $12000$ people?
]

#warnbox[
  - *Forgetting the starting amount.* The solution is $y = y_0 e^(k t)$, not $y = e^(k t)$. The number in front is $y(0)$.
  - *Writing $y = e^(k t) + C$.* From $ln abs(y) = k t + C$ you get $abs(y) = e^C e^(k t)$. The constant multiplies; it is not added.
  - *A negative half-life.* For decay $k < 0$, so $display((ln 2)/k)$ is negative. Use $display((ln 2)/abs(k))$.
  - *Solving when the equation is enough.* "How fast is $y$ changing when $y = 300$?" needs only $display((d y)/(d t)) = k dot 300$.
  - *Missing units.* $k$ is "per year" or "per hour". A time answer needs years or hours; a rate answer needs, for example, people per year.
]

#practice(8)[
  + Solve $display((d y)/(d t) = -3 y)$, $y(0) = 7$.
  + The rate of change of $N$ is proportional to $N$, with $k = 0.2$ per day, and $N(0) = 50$. Write the differential equation and its solution. Find $N(5)$ exactly.
  + A population is $P(t) = 1200 e^(0.025 t)$ people, $t$ in years. (a) What are $k$ and $P(0)$? (b) How fast is it growing when $P = 2000$? (c) What is its relative growth rate?
  + A colony of $500$ bacteria triples every $4$ hours. Find $k$ exactly and the number of bacteria after $12$ hours. (No calculator.)
  + $y$ satisfies $display((d y)/(d t) = k y)$, $y(0) = 10$, and $y(5) = 2.5$. Find $k$ and the half-life.
  + A substance has a half-life of $12$ years. A sample has $64$ grams. (a) How much is left after $36$ years? (b) #calc How much is left after $10$ years?
  + A population doubles every $6$ years. Find $k$. How long does it take to become $8$ times as large?
  + #calc At what continuous annual rate $r$ does money double in $10$ years? Give $r$ as a percent.
  + #calc A radioactive substance loses $20$% of its mass in $10$ days. Find $k$ and the half-life.
  + Show that the table fits a model $y = y_0 e^(k t)$ (look at the ratios of neighboring values). Find $k$ exactly and predict $y(5)$.
    #vtable(([$t$], [$0$], [$1$], [$2$], [$3$]), ([$y$], [$5$], [$10$], [$20$], [$40$]))
  + #calc A bone has $40$% of its original carbon-14. The half-life of carbon-14 is $5730$ years. How old is the bone?
  + A student says the half-life of $y = 100 e^(-0.5 t)$ is $display((ln 2)/(-0.5)) approx -1.39$. Explain the mistake and give the correct half-life exactly.
  + #block(breakable: false)[*AP style.* The rate of change of $y$ with respect to $t$ is proportional to $y$. If $y = 4$ when $t = 0$ and $y = 12$ when $t = 2$, what is $y$ when $t = 4$?
    #choices([$20$], [$24$], [$36$], [$48$])]
  + *AP style.* The amount $A(t)$ of a medicine in a patient's blood, in mg, satisfies $display((d A)/(d t) = -k A)$ for a constant $k > 0$, with $t$ in hours. At $t = 0$, $A = 120$; at $t = 3$, $A = 60$. \
    (a) Find $k$ and write $A(t)$. \
    (b) When will $15$ mg remain? \
    (c) Find the rate of change of $A$ at $t = 3$, with units, and say what it means.
]
