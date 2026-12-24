#import "tpl.typ": *

#lesson(9, [Logistic Models], [Goal: recognize the logistic differential equation, read its growth constant and carrying capacity, and describe its solutions without solving it.], newpage: false)

== Why exponential growth cannot last

In Lesson 8 of Handout 7 you solved $(dif P)/(dif t) = k P$. The solution is $P = P_0 e^(k t)$. When $k > 0$ the population grows faster and faster, with no upper limit. For a short time this can be a good model. But no lake can hold an endless number of fish: food and space run out. A better model should grow almost exponentially while the population is small, and slow down and almost stop as the population gets close to the largest size that the place can support.

To build such a model, multiply $k P$ by a "brake" factor $(1 - P/L)$, where $L$ is a positive number:
- When $P$ is small compared with $L$, the factor is close to $1$, so $(dif P)/(dif t) approx k P$: almost exponential growth.
- When $P$ is close to $L$, the factor is close to $0$, so the growth almost stops.
- When $P$ is larger than $L$, the factor is negative, so $P$ decreases.

#grid(columns: (1fr, 37%), column-gutter: 14pt, align: horizon, [
#defbox(title: "The logistic differential equation")[
  #set par(justify: false)
  $ (dif P)/(dif t) = k P (1 - P/L), quad k > 0, quad L > 0. $
  - $k$ is the *growth constant*. When $P$ is small, $(dif P)/(dif t) approx k P$, so the relative growth rate is close to $k$.
  - $L$ is the *carrying capacity*: the largest population that the place can support for a long time.
  A solution $P(t)$ is a *logistic function*, and the model is a *logistic model*.
]
], fig("p09_expvslog", width: 100%, caption: [Same start $10$ and same $k = 0.5$: the exponential model keeps rising; the logistic model levels off at $L = 100$.]))

#example("9.1", [Fish in a lake])[
  The number of fish $P$ in a lake satisfies $(dif P)/(dif t) = 0.4 P (1 - P/500)$, with $t$ in years.
  (a) Find $k$ and $L$. #h(1em) (b) Find $(dif P)/(dif t)$ when $P = 100$, $250$, $450$, and $600$. #h(1em) (c) Compare the rate at $P = 100$ with the exponential model $(dif P)/(dif t) = 0.4 P$.

  #sol[ (a) The equation already has the form $k P (1 - P/L)$: $k = 0.4$ and $L = 500$ fish.
  \
  (b) Substitute each value of $P$:
  $ P = 100: 0.4 dot 100 dot (1 - 1/5) = 32, quad quad P = 250: 0.4 dot 250 dot 1/2 = 50, $
  $ P = 450: 0.4 dot 450 dot 1/10 = 18, quad quad P = 600: 0.4 dot 600 dot (1 - 6/5) = -48. $
  The rates are $32$, $50$, $18$, and $-48$~#box[fish per year]. At $P = 600$ the population is *above* the carrying capacity, so it shrinks.
  \
  (c) The exponential model gives $0.4 dot 100 = 40$~#box[fish per year]. The logistic rate $32$ is smaller: the brake factor $1 - 100/500 = 4/5$ already slows the growth a little. At $P = 450$ the brake factor is only $1/10$.]
]

== Other forms of the equation

The same equation is often written in other ways. Multiply out, or take $1/L$ out of the bracket:
$ k P (1 - P/L) = k P - k/L P^2 quad quad "and" quad quad k P (1 - P/L) = k/L P (L - P). $
To read $k$ and $L$, rewrite the equation in the form $k P (1 - P/L)$.

#example("9.2", [Finding $k$ and $L$])[
  Find $k$ and $L$. #h(1em) (a) $(dif P)/(dif t) = 0.002 P (300 - P)$ #h(1em) (b) $(dif P)/(dif t) = 0.3 P - 0.0006 P^2$ #h(1em) (c) $(dif y)/(dif t) = (y (10 - y))/20$

  #sol[ (a) Take $300$ out of the bracket: $300 - P = 300 (1 - P/300)$. So
  $ (dif P)/(dif t) = 0.002 dot 300 dot P (1 - P/300) = 0.6 P (1 - P/300). $
  $k = 0.6$ and $L = 300$. Note that $k$ is *not* $0.002$.
  \
  (b) Take out $0.3 P$: $0.3 P - 0.0006 P^2 = 0.3 P (1 - 0.002 P)$, and $0.002 P = P/500$. So $(dif P)/(dif t) = 0.3 P (1 - P/500)$: $k = 0.3$ and $L = 500$.
  \
  (c) $(y (10 - y))/20 = 1/20 dot 10 dot y (1 - y/10) = 1/2 y (1 - y/10)$. So $k = 1/2$ and $L = 10$.]
]

#keybox(title: [Reading $k$ and $L$])[
  #set par(justify: false)
  - $(dif P)/(dif t) = m P (L - P)$ with $m > 0$: $L$ is the number in the bracket, and $k = m L$.
  - $(dif P)/(dif t) = a P - b P^2$ with $a, b > 0$: $k = a$ (the number in front of $P$), and $L = a/b$.
  - Quick check: $L$ is always the value of $P$, other than $0$, that makes $(dif P)/(dif t) = 0$.
]

#check("9.1")[
  + Find $k$ and $L$ for $(dif P)/(dif t) = 0.25 P (1 - P/800)$.
  + For $(dif P)/(dif t) = 0.5 P (1 - P/200)$, find $(dif P)/(dif t)$ when $P = 40$, $P = 100$, and $P = 260$.
  + Find $k$ and $L$ for $(dif N)/(dif t) = 0.01 N (150 - N)$.
  + Find $k$ and $L$ for $(dif P)/(dif t) = 2 P - 0.004 P^2$.
  + Find $k$ and $L$ for $(dif y)/(dif t) = (y (12 - y))/24$.
]

== Reading the equation without solving it

An *equilibrium solution* (Handout 7) is a constant solution: a value of $P$ where $(dif P)/(dif t) = 0$, so $P$ never changes. For the logistic equation,
$ k P (1 - P/L) = 0 quad <=> quad P = 0 quad "or" quad P = L. $
So $P = 0$ (no population at all) and $P = L$ (the population sits at the carrying capacity) are the two equilibrium solutions.

Between and beyond them, the *sign* of $(dif P)/(dif t)$ tells whether $P$ goes up or down. A population is never negative, so we look at $P >= 0$.

#block(breakable: false, vtable(
  ([$P$], [$0 < P < L$], [$P > L$]),
  ([sign of $P$], [$+$], [$+$]),
  ([sign of $1 - P/L$], [$+$], [$-$]),
  ([sign of $(dif P)/(dif t)$], [$+$], [$-$]),
  ([$P$ is], [increasing], [decreasing]),
))

So every solution with $P(0) > 0$ moves toward $L$: from below it rises to $L$, and from above it falls to $L$.

#example("9.3", [A slope field])[
  #grid(columns: (1fr, 40%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  The figure shows the slope field of $(dif P)/(dif t) = 0.6 P (1 - P/10)$ and three solution curves.
  (a) Find the equilibrium solutions. #h(0.4em) (b) Describe the solutions with $P(0) = 1$ and with $P(0) = 14$.

  #sol[ (a) $P = 0$ and $P = 10$. In the slope field these are the two rows of *horizontal* segments.
  \
  (b) $P(0) = 1$: here $0 < P < 10$, so $P$ increases. It rises slowly at first, then faster, then slower again as it gets close to $10$. The curve has the shape of a stretched letter S. It never reaches or crosses $10$.
  \
  $P(0) = 14$: here $P > 10$, so $P$ decreases. It falls toward $10$ and levels off, staying above $10$.]
  ], fig("p09_field", width: 100%, caption: [Slope field of $(dif P)/(dif t) = 0.6 P (1 - P/10)$ with $P(0) = 1$, $3$, and $14$.]))
]

#keybox(title: "Long-run behavior of a logistic model")[
  #set par(justify: false)
  For $(dif P)/(dif t) = k P (1 - P/L)$ with $k > 0$ and $L > 0$:
  - If $P(0) > 0$, then $lim_(t -> oo) P(t) = L$. This holds when $0 < P(0) < L$ (the population rises to $L$) *and* when $P(0) > L$ (it falls to $L$).
  - If $P(0) = 0$, then $P(t) = 0$ for all $t$, so the limit is $0$.
  - If $P(0) = L$, then $P(t) = L$ for all $t$.
  A solution curve never crosses the line $P = L$.
]

#example("9.4", [A rumor])[
  A rumor spreads in a school of $1200$ students. The number $y$ of students who have heard it after $t$ hours satisfies $(dif y)/(dif t) = 0.0005 y (1200 - y)$, and $y(0) = 10$.
  (a) Find $k$ and $L$. #h(1em) (b) Find $lim_(t -> oo) y(t)$. #h(1em) (c) How fast is the rumor spreading when $200$ students have heard it?

  #sol[ (a) This is the form $m y (L - y)$ with $m = 0.0005$ and $L = 1200$. So $k = m L = 0.0005 dot 1200 = 0.6$. The carrying capacity $1200$ makes sense: the rumor cannot reach more students than the school has.
  \
  (b) $y(0) = 10 > 0$, so $lim_(t -> oo) y(t) = 1200$. In the long run, almost every student hears it.
  \
  (c) $(dif y)/(dif t) = 0.0005 dot 200 dot 1000 = 100$~#box[students per hour].]
]

#example("9.5", [Starting above the carrying capacity])[
  The fish in a pond satisfy $(dif P)/(dif t) = 0.2 P (1 - P/2000)$, $t$ in years. The owner puts $2600$ fish in the pond.
  (a) Is $P$ increasing or decreasing at $t = 0$, and how fast? #h(1em) (b) Find $lim_(t -> oo) P(t)$. #h(1em) (c) Can $P(t)$ drop below $2000$?

  #sol[ (a) $(dif P)/(dif t) = 0.2 dot 2600 dot (1 - 2600/2000) = 520 dot (-0.3) = -156$. The population is decreasing at $156$~#box[fish per year].
  \
  (b) $P(0) > 0$, so the limit is $L = 2000$ fish.
  \
  (c) No. The curve falls toward the equilibrium $P = 2000$ but never crosses it.]
]

#check("9.2")[
  + Find the equilibrium solutions of $(dif P)/(dif t) = 0.3 P (1 - P/90)$. For which $P > 0$ is $P$ increasing? Decreasing?
  + For the same equation, find $lim_(t -> oo) P(t)$ when $P(0) = 10$, $P(0) = 90$, $P(0) = 150$, and $P(0) = 0$.
  + Let $(dif y)/(dif t) = 0.02 y (50 - y)$ with $y(0) = 60$. Is $y$ increasing or decreasing at $t = 0$? Find $lim_(t -> oo) y(t)$.
  + A solution of $(dif P)/(dif t) = 0.5 P (1 - P/40)$ has $P(0) = 25$. Can $P(t)$ ever equal $45$? Explain.
]

== The graph of $(dif P)/(dif t)$ against $P$

#grid(columns: (1fr, 38%), column-gutter: 14pt, align: horizon, [
#set par(justify: false)
Multiply out the right side: $(dif P)/(dif t) = k P - k/L P^2$. Think of this as a function of $P$ (not of $t$). It is a quadratic in $P$, and the number in front of $P^2$ is negative. So its graph is a *downward parabola*. It crosses the $P$-axis at $P = 0$ and $P = L$.

- Between $0$ and $L$ the parabola is above the axis: $P$ increases.
- For $P > L$ it is below the axis: $P$ decreases.
The arrows on the $P$-axis show which way $P$ moves. Both point to $L$. The highest point of the parabola is the topic of Lesson 10.
], fig("p09_parab", width: 100%, caption: [$(dif P)/(dif t)$ against $P$ for $(dif P)/(dif t) = 0.6 P (1 - P/10)$.]))

This gives a test. A differential equation $(dif P)/(dif t) = F(P)$ is logistic when $F(P)$ is a quadratic in $P$ that opens down and has zeros at $P = 0$ and at a positive number $L$.

#example("9.6", [Which equations are logistic?])[
  Decide which equations are logistic. For each logistic one, give $k$ and $L$.
  #grid(columns: (1fr, 1fr, 1fr), column-gutter: 12pt, row-gutter: 8pt,
    [(a) $(dif P)/(dif t) = 0.002 P (50 - P)$], [(b) $(dif P)/(dif t) = 0.2 (50 - P)$], [(c) $(dif P)/(dif t) = 0.2 P$],
    [(d) $(dif P)/(dif t) = 3 P - P^2/40$], [(e) $(dif P)/(dif t) = 0.1 P (1 + P/40)$], [])

  #sol[ (a) Logistic: $k = 0.002 dot 50 = 0.1$ and $L = 50$.
  \
  (b) Not logistic. There is no factor $P$, so the rate is largest when $P$ is small. This is the "limited growth" form $(dif y)/(dif t) = k (M - y)$ of Newton's law of cooling (Handout 7).
  \
  (c) Not logistic. It is exponential growth: no carrying capacity.
  \
  (d) Logistic: $3 P - P^2/40 = 3 P (1 - P/120)$, so $k = 3$ and $L = 120$.
  \
  (e) Not logistic. The bracket has a plus sign, so it grows as $P$ grows. There is no brake, and the rate is never $0$ for $P > 0$.]
]

#check("9.3")[
  + Let $(dif P)/(dif t) = 0.8 P - 0.002 P^2$. Where does the graph of $(dif P)/(dif t)$ against $P$ cross the $P$-axis? Does it open up or down? For which $P > 0$ is $P$ increasing?
  + For a logistic model, the graph of $(dif P)/(dif t)$ against $P$ crosses the $P$-axis at $0$ and $600$ and passes through $(100, 25)$. Find $k$ and $L$.
  + Which of these are logistic? For each logistic one, give $k$ and $L$.
    #grid(columns: (1fr, 1fr), column-gutter: 12pt, row-gutter: 8pt,
      [(a) $(dif y)/(dif t) = 0.5 y (1 - y/30)$], [(b) $(dif y)/(dif t) = 0.5 (30 - y)$],
      [(c) $(dif y)/(dif t) = y^2 - 4 y$], [(d) $(dif y)/(dif t) = 4 y - y^2/25$])
]

== Logistic models in context

The logistic equation fits many things that grow fast at first and then level off because something runs out:
- *fish or animals* in a lake or a park: food and space run out;
- *a rumor or a disease*: there are fewer and fewer people left who have not heard it or caught it;
- *sales of a new product*: fewer and fewer customers are left who do not own it yet.

For a rumor or a disease in a group of $L$ people, the spread happens when a person who has it meets a person who does not. So the rate is often *proportional to the product* of the two numbers: $(dif y)/(dif t) = m y (L - y)$. This is the logistic equation with $k = m L$.

#example("9.7", [A disease])[
  A town has $5000$ people. The number $I(t)$ of people infected after $t$ days grows at a rate proportional to the product of the number infected and the number not infected. When $1000$ people are infected, the disease spreads at $160$~#box[people per day].
  (a) Write the differential equation. #h(1em) (b) Find $k$ and $L$. #h(1em) (c) How fast does it spread when $2500$ people are infected? #h(1em) (d) Find $lim_(t -> oo) I(t)$ if $I(0) > 0$.

  #sol[ (a) $(dif I)/(dif t) = m I (5000 - I)$. At $I = 1000$: $m dot 1000 dot 4000 = 160$, so $m = 160/4000000 = 0.00004$. Then
  $ (dif I)/(dif t) = 0.00004 I (5000 - I). $
  (b) $L = 5000$ and $k = m L = 0.00004 dot 5000 = 0.2$.
  \
  (c) $0.00004 dot 2500 dot 2500 = 250$~#box[people per day].
  \
  (d) $5000$ people: in this model everyone is infected in the long run.]
]

#example("9.8", [An AP-style limit])[
  A population satisfies $(dif P)/(dif t) = P/4 (3 - P/200)$ and $P(0) = 900$. What is $lim_(t -> oo) P(t)$?
  #choices([$3$], [$200$], [$600$], [$900$])

  #sol[ Take $3$ out of the bracket: $P/4 (3 - P/200) = 3/4 P (1 - P/600)$. So $k = 3/4$ and $L = 600$. Since $P(0) = 900 > 0$, the limit is $600$: answer (C). The trap is (B): the $200$ in the bracket is not $L$, because the bracket does not start with $1$.]
]

#check("9.4")[
  + The number $S$ of households in a city of $40000$ households that own a new robot vacuum satisfies $(dif S)/(dif t) = 0.000005 S (40000 - S)$, with $t$ in months. Find $k$ and $L$. How fast is $S$ growing when $S = 10000$? Find $lim_(t -> oo) S(t)$ if $S(0) = 50$.
  + A rumor spreads in a town of $600$ people at a rate proportional to the product of the number who have heard it and the number who have not. It spreads at $20$~#box[people per hour] when $100$ people have heard it. Write the differential equation and find $k$.
  + A population satisfies $(dif P)/(dif t) = 2 P - P^2/50$ with $P(0) = 120$. Is $P$ increasing or decreasing at $t = 0$? Find $lim_(t -> oo) P(t)$.
]

#warnbox[
  - *Reading $k$ from the wrong form.* In $(dif P)/(dif t) = 0.002 P (300 - P)$ the growth constant is $k = 0.002 dot 300 = 0.6$, not $0.002$. First make the bracket start with $1$.
  - *Reading $L$ from the wrong form.* In $P/4 (3 - P/200)$ the carrying capacity is $600$, not $200$. $L$ is the nonzero value of $P$ that makes the rate $0$.
  - *Thinking the limit depends on $P(0)$.* Every positive start gives $lim_(t -> oo) P(t) = L$. Only $P(0) = 0$ gives $0$.
  - *A population above $L$.* It does not keep growing and does not die out. It decreases toward $L$.
  - *Mixing up two models.* Limited growth $(dif y)/(dif t) = k (M - y)$ (Handout 7) has no factor $y$ in front. The logistic equation has the factor $P$ *and* the brake.
]

#practice(9)[
  + Find $k$ and $L$ for $(dif P)/(dif t) = 0.7 P (1 - P/350)$.
  + Find $k$ and $L$ for $(dif P)/(dif t) = 0.001 P (800 - P)$.
  + Find $k$ and $L$ for $(dif y)/(dif t) = 1.2 y - 0.003 y^2$.
  + For $(dif P)/(dif t) = 0.1 P (1 - P/1000)$, find $(dif P)/(dif t)$ when $P = 200$, $P = 500$, and $P = 1200$.
  + For $(dif N)/(dif t) = 0.05 N (60 - N)$, find the equilibrium solutions and the values of $N > 0$ for which $N$ is increasing and decreasing.
  + For $(dif P)/(dif t) = 0.4 P (1 - P/250)$, find $lim_(t -> oo) P(t)$ when $P(0) = 20$, $P(0) = 250$, $P(0) = 400$, and $P(0) = 0$.
  + #block(breakable: false)[Which of these are logistic? For each logistic one, give $k$ and $L$.
    #grid(columns: (1fr, 1fr), column-gutter: 12pt, row-gutter: 8pt,
      [(a) $(dif P)/(dif t) = 0.3 P (1 - P/90)$], [(b) $(dif P)/(dif t) = 0.3 (90 - P)$],
      [(c) $(dif P)/(dif t) = 6 P - P^2/15$], [(d) $(dif P)/(dif t) = 0.3 P (1 + P/90)$])]
  + Sketch the graph of $(dif P)/(dif t)$ against $P$ for $(dif P)/(dif t) = 0.5 P - 0.01 P^2$. Label where it crosses the $P$-axis. For which $P > 0$ does $P$ increase?
  + A lake can support at most $3000$ trout. When there are few trout, the population grows at about $25$% per year. Write a logistic differential equation for the number $P$ of trout.
  + The fish in a lake satisfy $(dif F)/(dif t) = 0.3 F (1 - F/1500)$, with $t$ in years, and $F(0) = 1800$. (a) Is $F$ increasing or decreasing at $t = 0$, and how fast? (b) Find $lim_(t -> oo) F(t)$. (c) Describe the graph of $F$.
  + A dormitory has $400$ students. A flu spreads at a rate proportional to the product of the number infected and the number not infected. It spreads at $30$~#box[students per day] when $100$ students are infected. (a) Write the differential equation. (b) Find $k$. (c) How fast does it spread when $200$ students are infected?
  + The graph of $(dif P)/(dif t)$ against $P$ for a logistic model passes through $(0, 0)$, $(80, 0)$, and $(20, 9)$. Find $L$ and $k$, and write the differential equation.
  + #block(breakable: false)[*AP style.* Which of the following is a logistic differential equation with carrying capacity $40$?
    #choices2([$(dif y)/(dif t) = 0.4 (40 - y)$], [$(dif y)/(dif t) = 0.4 y - 0.01 y^2$], [$(dif y)/(dif t) = 0.4 y (1 - y/20)$], [$(dif y)/(dif t) = 0.4 y$])]
  + *AP style.* The number of deer $P(t)$ in a park satisfies $(dif P)/(dif t) = P/5 (3 - P/100)$, with $t$ in years. \
    (a) Find $lim_(t -> oo) P(t)$ if $P(0) = 100$, and if $P(0) = 450$. \
    (b) For which values of $P > 0$ is $P$ increasing? \
    (c) Find $(dif P)/(dif t)$ when $P = 200$, with units. \
    (d) A solution has $P(0) = 450$. Can it ever go below $300$? Explain.
]
