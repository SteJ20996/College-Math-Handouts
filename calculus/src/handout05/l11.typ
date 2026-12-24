#import "tpl.typ": *

#lesson(11, [Solving Optimization Problems], [Goal: solve optimization problems about boxes, cans, distances, rectangles inside curves, and paths, and show that each answer is an absolute maximum or minimum.], newpage: false)

== Boxes and cans

These problems use volume and surface area. For a box, the volume is $V = ("length")("width")("height")$. An *open* box has no top, so its surface is the bottom plus four sides. For a cylinder (a can) with radius $r$ and height $h$:
$ V = pi r^2 h, quad quad S = underbrace(2 pi r^2, "top and bottom") + underbrace(2 pi r h, "side"). $
The side, cut open and laid flat, is a rectangle $2 pi r$ long and $h$ high.

#fig("m11_box", width: 78%, caption: [Cut a square of side $x$ from each corner, then fold up the sides.])

#example("11.1", [An open box from a square sheet])[
  An open box is made from a square sheet of cardboard $12$~in on a side, as in the picture. Find the value of $x$ that gives the largest volume, the size of the box, and the largest volume.

  #sol[ The base is $(12 - 2x)$ by $(12 - 2x)$, because a square is cut from *both* ends of each side. The height is $x$. So
  $ V(x) = x(12 - 2x)^2, quad 0 <= x <= 6. $
  By the Product Rule and the Chain Rule,
  $ V'(x) = (12 - 2x)^2 + x dot 2(12 - 2x)(-2) = (12 - 2x)(12 - 2x - 4x) = (12 - 2x)(12 - 6x). $
  So $V'(x) = 0$ at $x = 6$ and at $x = 2$.
  \
  *Candidates Test:* $V(0) = 0$, #h(0.3em) $V(2) = 2(8)^2 = 128$, #h(0.3em) $V(6) = 0$.
  \
  Cut squares with $x = 2$~in. The box is $8$~in by $8$~in by $2$~in, and the largest volume is $128$~in#super[3].]
]

#example("11.2", [Least metal for a can])[
  A closed can in the shape of a cylinder must hold $16 pi$~in#super[3]. Find the radius and height that use the least metal, and that amount of metal (surface area).

  #sol[ *Constraint:* $pi r^2 h = 16 pi$, so $h = display(16/r^2)$. *Quantity:*
  $ S(r) = 2 pi r^2 + 2 pi r dot 16/r^2 = 2 pi r^2 + (32 pi)/r, quad r > 0. $
  *Critical points:* $S'(r) = 4 pi r - display((32 pi)/r^2) = 0$, so $r^3 = 8$ and $r = 2$.
  \
  *Justify:* $S''(r) = 4 pi + display((64 pi)/r^3) > 0$, so $S$ has a relative minimum at $r = 2$. It is the only critical point, so it is the absolute minimum.
  \
  So the radius is $2$~in and the height is $h = display(16/4) = 4$~in. The least surface area is
  $ S(2) = 8 pi + 16 pi = 24 pi approx 75.4 thick "in"^2. $
  Notice that the height equals the diameter.]
]

#keybox(title: "Three ways to show the answer is absolute")[
  + *Closed interval:* the Candidates Test. Compare the critical points and the endpoints (Example 11.1).
  + *Only one critical point* in the domain: a relative max (or min) there, found by the First or Second Derivative Test, is the absolute max (or min) (Example 11.2).
  + *Sign of the derivative on the whole domain:* if $Q' < 0$ everywhere to the left of $c$ and $Q' > 0$ everywhere to the right, then $Q(c)$ is the absolute minimum. Reverse the signs for a maximum.
]

#check("11.1")[
  + An open box is made from a square sheet $18$~cm on a side by cutting equal squares from the corners. Find the largest volume and the size of the box.
  + An open box with a square base must hold $4000$~cm#super[3]. Find the size that uses the least material, and that amount of material.
  + A closed can in the shape of a cylinder must hold $54 pi$~cm#super[3]. Find the radius and height that use the least metal, and the surface area.
  + A closed box with a square base must hold $27$~ft#super[3]. Find the size with the least surface area, and that area.
  + An open box is made from a sheet $8$~in by $15$~in by cutting equal squares of side $x$ from the corners. Find $x$ for the largest volume, and that volume.
]

== Closest point on a curve

#grid(columns: (1fr, 36%), column-gutter: 16pt, align: horizon, [
The distance from a point $(x, y)$ to a point $(a, b)$ is
$ d = sqrt((x - a)^2 + (y - b)^2). $
The square root makes the derivative messy. But $d$ is smallest exactly when $d^2$ is smallest, because the square root gets larger as its input gets larger. So minimize $D = d^2$ instead, and take the square root only at the end.
], fig("m11_closest", width: 100%, caption: [The point on the curve nearest to $(3, 0)$.]))

#example("11.3", [Closest point on $y = sqrt(x)$])[
  Find the point on the curve $y = sqrt(x)$ that is closest to the point $(3, 0)$, and find the shortest distance.

  #sol[ A point on the curve is $(x, sqrt(x))$. The square of its distance to $(3, 0)$ is
  $ D(x) = (x - 3)^2 + (sqrt(x))^2 = (x - 3)^2 + x, quad x >= 0. $
  *Critical points:* $D'(x) = 2(x - 3) + 1 = 2x - 5 = 0$ at $x = display(5/2)$.
  \
  *Justify:* $D''(x) = 2 > 0$, and $x = display(5/2)$ is the only critical point, so it gives the absolute minimum.
  $ "Closest point:" quad (5/2, sqrt(5/2)) = (5/2, sqrt(10)/2). quad quad "Distance:" quad sqrt(1/4 + 5/2) = sqrt(11)/2 approx 1.66. $]
]

#example("11.4", [Two closest points])[
  Find the points on the parabola $y = x^2$ that are closest to the point $(0, 2)$.

  #sol[ $D(x) = x^2 + (x^2 - 2)^2 = x^4 - 3x^2 + 4$ for all real $x$. Then
  $ D'(x) = 4x^3 - 6x = 2x(2x^2 - 3) = 0 quad => quad x = 0 "or" x = plus.minus sqrt(6)/2. $
  #vtable(([Interval], [$x < -display(sqrt(6)/2)$], [$-display(sqrt(6)/2) < x < 0$], [$0 < x < display(sqrt(6)/2)$], [$x > display(sqrt(6)/2)$]), ([Sign of $D'$], [$-$], [$+$], [$-$], [$+$]))
  $D$ falls, rises, falls, then rises. So $D$ is smallest at $x = plus.minus display(sqrt(6)/2)$, where $D = display(9/4) - display(9/2) + 4 = display(7/4)$. ($x = 0$ gives a relative maximum.) The closest points are $(plus.minus display(sqrt(6)/2), display(3/2))$, at distance $display(sqrt(7)/2) approx 1.32$.]
]

#check("11.2")[
  + Find the point on the line $y = 2x + 3$ that is closest to the origin, and the shortest distance.
  + Find the point on the curve $y = sqrt(x)$ that is closest to $(4, 0)$, and the shortest distance.
  + Find the point on the parabola $y = x^2$ that is closest to $(3, 0)$. (Hint: $x = 1$ is a zero of $D'(x)$.)
  + Find the points on the parabola $y = x^2$ that are closest to $(0, 5)$, and the shortest distance.
]

== Rectangles inside curves

#grid(columns: (1fr, 32%), column-gutter: 16pt, align: horizon, [
A rectangle sits under a curve that is symmetric about the $y$-axis. Its base is on the $x$-axis and its top corners are on the curve. If the right top corner is $(x, f(x))$, then the left top corner is $(-x, f(x))$.

So the width is $2x$, not $x$, and the height is $f(x)$:
$ A(x) = 2x dot f(x). $
], fig("m11_parab", width: 100%, caption: [The top corners lie on the parabola.]))

#example("11.5", [Rectangle under a parabola])[
  A rectangle has its base on the $x$-axis and its two upper corners on the parabola $y = 12 - x^2$. Find the dimensions of the rectangle with the largest area, and that area.

  #sol[ $A(x) = 2x(12 - x^2) = 24x - 2x^3$. The corner must be on the parabola above the axis, so $0 <= x <= sqrt(12) = 2 sqrt(3)$.
  \
  *Critical points:* $A'(x) = 24 - 6x^2 = 0$, so $x^2 = 4$ and $x = 2$ (in the domain).
  \
  *Candidates Test:* $A(0) = 0$, #h(0.3em) $A(2) = 4 dot 8 = 32$, #h(0.3em) $A(2 sqrt(3)) = 0$.
  \
  The rectangle is $4$ units wide and $12 - 4 = 8$ units tall. The largest area is $32$ square units.]
]

#check("11.3")[
  + A rectangle has its base on the $x$-axis and its upper corners on $y = 27 - x^2$. Find its largest area and its dimensions.
  + A rectangle in the first quadrant has one corner at the origin and the opposite corner on the line $y = 8 - 2x$. Find its largest area.
  + A rectangle has its base on the $x$-axis and its upper corners on the half-circle $y = sqrt(25 - x^2)$. Find its largest area and its dimensions.
  + A rectangle in the first quadrant has one corner at the origin, two sides on the axes, and the opposite corner on the curve $y = e^(-x)$. Find its largest area.
]

== Paths and costs

#grid(columns: (1fr, 44%), column-gutter: 16pt, align: horizon, [
Sometimes a path has two straight parts, and one part costs more per meter, or is slower, than the other. Then the cheapest path is not the shortest one. Let $x$ say where the path turns, write the total cost or time, and minimize it.
], fig("m11_pipe", width: 100%, caption: [Under water from A to P, then on land from P to B.]))

#example("11.6", [A pipe across a river])[
  A pipe must go from point A on the south bank of a straight river $300$~m wide to point B on the north bank, $1000$~m east of the point O straight across from A. The pipe runs under water from A to a point P on the north bank, then on land from P to B. Pipe under water costs \$50 per meter and pipe on land costs \$30 per meter. Where should P be to make the cost least?

  #sol[ Let $x = "OP"$. The underwater part is $sqrt(x^2 + 300^2)$ and the land part is $1000 - x$:
  $ C(x) = 50 sqrt(x^2 + 90000) + 30(1000 - x), quad 0 <= x <= 1000. $
  $ C'(x) = (50 x)/sqrt(x^2 + 90000) - 30 = 0 quad => quad 5x = 3 sqrt(x^2 + 90000) quad => quad 16 x^2 = 810000. $
  So $x = 225$. The underwater part is $sqrt(225^2 + 300^2) = 375$~m.
  \
  *Candidates Test:*
  $ C(0) = 45000, quad C(225) = 50(375) + 30(775) = 42000, quad C(1000) = 50 sqrt(1090000) > 50000. $
  Put P $225$~m east of O. The least cost is \$42000.]
]

#check("11.4")[
  + A cable runs from a station on one bank of a straight river $3$~km wide to a factory on the other bank, $6$~km downstream from the point straight across. Cable costs \$5000 per km under water and \$4000 per km on land. Let $x$ be the distance along the far bank from the point straight across to where the cable comes out. Find $x$ for the least cost, and that cost.
  + A rower is $2$~mi from the nearest point P on a straight shore and wants to reach a point Q, $6$~mi along the shore from P. The rower rows at $3$~mph and runs at $5$~mph. Where should the rower land to reach Q as soon as possible? How long does the trip take?
  + In Example 11.6, suppose pipe on land also costs \$50 per meter. Show that $C'(x) < 0$ for $0 < x < 1000$. Where should P be? Explain why this makes sense.
  + #calc In Example 11.6, suppose pipe under water costs \$40 per meter and pipe on land costs \$30 per meter. Find where P should be and the least cost.
]

#warnbox[
  - *Wrong base for the box.* From a $12$~in sheet the base is $12 - 2x$, not $12 - x$: a square is cut from both ends.
  - *Open or closed?* An open box has a bottom but no top.
  - *Taking the square root too early.* Minimize $D = d^2$; take the root only at the end.
  - *Width $x$ instead of $2x$.* A rectangle symmetric about the $y$-axis has width $2x$.
  - *Shortest is not cheapest.* With two costs or speeds, write the total cost or time.
]

#practice(11)[
#set enum(spacing: 0.72em)
  + An open box is made from a square sheet $24$~in on a side by cutting equal squares from the corners. Find the size of the box with the largest volume, and that volume.
  + An open box is made from a sheet $10$~in by $16$~in by cutting equal squares from the corners. Find the size of the box with the largest volume, and that volume.
  + An open box with a square base is made from $108$~in#super[2] of material. Find the size with the largest volume, and that volume.
  + A closed can in the shape of a cylinder must hold $128 pi$~cm#super[3]. Find the radius and height that use the least metal, and the surface area.
  + A closed box with a square base must hold $2000$~cm#super[3]. The top and bottom cost $2$ cents per cm#super[2] and the sides cost $1$ cent per cm#super[2]. Find the size with the least cost, and that cost.
  + Find the point on the line $y = 3x - 10$ that is closest to the origin, and the shortest distance.
  + Find the point on the curve $y = sqrt(x)$ that is closest to $(2, 0)$, and the shortest distance.
  + Find the point on the curve $y = display(4/x)$, $x > 0$, that is closest to the origin, and the shortest distance.
  + A rectangle has its base on the $x$-axis and its upper corners on $y = 16 - x^2$. Find its dimensions and its largest area.
  + A rectangle has its base on the $x$-axis and its upper corners on the half-circle $y = sqrt(100 - x^2)$. Find its dimensions and its largest area.
  + A hiker is in a boat $3$~km from the nearest point P on a straight shore and wants to reach a point Q, $8$~km along the shore from P. The hiker rows at $4$~#box[km/h] and walks at $5$~#box[km/h]. Where should the boat land to make the trip as short as possible in time? How long does the trip take?
  + A poster must have $150$~cm#super[2] of printed area, with margins of $3$~cm at the top and bottom and $2$~cm on each side. Find the size of the poster with the least total area, and that area.
  + #calc A rectangle has its base on the $x$-axis and its upper corners on $y = cos x$, for $-display(pi/2) <= x <= display(pi/2)$. Find the largest area.
  + *AP style.* A cylinder is placed inside a cone of height $12$~cm and base radius $4$~cm. The cylinder stands on the base of the cone, and its top rim touches the cone. (a) Use similar triangles to show that $h = 12 - 3r$. (b) Find the radius and height of the cylinder with the largest volume, and that volume.
]
