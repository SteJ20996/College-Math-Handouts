#import "tpl.typ": *

#lesson(3, [Sketching Slope Fields], [Goal: draw the slope field of a differential equation by computing slopes at grid points, and read from the equation where the segments are flat, rising, falling, or missing.], newpage: false)

== The slope at every point

Many differential equations are hard to solve, and some cannot be solved with a formula at all. But an equation of the form
$ (d y)/(d x) = F(x, y) $
already tells us a lot. If a solution curve passes through the point $(x, y)$, then its slope at that point is $F(x, y)$. So we know the slope of a solution at every point of the plane, even before we know any solution.

For example, take $(d y)/(d x) = x + y$. The solution curve through $(1, 2)$ has slope $1 + 2 = 3$ at that point. The solution curve through $(-2, 2)$ has slope $-2 + 2 = 0$ there, so its tangent line is horizontal.

#defbox(title: "Slope field")[
  Pick a grid of points. At each grid point $(a, b)$, draw a *short line segment* through the point with slope $F(a, b)$. The picture made by all these segments is the *slope field* (also called a *direction field*) of $(d y)/(d x) = F(x, y)$.

  Each segment is a tiny piece of the tangent line to the solution curve through that point.
]

#example("3.1", [Slopes of solution curves])[
  Consider $(d y)/(d x) = x^2 - 2y$. Find the slope of the solution curve at (a) $(0, 0)$, (b) $(2, 1)$, (c) $(-1, 3)$. (d) Is the solution curve through $(1, -1)$ rising or falling at that point?

  #sol[ Put the $x$-value and the $y$-value of the point into $x^2 - 2y$. Keep the order: the first number is $x$.
  \ (a) $0^2 - 2(0) = 0$. The segment at $(0, 0)$ is horizontal.
  \ (b) $2^2 - 2(1) = 2$. #h(1.5em) (c) $(-1)^2 - 2(3) = 1 - 6 = -5$.
  \ (d) $1^2 - 2(-1) = 1 + 2 = 3 > 0$, so the curve is rising (increasing) at $(1, -1)$.]
]

#keybox(title: "Drawing one segment")[
  - Slope $0$: a horizontal segment. Slope $1$: it rises at $45 degree$. Slope $-1$: it falls at $45 degree$.
  - Positive slope: the segment rises from left to right. Negative slope: it falls.
  - The larger the size $abs(m)$ of the slope, the steeper the segment.
  - All segments have the same short length, are centered on their points, and do not touch each other.
]

#fig("p03_ruler", width: 80%, caption: [Segments with slopes from $-3$ to $3$. Each one is centered on its point.])

#example("3.2", [A table of slopes, then the field])[
  Sketch the slope field of $(d y)/(d x) = x + y$ at the $25$ points whose coordinates $x$ and $y$ are $-2$, $-1$, $0$, $1$, or $2$.

  #sol[ First make a table of $x + y$. Put the row $y = 2$ on top, so the table looks like the plane.
  #grid(columns: (1fr, 43%), column-gutter: 12pt, align: horizon, [
  #align(center, table(
    columns: 6, align: center + horizon, inset: (x: 6pt, y: 5pt), stroke: 0.5pt + rgb("#9aa7b4"),
    fill: (x, y) => if x == 0 or y == 0 { accent-light } else { none },
    [$y backslash x$], [$-2$], [$-1$], [$0$], [$1$], [$2$],
    [$2$], [$0$], [$1$], [$2$], [$3$], [$4$],
    [$1$], [$-1$], [$0$], [$1$], [$2$], [$3$],
    [$0$], [$-2$], [$-1$], [$0$], [$1$], [$2$],
    [$-1$], [$-3$], [$-2$], [$-1$], [$0$], [$1$],
    [$-2$], [$-4$], [$-3$], [$-2$], [$-1$], [$0$],
  ))
  #set par(justify: false)
  Then draw one segment at each point with the slope from the table. The slope $4$ at $(2, 2)$ is the steepest rising segment; $-4$ at $(-2, -2)$ is the steepest falling one.
  ], fig("p03_ex2", width: 100%, caption: [The slope field of $(d y)/(d x) = x + y$.]))
  Notice that the slopes are equal along each line $x + y = c$. For example, every segment on the line $y = -x$ is horizontal.]
]

#check("3.1")[
  + For $(d y)/(d x) = 3x - y^2$, find the slope of the solution curve at $(1, 1)$, $(0, 2)$, and $(-1, -1)$.
  + For $(d y)/(d x) = x y - 1$, find the slope of the solution curve at $(2, 3)$ and at $(-1, 2)$.
  + For $(d y)/(d x) = 2y - x$, is the solution curve through $(3, 1)$ rising or falling at that point?
  + For $(d y)/(d x) = x - 2y$, which segment is steeper: the one at $(1, 2)$ or the one at $(2, -3)$?
  + Make a table of slopes for $(d y)/(d x) = y - x$ at the nine points whose coordinates $x$ and $y$ are $-1$, $0$, or $1$. Put the row $y = 1$ on top.
]

== Equations that use only $x$ or only $y$

If $F$ has no $y$ in it, the equation is $(d y)/(d x) = f(x)$. Then all points with the same $x$ get the same slope: the segments in each *column* (each vertical line) are parallel. Moving up or down does not change the picture. This matches Lesson 2: the solutions are $y = $ (an antiderivative of $f$) $+ C$, and changing $C$ slides a curve up or down. So the solution curves are *vertical shifts* of each other.

If $F$ has no $x$ in it, the equation is $(d y)/(d x) = g(y)$. Then all points with the same $y$ get the same slope: the segments in each *row* (each horizontal line) are parallel. Sliding a solution curve left or right gives another solution curve, so the solution curves are *horizontal shifts* of each other.

#example("3.3", [Two simple fields])[
  Describe the slope fields of (a) $(d y)/(d x) = x$ and (b) $(d y)/(d x) = y$, and their solution curves.

  #sol[ (a) The slope equals $x$: it is $-2$ in the column $x = -2$, $0$ on the $y$-axis, $2$ in the column $x = 2$, and so on, the same all the way up each column. The solutions are $y = display(x^2/2) + C$. The curves in the picture ($C = -2$, $-1$, $0$) are the same parabola moved up or down.
  \ (b) The slope equals $y$: all segments in the row $y = 0$ are horizontal, the segments rise above the $x$-axis and fall below it, and they get steeper farther from the $x$-axis. The solutions are $y = C e^x$ (check: $y' = C e^x = y$). The curves through $(0, 1)$ and $(1, 1)$ are $y = e^x$ and $y = e^(x - 1)$: the same curve, moved $1$ unit to the right. The lower curve, through $(0, -1)$, is $y = -e^x$. The row of flat segments on the $x$-axis is the constant solution $y = 0$.]
]

#fig("p03_ex3", width: 82%, caption: [Left: in each column the segments are parallel, and the solution curves are vertical shifts. Right: in each row the segments are parallel, and the solution curves are horizontal shifts.])

#keybox(title: "Patterns to look for")[
  - $F$ uses only $x$: equal slopes in each *column*. Solution curves are vertical shifts of each other.
  - $F$ uses only $y$: equal slopes in each *row*. Solution curves are horizontal shifts of each other.
  - $F$ is a constant number: all segments are parallel, and the solution curves are parallel lines.
  - $F$ uses both $x$ and $y$: the slopes change along rows and along columns, as in Example 3.2.
]

#check("3.2")[
  + For each equation, say whether the segments are equal in each column, equal in each row, both, or neither: \ (a) $(d y)/(d x) = cos x$ #h(1em) (b) $(d y)/(d x) = y^2 - 4$ #h(1em) (c) $(d y)/(d x) = x - y^2$ #h(1em) (d) $(d y)/(d x) = 5$
  + For $(d y)/(d x) = 2x$, write the general solution and explain why the solution curves are vertical shifts of each other.
  + For $(d y)/(d x) = 1 - y$, the slope at $(0, 3)$ is $-2$. Without any new work, give the slope at $(5, 3)$ and at $(-40, 3)$. Explain.
  + The solution of $(d y)/(d x) = y$ through $(0, 1)$ is $y = e^x$. The solution curve through $(2, 1)$ is a horizontal shift of it. Write its equation and check that it solves the differential equation.
]

== Where the slopes are zero, positive, negative, or missing

You do not have to compute every grid point to know the shape of a field. To find *all* the horizontal segments at once, solve $F(x, y) = 0$. The answer is usually a curve, often a line. On one side of it $F > 0$ (segments rise), and on the other side $F < 0$ (segments fall), unless $F$ is undefined somewhere in between. In the same way, along a curve $F(x, y) = c$ all the segments have the same slope $c$.

#grid(columns: (1fr, 40%), column-gutter: 14pt, align: horizon, [
#example("3.4", [Zero, positive, and negative slopes])[
  #set par(justify: false)
  Consider $(d y)/(d x) = x - y$. (a) Where are the segments horizontal? (b) Where do they rise, and where do they fall? (c) Show that every segment on the line $y = x - 1$ has slope $1$.

  #sol[ (a) $x - y = 0$ exactly when $y = x$. Every segment on the line $y = x$ (red) is horizontal.
  \ (b) $x - y > 0$ when $y < x$: below the red line the segments rise. Above it ($y > x$) they fall.
  \ (c) On $y = x - 1$: $x - y = x - (x - 1) = 1$. The line itself has slope $1$ too, so the segments lie right along the green line. You will use this in Lesson 4.]
]
], fig("p03_ex4", width: 100%, caption: [Field of $(d y)/(d x) = x - y$. Red: $y = x$ (slope $0$). Green: $y = x - 1$ (slope $1$).]))

Sometimes $F(x, y)$ is not defined at some points, for example when there is a division by zero. At such a point the equation gives no slope, so *no segment is drawn*. Close to such points the slopes are often very large, so the nearby segments are almost vertical.

#grid(columns: (1fr, 40%), column-gutter: 14pt, align: horizon, [
#example("3.5", [Missing segments])[
  #set par(justify: false)
  Consider $(d y)/(d x) = -display(x/y)$. (a) Where is no segment drawn? (b) Where are the segments horizontal? (c) Where do they rise and where do they fall?

  #sol[ (a) The fraction is undefined when $y = 0$, so no segments are drawn on the $x$-axis.
  \ (b) $-display(x/y) = 0$ when $x = 0$ (and $y != 0$): horizontal segments on the $y$-axis.
  \ (c) In the first and third quadrants, $x$ and $y$ have the same sign, so $-display(x/y) < 0$: the segments fall. In the second and fourth quadrants they rise.]
]
], fig("p03_ex5", width: 100%, caption: [The slope field of $(d y)/(d x) = -display(x/y)$ with the circles $x^2 + y^2 = 1$ and $x^2 + y^2 = 4$.]))

The segments in Example 3.5 seem to go around the origin. In Lesson 2 you checked that the circle $x^2 + y^2 = 25$ solves $(d y)/(d x) = -display(x/y)$, and the same check works for every circle centered at the origin. The top half and the bottom half of each circle are two separate solution curves; each one stops at the $x$-axis, where the slope is undefined.

#check("3.3")[
  + For $(d y)/(d x) = y - 3x$, on which line are the segments horizontal? On which side of that line do the segments rise?
  + For $(d y)/(d x) = x y$, where are the segments horizontal? In which quadrants do they rise, and in which do they fall?
  + For $(d y)/(d x) = x^2 - y$, on which curve are the segments horizontal? Where do the segments fall?
  + For $(d y)/(d x) = display((y - 1)/x)$, where is no segment drawn? Where are the segments horizontal?
]

== AP style: sketch the slope field at the points shown

On the AP exam you are often given a grid of dots and asked to "sketch the slope field at the nine points indicated". You draw one short segment through each dot.

#tipbox(title: "What graders look for")[
  + Make a small table of slopes first, so that you do not mix up $x$ and $y$.
  + Draw a segment through every dot, centered on the dot.
  + Slope $0$ must look clearly flat. Positive slopes must rise, negative slopes must fall.
  + Larger slopes must look steeper than smaller ones. The exact angle is not needed.
  + Draw nothing else (no solution curves) unless the problem asks for it.
]

#example("3.6", [Nine points])[
  Sketch the slope field of $(d y)/(d x) = 2x - y$ at the nine points with $x = -1, 0, 1$ and $y = -1, 0, 1$.

  #sol[ Table of $2x - y$ (row $y = 1$ on top):]
  #vtable(([$y backslash x$], [$-1$], [$0$], [$1$]), ([$1$], [$-3$], [$-1$], [$1$]), ([$0$], [$-2$], [$0$], [$2$]), ([$-1$], [$-1$], [$1$], [$3$]))
  #grid(columns: (1fr, 64%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  Then draw one short segment through each dot. The only horizontal segment is at the origin. The steepest segments are at $(1, -1)$ and $(-1, 1)$.
  ], fig("p03_ex6", width: 100%, caption: [Left: the grid as it is given. Right: the finished slope field.]))
]

#check("3.4")[
  Draw on the grids below. Make a table first.
  + Grid (1): sketch the slope field of $(d y)/(d x) = x + 1$ at the nine points shown.
  + Grid (2): sketch the slope field of $(d y)/(d x) = y - 1$ at the nine points shown.
  + Grid (3): sketch the slope field of $(d y)/(d x) = x y$ at the twelve points shown.
  + For Problem 1, how would your drawing change if the dots were at $y = 5$, $6$, and $7$ instead of $y = -1$, $0$, and $1$? Explain.
  #fig("p03_c4", width: 92%, caption: [Grids for Check 3.4.])
]

#warnbox[
  - *Swapping $x$ and $y$.* At the point $(2, 1)$, $x = 2$ and $y = 1$. A table with labeled rows and columns prevents this.
  - *Long segments or connected segments.* Each segment is short and centered on its dot. Do not join them into a curve.
  - *Drawing slope $0$ as a vertical segment.* Slope $0$ is horizontal. A vertical segment would mean an undefined slope.
  - *Mixing up rows and columns.* If $F$ uses only $x$, the slopes are equal in each *column* (same $x$), not in each row.
  - *Drawing a segment where $F$ is undefined.* At such a point leave the dot without a segment.
]

#practice(3)[
  + For $(d y)/(d x) = x^2 - y$, find the slope of the solution curve at $(2, -1)$, $(0, 3)$, and $(-3, 9)$.
  + For $(d y)/(d x) = 3 - x y$, is the solution curve through $(2, 4)$ rising or falling at that point?
  #block(sticky: true)[Grids A and B are for Problems 4 and 6.]
  #grid(columns: (1fr, 43%), column-gutter: 14pt, align: horizon, [
  #set enum(start: 3)
  + Make a table of slopes for $(d y)/(d x) = x + 2y$ at the nine points of Grid A.
  + Sketch the slope field of $(d y)/(d x) = x + 2y$ on Grid A.
  ], fig("p03_pab", width: 100%, caption: [Grids A and B.]))
  #set enum(start: 5)
  + For each equation, say whether the slopes are equal in each column, in each row, or neither: \ (a) $(d y)/(d x) = x^3 - x$ #h(1em) (b) $(d y)/(d x) = sin y$ #h(1em) (c) $(d y)/(d x) = e^(x + y)$ #h(1em) (d) $(d y)/(d x) = y - 3$
  + For $(d y)/(d x) = 2 - y$: (a) where are the segments horizontal? (b) where do they rise, and where do they fall? (c) Sketch the slope field at the twelve points of Grid B.
  + For $(d y)/(d x) = 3x^2 - 2$, write the general solution and explain why the solution curves are vertical shifts of each other.
  + For $(d y)/(d x) = x(y - 2)$, find all points where the segments are horizontal. In which regions do the segments rise?
  + For $(d y)/(d x) = x - 2y$, find the line on which all segments are horizontal and the line on which all segments have slope $1$.
  + For $(d y)/(d x) = display(y/x)$, where is no segment drawn? Show that every segment on the line $y = 2x$ has slope $2$.
  + A student sketching the slope field of $(d y)/(d x) = x - y$ draws a rising segment at $(1, 3)$. Explain the mistake.
  + For $(d y)/(d x) = x^2 + y^2$, explain why no segment falls. Where is the only horizontal segment? Where are the segments steepest within the square $-2 <= x <= 2$, $-2 <= y <= 2$?
  #block(sticky: true)[Grids C and D are for Problems 13 and 14.]
  #grid(columns: (1fr, 50%), column-gutter: 14pt, align: horizon, [
  #set enum(start: 13)
  + *AP style.* Consider $(d y)/(d x) = y(x - y)$. (a) On Grid C, sketch the slope field at the twelve points shown. (b) Describe all points in the $x y$-plane where the slopes are positive. (c) Explain why $y = 0$ is a solution of the differential equation.
  ], fig("p03_pcd", width: 100%, caption: [Grids C and D.]))
  #set enum(start: 14)
  + *AP style.* Consider $(d y)/(d x) = -display((2x)/y)$. (a) Where is the slope undefined? (b) On Grid D, sketch the slope field at the nine points shown. (c) Use implicit differentiation to show that every curve $2x^2 + y^2 = C$ satisfies the differential equation.
]
