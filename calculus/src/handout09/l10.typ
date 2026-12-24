#import "tpl.typ": *

#lesson(10, [Logistic Models: Fastest Growth and the Solution Formula], [Goal: find where a logistic population grows fastest, describe the concavity of its S-shaped graph, and find and use the formula for its solution.], newpage: false)

== Where a logistic population grows fastest

In Lesson 9 you saw that the graph of $(dif P)/(dif t)$ against $P$ is a downward parabola with zeros at $P = 0$ and $P = L$. The highest point of a parabola is halfway between its zeros. So the rate $(dif P)/(dif t)$ is largest when
$ P = L/2, $
that is, when the population is *half the carrying capacity*. Put $P = L/2$ into the equation to get the largest rate:
$ k dot L/2 dot (1 - 1/2) = (k L)/4. $
You can also find the top of the parabola with a derivative with respect to $P$: $display(dif/(dif P)) (k P - k/L P^2) = k - (2 k P)/L$, which is $0$ when $P = L/2$.

#grid(columns: (1fr, 37%), column-gutter: 14pt, align: horizon, [
#keybox(title: "Fastest growth")[
  #set par(justify: false)
  For $(dif P)/(dif t) = k P (1 - P/L)$:
  - the population grows fastest when $P = L/2$;
  - the largest rate is $(k L)/4$.
  This is a statement about the *size* of $P$, not about a time. The time comes later in this lesson.
]
], fig("p10_vertex", width: 100%, caption: [$(dif P)/(dif t) = 0.4 P (1 - P/500)$: the top is at $P = 250 = L/2$.]))

#example("10.1", [Fish in a lake again])[
  The fish in a lake satisfy $(dif P)/(dif t) = 0.4 P (1 - P/500)$, $t$ in years (Example 9.1). For what value of $P$ is the population growing fastest, and how fast is it growing then?

  #sol[ $L = 500$, so the population grows fastest when $P = 250$ fish. The rate then is $(k L)/4 = (0.4 dot 500)/4 = 50$~#box[fish per year]. (Example 9.1 also found $50$ at $P = 250$, and smaller rates at $100$ and $450$.)]
]

#example("10.2", [An expanded form])[
  Let $(dif N)/(dif t) = 0.9 N - 0.0015 N^2$. Find the value of $N$ where $N$ grows fastest, and the largest rate.

  #sol[ *Way 1.* $L = 0.9/0.0015 = 600$, so the fastest growth is at $N = 300$, and the rate is $(0.9 dot 600)/4 = 135$.
  \
  *Way 2.* Differentiate the right side with respect to $N$: $0.9 - 0.003 N = 0$ gives $N = 300$. The rate there is $0.9 dot 300 - 0.0015 dot 300^2 = 270 - 135 = 135$.]
]

== Concavity and the inflection point

The graph of $P$ against $t$ has the shape of a stretched S. To see where it bends up and where it bends down, find $(dif^2 P)/(dif t^2)$ from the equation, as in Lesson 5 of Handout 7: differentiate $(dif P)/(dif t) = k P - k/L P^2$ with respect to $t$. Since $P$ is a function of $t$, the chain rule puts a factor $(dif P)/(dif t)$ on each term:
$ (dif^2 P)/(dif t^2) = k (dif P)/(dif t) - (2 k P)/L (dif P)/(dif t) = k (1 - (2 P)/L) (dif P)/(dif t). $
For $0 < P < L$ the factor $(dif P)/(dif t)$ is positive, so the sign of $(dif^2 P)/(dif t^2)$ is the sign of $1 - (2 P)/L$. For $P > L$ both factors are negative, so the product is positive.

#keybox(title: "Concavity of a logistic solution")[
  #set par(justify: false)
  $ (dif^2 P)/(dif t^2) = k (1 - (2 P)/L) (dif P)/(dif t). $
  A solution that starts below $L/2$ is concave up while $P < L/2$ (the growth speeds up) and concave down while $L/2 < P < L$ (the growth slows down). It has an *inflection point* where $P = L/2$: the same place where it grows fastest. A solution that starts between $L/2$ and $L$ never passes $L/2$, so it is concave down the whole time and has no inflection point.
]

#block(breakable: false, vtable(
  ([$P$], [$0 < P < L/2$], [$L/2 < P < L$], [$P > L$]),
  ([$(dif P)/(dif t)$], [$+$], [$+$], [$-$]),
  ([$(dif^2 P)/(dif t^2)$], [$+$], [$-$], [$+$]),
  ([graph of $P$], [increasing, concave up], [increasing, concave down], [decreasing, concave up]),
))

#example("10.3", [Finding $(dif^2 P)/(dif t^2)$])[
  For $(dif P)/(dif t) = 0.4 P (1 - P/500)$, find $(dif^2 P)/(dif t^2)$ in terms of $P$. For which $P > 0$ is the graph of $P$ concave up?

  #sol[ Use the key idea with $k = 0.4$ and $L = 500$, then replace $(dif P)/(dif t)$:
  $ (dif^2 P)/(dif t^2) = 0.4 (1 - P/250) (dif P)/(dif t) = 0.16 P (1 - P/250) (1 - P/500). $
  The factors $1 - P/250$ and $1 - P/500$ are both positive for $0 < P < 250$ and both negative for $P > 500$. So the graph is concave up for $0 < P < 250$ and for $P > 500$, and concave down for $250 < P < 500$.]
]

#check("10.1")[
  + For $(dif P)/(dif t) = 0.5 P (1 - P/600)$, for what $P$ is the population growing fastest? What is the largest rate?
  + For $(dif y)/(dif t) = 0.002 y (900 - y)$, for what $y$ is $y$ growing fastest? What is the largest rate?
  + For $(dif P)/(dif t) = 1.5 P - 0.005 P^2$, for what $P$ is $P$ growing fastest? What is the largest rate?
  + For $(dif P)/(dif t) = 0.2 P (1 - P/80)$, find $(dif^2 P)/(dif t^2)$ in terms of $P$. For which $P > 0$ is the graph of $P$ concave up? Concave down?
  + A logistic population has $L = 100$ and $P(0) = 70$. Does its graph have an inflection point for $t > 0$? Explain.
]

== The solution formula

Now we solve the logistic equation once, carefully, by separation of variables (Handout 7). The integral that appears needs partial fractions (Lesson 3).

#example("10.4", [Solving the logistic equation])[
  Solve $(dif P)/(dif t) = k P (1 - P/L)$ with $P(0) = P_0$, where $0 < P_0 < L$.

  #set par(justify: false)
  #sol[ *Step 1: rewrite and separate.* Since $1 - P/L = (L - P)/L$, the equation is $(dif P)/(dif t) = k/L P (L - P)$. Divide by $P (L - P)$:
  $ 1/(P (L - P)) dif P = k/L dif t. $
  *Step 2: partial fractions.* Write $1/(P (L - P)) = a/P + b/(L - P)$. (We use small letters, because the capital $A$ is saved for the solution.) Multiply by $P (L - P)$: $1 = a (L - P) + b P$. Put $P = 0$: $1 = a L$, so $a = 1/L$. Put $P = L$: $1 = b L$, so $b = 1/L$. Therefore
  $ 1/(P (L - P)) = 1/L (1/P + 1/(L - P)). $
  (Check by adding back: $1/P + 1/(L - P) = (L - P + P)/(P (L - P)) = L/(P (L - P))$.)
  \
  *Step 3: integrate.* Put this into Step 1 and multiply both sides by $L$:
  $ integral (1/P + 1/(L - P)) dif P = integral k dif t. $
  The integral of $1/(L - P)$ is $-ln abs(L - P)$ (substitute $u = L - P$, $dif u = -dif P$). So
  $ ln abs(P) - ln abs(L - P) = k t + C. $
  *Step 4: solve for $P$.* Multiply by $-1$ and combine the logs: $ln abs((L - P)/P) = -k t - C$. Raise $e$ to each side:
  $ abs((L - P)/P) = e^(-C) e^(-k t), quad "so" quad (L - P)/P = A e^(-k t), $
  where $A = plus.minus e^(-C)$ is a constant. Now $(L - P)/P = L/P - 1$, so
  $ L/P = 1 + A e^(-k t) quad => quad P = L/(1 + A e^(-k t)). $
  *Step 5: find $A$.* Put $t = 0$ into $(L - P)/P = A e^(-k t)$: $A = (L - P_0)/P_0$.]
]

#keybox(title: "The logistic solution")[
  #set par(justify: false)
  The solution of $(dif P)/(dif t) = k P (1 - P/L)$ with $P(0) = P_0 > 0$ is
  $ P(t) = L/(1 + A e^(-k t)), quad quad A = (L - P_0)/P_0. $
  The same formula works when $P_0 > L$ (then $A$ is negative, between $-1$ and $0$) and when $P_0 = L$ (then $A = 0$ and $P = L$).
  The number in the exponent is $k$, not $k/L$.
]

*Checking the formula.* Three quick checks show that it behaves as Lesson 9 said.
- *Start:* $1 + A = 1 + (L - P_0)/P_0 = L/P_0$, so $P(0) = L/(1 + A) = L dot P_0/L = P_0$.
- *Long run:* $k > 0$, so $e^(-k t) -> 0$ and $lim_(t -> oo) P(t) = L/(1 + 0) = L$.
- *Half way:* $P = L/2$ when $1 + A e^(-k t) = 2$, that is, $e^(k t) = A$, so $t = (ln A)/k$. This needs $A > 1$, which means $P_0 < L/2$. It is the time of fastest growth and of the inflection point.

#example("10.5", [The fish formula])[
  #grid(columns: (1fr, 40%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  The fish in a lake satisfy $(dif P)/(dif t) = 0.4 P (1 - P/500)$ with $P(0) = 50$, $t$ in years.
  (a) Find $P(t)$. #h(0.4em) (b) When is the population growing fastest? #h(0.4em) (c) #calc Find $P(5)$.

  #sol[ (a) $A = (500 - 50)/50 = 9$, so $P(t) = 500/(1 + 9 e^(-0.4 t))$. Check: $P(0) = 500/10 = 50$.
  \
  (b) When $P = 250$, at $t = (ln 9)/0.4 = 5 ln 3 approx 5.493$ years.
  \
  (c) $P(5) = 500/(1 + 9 e^(-2)) approx 225.427$, about $225$ fish.]
  ], fig("p10_scurve", width: 100%, caption: [$P(t) = 500/(1 + 9 e^(-0.4 t))$. The inflection point is at $(5 ln 3, 250)$.]))
]

#check("10.2")[
  + $P(t) = 1000/(1 + 4 e^(-0.2 t))$ is a logistic function. Find $L$, $k$, and $P(0)$, and write the differential equation it solves.
  + Solve $(dif P)/(dif t) = 0.5 P (1 - P/200)$ with $P(0) = 20$.
  + For the solution in item 2, find the exact time when $P$ grows fastest. #calc Give it to three decimal places.
  + Solve $(dif y)/(dif t) = 0.003 y (400 - y)$ with $y(0) = 100$. (Find $k$ first.)
  + Solve $(dif P)/(dif t) = 0.1 P (1 - P/60)$ with $P(0) = 80$. Is $A$ positive or negative? Find $lim_(t -> oo) P(t)$.
]

== Using the formula with data

Often $k$ is not given. If you know $L$, the value $P(0)$, and one more value, then $P(0)$ gives $A$, and the other value gives $k$.

#example("10.6", [A rumor, from data])[
  A rumor spreads in a school of $1000$ students. The number $y$ who have heard it after $t$ days follows a logistic model with $L = 1000$. At $t = 0$, $100$ students have heard it; at $t = 4$, $500$ have.
  (a) Find $A$, $k$, and $y(t)$. #h(1em) (b) Find $y(8)$. #h(1em) (c) When will $750$ students have heard it?

  #sol[ (a) $A = (1000 - 100)/100 = 9$. Use $y(4) = 500$:
  $ 1000/(1 + 9 e^(-4 k)) = 500 quad => quad 1 + 9 e^(-4 k) = 2 quad => quad e^(-4 k) = 1/9 quad => quad k = (ln 9)/4 = (ln 3)/2. $
  So $y(t) = 1000/(1 + 9 e^(-k t))$ with this $k$. For a neater form, note that $e^(-4 k) = 1/9 = 3^(-2)$, so $e^(-k) = 3^(-1/2)$ and $e^(-k t) = (e^(-k))^t = 3^(-t/2)$:
  $ y(t) = 1000/(1 + 9 dot 3^(-t/2)). $
  \
  (b) At $t = 8$: $3^(-t/2) = 3^(-4) = 1/81$, so $y(8) = 1000/(1 + 9/81) = 1000/(10/9) = 900$ students.
  \
  (c) $1000/(1 + 9 dot 3^(-t/2)) = 750$ gives $1 + 9 dot 3^(-t/2) = 4/3$, so $3^(-t/2) = 1/27 = 3^(-3)$. Then $t/2 = 3$ and $t = 6$ days.]
]

#example("10.7", [#calc A given model])[
  The number of animals in a reserve is modeled by $P(t) = 800/(1 + 15 e^(-0.3 t))$, $t$ in years.
  (a) Find $L$, $k$, and $P(0)$. #h(1em) (b) When will $P$ reach $600$? #h(1em) (c) How fast is $P$ growing at that moment?

  #sol[ (a) $L = 800$, $k = 0.3$, and $P(0) = 800/16 = 50$ animals.
  \
  (b) $1 + 15 e^(-0.3 t) = 800/600 = 4/3$, so $e^(-0.3 t) = 1/45$ and $t = (ln 45)/0.3 approx 12.689$ years.
  \
  (c) Use the differential equation $(dif P)/(dif t) = 0.3 P (1 - P/800)$; no derivative of the formula is needed:
  $ (dif P)/(dif t) = 0.3 dot 600 dot (1 - 600/800) = 45 "animals per year". $]
]

#check("10.3")[
  + A logistic model has $L = 200$, $y(0) = 40$, and $y(2) = 100$. Find $A$ and $k$, then find $y(4)$.
  + For the model in item 1, find the exact time when $y = 180$. #calc Give it to three decimal places.
  + #calc The number of trees in a young forest is $P(t) = 2000/(1 + 19 e^(-0.25 t))$, $t$ in years. (a) Find $P(0)$. (b) When does $P$ reach $1500$? (c) How fast is $P$ growing then?
  + The graph of a logistic solution $P(t) = L/(1 + A e^(-k t))$ has its inflection point at $(6, 400)$, and $P(0) = 80$. Find $L$, $A$, and $k$.
]

== A complete AP-style question

#example("10.8", [Birds on an island])[
  The number of birds $P(t)$ on an island satisfies $(dif P)/(dif t) = P/5 (1 - P/1200)$, with $t$ in years, and $P(0) = 200$.
  (a) Find $lim_(t -> oo) P(t)$. If instead $P(0) = 1500$, what is the limit? \
  (b) For what value of $P$ is the population growing fastest? How fast is it growing then? \
  (c) Find $(dif^2 P)/(dif t^2)$ in terms of $P$. Where is the graph of this solution concave up? \
  (d) Use separation of variables to find $P(t)$. \
  (e) #calc At what time is the population growing fastest?

  #sol[ (a) $k = 1/5$ and $L = 1200$. Both starts are positive, so both limits are $1200$ birds.
  \
  (b) At $P = L/2 = 600$ birds. Here $k L = 1/5 dot 1200 = 240$, so the rate is $(k L)/4 = 240/4 = 60$~#box[birds per year].
  \
  (c) $(dif^2 P)/(dif t^2) = 1/5 (1 - P/600) (dif P)/(dif t) = P/25 (1 - P/600) (1 - P/1200)$. This solution starts at $200$ and rises toward $1200$, so $0 < P < 1200$. It is concave up while $P < 600$ and concave down while $600 < P < 1200$.
  \
  (d) Follow Example 10.4 with $k = 1/5$ and $L = 1200$: separate, use partial fractions, integrate, and solve. With $A = (1200 - 200)/200 = 5$:
  $ P(t) = 1200/(1 + 5 e^(-t/5)). $
  (e) $P = 600$ when $e^(t/5) = 5$, so $t = 5 ln 5 approx 8.047$ years.]
]

#warnbox[
  - *Fastest growth at the wrong place.* The rate is largest when $P = L/2$. That is a size, not a time. The time is $t = (ln A)/k$.
  - *$A$ upside down.* $A = (L - P_0)/P_0$, not $P_0/(L - P_0)$ and not $(P_0 - L)/P_0$. Check with $P(0) = L/(1 + A)$.
  - *Wrong number in the exponent.* For $(dif P)/(dif t) = 0.002 P (300 - P)$ the solution has $e^(-0.6 t)$, not $e^(-0.002 t)$.
  - *Forgetting the chain rule.* $(dif^2 P)/(dif t^2)$ has the factor $(dif P)/(dif t)$. Without it the sign is wrong for $P > L$.
  - *A sign slip in the integral.* $integral 1/(L - P) dif P = -ln abs(L - P) + C$, with a minus sign.
  - *Every S-curve has an inflection point.* Only when $P(0) < L/2$. A start between $L/2$ and $L$ gives a curve that is concave down the whole time.
]

#practice(10)[
  + For $(dif P)/(dif t) = 0.8 P (1 - P/1000)$, for what $P$ is the population growing fastest? Find the largest rate.
  + For $(dif y)/(dif t) = 0.004 y (250 - y)$, for what $y$ is $y$ growing fastest? Find the largest rate.
  + $P(t) = 120/(1 + 5 e^(-0.7 t))$. Find $L$, $k$, and $P(0)$, and write the differential equation it solves.
  + Solve $(dif P)/(dif t) = 0.3 P (1 - P/450)$ with $P(0) = 50$.
  + For the solution in Problem 4, find the exact time when $P$ grows fastest. #calc Give it to three decimal places.
  + For $(dif P)/(dif t) = 0.5 P (1 - P/90)$, find $(dif^2 P)/(dif t^2)$ in terms of $P$. For which $P > 0$ is the graph of $P$ concave up? Concave down?
  + Show that if $P(0) = L/10$, then $A = 9$, and the population reaches $L/2$ at $t = (ln 9)/k$, whatever $L$ is.
  + Solve $(dif P)/(dif t) = 0.2 P (1 - P/400)$ with $P(0) = 500$. Find $lim_(t -> oo) P(t)$. Is the graph concave up or concave down?
  + A logistic model has $L = 300$, $P(0) = 60$, and $P(5) = 150$. Find $A$ and $k$, then find $P(10)$.
  + The graph of a logistic solution has its inflection point at $(4, 75)$, and $P(0) = 15$. Find $L$, $A$, $k$, and $P(t)$.
  + #calc The number of people who have heard a news story $t$ hours after it breaks is $P(t) = 5000/(1 + 49 e^(-0.4 t))$. (a) How many had heard it at $t = 0$? (b) When have $4000$ people heard it? (c) When is the story spreading fastest? (d) How fast is it spreading then?
  + Show by differentiating that $P(t) = L/(1 + A e^(-k t))$ satisfies $(dif P)/(dif t) = k P (1 - P/L)$.
  + #block(breakable: false)[*AP style.* A population satisfies $(dif P)/(dif t) = 0.4 P - 0.0002 P^2$. For what value of $P$ is the population growing fastest?
    #choices([$200$], [$1000$], [$2000$], [$4000$])]
  + *AP style.* The number of users $W(t)$ of a new app, in thousands, $t$ weeks after launch, satisfies $(dif W)/(dif t) = W/4 (1 - W/60)$, and $W(0) = 12$. \
    (a) Find $lim_(t -> oo) W(t)$. \
    (b) Find $(dif^2 W)/(dif t^2)$ in terms of $W$. For what value of $W$ does the graph of $W$ have an inflection point? How fast is $W$ growing then? \
    (c) Use separation of variables to find $W(t)$. \
    (d) #calc At what time is the number of users growing fastest?
]
