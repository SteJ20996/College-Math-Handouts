#import "tpl.typ": *

#lesson(8, [Volumes with Cross Sections: Triangles and #box[Semicircles]], [Goal: write the area of a triangle or semicircle cross section in terms of the side $s$ on the base, and use it to find volumes.], newpage: false)

== Areas in terms of the side $s$

The method of Lesson 7 does not change: find the side $s$ on the base, write the area $A$ of one cross section, and integrate. Only the area formula changes. In every problem, $s$ is the part of the cross section that *lies on the base*. Read the problem carefully to see which part that is.

#keybox(title: [Cross section areas, with $s$ on the base])[
  #set par(justify: false)
  #grid(columns: (1fr, 1fr), column-gutter: 14pt, row-gutter: 6pt, align: left + horizon,
    [Square: $A = s^2$], [Equilateral triangle: $A = display(sqrt(3)/4) s^2$],
    [Isosceles right, leg on base: $A = display(1/2) s^2$], [Isosceles right, hypotenuse on base: $A = display(1/4) s^2$],
    [Semicircle, diameter on base: $A = display(pi/8) s^2$], [Rectangle of height $h$: $A = s h$],
  )
]

#fig("p08_shapes", width: 100%, caption: [The four common cross sections. In each one, the side $s$ lies on the base (dashed line).])

Here is where each formula comes from.

- *Equilateral triangle.* All three sides are $s$. The height splits the base into two halves of $display(s/2)$, so by the Pythagorean Theorem the height is $sqrt(s^2 - s^2/4) = display(sqrt(3)/2) s$. Then $A = display(1/2) dot s dot display(sqrt(3)/2) s = display(sqrt(3)/4) s^2$.
- *Isosceles right triangle, a leg on the base.* The two legs are $s$ and $s$, so $A = display(1/2) s^2$.
- *Isosceles right triangle, the hypotenuse on the base.* The hypotenuse is $s$. The height from the right angle is $display(s/2)$, so $A = display(1/2) dot s dot display(s/2) = display(1/4) s^2$.
- *Semicircle, the diameter on the base.* The diameter is $s$, so the *radius* is $display(s/2)$. Then $A = display(1/2) pi (s/2)^2 = display(pi/8) s^2$.

#example("8.1", [Areas when $s = 6$])[
  Find the area of each cross section when the side on the base is $s = 6$: (a) an equilateral triangle, (b) an isosceles right triangle with a leg on the base, (c) an isosceles right triangle with the hypotenuse on the base, (d) a semicircle.

  #sol[ $s^2 = 36$. \
  (a) $A = display(sqrt(3)/4) dot 36 = 9 sqrt(3)$. #h(1em) (b) $A = display(1/2) dot 36 = 18$. #h(1em) (c) $A = display(1/4) dot 36 = 9$.
  \
  (d) The diameter is $6$, so the radius is $3$ and $A = display(1/2) pi dot 3^2 = display((9 pi)/2)$. The formula gives the same: $display(pi/8) dot 36 = display((9 pi)/2)$.]
]

#check("8.1")[
  + Find the area of an equilateral triangle with side $4$.
  + Find the area of a semicircle whose diameter is $10$.
  + An isosceles right triangle has its hypotenuse, of length $8$, on the base. Find its area.
  + An isosceles right triangle has a leg, of length $8$, on the base. Find its area.
  + A semicircle cross section has area $8 pi$, and its diameter lies on the base. How long is the diameter?
]

== Cross sections perpendicular to the #box[$x$-axis]

#grid(columns: (1fr, 34%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  As in Lesson 7, for cuts perpendicular to the #box[$x$-axis] the side is $s(x) = "top" - "bottom"$, and we integrate with $dif x$. The base can be any region from Lessons 4 to 6.

  The figure shows the base of Example 8.2: the region between $y = 4 - x^2$ and $y = x + 2$. The side $s$ at one value of $x$ is the orange segment. The cross section at that $x$ is an equilateral triangle that stands on this segment.
], fig("p08_equi_base", width: 100%, caption: [The base of Example 8.2 and the side $s$ at $x$.]))

#example("8.2", [Equilateral triangles])[
  #grid(columns: (1fr, 40%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  The base of a solid is the region between $y = 4 - x^2$ and $y = x + 2$ (Example 4.2). Cross sections perpendicular to the #box[$x$-axis] are equilateral triangles. Find the volume.

  #sol[ *Limits.* $4 - x^2 = x + 2$ gives $x^2 + x - 2 = 0$, so $(x + 2)(x - 1) = 0$ and $x = -2$ or $x = 1$.
  \
  *Top.* At $x = 0$: $4 > 2$, so $y = 4 - x^2$ is on top.]
  ], fig("p08_equi_solid", width: 100%, caption: [Equilateral triangle cross sections stand on the base.]))
  *Side.* $s = (4 - x^2) - (x + 2) = 2 - x - x^2$, and $s^2 = x^4 + 2 x^3 - 3 x^2 - 4 x + 4$.
  $ V = sqrt(3)/4 integral_(-2)^1 (2 - x - x^2)^2 dif x = sqrt(3)/4 [x^5/5 + x^4/2 - x^3 - 2 x^2 + 4 x]_(-2)^1. $
  The bracket is $display(17/10) - (-display(32/5)) = display(81/10)$. So $V = display(sqrt(3)/4 dot 81/10 = (81 sqrt(3))/40) approx 3.507$ cubic units.
]

#example("8.3", [Semicircles on a disc])[
  #grid(columns: (1fr, 40%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  The base of a solid is the disc $x^2 + y^2 <= 4$. Cross sections perpendicular to the #box[$x$-axis] are semicircles with their diameters on the base. Find the volume.

  #sol[ *Side.* $s = sqrt(4 - x^2) - (-sqrt(4 - x^2)) = 2 sqrt(4 - x^2)$. This is the *diameter*. The radius is $display(s/2) = sqrt(4 - x^2)$.]
  ], fig("p08_semi_solid", width: 100%, caption: [Semicircles on the disc: half of a ball.]))
  *Area.* $A = display(pi/8) s^2 = display(pi/8) dot 4 (4 - x^2) = display(pi/2) (4 - x^2)$.
  $ V = pi/2 integral_(-2)^2 (4 - x^2) dif x = pi/2 [4 x - x^3/3]_(-2)^2 = pi/2 dot 32/3 = (16 pi)/3 approx 16.755 "cubic units". $
  *Check.* The solid is half of a ball of radius $2$: $display(1/2 dot 4/3) pi dot 2^3 = display((16 pi)/3)$. If you used $s$ as the radius, you would get $4$ times too much.
]

#check("8.2")[
  Cross sections are perpendicular to the #box[$x$-axis]. Find the volume.
  + The base is the region under $y = sqrt(x)$, above the #box[$x$-axis], from $x = 0$ to $x = 4$. The cross sections are equilateral triangles.
  + The same base as in Problem 1, but the cross sections are semicircles with their diameters on the base.
  + The base is the triangle bounded by the #box[$x$-axis], the #box[$y$-axis], and $y = 2 - x$. The cross sections are isosceles right triangles with a leg on the base.
  + The base is the disc $x^2 + y^2 <= 9$. The cross sections are isosceles right triangles with the hypotenuse on the base.
]

== Cross sections perpendicular to the #box[$y$-axis]

For cuts perpendicular to the #box[$y$-axis] the side is horizontal: $s(y) = "right" - "left"$, with each curve written as $x = g(y)$, limits that are values of $y$, and $dif y$.

#grid(columns: (1fr, 34%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  The figure shows the base of Example 8.4: the region between the parabola $x = y^2$ and the line $x = y + 2$ (Example 5.2). The side at one value of $y$ is the orange segment.
], fig("p08_leg_base", width: 100%, caption: [The side at $y$ goes from $x = y^2$ to $x = y + 2$.]))

#example("8.4", [Right triangles, perpendicular to the #box[$y$-axis]])[
  #grid(columns: (1fr, 42%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  The base of a solid is the region bounded by $x = y^2$ and $x = y + 2$. Cross sections perpendicular to the #box[$y$-axis] are isosceles right triangles with a leg on the base. Find the volume.

  #sol[ *Limits.* $y^2 = y + 2$ gives $y^2 - y - 2 = 0$, so $(y - 2)(y + 1) = 0$ and $y = -1$ or $y = 2$.]
  ], fig("p08_leg_solid", width: 100%, caption: [Isosceles right triangles with a leg on the base.]))
  *Right and left.* At $y = 0$: $x = 2$ on the line and $x = 0$ on the parabola, so the line $x = y + 2$ is on the right.
  \
  *Side.* $s = (y + 2) - y^2$, and $A = display(1/2) s^2$.
  $ V = 1/2 integral_(-1)^2 (y + 2 - y^2)^2 dif y = 1/2 dot 81/10 = 81/20 = 4.05 "cubic units". $
  (The integral $display(integral_(-1)^2 (y + 2 - y^2)^2 dif y = 81/10)$ is Problem 4 of Check 7.3.)
]

#check("8.3")[
  Cross sections are perpendicular to the #box[$y$-axis]. Find the volume.
  + The base is the region bounded by $y = x^2$ and $y = 4$. The cross sections are semicircles with their diameters on the base.
  + The base is the triangle bounded by $y = 2x$, $y = 4$, and the #box[$y$-axis]. The cross sections are isosceles right triangles with the hypotenuse on the base.
  + The base is the region bounded by $x = y^2$ and $x = 4$. The cross sections are equilateral triangles.
  + The base is the region bounded by $y = ln x$, the #box[$x$-axis], and $x = e$. The cross sections are semicircles with their diameters on the base. (Write $y = ln x$ as $x = e^y$.)
]

== Comparing shapes, and an AP problem

Every area formula in this lesson has the form $A = c dot s^2$ for a number $c$. So on the same base, with cuts perpendicular to the #box[$x$-axis],
$ V = integral_a^b c dot s(x)^2 dif x = c integral_a^b s(x)^2 dif x. $
The integral $display(integral_a^b s(x)^2 dif x)$ is the volume with *square* cross sections. To get the volume for another shape, multiply it by that shape's $c$. (For cuts perpendicular to the #box[$y$-axis], the same is true with $s(y)$ and $dif y$.)

#example("8.5", [Five solids on one base])[
  #grid(columns: (1fr, 46%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  The base is the region under $y = sqrt(x)$, above the #box[$x$-axis], from $x = 0$ to $x = 4$, and cross sections are perpendicular to the #box[$x$-axis]. Find the volume for each shape, and order the solids from largest to smallest.

  #sol[ With squares, $display(integral_0^4 (sqrt(x))^2 dif x = 8)$ (Example 7.1). Multiply $8$ by each $c$ (table).
  \
  *Order:* square, leg on base, equilateral, semicircle, hypotenuse on base.]
  ], align(center, table(columns: 3, align: (left, center, center), inset: (x: 6pt, y: 5pt), stroke: 0.5pt + rgb("#9aa7b4"),
    [*Shape*], [$c$], [*Volume*],
    [Square], [$1$], [$8$],
    [Leg on base], [$display(1/2)$], [$4$],
    [Equilateral], [$display(sqrt(3)/4)$], [$2 sqrt(3) approx 3.464$],
    [Semicircle], [$display(pi/8)$], [$pi approx 3.142$],
    [Hypotenuse on base], [$display(1/4)$], [$2$],
  )))
]

On the AP exam a cross section question is usually one part of a longer problem about one region $R$. You earn points for the integral expression (the area formula, the side $s$, and the limits) and for the answer.

#example("8.6", [#calc AP style: one region, several questions])[
  #v(-10pt)
  #grid(columns: (1fr, 32.5%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  Let $R$ be the region between $y = 4 - x^2$ and $y = e^x$.
  \ (a) Find the area of $R$.
  \ (b) $R$ is the base of a solid whose cross sections perpendicular to the #box[$x$-axis] are squares. Find its volume.
  \ (c) Do the same for semicircles with their diameters in $R$.
  ], fig("p08_frq_base", width: 100%, caption: [The region $R$ and the side $s$.]))

  #sol[ Solve $4 - x^2 = e^x$ with the calculator and store the answers: $a approx -1.964636$ and $b approx 1.058006$ (the dots). At $x = 0$, $4 > 1$, so $4 - x^2$ is on top, and $s = 4 - x^2 - e^x$.]
  \
  (a) $display("Area" = integral_a^b (4 - x^2 - e^x) dif x approx 6.428)$ square units.
  \
  (b) $display(V = integral_a^b (4 - x^2 - e^x)^2 dif x approx 16.353)$ cubic units.
  \
  (c) $display(V = pi/8 integral_a^b (4 - x^2 - e^x)^2 dif x approx 6.422)$ cubic units. (This is $display(pi/8)$ times the answer to (b).)
]

#check("8.4")[
  + A solid on base $R$ with square cross sections perpendicular to the #box[$x$-axis] has volume $12$. Find the volume of the solid on the same base whose cross sections perpendicular to the #box[$x$-axis] are (a) semicircles with their diameters on the base, (b) equilateral triangles.
  + The base is the region between $y = x$ and $y = x^2$. Cross sections are perpendicular to the #box[$x$-axis]. Find the volume for each of the five shapes of Example 8.5.
  + #calc The base is the region between $y = ln x$ and $y = x - 2$ (Check 4.4). Cross sections perpendicular to the #box[$x$-axis] are semicircles with their diameters on the base. Find the volume.
]

#warnbox[
  - *Using $s$ as the radius.* For a semicircle the side on the base is the *diameter*, so the radius is $display(s/2)$ and $A = display(pi/8) s^2$. Using $A = display(1/2) pi s^2$ makes the volume $4$ times too big.
  - *Mixing up the right triangles.* A leg on the base gives $display(1/2) s^2$. The hypotenuse on the base gives $display(1/4) s^2$. Read which side lies on the base.
  - *A wrong height for the equilateral triangle.* Its height is $display(sqrt(3)/2) s$, not $s$.
  - *Losing the constant.* Keep $display(sqrt(3)/4)$, $display(1/2)$, $display(1/4)$, or $display(pi/8)$ in front of the integral all the way to the answer.
  - *The wrong variable.* Perpendicular to the #box[$y$-axis] means $s(y) = "right" - "left"$ and $dif y$.
]

#practice(8)[
  + The side on the base is $s = 3x$. Write the area $A(x)$ of the cross section for (a) an equilateral triangle, (b) an isosceles right triangle with a leg on the base, (c) an isosceles right triangle with the hypotenuse on the base, (d) a semicircle.
  + The base is the region under $y = x$, above the #box[$x$-axis], from $x = 0$ to $x = 3$. Cross sections perpendicular to the #box[$x$-axis] are equilateral triangles. Find the volume.
  + The base is the region under $y = sqrt(x)$, above the #box[$x$-axis], from $x = 0$ to $x = 9$. Cross sections perpendicular to the #box[$x$-axis] are semicircles with their diameters on the base. Find the volume.
  + The base is the region under $y = e^x$, above the #box[$x$-axis], from $x = 0$ to $x = 2$. Cross sections perpendicular to the #box[$x$-axis] are isosceles right triangles with a leg on the base. Find the volume.
  + The base is the disc $x^2 + y^2 <= 1$. Cross sections perpendicular to the #box[$x$-axis] are equilateral triangles. Find the volume.
  + The base is the disc $x^2 + y^2 <= 16$. Cross sections perpendicular to the #box[$x$-axis] are isosceles right triangles with the hypotenuse on the base. Find the volume.
  + The base is the region between $y = x^2$ and $y = 2x$. Cross sections perpendicular to the #box[$x$-axis] are semicircles with their diameters on the base. Find the volume.
  + The base is the region between $y = 1 - x^2$ and $y = x^2 - 1$. Cross sections perpendicular to the #box[$x$-axis] are equilateral triangles. Find the volume.
  + The base is the region bounded by $y = x^2$ and $y = 9$. Cross sections perpendicular to the #box[$y$-axis] are isosceles right triangles with the hypotenuse on the base. Find the volume.
  + The base is the triangle bounded by the #box[$x$-axis], the #box[$y$-axis], and the line $x + 2 y = 4$. Cross sections perpendicular to the #box[$y$-axis] are semicircles with their diameters on the base. Find the volume.
  + The base is the region under $y = sqrt(x)$, above the #box[$x$-axis], from $x = 0$ to $x = 4$. Cross sections perpendicular to the #box[$x$-axis] are semicircles with their diameters on the base. A student writes $display(V = pi/2 integral_0^4 (sqrt(x))^2 dif x = 4 pi)$. Find the mistake and the correct volume.
  + #block(breakable: false)[*AP style.* The base of a solid is the region bounded by $y = sqrt(x)$, the #box[$x$-axis], and $x = 4$. Cross sections perpendicular to the #box[$y$-axis] are equilateral triangles. Which integral gives the volume?
    #choices2([$display(sqrt(3)/4 integral_0^4 x dif x)$], [$display(sqrt(3)/4 integral_0^2 (4 - y^2)^2 dif y)$], [$display(sqrt(3)/4 integral_0^2 y^4 dif y)$], [$display(sqrt(3)/2 integral_0^2 (4 - y^2)^2 dif y)$])]
  + #calc *AP style.* Let $R$ be the region between $y = display(4/(1 + x^2))$ and $y = x^2$. \
    (a) Find the area of $R$. \
    (b) $R$ is the base of a solid whose cross sections perpendicular to the #box[$x$-axis] are semicircles with their diameters in $R$. Write an integral expression for its volume, and find the volume. \
    (c) Find the volume if the cross sections are equilateral triangles instead.
  + The base of a solid is the region under $y = sqrt(x)$, above the #box[$x$-axis], from $x = 0$ to $x = k$, where $k > 0$. Cross sections perpendicular to the #box[$x$-axis] are semicircles with their diameters on the base. The volume is $9 pi$. Find $k$.
]
