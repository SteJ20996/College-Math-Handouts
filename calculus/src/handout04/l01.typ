#import "tpl.typ": *

#lesson(1, [The Derivative as a Rate of Change], [Goal: read $f'(a)$ as an instantaneous rate, give it units, and explain it in a sentence about the situation.])

== Average rate and instantaneous rate

In Handout 2 the derivative was the slope of a tangent line. In a real situation, the same number is a *rate*: it tells how fast one quantity changes when another one changes. There are two kinds of rate. The *average* rate looks at a whole interval. The *instantaneous* rate looks at one moment.

#defbox(title: "Two kinds of rate")[
  *Average rate of change* of $f$ on $[a, b]$: #h(4pt) $display((f(b) - f(a))/(b - a))$. It is the slope of the *secant line* through $(a, f(a))$ and $(b, f(b))$.

  *Instantaneous rate of change* of $f$ at $x = a$: the derivative $f'(a)$. It is the slope of the *tangent line* at $x = a$.

  Both rates have the same units: *output units per input unit*.
]

#grid(columns: (1fr, 46%), column-gutter: 14pt, align: horizon,
  [The graph shows the temperature $H(t)$ of a cup of coffee, in degrees Fahrenheit (°F), $t$ minutes after it is poured.

  The coffee cools, so both slopes are negative. The secant line gives the average rate over the first 20 minutes. The tangent line gives the rate at the single moment $t = 10$.],
  fig("k01_coffee", width: 100%, caption: [Coffee temperature $H(t)$ with a secant line and the tangent line at $t = 10$.]),
)

#example("1.1", [Average rate versus instantaneous rate])[
  An oven heats up. Its temperature is $T(t) = 70 + 40t - 2t^2$~°F, $t$ minutes after it is turned on, for $0 <= t <= 10$.
  (a) Find the average rate of change of $T$ on $[0, 5]$.
  (b) Find $T'(5)$.
  (c) Compare the two answers.

  #sol[ (a) $T(0) = 70$ and $T(5) = 220$, so the average rate is $display((220 - 70)/(5 - 0)) = 30$~°F per minute.
  \
  (b) $T'(t) = 40 - 4t$, so $T'(5) = 20$~°F per minute.
  \
  (c) At the moment $t = 5$, the oven warms more slowly than its average over the first 5 minutes. The heating is slowing down.]
]

#check("1.1")[
  + Find the average rate of change of $f(x) = x^2 + 3x$ on $[1, 4]$.
  + For the same $f$, find the instantaneous rate of change at $x = 2$.
  + A rock falls $s(t) = 16t^2$ feet in $t$ seconds. Find its average speed on $[1, 3]$ and its speed at $t = 3$.
  + A tank holds $V(t) = 500 - 20t + 0.2t^2$ liters after $t$ minutes. Find the average rate of change of $V$ on $[0, 10]$ and $V'(10)$, with units.
]

== Units of $f$, $f'$, and $f''$

The units of a derivative come straight from the difference quotient. In $display((f(b) - f(a))/(b - a))$, the top is in output units and the bottom is in input units. The second derivative is the rate of change of $f'$, so it adds one more "per input unit".

#keybox(title: "Units")[
  Suppose $f(x)$ is measured in *output units* and $x$ in *input units*. Then
  - $f'(x)$ is in *output units per input unit*;
  - $f''(x)$ is in *output units per input unit per input unit*.
]

#example("1.2", [Naming the units])[
  Give the units of the first and second derivative.
  (a) $h(t)$ is the height of a rocket in meters, $t$ seconds after launch.
  (b) $C(x)$ is the cost in dollars to print $x$ shirts.
  (c) $P(t)$ is the number of people in a town, $t$ years after 2020.

  #sol[ (a) $h'(t)$: meters per second. $h''(t)$: meters per second per second (#box[m/s]#super[2]).
  \
  (b) $C'(x)$: dollars per shirt. $C''(x)$: dollars per shirt per shirt.
  \
  (c) $P'(t)$: people per year. $P''(t)$: people per year per year.]
]

#check("1.2")[
  + $A(t)$ is the number of acres burned by a forest fire $t$ hours after it starts. Give the units of $A'(t)$.
  + $G(m)$ is the gallons of gas left in a car's tank after $m$ miles of driving. Give the units of $G'(m)$. Is it positive or negative?
  + $T(t)$ is a temperature in degrees Celsius, $t$ hours after noon. Give the units of $T''(t)$.
  + $v(t)$ is the velocity of a cart in meters per second, $t$ seconds after it starts. Give the units of $v'(t)$.
  + $h(r)$ is the height in cm of a can of fixed volume with radius $r$ cm. Give the units of $h'(r)$.
]

== Writing an interpretation sentence

On the AP exam you are often asked to "interpret" a value such as $W'(5) = -3$. A number alone is not enough. Write one sentence about the situation.

#keybox(title: "A good interpretation sentence has four parts")[
  + *When:* the input value with its unit ("At $t = 5$ minutes, ...").
  + *What:* the quantity, named in the words of the problem ("the amount of water in the tank").
  + *Which way:* increasing or decreasing (from the sign of the rate).
  + *How fast:* the size of the rate, with units ("at a rate of 3 gallons per minute").
]

#example("1.3", [Value, rate, and average rate])[
  $W(t)$ is the number of gallons of water in a tank $t$ minutes after a drain is opened. Interpret each statement.
  (a) $W(5) = 40$ #h(1em) (b) $W'(5) = -3$ #h(1em) (c) $display((W(10) - W(0))/(10 - 0)) = -3.2$

  #sol[ (a) At $t = 5$ minutes, the tank holds 40 gallons of water.
  \
  (b) At $t = 5$ minutes, the amount of water in the tank is decreasing at a rate of 3 gallons per minute.
  \
  (c) Over the first 10 minutes, the amount of water in the tank decreased at an average rate of 3.2 gallons per minute.]
]

#example("1.4", [Interpreting a second derivative])[
  $T(t)$ is the temperature in~°F outside a school, $t$ hours after midnight. Interpret $T'(6) = 2$ and $T''(6) = -0.5$.

  #sol[ $T'(6) = 2$: At $t = 6$ hours, the temperature is increasing at a rate of 2~°F per hour.
  \
  $T''(6) = -0.5$: At $t = 6$ hours, the rate at which the temperature is changing is decreasing at 0.5~°F per hour per hour. The air is still warming, but more slowly.]
]

The input does not have to be time. Then the "when" part names the input value in its own units.

#example("1.5", [When the input is a distance])[
  $T(d)$ is the time in minutes it takes a cyclist to ride the first $d$ miles of a race. Interpret $T'(12) = 4$.

  #sol[ When the cyclist has ridden 12 miles, the time is increasing at a rate of 4 minutes per mile. So the next mile takes about 4 minutes. That is a speed of about $display(1/4)$ mile per minute, or 15 miles per hour.]
]

#check("1.3")[
  + $P(t)$ is the number of people at a fair $t$ hours after 9 AM. Interpret $P'(2) = 150$.
  + $h(t)$ is the height in centimeters of a burning candle after $t$ hours. Interpret $h'(3) = -1.5$.
  + $D(t)$ is the distance in miles a bus has traveled after $t$ hours. Explain the difference between $D(2) = 110$ and $D'(2) = 60$.
  + $R(t)$ is the rate of rainfall in inches per hour, $t$ hours after a storm starts. Interpret $R'(2) = -0.3$.
  + $f(x)$ is the time in seconds needed to download the first $x$ megabytes of a file. Interpret $f'(50) = 0.25$, and give the download speed at that moment.
]

#warnbox[
  - *Giving the units of $f$ instead of $f'$.* If $W$ is in gallons and $t$ in minutes, $W'(5)$ is in *gallons per minute*, not gallons.
  - *Saying "the amount is 3".* $W'(5) = -3$ does not say the tank holds 3 gallons. It says the amount is *changing* by 3 gallons per minute.
  - *Mixing average and instantaneous rates.* $f'(a)$ is the rate at one moment. A difference quotient over $[a, b]$ is an average over the whole interval.
  - *Forgetting the time stamp.* "The water is decreasing at 3 gallons per minute" is not complete. Say *when*: "At $t = 5$ minutes, ..."
  - *Dropping the sign.* Use the sign to choose "increasing" or "decreasing", then give the size of the rate as a positive number.
]

#practice(1)[
  + Find the average rate of change of $f(x) = x^3$ on $[1, 3]$ and the instantaneous rate of change at $x = 2$.
  + Find the average rate of change of $g(x) = sqrt(x)$ on $[1, 9]$ and the value $g'(4)$. What do you notice?
  + A ball is thrown up. Its height is $h(t) = 48t - 16t^2$ feet after $t$ seconds. Find the average velocity on $[0, 1]$, and find $h'(1)$ and $h'(2)$. What does the sign of $h'(2)$ tell you?
  + $B(t)$ is the number of bushels of corn harvested on a farm after $t$ days. Give the units of $B'(t)$ and of $B''(t)$.
  + $S(p)$ is the number of tickets sold when the price is $p$ dollars. Give the units of $S'(p)$. Would you expect $S'(p)$ to be positive or negative? Explain.
  + $V(t)$ is the number of liters of water in a pool $t$ hours after it starts to drain. Interpret $V'(10) = -2.5$.
  + $F(t)$ is the number of followers of a club's web page $t$ days after it opens. Interpret $F(30) = 4200$ and $F'(30) = 50$.
  + $E(t)$ is the elevation in feet of a hiker $t$ hours after the hike starts. Interpret $E'(4) = 300$ and $E''(4) = -80$.
  + The area of a patch of algae on a pond is $A(t)$ square meters after $t$ days, with $A(0) = 2$, $A(4) = 5$, and $A(10) = 14$. Find the average rate of change of $A$ on $[0, 10]$ and interpret it in a sentence.
  + $P(t)$ is the number of birds on an island after $t$ years. A student says, "$P'(3) = 20$ means there are 20 birds on the island at $t = 3$." Explain the mistake and write a correct sentence.
  + $f(v)$ is the time in seconds a car needs to speed up from rest to $v$ miles per hour. Interpret $f'(40) = 0.5$. At that moment, about how fast is the speed increasing?
  + A snowball melts. Its volume is $V(t) = display(4/3) pi (6 - 0.5t)^3$ cm#super[3] after $t$ hours, $0 <= t <= 12$. Find $V'(4)$ and interpret it.
  + The depth of water in a tank is $H(t)$ feet, $t$ hours after a pump starts. We know $H(2) = 6$, $H'(2) = -0.4$, and $H''(2) = 0.1$.
    (a) Interpret each of the three values.
    (b) At $t = 2$, is the water level falling faster and faster or more and more slowly? Explain.
  + The temperature in a greenhouse is $G(t) = 60 + 6t - 0.5t^2$~°F, $t$ hours after 6 AM, for $0 <= t <= 12$.
    (a) Find the average rate of change of $G$ on $[0, 4]$.
    (b) Find $G'(4)$ and interpret it.
    (c) Find $G''(4)$ with its units and interpret it.
    (d) At what time of day is the temperature changing at the rate found in part (a)?
]
