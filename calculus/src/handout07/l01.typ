#import "tpl.typ": *

#lesson(1, [Modeling Situations with Differential Equations], [Goal: turn a sentence about a rate of change into a differential equation, and read facts about the quantity straight from the equation.])

== What is a differential equation?

In Handouts 2 to 6 you were given a function and asked for its derivative, or given a derivative and asked for the function. In real problems we often know something different: a rule that says how fast a quantity changes, and the rule uses the quantity itself. For example, a population of bacteria grows faster when there are more bacteria. If $P$ is the population after $t$ hours, a rule such as
$ (d P)/(d t) = 0.05 P $
says: "the population grows at a rate equal to $5%$ of its current size, per hour." This is an equation, and it contains a derivative. We do not know $P$ yet. We only know how $P$ changes.

#defbox(title: "Differential equation")[
  A *differential equation* is an equation that contains a derivative of an unknown function. The unknown is a *function*, such as $y = y(x)$ or $P = P(t)$, not a number. To *solve* a differential equation means to find the function (or all such functions).
  - It is *first order* if the highest derivative in it is the first derivative, as in $(d y)/(d x) = 2y$.
  - It is *second order* if the highest derivative is the second derivative, as in $y'' + 9y = 0$.
]

Read $(d P)/(d t)$ as a rate, just as in Handout 4: it is the rate of change of $P$ with respect to $t$. Its units are the units of $P$ per unit of $t$. If $P$ counts bacteria and $t$ is in hours, then $(d P)/(d t)$ is in #box[bacteria per hour]. The variable in the bottom, here $t$, is called the *independent variable*. When the story is about time, we use $t$; otherwise we usually use $x$.

#example("1.1", [Is it a differential equation?])[
  For each equation, say whether it is a differential equation. If it is, name the unknown function, the independent variable, and the order.
  #grid(columns: (1fr, 1fr, 1fr), column-gutter: 12pt, align: horizon,
    [(a) $(d y)/(d x) = 3x^2 y$], [(b) $(d^2 s)/(d t^2) = -32$], [(c) $y = x^2 + 5x$],
  )
  #sol[ (a) Yes. The unknown function is $y$, the independent variable is $x$, and it is first order.
  \
  (b) Yes. The unknown function is $s$ (a position), the independent variable is $t$, and it is second order, because the highest derivative is the second derivative of $s$.
  \
  (c) No. There is no derivative in it. It simply gives $y$ as a function of $x$.]
]

#check("1.1")[
  + Is $x^2 + y^2 = 16$ a differential equation? Why or why not?
  + For $(d Q)/(d t) = -0.4 Q$, name the unknown function, the independent variable, and the order.
  + Give the order of $y'' - 3y' + 2y = 0$ and of $(d y)/(d x) = x - y$.
  + $V$ is the volume of water in a tank in gallons and $t$ is time in minutes. What are the units of $(d V)/(d t)$?
]

== From words to an equation: "proportional to"

Most stories describe a rate with the word *proportional*.

#defbox(title: "Proportional and constant of proportionality")[
  "$y$ is *proportional* to $x$" means $y = k x$ for some constant $k$. The number $k$ is called the *constant of proportionality*. In the same way:
  #align(center, table(
    columns: (auto, auto),
    align: (left + horizon, left + horizon),
    inset: (x: 9pt, y: 5pt),
    stroke: 0.5pt + rgb("#9aa7b4"),
    fill: (x, y) => if y == 0 { accent-light } else { none },
    [*Words*], [*Equation*],
    [$y$ is proportional to $x$], [$y = k x$],
    [$y$ is proportional to the square of $x$], [$y = k x^2$],
    [$y$ is proportional to the square root of $x$], [$y = k sqrt(x)$],
    [$y$ is inversely proportional to $x$], [$y = display(k/x)$],
    [$y$ is proportional to the product of $a$ and $b$], [$y = k a b$],
  ))
]

To write a differential equation, replace "$y$" in the table by "the rate of change of the quantity". The phrase "the rate of change of $P$ with respect to $t$" is $(d P)/(d t)$.

#example("1.2", [Translating sentences])[
  #set enum(numbering: "(a)")
  Write a differential equation for each sentence. Use $k$ for the constant of proportionality.
  + The rate of change of a population $P$ with respect to time $t$ is proportional to $P$.
  + The rate of change of $y$ with respect to $x$ is proportional to the square of $y$.
  + The rate of change of the height $h$ of water in a tank with respect to time $t$ is proportional to the square root of $h$.
  + The rate of change of $y$ with respect to $x$ is inversely proportional to $x$.
  #sol[ (a) $(d P)/(d t) = k P$. #h(1.2em) (b) $(d y)/(d x) = k y^2$. #h(1.2em) (c) $(d h)/(d t) = k sqrt(h)$. #h(1.2em) (d) $(d y)/(d x) = k/x$.
  \
  Equation (a) is the most important one in this handout. It describes growth and decay, and Lesson 8 is about it.]
]

Two more patterns appear often. In each one, the rate depends on *how far* the quantity is from some number.

#example("1.3", [A difference and a product])[
  (a) A cup of coffee sits in a room kept at $70$ degrees Fahrenheit. The temperature $T$ of the coffee changes at a rate proportional to the difference between $T$ and the room temperature. Write a differential equation.

  (b) A school has $1000$ students. Let $y$ be the number of students, in hundreds, who have heard a rumor after $t$ days. The rumor spreads at a rate proportional to the product of $y$ and the number (in hundreds) who have not heard it. Write a differential equation.

  #sol[ (a) The difference between $T$ and $70$ is $T - 70$, so
  $ (d T)/(d t) = k (T - 70). $
  Keep the parentheses: $k (T - 70)$ is not the same as $k T - 70$. This is *Newton's Law of Cooling*; we solve it in Lesson 9.
  \
  (b) $1000$ students is $10$ hundred students, so $10 - y$ (hundreds) have not heard the rumor. The product of $y$ and $10 - y$ gives
  $ (d y)/(d t) = k y (10 - y). $
  We will only write and read this equation. Solving it is not part of the AB course.]
]

#check("1.2")[
  Write a differential equation for each sentence. Use $k$ for the constant of proportionality.
  + The rate of change of the amount $A$ with respect to time $t$ is proportional to $A$.
  + The rate of change of $y$ with respect to $x$ is proportional to the cube of $x$.
  + The rate of change of $Q$ with respect to $t$ is inversely proportional to $Q$.
  + The rate of change of the temperature $T$ of a pie is proportional to the difference between $T$ and the oven temperature, $350$ degrees.
  + In a town of $8000$ people, the number $N$ of people who have the flu grows at a rate proportional to the product of $N$ and the number of people who do not have the flu.
]

== The sign of $k$, units, and rates in and out

The sentence "is proportional to" does not say whether $k$ is positive or negative. The story does. Look at whether the quantity grows or shrinks, and at the sign of the other factor.

#keybox(title: "The sign of the constant")[
  - If the quantity is positive and *increases*, then its rate is positive. In $(d P)/(d t) = k P$ with $P > 0$, this means $k > 0$.
  - If the quantity is positive and *decreases*, then its rate is negative, so $k < 0$.
  - Many books write a decreasing model with a minus sign and a positive constant, such as $(d A)/(d t) = -k A$ with $k > 0$. Both forms say the same thing.
]

The units of $k$ are whatever makes both sides of the equation have the same units.

#example("1.4", [Finding the sign and the units of $k$])[
  (a) A radioactive substance decays at a rate proportional to the amount $A$ present, in grams, with $t$ in years. Write the equation, give the sign of $k$, and give the units of $k$.

  (b) For the coffee in Example 1.3, the coffee starts at $180$ degrees. What is the sign of $k$?

  (c) A cold drink at $40$ degrees is placed in the same $70$-degree room. Its temperature also satisfies $(d T)/(d t) = k (T - 70)$. What is the sign of $k$?

  #sol[ (a) $(d A)/(d t) = k A$. The amount decreases and $A > 0$, so $(d A)/(d t) < 0$ and $k < 0$. The left side is in #box[grams per year], and the right side is $k$ times grams. So $k$ is in #box[per year].
  \
  (b) The coffee cools, so $(d T)/(d t) < 0$. Also $T - 70 > 0$. A negative number equals $k$ times a positive number, so $k < 0$.
  \
  (c) The drink warms up, so $(d T)/(d t) > 0$. But now $T - 70 < 0$. A positive number equals $k$ times a negative number, so again $k < 0$. The same equation, with the same negative $k$, describes cooling and warming.]
]

Sometimes a quantity has something flowing *in* and something flowing *out*. Then
$ "rate of change" = ("rate in") - ("rate out"). $

#example("1.5", [A rate in and a rate out])[
  A pollutant enters a pond at a constant rate of $5$ kilograms per day. Natural processes remove the pollutant at a rate proportional to the amount $A$ (in kilograms) in the pond, with constant of proportionality $0.2$ per day. Write a differential equation for $A$, with $t$ in days.

  #sol[ The rate in is $5$ #box[kilograms per day]. The rate out is $0.2 A$, also in #box[kilograms per day], because $0.2$ is in #box[per day] and $A$ is in kilograms. So
  $ (d A)/(d t) = 5 - 0.2 A. $]
]

#check("1.3")[
  + A population of fish grows at a rate proportional to its size $F$. Write a differential equation and give the sign of $k$.
  + The amount $M$ of a medicine in the blood, in milligrams, decreases at a rate proportional to $M$, with $t$ in hours. Write the equation, give the sign of $k$, and give the units of $k$.
  + A baked potato at $400$ degrees Fahrenheit is put on a plate in a kitchen at $75$ degrees. Its temperature changes at a rate proportional to the difference between $T$ and the kitchen temperature. Write the equation and explain the sign of $k$.
  + Water flows into a tank at $3$ gallons per minute and leaks out at a rate of $0.1 V$ gallons per minute, where $V$ is the volume in gallons. Write a differential equation for $V$ and give its units.
]

== Reading the equation without solving it

A differential equation already tells you a lot before you solve it. Its right side *is* the rate.

#keybox(title: "What you can read from the equation")[
  + *The rate at a given value.* Put the value into the right side.
  + *Increasing or decreasing.* If the right side is positive, the quantity is increasing at that moment. If it is negative, the quantity is decreasing.
  + *Where the rate is $0$.* Set the right side equal to $0$ and solve. At such a value the quantity does not change at that moment. (In Lesson 2 these values give the *constant solutions*.)
]

#example("1.6", [Reading the pond equation])[
  #grid(columns: (1fr, 37%), column-gutter: 14pt, align: horizon, [
    #set par(justify: false)
    #set enum(numbering: "(a)")
    Use $(d A)/(d t) = 5 - 0.2 A$ from Example 1.5.
    + Find the rate when $A = 10$ and when $A = 40$. Is $A$ increasing or decreasing?
    + For what amount is the rate $0$?
  ], fig("p01_pond", width: 100%, caption: [The rate plotted against $A$.]))
  #sol[ (a) $A = 10$: $5 - 0.2(10) = 3$ #box[kilograms per day]. The rate is positive, so $A$ is increasing. $A = 40$: $5 - 0.2(40) = -3$ #box[kilograms per day]. The rate is negative, so $A$ is decreasing.
  \
  (b) $5 - 0.2 A = 0$ gives $A = 25$ kilograms. With $25$ kilograms in the pond, the pollutant comes in exactly as fast as it goes out. The graph shows the same facts: the rate is positive for $A < 25$ and negative for $A > 25$.]
]

The next example uses a tool from Handout 5. The rate is itself a function of the quantity, so we can ask when the rate is largest.

#example("1.7", [The rumor equation, and back to words])[
  #grid(columns: (1fr, 37%), column-gutter: 14pt, align: horizon, [
    #set par(justify: false)
    #set enum(numbering: "(a)")
    Suppose the rumor in Example 1.3 follows $(d y)/(d t) = 0.1 y (10 - y)$, with $y$ in hundreds of students and $t$ in days.
    + Find the rate when $y = 2$, with units.
    + For which $y$ is the rumor spreading fastest?
    + Describe $(d y)/(d t) = -0.3 y$ in words.
  ], fig("p01_rumor", width: 100%, caption: [The rate plotted against $y$.]))
  #sol[ (a) $0.1(2)(8) = 1.6$ hundred students per day, that is, $160$ #box[students per day].
  \
  (b) The rate is $R(y) = 0.1 (10 y - y^2)$. Then $R'(y) = 0.1 (10 - 2y)$, which is $0$ at $y = 5$, and $R''(y) = -0.2 < 0$. So $y = 5$ gives the largest rate: $R(5) = 2.5$ hundred, or $250$ #box[students per day]. The rumor spreads fastest when half the school has heard it.
  \
  (c) "The rate of change of $y$ with respect to $t$ is proportional to $y$, with constant $-0.3$." Since the constant is negative, a positive $y$ decreases. At each moment it decreases at a rate equal to $30%$ of its current value per unit of time.]
]

#check("1.4")[
  + A town's population satisfies $(d P)/(d t) = 0.02 P$, with $P$ in people and $t$ in years. Find $(d P)/(d t)$ when $P = 5000$, with units. Is $P$ increasing or decreasing?
  + The temperature of a bowl of soup satisfies $(d T)/(d t) = -0.1 (T - 68)$, with $T$ in degrees Fahrenheit and $t$ in minutes. Find the rate when $T = 98$ and when $T = 50$, with units. Is the soup warming or cooling at each value?
  + For $(d y)/(d t) = y (6 - y)$, find the values of $y$ where the rate is $0$. Is $y$ increasing or decreasing when $y = 2$? When $y = 7$?
  + Describe $(d Q)/(d t) = -0.05 Q$ in words.
]

#warnbox[
  - *Treating the unknown as a number.* In $(d y)/(d x) = 2y$, the unknown $y$ is a function of $x$. A solution is a function, such as the ones in Lesson 2.
  - *Mixing up "proportional" and "inversely proportional".* "Inversely proportional to $Q$" is $display(k/Q)$, not $k Q$.
  - *Dropping parentheses.* "Proportional to the difference between $T$ and $70$" is $k (T - 70)$, not $k T - 70$.
  - *The wrong sign.* A quantity that decreases has a negative rate. Check the sign of $k$ against the story.
  - *Wrong units.* $(d y)/(d t)$ is in units of $y$ *per* unit of $t$, not in units of $y$.
]

#practice(1)[
  + Which of these are differential equations? Give the order of each one that is. \ #box[(a) $(d y)/(d x) = x^2 y$] #h(2em) #box[(b) $y = 3x + 1$] #h(2em) #box[(c) $y'' - y' = 2$] #h(2em) #box[(d) $x^2 - y^2 = 4$]
  + Write a differential equation: the rate of change of $N$ with respect to $t$ is proportional to $N$.
  + Write a differential equation: the rate of change of $y$ with respect to $x$ is proportional to the product of $x$ and $y$.
  + Write a differential equation: the rate of change of $P$ with respect to $t$ is inversely proportional to the square root of $P$.
  + A hot metal bar is dropped into water kept at $20$ degrees Celsius. The temperature $T$ of the bar changes at a rate proportional to the difference between $T$ and the water temperature. Write a differential equation and give the sign of $k$.
  + In a town of $5000$ people, a disease spreads at a rate proportional to the product of the number $I$ of infected people and the number of people who are not infected. Write a differential equation for $I$.
  + A cup of tea at $200$ degrees Fahrenheit cools in a room at $72$ degrees. Write a differential equation for its temperature $T$, using $k$, and explain the sign of $k$.
  + Salt enters a tank at $12$ grams per minute and leaves at a rate of $0.04 S$ grams per minute, where $S$ is the amount of salt in grams. (a) Write a differential equation for $S$. (b) For what amount of salt is the rate $0$?
  + The volume $V$ of a growing crystal, in cubic centimeters, satisfies $(d V)/(d t) = k V^(2/3)$, with $t$ in days. What are the units of $k$?
  + For $(d y)/(d t) = 0.3 y (6 - y)$, find the rate when $y = 2$ and when $y = 7$. Is $y$ increasing or decreasing at each value?
  + The temperature of a drink satisfies $(d T)/(d t) = -0.2 (T - 72)$, with $T$ in degrees Fahrenheit and $t$ in minutes. \ (a) For what $T$ is the rate $0$? \ (b) Find the rate when $T = 100$, with units. \ (c) Is the drink warming or cooling when $T = 60$?
  + Describe each equation in words. #h(0.6em) (a) $(d A)/(d t) = 0.07 A$ #h(1em) (b) $(d h)/(d t) = -0.5 sqrt(h)$
  + *AP style.* The number of fish $F$ in a lake, in thousands, satisfies $(d F)/(d t) = 0.2 F (8 - F)$, with $t$ in years. \
    (a) Is the number of fish increasing or decreasing when $F = 3$? Find the rate, with units. \
    (b) For what values of $F$ is the rate $0$? \
    (c) For what value of $F$ is the number of fish growing fastest? Justify your answer.
  + *AP style.* Water flows into a tank at $6$ liters per minute and leaks out at a rate of $0.3 sqrt(V)$ liters per minute, where $V$ is the volume of water in liters. \
    (a) Write a differential equation for $V$. \
    (b) Find the rate of change of $V$ when $V = 100$. Is the volume increasing or decreasing? \
    (c) For what volume does the water level stay the same? Is $V$ increasing or decreasing when $V = 625$?
]
