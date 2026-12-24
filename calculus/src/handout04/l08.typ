#import "tpl.typ": *

#lesson(8, [Related Rates: Cones, Angles, and More], [Goal: use similar triangles to remove a variable, and use trig to find how fast an angle changes.])

== Tanks with straight sides

Start with the easy tanks. A cylinder with a fixed radius $r$ holds a volume $V = pi r^2 h$ of water when the depth is $h$. Only $h$ changes, so $pi r^2$ is a constant:
$ (d V)/(d t) = pi r^2 (d h)/(d t). $
The same idea works for any tank whose sides go straight up, such as a box: $V = ("base area") dot h$.

#example("8.1", [Filling a cylinder])[
  A cylindrical tank has radius $5$~ft. Water flows in at $10$~#box[ft#super[3]/min]. How fast is the water level rising?

  #sol[ $V = pi (5)^2 h = 25 pi h$, so $display((d V)/(d t) = 25 pi (d h)/(d t))$. With $display((d V)/(d t) = 10)$:
  $ 10 = 25 pi (d h)/(d t) quad => quad (d h)/(d t) = 2/(5 pi) approx 0.127. $
  The level rises at $display(2/(5 pi)) approx 0.127$~#box[ft/min]. For a cylinder the answer is the same at every depth.]
]

#check("8.1")[
  + A cylindrical tank of radius $2$~m drains at $3$~#box[m#super[3]/min]. How fast is the water level changing?
  + Water rises in a cylinder of radius $10$~cm at $0.5$~#box[cm/s]. How fast is the volume growing?
  + A rectangular pool is $10$~m wide and $20$~m long with a flat bottom. It is filled at $4$~#box[m#super[3]/min]. How fast does the water level rise?
  + A cylindrical can of radius $4$~cm is filled at $8 pi$~#box[cm#super[3]/s]. How fast does the level rise? Does the answer depend on how full the can is?
]

== Cones: remove a variable first

A cone with radius $r$ and height $h$ has volume $V = display(1/3) pi r^2 h$. In a cone-shaped tank that points down, both the depth $h$ and the radius $r$ of the water surface change. We know $display((d V)/(d t))$ and want $display((d h)/(d t))$, so $r$ is one variable too many.

Look at the tank from the side, as in the picture below. The water is a small triangle inside the big triangle of the tank, and the two triangles are similar. So
$ r/h = R/H quad => quad r = R/H h, $
where $R$ is the radius of the top of the tank and $H$ is its height. Put this into $V$ *before* you differentiate. Then $V$ depends on $h$ only.

#keybox(title: "Cone tank, point down")[
  #grid(columns: (1fr, 25%), column-gutter: 16pt, align: horizon, [
  For a tank with top radius $R$ and height $H$, water of depth $h$ has surface radius $display(r = R/H h)$, so
  $ V = 1/3 pi (R/H h)^2 h = 1/3 pi (R/H)^2 h^3. $
  The big triangle (the tank) and the small triangle (the water) have the same shape.
  ], fig("k08_cone", width: 100%, caption: [Side view of a cone tank with water of depth $h$.]))
]

#example("8.2", [Filling a cone])[
  A tank shaped like a cone, point down, is $12$~ft tall and has radius $4$~ft at the top. Water is poured in at $2$~#box[ft#super[3]/min]. How fast is the water level rising when the water is $6$~ft deep?

  #sol[ Similar triangles: $display(r/h = 4/12)$, so $display(r = h/3)$. Then
  $ V = 1/3 pi (h/3)^2 h = (pi h^3)/27 quad => quad (d V)/(d t) = (pi h^2)/9 (d h)/(d t). $
  At $h = 6$ we get $display(2 = 4 pi (d h)/(d t))$, so $display((d h)/(d t) = 1/(2 pi) approx 0.159)$. The level rises at about $0.159$~#box[ft/min].]
]

#example("8.3", [A draining funnel])[
  A funnel shaped like a cone, point down, is $20$~cm tall and has radius $10$~cm at the top. Water drains out at $3$~#box[cm#super[3]/s]. When the water is $6$~cm deep, how fast is (a) the water level falling, (b) the radius of the water surface changing?

  #sol[ $display(r/h = 10/20)$, so $display(r = h/2)$ and $display(V = 1/3 pi (h/2)^2 h = (pi h^3)/12)$. Then $display((d V)/(d t) = (pi h^2)/4 (d h)/(d t))$. The water drains, so $display((d V)/(d t) = -3)$.
  \
  (a) At $h = 6$ we get $display(-3 = 9 pi (d h)/(d t))$, so $display((d h)/(d t) = -1/(3 pi) approx -0.106)$. The level is falling at about $0.106$~#box[cm/s].
  \
  (b) $display(r = h/2)$, so $display((d r)/(d t) = 1/2 (d h)/(d t) = -1/(6 pi) approx -0.0531)$. The radius is shrinking at about $0.0531$~#box[cm/s].]
]

#check("8.2")[
  + A cone tank, point down, is $10$~m tall with top radius $5$~m. Write $r$ in terms of $h$, then write $V$ in terms of $h$ only.
  + Water is poured into the tank of Problem 1 at $4$~#box[m#super[3]/min]. How fast is the level rising when the water is $4$~m deep?
  + In Problem 2, how fast is the radius of the water surface growing at that moment?
  + A cone tank, point down, is $8$~ft tall with top radius $6$~ft. Water drains out at $6$~#box[ft#super[3]/min]. How fast is the level changing when the water is $4$~ft deep?
]

== How fast an angle changes

When an angle $theta$ changes, write a trig equation that links $theta$ to the sides of a right triangle. Then differentiate with the Chain Rule:
$ d/(d t) [tan theta] = sec^2 theta (d theta)/(d t), quad d/(d t) [sin theta] = cos theta (d theta)/(d t), quad d/(d t) [cos theta] = -sin theta (d theta)/(d t). $
Angles must be in radians. The answer is in radians per second (or per minute, or per hour).

#example("8.4", [A rising balloon])[
  #grid(columns: (1fr, 31%), column-gutter: 12pt, align: horizon, [
  A balloon rises straight up at $5$~#box[m/s] from a point on the ground $100$~m from an observer. How fast is the angle of elevation growing when the balloon is $100$~m high? In the picture, $d = 100$~m.
  ], fig("k08_angle", width: 100%, caption: [The angle of elevation $theta$ from the observer to the balloon.]))

  #sol[ Let $h$ be the height and $theta$ the angle of elevation, so $display((d h)/(d t) = 5)$ and $display(tan theta = h/100)$. Differentiate:
  $ sec^2 theta (d theta)/(d t) = 1/100 (d h)/(d t). $
  At $h = 100$ we get $tan theta = 1$, so $display(theta = pi/4)$ and $sec^2 theta = 2$. Then $display(2 (d theta)/(d t) = 5/100)$, so $display((d theta)/(d t) = 1/40 = 0.025)$.
  The angle of elevation is growing at $0.025$~#box[rad/s].]
]

#tipbox[
  Get $sec^2 theta$ from the triangle: $display(sec theta = "hypotenuse"/"adjacent")$. Or use $sec^2 theta = 1 + tan^2 theta$.
]

#example("8.5", [A camera follows a car])[
  A TV camera stands $30$~m from a straight road. A car drives along the road at $20$~#box[m/s]. How fast is the camera turning when the car is $40$~m past the point of the road closest to the camera?

  #sol[ Let $x$ be the car's distance from the closest point, and $theta$ the angle between the camera's line of sight and the shortest line to the road. Then $display(tan theta = x/30)$, so
  $ sec^2 theta (d theta)/(d t) = 1/30 (d x)/(d t). $
  At $x = 40$ the hypotenuse is $50$, so $display(sec theta = 50/30 = 5/3)$ and $display(sec^2 theta = 25/9)$. Then $display(25/9 (d theta)/(d t) = 20/30)$, so $display((d theta)/(d t) = 6/25 = 0.24)$. The camera turns at $0.24$~#box[rad/s].]
]

#check("8.3")[
  + A rocket rises straight up. An observer stands $4$~km from the launch pad. When the rocket is $3$~km high, it rises at $0.5$~#box[km/s]. How fast is the angle of elevation growing?
  + In Example 8.4, how fast is the angle growing when the balloon is $300$~m high?
  + A balloon $300$~m from an observer rises at $6$~#box[m/s]. How fast is the angle of elevation growing when the balloon is $400$~m high?
  + A camera stands $50$~m from a straight road. A car passes at $25$~#box[m/s]. How fast is the camera turning when the car is directly in front of it?
  + A $10$~ft ladder slides so that its bottom moves away from the wall at $2$~#box[ft/s]. How fast is the angle between the ladder and the ground changing when the bottom is $6$~ft from the wall?
]

#warnbox[
  - *Treating $r$ as a constant in a cone.* In $V = display(1/3) pi r^2 h$ both $r$ and $h$ change. Replace $r$ with $display(R/H h)$ first.
  - *Substituting the depth too early.* Putting $h = 6$ into the volume before differentiating turns it into a constant.
  - *Using degrees.* The derivative rules for trig need radians. Give angle rates in radians per unit of time.
  - *Wrong sign when draining.* Water flowing *out* means $display((d V)/(d t))$ is negative.
  - *Forgetting $display((d theta)/(d t))$.* The derivative of $tan theta$ with respect to $t$ is $display(sec^2 theta (d theta)/(d t))$, not just $sec^2 theta$.
]

#practice(8)[
  + An oil tank is a cylinder of radius $3$~m. Oil is drained at $2$~#box[m#super[3]/min]. How fast is the oil level changing?
  + Water rises in a cylinder of radius $6$ in at $0.25$~#box[in/s]. How fast is the volume growing?
  + A cone tank, point down, is $9$~ft tall with top radius $3$~ft. Water flows in at $5$~#box[ft#super[3]/min]. How fast is the level rising when the water is $3$~ft deep?
  + For the tank in Problem 3, how fast is the radius of the water surface growing at that moment?
  + A paper cup is a cone, point down, $10$~cm tall with top radius $4$~cm. Water leaks out at $2$~#box[cm#super[3]/s]. How fast is the level falling when the water is $5$~cm deep?
  + Sand falls onto a cone-shaped pile at $10$~#box[ft#super[3]/min]. The height of the pile always equals the diameter of its base. How fast is the height growing when the pile is $5$~ft high?
  + A trough is $10$~ft long. Its ends are triangles, point down, $3$~ft across the top and $1$~ft deep. Water flows in at $12$~#box[ft#super[3]/min]. How fast is the level rising when the water is $6$ in deep?
  + A plane flies level at a height of $5$~km toward a point directly above an observer, at $600$~#box[km/h]. How fast is the angle of elevation changing when it is $display(pi/4)$? Give the answer in radians per hour.
  + A $13$~ft ladder slides so that its bottom moves away from the wall at $2$~#box[ft/s]. How fast is the angle between the ladder and the ground changing when the bottom is $5$~ft from the wall?
  + A lighthouse is $1$~km from a straight shore, and its beam turns at $2$~#box[rad/min]. How fast does the light move along the shore at a point $1$~km from the point of the shore closest to the lighthouse?
  + A camera is $40$~ft from a straight track. A runner runs along the track at $25$~#box[ft/s]. How fast is the camera turning when the runner is $30$~ft past the point closest to the camera?
  + Water is pumped into a cone tank, point down, $12$~m tall with top radius $6$~m, at $10$~#box[m#super[3]/min]. Water also leaks out. When the water is $4$~m deep, the level is rising at $0.5$~#box[m/min]. How fast is water leaking out?
  + *AP style.* Two sides of a triangle are $4$~m and $5$~m long, and the angle $theta$ between them grows at $0.06$~#box[rad/s]. The area is $display(A = 1/2 (4)(5) sin theta)$. How fast is the area growing when $display(theta = pi/3)$?
  + *AP style.* A kite flies $100$~ft above the ground and moves horizontally away at $8$~#box[ft/s]. How fast is the angle between the string and the ground changing when $200$~ft of string is out?
]
