#import "tpl.typ": *

#lesson(5, [Rates of Change in Other Contexts], [Goal: use derivatives as rates in economics, science, and flow problems, and interpret them.])

== Economics: marginal cost, revenue, and profit

A company makes and sells $x$ items. Three functions, all in dollars, describe its money: the *cost* $C(x)$ to make $x$ items, the *revenue* $R(x)$ taken in from selling them, and the *profit* $P(x) = R(x) - C(x)$.

Their derivatives are called *marginal* cost, *marginal* revenue, and *marginal* profit. Each is measured in *dollars per item*.

#keybox(title: "Marginal cost")[
  For a small step of one item, the change in cost is close to the derivative:
  $ C(x + 1) - C(x) approx C'(x). $
  So $C'(x)$ is about the extra cost of making *one more item* after $x$ items. The same idea holds for $R'(x)$ and $P'(x)$.
]

Why does this work? The difference $C(x + 1) - C(x)$ is the average rate of change over an interval of length $1$. When that interval is short compared with $x$, the average rate is close to the instantaneous rate.

#example("5.1", [Marginal cost])[
  It costs $C(x) = 1500 + 4x + 0.01x^2$ dollars to make $x$ chairs. Find $C'(100)$ and interpret it. Then compare it with $C(101) - C(100)$.

  #sol[ $C'(x) = 4 + 0.02x$, so $C'(100) = 6$ dollars per chair. When 100 chairs have been made, the cost is increasing at 6 dollars per chair: the 101st chair costs about 6 dollars.
  \
  The exact change is $C(101) - C(100) = 2006.01 - 2000 = 6.01$ dollars, very close to $C'(100)$.]
]

#example("5.2", [Marginal profit])[
  The chairs in Example 5.1 sell with revenue $R(x) = 20x - 0.01x^2$ dollars, for $0 <= x <= 1000$. Find the profit $P(x)$, then find $P'(300)$ and $P'(500)$ and interpret them.

  #sol[ $P(x) = R(x) - C(x) = 16x - 0.02x^2 - 1500$, so $P'(x) = 16 - 0.04x$.
  \
  $P'(300) = 4$: at 300 chairs, profit is increasing at 4 dollars per chair. One more chair adds about 4 dollars of profit.
  \
  $P'(500) = -4$: at 500 chairs, one more chair *lowers* the profit by about 4 dollars.]
]

#check("5.1")[
  + It costs $C(x) = 500 + 12x + 0.05x^2$ dollars to make $x$ lamps. Find $C'(40)$ and interpret it.
  + For the same $C$, find $C(41) - C(40)$ and compare it with $C'(40)$.
  + The revenue from selling $x$ lamps is $R(x) = 30x - 0.01x^2$ dollars. Find $R'(200)$ with units and interpret it.
  + Using $C$ and $R$ above, find the marginal profit $P'(x)$. Find $P'(100)$ and $P'(200)$ and say what each means.
]

== Science: growth, cooling, and concentration

In science, the derivative of a quantity with respect to time is its rate of growth or decay. The units are always "units of the quantity per unit of time".

*Growth.* A culture of bacteria has $P(t) = 500 e^(0.2t)$ cells after $t$ hours. Then $P'(t) = 100 e^(0.2t)$ cells per hour. Notice that $P'(t) = 0.2 P(t)$: the larger the culture, the faster it grows.

#example("5.3", [A cooling cup of tea])[
  A cup of tea has temperature $T(t) = 20 + 70e^(-0.1t)$~°C, $t$ minutes after it is poured. Find $T'(0)$ and $T'(10)$ and interpret them.

  #sol[ $T'(t) = 70e^(-0.1t) dot (-0.1) = -7e^(-0.1t)$.
  \
  $T'(0) = -7$: when the tea is poured, its temperature is decreasing at 7~°C per minute.
  \
  $T'(10) = -7e^(-1) approx -2.58$: at $t = 10$ minutes, the temperature is decreasing at about 2.58~°C per minute.
  \
  The tea cools fast at first and then more slowly. As $t$ grows, $T(t)$ gets close to $20$~°C, the room temperature.]
]

#example("5.4", [When is the medicine level rising?])[
  The concentration of a medicine in a patient's blood is $C(t) = display((5t)/(t^2 + 4))$ mg per liter, $t$ hours after a dose. Find $C'(1)$ and $C'(4)$. When is the concentration rising, and when is it falling?

  #sol[ By the Quotient Rule,
  $ C'(t) = (5(t^2 + 4) - 5t dot 2t)/(t^2 + 4)^2 = (5(4 - t^2))/(t^2 + 4)^2. $
  $C'(1) = display(15/25) = 0.6$ #box[mg/L] per hour, and $C'(4) = display(-60/400) = -0.15$ #box[mg/L] per hour.
  \
  The bottom is always positive, so the sign of $C'$ is the sign of $4 - t^2$. The concentration rises for $0 <= t < 2$ and falls for $t > 2$. It is highest at $t = 2$ hours.]
]

#fig("k05_conc", width: 58%, caption: [$C(t) = display((5t)/(t^2 + 4))$ rises while $C' > 0$ and falls while $C' < 0$.])

#check("5.2")[
  + A colony has $P(t) = 200e^(0.3t)$ bacteria after $t$ hours. Find $P'(0)$ and interpret it.
  + For the same colony, show that $P'(t) = 0.3 P(t)$. What does this say about how fast a large colony grows?
  + A bowl of soup has temperature $T(t) = 25 + 60e^(-0.2t)$~°C after $t$ minutes. Find $T'(5)$ and interpret it.
  + A drug has concentration $C(t) = display((8t)/(t^2 + 9))$ mg per liter after $t$ hours. Find $C'(1)$. For which $t$ is the concentration rising?
  + A balloon has volume $V(r) = display(4/3) pi r^3$ cm#super[3] when its radius is $r$ cm. Find $V'(3)$ and interpret it.
]

== Flow: rate in and rate out

Water flows into a tank at a rate $R(t)$ and drains out at a rate $D(t)$, both in gallons per hour. Let $A(t)$ be the amount of water in the tank. The amount changes by what comes in minus what goes out:

#keybox(title: "Rate in minus rate out")[
  $ A'(t) = R(t) - D(t). $
  - If $R(t) > D(t)$, then $A'(t) > 0$: the amount is *increasing*.
  - If $R(t) < D(t)$, then $A'(t) < 0$: the amount is *decreasing*.

  Compare the *values* of $R$ and $D$, not their slopes.
]

#example("5.5", [Is the tank filling or emptying?])[
  For $0 <= t <= 8$ hours, water enters a tank at $R(t) = 20 + 8t - t^2$ gallons per hour and leaves at $D(t) = 4t + 8$ gallons per hour. Is the amount of water increasing or decreasing at $t = 3$? At $t = 7$? When is the amount increasing?

  #sol[ $A'(t) = R(t) - D(t) = 12 + 4t - t^2$.
  \
  At $t = 3$: $R(3) = 35$ and $D(3) = 20$, so $A'(3) = 15$. The amount of water is increasing at 15 gallons per hour.
  \
  At $t = 7$: $R(7) = 27$ and $D(7) = 36$, so $A'(7) = -9$. The amount is decreasing at 9 gallons per hour.
  \
  $12 + 4t - t^2 = -(t - 6)(t + 2)$ is positive for $0 <= t < 6$ and negative for $6 < t <= 8$. The amount increases for $0 <= t < 6$ and decreases after that, so it is greatest at $t = 6$ hours.]
]

#fig("k05_flow", width: 60%, caption: [Where the rate in is above the rate out, the amount of water rises. The curves cross at $t = 6$.])

== The second derivative in context

The second derivative is the rate at which the rate changes. In context it answers questions like "is the population growing *faster* or *slower*?"

#keybox(title: "Reading the signs of the first and second derivatives")[
  #align(center, table(
    columns: (auto, auto, auto),
    align: (center + horizon, center + horizon, left + horizon),
    inset: (x: 9pt, y: 6pt),
    stroke: 0.5pt + rgb("#9aa7b4"),
    fill: (x, y) => if y == 0 { accent-light } else { none },
    [$f'$], [$f''$], [*In words*],
    [$+$], [$+$], [increasing, and faster and faster],
    [$+$], [$-$], [increasing, but more and more slowly],
    [$-$], [$-$], [decreasing, and faster and faster],
    [$-$], [$+$], [decreasing, but more and more slowly],
  ))
]

#example("5.6", [Faster or slower?])[
  (a) For the bacteria $P(t) = 500e^(0.2t)$, find $P''(0)$ and interpret it. Is the culture growing faster or slower as time goes on?
  (b) For the tea in Example 5.3, is the tea cooling faster or more slowly as time goes on?

  #sol[ (a) $P'(t) = 100e^(0.2t)$ and $P''(t) = 20e^(0.2t)$, so $P''(0) = 20$. At $t = 0$, the growth rate of the culture is increasing at 20 cells per hour per hour. Since $P' > 0$ and $P'' > 0$ for all $t$, the culture grows faster and faster.
  \
  (b) $T'(t) = -7e^(-0.1t) < 0$ and $T''(t) = 0.7e^(-0.1t) > 0$. The temperature decreases, but more and more slowly: the rate climbs toward $0$.]
]

#check("5.3")[
  Problems 1 to 3: water enters a tank at $R(t) = 40 - t^2$ liters per minute and leaves at $D(t) = 6t$ liters per minute, for $0 <= t <= 6$.
  + Is the amount of water increasing or decreasing at $t = 2$? At what rate?
  + Is the amount increasing or decreasing at $t = 5$? At what rate?
  + On what interval is the amount of water increasing?
  + A lake has $P(t) = 1000 + 50t^2 - t^3$ fish after $t$ months, $0 <= t <= 30$. At $t = 10$ and at $t = 25$, is the population growing faster or more slowly?
  + $D(t)$ is the depth of snow on a roof $t$ hours after sunrise. At $t = 3$, $D'(3) < 0$ and $D''(3) < 0$. Describe what is happening in words.
]

#warnbox[
  - *Marginal cost is not total cost.* $C'(100) = 6$ means the next item costs about 6 dollars, not that 100 items cost 6 dollars.
  - *Dropping the sign of a rate.* $T'(10) approx -2.58$~°C per minute means the temperature is *decreasing* at 2.58~°C per minute.
  - *Comparing slopes in a flow problem.* Whether the amount rises depends on $R(t) - D(t)$, the rates themselves, not on $R'(t)$ and $D'(t)$.
  - *Mixing up "growing" and "growing faster".* $P' > 0$ means the population is growing. $P'' > 0$ means its growth rate is going up.
  - *Wrong units for a second derivative.* $P''(t)$ for cells and hours is in cells per hour per hour.
]

#practice(5)[
  + It costs $C(x) = 800 + 10x + 0.02x^2$ dollars to make $x$ bikes. Find $C'(50)$ and interpret it.
  + For the same $C$, find $C(51) - C(50)$ and compare it with $C'(50)$.
  + The revenue from selling $x$ bikes is $R(x) = 45x - 0.03x^2$ dollars. Find $R'(300)$ and interpret it.
  + Using $C$ and $R$ from Problems 1 and 3, find $P'(x)$. Find $P'(400)$ and interpret it. For what $x$ is $P'(x) = 0$?
  + A culture has $N(t) = 1200e^(0.05t)$ cells after $t$ hours. Find $N'(0)$ and $N'(20)$, with units.
  + A pie comes out of the oven. Its temperature is $T(t) = 70 + 130e^(-0.05t)$~°F after $t$ minutes. Find $T'(0)$ and interpret it. Is the size of $T'(20)$ larger or smaller than the size of $T'(0)$? What does that mean?
  + A drug has concentration $C(t) = 20t e^(-0.5t)$ mg per liter after $t$ hours. Find $C'(t)$. When is the concentration rising, and when is it falling? Find $C'(4)$ with units.
  + Oil spreads in a circle. The area of the spill is $A(r) = pi r^2$ square meters when the radius is $r$ meters. Find $A'(5)$ and interpret it.
  + The pressure of a gas is $P(V) = display(600/V)$ kilopascals (kPa) when its volume is $V$ liters. Find $P'(20)$ and interpret it.
  #block(breakable: false)[
  Problems 10 to 12: water enters a tank at $R(t) = 30 + 2t$ gallons per minute and leaves at $D(t) = t^2 + 6$ gallons per minute, for $0 <= t <= 10$.
  #set enum(start: 10)
  + Is the amount of water increasing or decreasing at $t = 4$? At $t = 7$? Give the rates.
  + On what interval is the amount increasing? At what time is the amount of water greatest?
  + Find $A''(4)$, where $A(t)$ is the amount of water. Interpret it.
  ]
  #set enum(start: 13)
  + A herd has $P(t) = 400 + 36t^2 - t^3$ deer after $t$ years, $0 <= t <= 20$. At $t = 4$ and at $t = 16$, is the herd growing, and is it growing faster or more slowly?
  + Cars enter a garage at a rate $E(t)$ and leave at a rate $L(t)$, both in cars per hour, $t$ hours after it opens. $E$ is differentiable.
    #vtable(
      ([$t$ (hours)], [$0$], [$1$], [$3$], [$4$]),
      ([$E(t)$ (#box[cars/hr])], [$60$], [$90$], [$120$], [$100$]),
      ([$L(t)$ (#box[cars/hr])], [$20$], [$40$], [$130$], [$150$]),
    )
    (a) Is the number of cars in the garage increasing or decreasing at $t = 1$? At $t = 3$? Give the rates.
    (b) Estimate $E'(2)$. Give units and interpret it.
  + A baked potato cools so that its temperature $T(t)$, in~°C, satisfies $T'(t) = -0.2(T(t) - 25)$, with $t$ in minutes. At $t = 0$ its temperature is $200$~°C.
    (a) Find $T'(0)$ with units and interpret it.
    (b) Find $T'$ at the moment when $T = 100$~°C. Is the potato cooling faster at the start or at that later moment?
]
