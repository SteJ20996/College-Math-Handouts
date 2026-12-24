#import "tpl.typ": *

#lesson(3, [Using Accumulation Functions and Definite Integrals in Applied Contexts], [Goal: use the integral of a rate to find how much an amount changes, find the amount itself, and explain the answer in context with units.], newpage: false)

== Net change: the integral of a rate

In Handout 6 you saw that a definite integral adds up many small pieces. Here is the most useful case. Suppose an amount $R(t)$ changes over time, and you know its *rate of change* $R'(t)$. In a short time $Delta t$, the amount changes by about $R'(t) dot Delta t$. Add all these small changes from $t = a$ to $t = b$, and you get a Riemann sum for $integral_a^b R'(t) dif t$. Adding all the small changes gives the whole change. This is just the Fundamental Theorem of Calculus (Handout 6), read in a new way.

#keybox(title: "The Net Change Theorem")[
  If $R'(t)$ is the rate of change of an amount $R(t)$, then
  $ integral_a^b R'(t) dif t = R(b) - R(a). $
  The integral of a rate gives the *net change* in the amount from $t = a$ to $t = b$. "Net" means increases count as positive and decreases count as negative. So the amount at a later time is
  $ R(b) = R(a) + integral_a^b R'(t) dif t, $
  that is, *amount at the end = amount at the start + net change*.
]

#example("3.1", [Water flowing into a tank])[
  #grid(columns: (1fr, 37%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  Water flows into a tank at the rate $r(t) = 6 + 2t$ gallons per hour, for $0 <= t <= 5$ hours. At $t = 0$ the tank holds $40$ gallons, and no water leaves.
  (a) How much water flows in during the first $3$ hours? #h(0.6em) (b) How much water is in the tank at $t = 3$?

  #sol[ (a) The water that flows in is the integral of the rate:
  $ integral_0^3 (6 + 2t) dif t = [6t + t^2]_0^3 = 18 + 9 = 27. $
  So $27$~#box[gallons] flow in. (b) $40 + 27 = 67$~#box[gallons].]
  ], fig("p03_tank", width: 100%, caption: [The area under the rate graph is the water that flowed in.]))
]

*Units.* Each piece of a Riemann sum is $R'(t_i) dot Delta t$: a rate times a time. So the units of an integral are the units of the integrand *times* the units of the variable. In Example 3.1, (gallons per hour) $times$ (hours) $=$ gallons. (The shaded region there is a trapezoid, and its area $display((6 + 12)/2) dot 3 = 27$ agrees with the integral.)

#keybox(title: "Units and meaning of a definite integral")[
  - *Units:* the units of $integral_a^b f(t) dif t$ are (units of $f$) $times$ (units of $t$).
  - *Meaning:* if $f(t)$ is the rate at which something is added, then $integral_a^b f(t) dif t$ is the *total amount added* from $t = a$ to $t = b$. A full AP answer names three things: the quantity with its units, the action, and the time interval with its units. For example: "the total number of gallons of water that flowed into the tank from $t = 0$ to $t = 3$ hours."
  - If $f(t)$ is the rate of change of an amount, the integral is the *change* in the amount, not the amount itself.
]

#example("3.2", [Units and meaning sentences])[
  (a) Oil leaks from a tanker at the rate $L(t)$ gallons per minute, where $t$ is in minutes. Give the units and the meaning of $integral_0^60 L(t) dif t$.
  \
  (b) A town's population $P(t)$ changes at the rate $P'(t)$ people per year, where $t$ is years since 2000. Explain $integral_10^20 P'(t) dif t = 1500$.
  \
  (c) The temperature of a room is $T(t)$ degrees Fahrenheit at $t$ hours. Give the units of $T'(t)$, and explain $integral_0^6 T'(t) dif t = -8$.

  #sol[ (a) Units: (gallons per minute) $times$ (minutes) $=$ gallons. Meaning: the total number of gallons of oil that leaked from the tanker from $t = 0$ to $t = 60$ minutes.
  \
  (b) By the Net Change Theorem, $P(20) - P(10) = 1500$. The population increased by $1500$ people from $t = 10$ to $t = 20$ (from 2010 to 2020). It does *not* say the population is $1500$.
  \
  (c) $T'(t)$ is in degrees Fahrenheit per hour. The integral is $T(6) - T(0) = -8$: the temperature at $t = 6$ hours is $8$ degrees Fahrenheit lower than at $t = 0$. A negative net change means a decrease.]
]

#check("3.1")[
  + Sand is poured onto a pile at the rate $S(t) = 4 + t$ cubic feet per hour. How much sand is added from $t = 0$ to $t = 4$ hours?
  + The amount of water $W(t)$ in a tank changes at the rate $W'(t) = 10 - 2t$ liters per minute, and $W(0) = 100$ liters. Find $W(6)$.
  + Cars pass a point on a road at the rate $c(t)$ cars per minute, with $t$ in minutes. Give the units and the meaning of $integral_0^30 c(t) dif t$.
  + The volume of a balloon is $V(t)$ cubic inches at $t$ seconds. Explain $integral_2^5 V'(t) dif t = -12$. If $V(2) = 100$, find $V(5)$.
]

== Rates in and rates out

Often an amount has two rates at the same time: a rate *in* (water pumped in, people arriving, snow falling) and a rate *out* (water draining, people leaving, a plow removing snow). The amount changes at the rate (in) $-$ (out).

#keybox(title: "Rate in minus rate out")[
  If an amount $A(t)$ has rate in $I(t)$ and rate out $O(t)$, then $A'(t) = I(t) - O(t)$ and
  $ A(t) = A(0) + integral_0^t (I(s) - O(s)) dif s. $
  - $A$ is *increasing* at time $t$ when $I(t) > O(t)$, and *decreasing* when $I(t) < O(t)$.
  - To find when $A$ is *greatest* or *least* on $[0, T]$, use the Candidates Test (Handout 5): find the times where $I(t) = O(t)$ (so $A'(t) = 0$), then make a table of $A$ at those times and at both endpoints.
]

(Inside the integral we write $s$ instead of $t$, because $t$ is already used as the upper limit.)

#example("3.3", [A tank with a pump and a drain])[
  #grid(columns: (1fr, 33%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  A pump adds water to a tank at $I(t) = 20$ liters per minute, and a drain removes it at $O(t) = 4t$ liters per minute, for $0 <= t <= 8$. The tank holds $50$ liters at $t = 0$.
  (a) Is the amount increasing or decreasing at $t = 3$? At $t = 6$? #h(0.4em)
  (b) How much water is in the tank at $t = 8$? #h(0.4em)
  (c) When is the amount greatest on $[0, 8]$?
  ], fig("p03_inout", width: 100%, caption: [Green: in $>$ out. Red: out $>$ in.]))

  #sol[ (a) $A'(3) = 20 - 12 = 8 > 0$, so the amount is increasing at $t = 3$.
  \
  $A'(6) = 20 - 24 = -4 < 0$, so the amount is decreasing at $t = 6$.
  \
  (b) $A(8) = 50 + integral_0^8 (20 - 4t) dif t = 50 + [20t - 2t^2]_0^8 = 50 + 160 - 128 = 82$~#box[liters].
  \
  (c) $A'(t) = 20 - 4t = 0$ at $t = 5$. Use $A(t) = 50 + 20t - 2t^2$ in a table of candidates:
  #vtable(([$t$], [$0$], [$5$], [$8$]), ([$A(t)$], [$50$], [$100$], [$82$]))
  The amount is greatest, $100$~#box[liters], at $t = 5$ minutes. This makes sense: before $t = 5$ more water comes in than goes out, and after $t = 5$ more goes out.]
]

The largest amount does not always happen where $I = O$. An endpoint can win, so always check the endpoints.

#example("3.4", [The endpoint wins])[
  Water is pumped into a tank at $I(t) = 3t^2 + 12$ gallons per hour and drains out at $O(t) = 15t$ gallons per hour, for $0 <= t <= 6$. At $t = 0$ the tank holds $20$ gallons. Find the greatest and the least amount of water in the tank on $[0, 6]$.

  #sol[ $A'(t) = 3t^2 - 15t + 12 = 3(t^2 - 5t + 4) = 3(t - 1)(t - 4)$, which is $0$ at $t = 1$ and $t = 4$. The amount is
  $ A(t) = 20 + integral_0^t (3s^2 - 15s + 12) dif s = 20 + t^3 - 15/2 t^2 + 12t. $
  #vtable(([$t$], [$0$], [$1$], [$4$], [$6$]), ([$A(t)$], [$20$], [$25.5$], [$12$], [$38$]))
  Greatest: $38$~#box[gallons] at $t = 6$ (an endpoint, not $t = 1$). Least: $12$~#box[gallons] at $t = 4$.]
]

#check("3.2")[
  Problems 1 to 3 use one tank. Water enters at $12$ liters per minute and leaves at the rate $3t$ liters per minute, for $0 <= t <= 10$. The tank holds $40$ liters at $t = 0$.
  + Is the amount of water increasing or decreasing at $t = 2$? At $t = 6$? Give a reason.
  + How much water is in the tank at $t = 10$?
  + When is the amount greatest, and what is the greatest amount? When is it least?
  + Trucks add gravel to a pile at $t^2 + 8$ tons per hour, and a loader removes gravel at $6t$ tons per hour, for $0 <= t <= 6$. The pile has $10$ tons at $t = 0$. Find the greatest and the least amount of gravel on $[0, 6]$.
]

== Rates given in a table

When the rate is known only at a few times, estimate the integral with a Riemann sum or a trapezoidal sum (Handout 6). The units and the meaning stay the same; the answer is now an *estimate*.

#example("3.5", [Estimating from data])[
  Water flows into a tank at the rate $R(t)$ gallons per hour. Some values are in the table.
  #grid(columns: (1fr, 34%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  #vtable(([$t$ (hours)], [$0$], [$2$], [$5$], [$7$], [$8$]), ([$R(t)$], [$30$], [$42$], [$50$], [$46$], [$40$]))
  (a) Use a trapezoidal sum with the four subintervals of the table to estimate $integral_0^8 R(t) dif t$. Explain its meaning. #h(0.3em)
  (b) Use a left Riemann sum to estimate the same integral. #h(0.3em)
  (c) The tank held $500$ gallons at $t = 0$. Estimate the amount at $t = 8$ with your answer to (a).
  ], fig("p03_trap", width: 100%, caption: [Trapezoids on the four subintervals of the table.]))

  #sol[ The subintervals have widths $2$, $3$, $2$, $1$ (they are not equal).
  \
  (a) Each trapezoid has area (width) $times$ (average of the two heights):
  $ 2 dot (30 + 42)/2 + 3 dot (42 + 50)/2 + 2 dot (50 + 46)/2 + 1 dot (46 + 40)/2 = 72 + 138 + 96 + 43 = 349. $
  So $integral_0^8 R(t) dif t approx 349$~#box[gallons]. Meaning: about $349$ gallons of water flowed into the tank from $t = 0$ to $t = 8$ hours.
  \
  (b) $2 dot 30 + 3 dot 42 + 2 dot 50 + 1 dot 46 = 60 + 126 + 100 + 46 = 332$~#box[gallons].
  \
  (c) $500 + 349 = 849$~#box[gallons], approximately.]
]

#check("3.3", breakable: false)[
  Snow falls at the rate $s(t)$ inches per hour, with $t$ in hours.
  #vtable(([$t$ (hours)], [$0$], [$1$], [$3$], [$4$], [$6$]), ([$s(t)$], [$0.4$], [$1.0$], [$1.6$], [$1.2$], [$0.8$]))
  + What are the units of $integral_0^6 s(t) dif t$? What does it mean in this context?
  + Estimate $integral_0^6 s(t) dif t$ with a right Riemann sum and the four subintervals of the table.
  + Estimate $integral_0^6 s(t) dif t$ with a trapezoidal sum and the same subintervals.
  + At $t = 0$ there were $2$ inches of snow on the ground, and none melted. Use your answer to Problem 3 to estimate the depth at $t = 6$.
]

== The amount as an accumulation function

In Handout 6 you met accumulation functions $g(x) = integral_a^x f(t) dif t$. An amount with a known start and a known rate is exactly such a function:
$ A(x) = A(0) + integral_0^x r(t) dif t. $
By the Fundamental Theorem (part 1), $A'(x) = r(x)$: the rate of change of the amount at time $x$ is the rate inside the integral. Also $A''(x) = r'(x)$. So we can answer "how fast" questions without integrating at all.

On the AP exam, many of these questions use rates that you cannot integrate by hand. Then the calculator does the integral, and you write the set-up and the answer to three decimal places.

#example("3.6", [#calc Snow on a driveway])[
  #grid(columns: (1fr, 34%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  From $t = 0$ to $t = 6$ hours, snow falls on a driveway at the rate $f(t) = 6t e^(-t/2)$ cubic feet per hour. A small plow removes snow at the constant rate $p(t) = 2$ cubic feet per hour. At $t = 0$ there are $10$ cubic feet of snow on the driveway. Let $S(t)$ be the amount of snow at time $t$.
  (a) How much snow falls on the driveway from $t = 0$ to $t = 6$? #h(0.5em)
  (b) Is $S$ increasing or decreasing at $t = 5$? #h(0.5em)
  (c) Find $S(6)$. #h(0.5em)
  (d) At what time is the amount of snow greatest? What is the greatest amount?
  ], fig("p03_snow", width: 100%, caption: [Snow falling in (blue) and removed (red). They are equal at the two dots.]))

  #sol[ (a) $integral_0^6 6t e^(-t/2) dif t approx 19.220$~#box[cubic feet].
  \
  (b) $S'(5) = f(5) - p(5) = 30 e^(-2.5) - 2 approx 0.463 > 0$, so $S$ is increasing at $t = 5$.
  \
  (c) $S(6) = 10 + integral_0^6 (f(t) - 2) dif t approx 10 + 19.220 - 12 = 17.220$~#box[cubic feet].
  \
  (d) $S'(t) = f(t) - 2 = 0$ when $t approx 0.409$ and $t approx 5.666$ (calculator; store both values). Candidates:
  #vtable(([$t$], [$0$], [$0.409$], [$5.666$], [$6$]), ([$S(t)$], [$10$], [$9.620$], [$17.256$], [$17.220$]))
  The amount is greatest at $t approx 5.666$ hours, about $17.256$~#box[cubic feet]. (After that the plow removes snow faster than it falls.)]
]

#v(-6pt)
#check("3.4")[
  + The volume of water in a tank is $A(x) = 50 + integral_0^x (4t - t^2) dif t$ liters at $x$ minutes. Find $A'(3)$ with units and say what it means. Then find $A(3)$.
  + For the same tank, find $A''(3)$. Is the rate of change of the volume increasing or decreasing at $x = 3$?
  + #calc Oil leaks from a tank at the rate $L(t) = 20 e^(-0.3t)$ gallons per hour. How many gallons leak out during the first $5$ hours?
  + #calc A tank holds $100$ gallons at $t = 0$. Water enters at $E(t) = 15 + 5 sin t$ gallons per hour and leaves at $D(t) = 2t + 4$ gallons per hour, for $0 <= t <= 8$. Is the amount increasing or decreasing at $t = 6$? How much water is in the tank at $t = 8$?
]

#warnbox[
  - *Forgetting the starting amount.* $integral_0^t r(s) dif s$ is the *change* in the amount. The amount is the starting amount plus this change.
  - *Wrong units.* The integral of gallons per hour over hours is *gallons*, not gallons per hour. The units of $A'(t)$ are a rate; the units of $A(t)$ and of the integral are an amount.
  - *Mixing up "the amount is increasing" with "the rate is increasing".* The amount increases when in $>$ out, even if both rates are going down.
  - *Skipping endpoints* in the Candidates Test. The greatest or least amount can be at $t = 0$ or at the last time.
  - *Vague meaning sentences.* Name the quantity with units, the action, and the time interval with units.
]

#practice(3)[
  + Water flows out of a pipe at the rate $R(t)$ gallons per minute, with $t$ in minutes. What are the units of $integral_0^10 R(t) dif t$? What does it mean?
  + People enter a store at the rate $r(t) = 50 + 10t$ people per hour. How many people enter from $t = 0$ to $t = 4$ hours?
  + The population of a town is $P(t)$ people, with $t$ in years. Explain the meaning of $integral_5^10 P'(t) dif t = -300$.
  + Air is pumped into a balloon at the rate $r(t) = 3t^2$ cubic inches per second. The balloon holds $20$ cubic inches at $t = 0$. How much air is in it at $t = 2$?
  + *Find the error.* A tank holds $50$ gallons at $t = 0$, and water flows in at the rate $r(t)$ gallons per hour. A student finds $integral_0^4 r(t) dif t = 30$ and says, "The tank holds $30$ gallons at $t = 4$." Explain the error and give the correct amount.
  + A colony of bacteria grows at the rate $300 e^(0.2t)$ bacteria per hour. There are $2000$ bacteria at $t = 0$. Find the number of bacteria at $t = 5$. Give the exact value, then round to a whole number.
  + Water enters a tank at $8$ liters per minute and leaves at $display(t^2/2)$ liters per minute, for $0 <= t <= 6$. The tank holds $20$ liters at $t = 0$. (a) Is the amount increasing or decreasing at $t = 5$? (b) How much water is in the tank at $t = 6$? (c) Find the greatest amount of water on $[0, 6]$.
  + #block(breakable: false)[Cars pass a toll booth at the rate $c(t)$ cars per minute.
    #vtable(([$t$ (minutes)], [$0$], [$5$], [$10$], [$20$], [$30$]), ([$c(t)$], [$12$], [$18$], [$20$], [$14$], [$8$]))
    Estimate $integral_0^30 c(t) dif t$ with (a) a left Riemann sum and (b) a trapezoidal sum, both with the four subintervals of the table. (c) Explain the meaning of the integral.]
  + #block(breakable: false)[Oil leaks from a tank at the rate $r(t)$ gallons per hour.
    #vtable(([$t$ (hours)], [$0$], [$1$], [$3$], [$5$], [$6$]), ([$r(t)$], [$10$], [$9$], [$7.5$], [$6.6$], [$6.4$]))
    Use a midpoint Riemann sum with three subintervals of equal length to estimate the gallons that leak from $t = 0$ to $t = 6$.]
  + The number of people at a party $x$ hours after 6 p.m. is $P(x) = 120 + integral_0^x (32 - 4t) dif t$, for $0 <= x <= 10$. (a) Find $P'(2)$ and explain its meaning. (b) When is the number of people greatest, and how many are there then?
  + The temperature of a room changes at the rate $T'(t) = 2 cos(display((pi t)/12))$ degrees Fahrenheit per hour, with $T(0) = 60$. (a) Find $T(6)$. (b) Find $integral_0^12 T'(t) dif t$ and explain what it says about $T(12)$.
  + *AP style.* #calc Water flows into a pond at the rate $F(t) = 25 e^(-0.1t) + 10$ gallons per hour and drains at the rate $D(t) = 2t + 8$ gallons per hour, for $0 <= t <= 10$. The pond holds $200$ gallons at $t = 0$. (a) How many gallons flow in from $t = 0$ to $t = 10$? (b) Is the amount increasing or decreasing at $t = 5$? Give a reason. (c) At what time is the amount greatest? What is the greatest amount? (d) How much water is in the pond at $t = 10$?
  + #block(breakable: false)[*AP style.* People enter a park at the rate $E(t)$ people per hour, given in the table, and leave at the rate $L(t) = 15t$ people per hour, for $0 <= t <= 8$. There are $100$ people in the park at $t = 0$.
    #vtable(([$t$ (hours)], [$0$], [$2$], [$4$], [$6$], [$8$]), ([$E(t)$], [$40$], [$70$], [$90$], [$80$], [$50$]))
    (a) Use a trapezoidal sum with four subintervals to estimate $integral_0^8 E(t) dif t$, and explain its meaning. (b) How many people leave from $t = 0$ to $t = 8$? (c) Estimate the number of people in the park at $t = 8$. (d) Is the number of people increasing or decreasing at $t = 4$? Give a reason.]
]
