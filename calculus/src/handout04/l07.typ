#import "tpl.typ": *

#lesson(7, [Related Rates: Distances and Triangles], [Goal: solve related-rates problems with the Pythagorean theorem and similar triangles.])

== The sliding ladder

#grid(columns: (1fr, 25%), column-gutter: 16pt, align: horizon, [
Many problems have two distances that meet at a right angle. The Pythagorean theorem links them to the third side:
$ x^2 + y^2 = z^2. $
Differentiate each square with respect to $t$:
$ 2x (d x)/(d t) + 2y (d y)/(d t) = 2z (d z)/(d t). $
You can divide by $2$. If one side has a fixed length, such as a ladder, its rate is $0$. In the picture the ladder is $13$~ft long, $x$ is the distance from the wall to its bottom, and $y$ is the height of its top.
], fig("k07_ladder", width: 100%, caption: [The ladder keeps its length: the bottom slides out as the top slides down.]))

#example("7.1", [A sliding ladder])[
  A $13$~ft ladder leans against a vertical wall. The bottom slides away from the wall at $2$~#box[ft/s]. How fast is the top sliding down the wall when the bottom is (a) $5$~ft from the wall, #h(0.5em) (b) $12$~ft from the wall?

  #sol[ Let $x$ be the distance from the wall to the bottom, and $y$ the height of the top. Known: $display((d x)/(d t) = 2)$. Wanted: $display((d y)/(d t))$. The ladder stays $13$~ft long:
  $ x^2 + y^2 = 169 quad => quad 2x (d x)/(d t) + 2y (d y)/(d t) = 0. $
  (a) When $x = 5$, $y = sqrt(169 - 25) = 12$. Then $display(2(5)(2) + 2(12) (d y)/(d t) = 0)$, so $display((d y)/(d t) = -20/24 = -5/6)$.
  The top is sliding down at $display(5/6) approx 0.83$~#box[ft/s].
  \
  (b) When $x = 12$, $y = 5$. Then $display(48 + 10 (d y)/(d t) = 0)$, so $display((d y)/(d t) = -24/5)$. The top is sliding down at $4.8$~#box[ft/s]. The top speeds up as it gets near the ground.]
]

#check("7.1")[
  + A $10$~ft ladder leans against a wall. The bottom is pulled away at $1$~#box[ft/s]. How fast is the top sliding down when the bottom is $6$~ft from the wall?
  + For the ladder in Problem 1, how fast is the top sliding down when the top is $6$~ft above the ground?
  + The top of a $25$~ft ladder slides down a wall at $3$~#box[ft/s]. How fast is the bottom moving away from the wall when the top is $20$~ft high?
  + A $5$~m ladder slides so that its bottom moves away from the wall at $0.6$~#box[m/s]. How fast is the top moving when the bottom is $3$~m from the wall?
]

== Two objects at right angles

#grid(columns: (1fr, 31%), column-gutter: 16pt, align: horizon, [
When two objects move along roads that cross at a right angle, the distance between them is the third side of a right triangle. With $x$ and $y$ the distances from the intersection and $z$ the distance between the objects, again $x^2 + y^2 = z^2$.

When an object moves *toward* the intersection, its distance from the intersection gets smaller, so its rate is negative. This is true even though its speed is a positive number.
], fig("k07_cars", width: 100%, caption: [Two roads meet at a right angle; $z$ is the distance between the cars.]))

#example("7.2", [Two cars])[
  Two cars leave the same intersection at the same time. Car A drives east at $30$~mph and car B drives north at $40$~mph. How fast is the distance between them growing $2$ hours later?

  #sol[ Let $x$ and $y$ be the distances of A and B from the intersection, and $z$ the distance between the cars. Known: $display((d x)/(d t) = 30)$ and $display((d y)/(d t) = 40)$. After $2$ hours, $x = 60$, $y = 80$, and $z = sqrt(3600 + 6400) = 100$. From $z^2 = x^2 + y^2$ (after dividing by $2$):
  $ z (d z)/(d t) = x (d x)/(d t) + y (d y)/(d t) quad => quad 100 (d z)/(d t) = 60(30) + 80(40) = 5000. $
  So $display((d z)/(d t) = 50)$. The distance between the cars is increasing at $50$~mph.]
]

#example("7.3", [Police radar])[
  A police car is $0.6$~mi north of an intersection, driving south toward it at $60$~mph. A car is $0.8$~mi east of the intersection, driving east. The radar shows that the distance between them is increasing at $20$~mph. How fast is the car going?

  #sol[ Let $y$ be the police car's distance from the intersection and $x$ the car's distance. Since $y$ is shrinking, $display((d y)/(d t) = -60)$. At this moment $z = sqrt(0.36 + 0.64) = 1$ and $display((d z)/(d t) = 20)$. Then
  $ z (d z)/(d t) = x (d x)/(d t) + y (d y)/(d t) quad => quad 1(20) = 0.8 (d x)/(d t) + 0.6(-60). $
  So $display(0.8 (d x)/(d t) = 56)$ and $display((d x)/(d t) = 70)$. The car is going $70$~mph.]
]

#check("7.2")[
  + Two ships leave a port at noon. One sails east at $15$~#box[km/h] and the other sails north at $20$~#box[km/h]. How fast is the distance between them growing at 3 p.m.?
  + Car A is $6$~mi east of an intersection, driving toward it at $30$~mph. Car B is $8$~mi north of it, driving toward it at $40$~mph. How fast is the distance between the cars changing?
  + A kite flies $100$~ft above the ground, and the wind carries it horizontally away at $8$~#box[ft/s]. How fast is the string being let out when $260$~ft of string is out?
  + A baseball diamond is a square with sides of $90$~ft. A runner runs from home plate to first base at $24$~#box[ft/s]. How fast is the runner's distance from second base changing when the runner is halfway to first base?
  + A plane flies level at a height of $6$~km and $600$~#box[km/h]. It has just passed over a radar station. How fast is its distance from the station growing when that distance is $10$~km?
]

== Shadows and similar triangles

#grid(columns: (1fr, 38%), column-gutter: 16pt, align: horizon, [
Two triangles are *similar* when they have the same angles. Then their matching sides are in the same ratio.

A street light, a person, and the person's shadow make two similar right triangles. They share the angle at the tip of the shadow. The big triangle has the lamppost as its height; the small one has the person.
], fig("k07_shadow", width: 100%, caption: [The post and the person make two similar triangles.]))

#example("7.4", [Walking away from a street light])[
  A woman $6$~ft tall walks away from a $15$~ft lamppost at $5$~#box[ft/s]. (a) How fast is her shadow getting longer? (b) How fast is the tip of her shadow moving?

  #sol[ Let $x$ be her distance from the post and $s$ the length of her shadow, so $display((d x)/(d t) = 5)$. The big triangle has height $15$ and base $x + s$. The small triangle has height $6$ and base $s$. By similar triangles,
  $ 15/(x + s) = 6/s quad => quad 15 s = 6x + 6s quad => quad s = 2/3 x. $
  (a) $display((d s)/(d t) = 2/3 (d x)/(d t) = 10/3 approx 3.33)$. The shadow gets longer at $display(10/3)$~#box[ft/s].
  \
  (b) The tip is $L = x + s$ from the post, so $display((d L)/(d t) = 5 + 10/3 = 25/3 approx 8.33)$~#box[ft/s].
  \
  Neither answer depends on where she is, because $s$ is a constant times $x$.]
]

#example("7.5", [A shadow on a wall])[
  A spotlight on the ground shines on a wall $12$~m away. A man $2$~m tall walks from the spotlight toward the wall at $1.6$~#box[m/s]. How fast is the height of his shadow on the wall changing when he is $4$~m from the wall?

  #sol[ Let $x$ be his distance from the spotlight and $y$ the height of the shadow on the wall. Both triangles have their corner at the spotlight, so
  $ y/12 = 2/x quad => quad y = 24/x quad => quad (d y)/(d t) = -24/x^2 (d x)/(d t). $
  He is $4$~m from the wall, so $x = 8$. Then $display((d y)/(d t) = -24/64 (1.6) = -0.6)$. The shadow on the wall is getting shorter at $0.6$~#box[m/s].]
]

#check("7.3")[
  + A person $5$~ft tall walks away from a $20$~ft lamppost at $4$~#box[ft/s]. How fast is the shadow getting longer?
  + In Problem 1, how fast is the tip of the shadow moving?
  + A person $6$~ft tall walks toward an $18$~ft lamppost at $3$~#box[ft/s]. How fast is the shadow length changing?
  + Explain why the answer to Problem 1 is the same whether the person is $10$~ft or $40$~ft from the post.
]

#warnbox[
  - *Squaring the rates.* From $x^2 + y^2 = z^2$ it does *not* follow that $(x')^2 + (y')^2 = (z')^2$. Differentiate each square: $2x x' + 2y y' = 2z z'$.
  - *Not finding the missing side.* In Example 7.1 you need $y = 12$ at that moment. Use the Pythagorean theorem to get it before you substitute.
  - *Wrong sign for a shrinking distance.* A car driving toward an intersection at $30$~mph has $display((d x)/(d t) = -30)$.
  - *Treating a fixed length as changing.* The ladder is always $13$~ft, so put $169$ in the equation before you differentiate.
  - *Wrong base in the big triangle.* In a lamppost problem the big triangle's base is $x + s$, not $x$.
]

#practice(7)[
  + A $17$~ft ladder leans against a wall. Its bottom slides away at $3$~#box[ft/s]. How fast is the top sliding down when the bottom is $8$~ft from the wall?
  + The top of a $20$~ft ladder slides down a wall at $2$~#box[ft/s]. How fast is the bottom moving when it is $12$~ft from the wall?
  + Two cars leave the same point at the same time. One drives east at $45$~mph and the other drives south at $60$~mph. How fast is the distance between them growing after $1$ hour?
  + A kite flies at a constant height of $60$~m and moves horizontally away at $2$~#box[m/s]. How fast is the string being let out when the string is $100$~m long?
  + A runner runs from home plate to first base at $25$~#box[ft/s] on a $90$~ft square diamond. How fast is the runner's distance from second base changing when the runner is $30$~ft from first base?
  + A police car is $0.3$~mi north of an intersection, driving south toward it at $40$~mph. A car is $0.4$~mi east of the intersection, driving east. The distance between them is increasing at $16$~mph. How fast is the car going?
  + Car A is $9$~mi west of an intersection, driving east toward it at $40$~mph. Car B is $12$~mi north of it, driving north at $30$~mph. Find the rate of change of the distance between them, and explain what it means.
  + A person $1.8$~m tall walks away from a $6$~m lamppost at $1.4$~#box[m/s]. (a) How fast is the shadow getting longer? (b) How fast is the tip of the shadow moving?
  + A child $1.5$~m tall walks toward a $4.5$~m lamppost at $1.2$~#box[m/s]. How fast is the tip of the shadow moving, and in which direction?
  + A spotlight on the ground shines on a wall $15$~m away. A person $2$~m tall walks from the spotlight toward the wall at $1.5$~#box[m/s]. How fast is the shadow on the wall changing when the person is $5$~m from the wall?
  + A $15$~ft ladder leans against a wall, and its bottom is pulled away at $1$~#box[ft/s]. When the top is $9$~ft high, find (a) how fast the top is moving, and (b) how fast the area of the triangle formed by the ladder, the wall, and the ground is changing.
  + *AP style.* A boat is pulled toward a dock by a rope tied to its front. The rope runs through a pulley on the dock $1$~m higher than the front of the boat, and it is pulled in at $1$~#box[m/s]. How fast is the boat moving toward the dock when it is $8$~m from the dock?
  + *AP style.* A particle moves along the curve $y = sqrt(x)$. As it passes the point $(4, 2)$, its $x$-coordinate grows at $3$~#box[cm/s]. How fast is its distance from the origin changing at that moment?
]
