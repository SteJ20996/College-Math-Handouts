#import "tpl.typ": *

#lesson(6, [Related Rates: The Idea], [Goal: differentiate an equation with respect to time and use one known rate to find another.])

== Everything changes with time

When you blow up a balloon, its radius $r$ and its volume $V$ both grow as time passes. Each one is a function of time $t$, even if we never write a formula for it. The two rates $display((d r)/(d t))$ and $display((d V)/(d t))$ are linked, because $V$ and $r$ are linked by an equation.

A *related rates* problem gives you one rate and asks for another. The tool is implicit differentiation from Handout 3, done with respect to $t$ instead of $x$.

To differentiate $r^2$ with respect to $t$, use the Chain Rule. The outside is "square" and the inside is $r$, which depends on $t$:
$ d/(d t) [r^2] = 2r dot (d r)/(d t). $
Each time you differentiate a changing quantity, its own rate comes out as a factor. A constant, such as $pi$ or a fixed length, has rate $0$.

#keybox(title: "Differentiating with respect to time")[
  Treat every changing quantity as a function of $t$. For example,
  $ d/(d t) [x^n] = n x^(n - 1) (d x)/(d t), #h(2em) d/(d t) [x y] = x (d y)/(d t) + y (d x)/(d t). $
  The second one is the Product Rule. The result is an equation that links the rates.
]

#example("6.1", [Differentiate with respect to $t$])[
  Differentiate each equation with respect to $t$.
  \
  (a) $A = pi r^2$ #h(2em) (b) $V = s^3$ #h(2em) (c) $x y = 12$ #h(2em) (d) $x^2 + y^2 = 25$

  #sol[ (a) $display((d A)/(d t) = 2 pi r (d r)/(d t))$. #h(1em) (b) $display((d V)/(d t) = 3 s^2 (d s)/(d t))$.
  \
  (c) Product Rule on the left; the derivative of $12$ is $0$: #h(3pt) $display(x (d y)/(d t) + y (d x)/(d t) = 0)$.
  \
  (d) $display(2x (d x)/(d t) + 2y (d y)/(d t) = 0)$.]
]

#check("6.1")[
  Differentiate each equation with respect to $t$.
  + $y = x^3$
  + $A = s^2$ #h(1em) (area of a square with side $s$)
  + $C = 2 pi r$ #h(1em) (circumference of a circle)
  + $V = display(4/3) pi r^3$ #h(1em) (volume of a sphere)
  + $x^2 + y^2 = 100$
]

== One rate gives another

After you differentiate, put in the numbers you know for that moment, and solve for the rate you want.

#example("6.2", [A point on a circle])[
  A point moves on the circle $x^2 + y^2 = 25$. When the point is at $(3, 4)$, its $x$-coordinate is increasing at $3$ units per second. How fast is its $y$-coordinate changing at that moment?

  #sol[ We know $display((d x)/(d t) = 3)$ and want $display((d y)/(d t))$. Differentiate with respect to $t$:
  $ 2x (d x)/(d t) + 2y (d y)/(d t) = 0. $
  Now substitute $x = 3$, $y = 4$, and $display((d x)/(d t) = 3)$:
  $ 2(3)(3) + 2(4) (d y)/(d t) = 0 quad => quad 18 + 8 (d y)/(d t) = 0 quad => quad (d y)/(d t) = -9/4. $
  The $y$-coordinate is decreasing at $display(9/4)$ units per second. The point is moving down.]
]

#check("6.2")[
  + $y = x^2$ and $display((d x)/(d t) = 3)$. Find $display((d y)/(d t))$ when $x = 4$.
  + $y = 2x^3 - x$ and $display((d x)/(d t) = -2)$. Find $display((d y)/(d t))$ when $x = 1$.
  + $x^2 + y^2 = 169$ and $display((d y)/(d t) = -1)$. Find $display((d x)/(d t))$ at the point $(5, 12)$.
  + $x y = 6$ and $display((d x)/(d t) = 3)$. Find $display((d y)/(d t))$ when $x = 2$.
  + $y = sqrt(x)$ and $display((d y)/(d t) = 2)$. Find $display((d x)/(d t))$ when $x = 9$.
]

== A plan for word problems

Word problems use the same idea. A plan keeps the steps in order.

#keybox(title: "Related rates in six steps")[
  + *Draw and label.* Draw a picture. Give a letter to each quantity that changes. Write fixed numbers on the picture.
  + *List the rates.* Write the rate you know and the rate you want as derivatives, with units. A quantity that is *decreasing* has a *negative* rate.
  + *Write an equation* that links the variables: an area or volume formula, the Pythagorean theorem, and so on.
  + *Differentiate* both sides with respect to $t$.
  + *Substitute* the numbers for the moment in the question. Do this only *after* differentiating.
  + *Answer in a sentence* with units, and say whether the quantity is increasing or decreasing.
]

#example("6.3", [A ripple in a pond])[
  #grid(columns: (1fr, 27%), column-gutter: 12pt, align: horizon, [
  A stone dropped into a pond makes a circular ripple. The radius grows at $3$~#box[ft/s]. How fast is the area inside the ripple growing when the radius is $10$~ft?

  #sol[ *Rates.* Known: $display((d r)/(d t) = 3)$~#box[ft/s]. Wanted: $display((d A)/(d t))$ when $r = 10$.
  \
  *Equation.* $A = pi r^2$. #h(1em) *Differentiate.* $display((d A)/(d t) = 2 pi r (d r)/(d t))$.
  \
  *Substitute.* $display((d A)/(d t) = 2 pi (10)(3) = 60 pi approx 188.5)$.
  \
  *Answer.* When $r = 10$~ft, the area grows at $60 pi approx 188.5$~#box[ft#super[2]/s].]
  ], fig("k06_ripple", width: 100%, caption: [The radius $r$ grows, so the area $A$ inside the ripple grows too.]))
]

#example("6.4", [Filling a balloon])[
  Air is pumped into a spherical balloon at $100$~#box[cm#super[3]/s]. How fast is the radius growing when the radius is (a) $5$~cm, #h(0.5em) (b) $10$~cm?

  #sol[ Known: $display((d V)/(d t) = 100)$. Wanted: $display((d r)/(d t))$. The equation is $V = display(4/3) pi r^3$, so $display((d V)/(d t) = 4 pi r^2 (d r)/(d t))$.
  \
  (a) $display(100 = 4 pi (25) (d r)/(d t) = 100 pi (d r)/(d t))$, so $display((d r)/(d t) = 1/pi approx 0.318)$~#box[cm/s].
  \
  (b) $display(100 = 4 pi (100) (d r)/(d t))$, so $display((d r)/(d t) = 1/(4 pi) approx 0.0796)$~#box[cm/s].
  \
  The air flows in at the same rate, but a bigger balloon has more surface to spread it over, so the radius grows more slowly.]
]

#example("6.5", [A melting ice cube])[
  The edge of an ice cube shrinks at $0.5$~#box[cm/min] as it melts. When the edge is $4$~cm, how fast are (a) the volume and (b) the surface area changing?

  #sol[ The edge $s$ is decreasing, so $display((d s)/(d t) = -0.5)$~#box[cm/min].
  \
  (a) $V = s^3$, so $display((d V)/(d t) = 3 s^2 (d s)/(d t) = 3(16)(-0.5) = -24)$. The volume is decreasing at $24$~#box[cm#super[3]/min].
  \
  (b) $S = 6 s^2$, so $display((d S)/(d t) = 12 s (d s)/(d t) = 12(4)(-0.5) = -24)$. The surface area is decreasing at $24$~#box[cm#super[2]/min].]
]

#check("6.3")[
  + The side of a square grows at $2$~#box[in/s]. How fast is the area growing when the side is $6$ in?
  + The radius of a circle grows at $0.5$~#box[m/min]. How fast is the circumference growing? Does the answer depend on the radius?
  + The area of a circle grows at $10$~#box[cm#super[2]/s]. How fast is the radius growing when $r = 5$~cm?
  + A spherical balloon leaks, and its radius shrinks at $0.2$~#box[cm/s]. How fast is the volume changing when $r = 10$~cm?
  + The volume of a cube grows at $12$~#box[cm#super[3]/s]. How fast is the edge growing when the edge is $2$~cm?
]

#warnbox[
  - *Substituting before differentiating.* If you put $r = 10$ into $A = pi r^2$ first, you get $A = 100 pi$, a constant, and its derivative is $0$. Differentiate first, then substitute.
  - *Wrong sign.* "Shrinks", "leaks", "drains", and "falls" mean the rate is negative. Write $display((d s)/(d t) = -0.5)$, not $0.5$.
  - *Missing units.* A rate has units of the quantity per unit of time: #box[cm#super[3]/s] for volume, #box[cm#super[2]/s] for area, #box[cm/s] for length.
  - *Mixing up the rates.* In the balloon, $100$~#box[cm#super[3]/s] is $display((d V)/(d t))$, not $display((d r)/(d t))$. Read the units: cm#super[3] means volume.
]

#practice(6)[
  + $y = 4x^2 - x$ and $display((d x)/(d t) = 2)$. Find $display((d y)/(d t))$ when $x = 3$.
  + $x^2 + y^2 = 25$ and $display((d y)/(d t) = 6)$. Find $display((d x)/(d t))$ at the point $(4, 3)$.
  + $x y = 10$ and $display((d y)/(d t) = -1)$. Find $display((d x)/(d t))$ when $x = 5$.
  + $y = e^(2x)$ and $display((d x)/(d t) = 3)$. Find $display((d y)/(d t))$ when $x = 0$.
  + $y^2 = x^3 + 1$ and $display((d x)/(d t) = 4)$. Find $display((d y)/(d t))$ at the point $(2, 3)$.
  + The area of a square shrinks at $8$~#box[cm#super[2]/s]. How fast is the side changing when the side is $4$~cm?
  + An oil spill spreads in a circle. The radius grows at $4$~#box[m/min]. How fast is the area growing when the radius is $50$~m?
  + The area of a circle grows at $6 pi$~#box[in#super[2]/s]. How fast is the radius growing when the area is $36 pi$~in#super[2]?
  + Air is pumped into a spherical balloon at $50$~#box[cm#super[3]/s]. How fast is the radius growing when the diameter is $10$~cm?
  + The edge of a cube grows at $3$~#box[cm/s]. When the edge is $10$~cm, how fast are (a) the surface area and (b) the volume growing?
  + A spherical snowball melts, and its volume shrinks at $2$~#box[cm#super[3]/min]. How fast is the radius changing when $r = 4$~cm?
  + The length of a rectangle grows at $3$~#box[cm/s] and its width shrinks at $2$~#box[cm/s]. When the length is $10$~cm and the width is $6$~cm, how fast is the area changing? Is it increasing or decreasing?
  + When the radius of a sphere is $6$~cm, its volume is growing at $144 pi$~#box[cm#super[3]/s]. (a) How fast is the radius growing? (b) How fast is the surface area $S = 4 pi r^2$ growing at that moment?
  + *AP style.* The length of a rectangle is always twice its width, and the width grows at a constant rate of $0.3$~#box[m/s]. What is the rate of increase of the area at the moment when the perimeter is $30$~m?
]
