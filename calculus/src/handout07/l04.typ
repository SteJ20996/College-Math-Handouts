#import "tpl.typ": *

#lesson(4, [Reasoning Using Slope Fields], [Goal: match a slope field with its equation, sketch solution curves on a field, and use equilibrium solutions to describe what solutions do in the long run.], newpage: false)

== Matching a slope field with its equation

A common AP question shows a slope field and four equations and asks which equation the field could belong to. You do not need to check every segment. Use quick tests, and cross out a choice as soon as it fails one test.

#keybox(title: "Tests for matching a field with an equation")[
  + *Rows or columns.* Equal slopes in every column: $F$ uses only $x$. Equal slopes in every row: $F$ uses only $y$.
  + *Along the $x$-axis.* Put $y = 0$ into each choice and compare with the segments on the $x$-axis.
  + *Along the $y$-axis.* Put $x = 0$ into each choice and compare with the segments on the $y$-axis.
  + *Horizontal segments.* They sit exactly where $F(x, y) = 0$.
  + *Signs.* Are the segments rising or falling in each quadrant (or each region)?
  + *Missing segments.* No segment at a point means $F$ is undefined there.
  When only one choice is left, test one or two more points to be sure.
]

#example("4.1", [Rows that repeat])[
  #grid(columns: (1fr, 35%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  Which differential equation could the slope field at the right represent?
  #choices2([$(d y)/(d x) = x - 1$], [$(d y)/(d x) = y - 1$], [$(d y)/(d x) = 1 - y$], [$(d y)/(d x) = 1 - x$])

  #sol[ Every row has equal slopes, so $F$ uses only $y$. Choices (A) and (D) use only $x$: cross them out.
  \ The segments in the row $y = 1$ are horizontal. Both (B) and (C) give $0$ there, so look at another row.]
  ], fig("p04_ex1", width: 100%, caption: [The slope field for Examples 4.1 and 4.6.]))
  At $(0, 2)$ the segment falls. (B) gives $2 - 1 = 1 > 0$: out. (C) gives $1 - 2 = -1 < 0$. #sym.checkmark
  One more point: at $(0, -1)$, (C) gives $1 - (-1) = 2$, and the segment there rises steeply. The answer is (C).
]

#example("4.2", [AP style: four choices])[
  #grid(columns: (1fr, 33%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  Which differential equation could the slope field at the right represent?
  #choices2([$(d y)/(d x) = x + y$], [$(d y)/(d x) = display(x/y)$], [$(d y)/(d x) = x y$], [$(d y)/(d x) = x^2 y$])
  ], fig("p04_ex2", width: 100%, caption: [The slope field for Example 4.2.]))
  #sol[ All segments on the $x$-axis are horizontal.
  \ (A) gives slope $x$ on the $x$-axis, for example $1$ at $(1, 0)$: out.
  \ (B) is undefined on the $x$-axis, but the field has segments there: out.]
  \ (D) gives $(-1)^2 (1) = 1 > 0$ at $(-1, 1)$, but the segment there falls: out.
  \ (C) $x y$ is $0$ on both axes, positive in the first and third quadrants, and negative in the second and fourth. #sym.checkmark At $(2, 1)$ it gives $2$, steeper than the slope $1$ at $(1, 1)$, as in the picture. The answer is (C).
]

#check("4.1")[
  #grid(columns: (1fr, 54%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  The four slope fields I to IV are drawn on the same grid. Match each equation with its field, and name a test you used.
  + $(d y)/(d x) = 1 - x$
  + $(d y)/(d x) = y - 1$
  + $(d y)/(d x) = x + y$
  + $(d y)/(d x) = x - y$
  ], fig("p04_c1", width: 100%, caption: [Slope fields I to IV for Check 4.1.]))
]

== Sketching a solution curve

A *solution curve through a point* is the graph of the particular solution whose graph passes through that point. The slope field lets you sketch it without solving the equation.

#colorbox("Sketching the solution curve through a given point", [
  - Start at the point. Move a little to the right in the direction of the segment there.
  - Keep going. The curve is tangent to the segments it meets, and between segments its direction is a blend of the nearby ones. It runs along the segments; it never cuts across them.
  - Go back to the point and sketch to the left in the same way, unless the problem asks for one side only.
  - For the equations in this lesson, only one solution curve passes through each point. So two different solution curves never cross or touch.
], green-c, green-light, breakable: true)

#example("4.3", [Three solution curves])[
  #grid(columns: (1fr, 34%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  The slope field of $(d y)/(d x) = x - y$ is shown. Sketch the solution curves through $(0, 1)$, $(0, -1)$, and $(0, -2)$. Describe them.

  #sol[ *Through $(0, 1)$:* the slope there is $0 - 1 = -1$, so the curve starts by falling to the right. It becomes flat where it meets the line $y = x$ (the horizontal segments of Example 3.4), and then it rises. To the left of $(0, 1)$ the segments are steep and falling, so moving left the curve climbs fast.]
  ], fig("p04_ex3", width: 100%, caption: [The slope field of $(d y)/(d x) = x - y$ and the solution curves of Example 4.3.]))
  *Through $(0, -1)$:* the point is on the line $y = x - 1$, and Example 3.4 showed that every segment on that line has slope $1$, the slope of the line itself. So this solution curve *is* the line $y = x - 1$.
  \ *Through $(0, -2)$:* the slope starts at $2$; the curve rises and bends toward the line $y = x - 1$ from below.
]

In Example 4.3, as $x$ gets larger, the other two curves come closer and closer to the line $y = x - 1$, one from above and one from below. They never touch it, because the line is itself a solution curve.

#check("4.2")[
  #grid(columns: (1fr, 36%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  The slope field of $(d y)/(d x) = x + y$ is shown at the right. Draw on it.
  + Sketch the solution curve through $(0, 0)$.
  + Sketch the solution curve through $(0, 1)$.
  + Sketch the solution curve through $(0, -1)$. What kind of curve is it? Check your answer with the equation.
  ], fig("p04_c2", width: 100%, caption: [The slope field of $(d y)/(d x) = x + y$.]))
  #set enum(start: 4)
  + Explain why the solution curve through $(0, 0)$ has its lowest point at $(0, 0)$.
  + Can the solution curve through $(0, 1)$ ever touch the one through $(0, -1)$? Explain.
]

== Equilibrium solutions and the long run

Recall from Lesson 2: a constant function $y = c$ is an *equilibrium solution* exactly when $F(x, c) = 0$ for every $x$. In a slope field it shows up as a *whole row of horizontal segments*. Its graph, the horizontal line $y = c$, is itself a solution curve.

Since two solution curves never cross, *no solution curve can cross an equilibrium line*. A solution that starts between two equilibrium lines stays between them for all $x$. It can come closer and closer to a line, but it never reaches it.

To see what happens near an equilibrium line, look just above it and just below it. If the solutions on both sides move toward the line as $x$ increases, nearby solutions approach it in the long run. (Such an equilibrium is called *stable*.) If solutions move away from it on at least one side, it is called *unstable*. You may explain this with words or arrows instead of these names.

#example("4.4", [Equilibrium lines and the long run])[
  #grid(columns: (1fr, 38%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  Consider $(d y)/(d x) = y(2 - y)$ for $x >= 0$. (a) Find the equilibrium solutions. (b) Describe the solution through $(0, 1)$ and find $lim_(x -> oo) y$. (c) Do the same through $(0, 3)$. (d) Describe the solution through $(0, -0.5)$.

  #sol[ (a) $y(2 - y) = 0$ when $y = 0$ or $y = 2$. These rows of horizontal segments are the equilibrium solutions $y = 0$ and $y = 2$ (green).
  \ (b) For $0 < y < 2$, $y(2 - y) > 0$: the curve rises. It cannot cross $y = 2$, so it rises toward $2$: $lim_(x -> oo) y = 2$.
  \ (c) For $y > 2$, $y(2 - y) < 0$: the curve falls toward $2$ but stays above it. Again $lim_(x -> oo) y = 2$.]
  ], fig("p04_ex4", width: 100%, caption: [The slope field of $(d y)/(d x) = y(2 - y)$ with the equilibrium lines $y = 0$ and $y = 2$ (green, dashed) and three solution curves.]))
  (d) For $y < 0$, both $y < 0$ and $2 - y > 0$, so $y(2 - y) < 0$: the curve falls, and it falls faster and faster as it moves away from $y = 0$. It decreases without bound (it leaves the bottom of the picture).
  \ So solutions near $y = 2$ move toward it from both sides, while solutions near $y = 0$ move away from it. The equilibrium $y = 2$ is stable, and $y = 0$ is unstable.
]

#check("4.3")[
  #grid(columns: (1fr, 42%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  The slope field of $(d y)/(d x) = (y - 1)(y - 3)$ for $x >= 0$ is shown at the right.
  + Find the equilibrium solutions. Where do you see them in the field?
  + Is the solution through $(0, 2)$ increasing or decreasing? Find its limit as $x -> oo$.
  + Describe the solutions through $(0, 0)$ and through $(0, 3.5)$ in the long run.
  + Without a picture: for $(d y)/(d x) = 3 - y$, find the equilibrium solution and $lim_(x -> oo) y$ for the solutions through $(0, 10)$ and through $(0, -2)$.
  ], fig("p04_c3", width: 100%, caption: [The slope field of $(d y)/(d x) = (y - 1)(y - 3)$.]))
]

== Checking a field, and matching solutions

A slope field drawn by hand can contain a mistake. To check it, use the tests above: rows or columns, the axes, the zero slopes, and the signs. Then compute the slope at any segment that looks out of place.

#example("4.5", [Find the wrong segment])[
  #grid(columns: (1fr, 36%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  The slope field at the right was drawn for $(d y)/(d x) = x + y - 1$, but one segment is wrong. Find it.

  #sol[ The slope is $0$ where $y = 1 - x$: at $(-1, 2)$, $(0, 1)$, $(1, 0)$, and $(2, -1)$. All four segments are horizontal. #sym.checkmark
  \ Above this line $x + y - 1 > 0$, so every segment there should rise. The segment at $(1, 2)$ falls. The correct slope there is $1 + 2 - 1 = 2$.
  \ Below the line every segment should fall, and each one does. So every other segment matches the equation.]
  ], fig("p04_ex6", width: 100%, caption: [A slope field for $(d y)/(d x) = x + y - 1$ with one wrong segment.]))
]

Sometimes the choices are *families of functions* instead of equations. Differentiate each family and test the result against the field, just as before.

#example("4.6", [Which family fits the field?])[
  Which family could give the solution curves of the slope field in Example 4.1?
  #choices2([$y = 1 + C e^(-x)$], [$y = x - display(x^2/2) + C$], [$y = 1 + C e^x$], [$y = C - x$])

  #sol[ (B) gives $y' = 1 - x$ and (D) gives $y' = -1$. These depend on $x$ only (or on nothing), so their fields have equal slopes in each column. The field has equal slopes in each *row*: out.
  \ (C) gives $y' = C e^x = y - 1$. At $(0, 2)$ that is $1 > 0$, but the segment there falls: out.
  \ (A) gives $y' = -C e^(-x) = -(y - 1) = 1 - y$, the equation of Example 4.1. The answer is (A).]
]

#check("4.4")[
  #grid(columns: (1fr, 38%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  + The slope field at the right was drawn for $(d y)/(d x) = x^2 - y$, but one segment is wrong. Find it and give the correct slope.
  + Which family solves $(d y)/(d x) = y$: $y = e^x + C$ or $y = C e^x$? Test each by differentiating.
  + A slope field has equal slopes in each column. The slopes are $0$ along the $y$-axis and $-1$ along the line $x = 1$. Which family could give its solution curves?
    #choices2([$y = x^2 + C$], [$y = C - display(x^2/2)$], [$y = C e^(-x)$], [$y = C - x$])
  ], fig("p04_c4", width: 100%, caption: [A slope field for $(d y)/(d x) = x^2 - y$ with one wrong segment.]))
  #set enum(start: 4)
  + Two students sketch the solutions of $(d y)/(d x) = y(2 - y)$ through $(0, 1)$ and through $(0, 3)$, and their curves cross at the point $(2, 2)$. Explain why this cannot happen.
]

#warnbox[
  - *Choosing after one matching point.* Many choices agree at one point. Rule choices out with tests, then confirm the last one at another point.
  - *Curves that cross.* Two solution curves never cross, and no solution curve crosses an equilibrium line.
  - *Sketching only to the right.* Unless the problem says otherwise, sketch the curve on both sides of the given point.
  - *"It reaches $2$."* A solution that approaches the equilibrium $y = 2$ gets closer and closer, but it never equals $2$.
  - *Cutting across the segments.* The curve must run along the segments, tangent to them, not through them at an angle.
]

#practice(4)[
  #block(sticky: true)[Problems 1 to 3 use Fields P, Q, and R.]
  #fig("p04_ppqr", width: 92%, caption: [Fields P, Q, and R for Problems 1 to 3.])
  + Which equation could Field P represent?
    #choices([$(d y)/(d x) = y + 1$], [$(d y)/(d x) = x + 1$], [$(d y)/(d x) = x - 1$], [$(d y)/(d x) = 1 - x$])
  + Which equation could Field Q represent?
    #choices([$(d y)/(d x) = y$], [$(d y)/(d x) = x^2$], [$(d y)/(d x) = y^3$], [$(d y)/(d x) = y^2$])
  + Which equation could Field R represent?
    #choices([$(d y)/(d x) = x y$], [$(d y)/(d x) = display(y/x)$], [$(d y)/(d x) = -display(x/y)$], [$(d y)/(d x) = display(x/y)$])
  + For $(d y)/(d x) = y^2 - 4$, find the equilibrium solutions. Then describe the solutions through $(0, 0)$ and through $(0, 3)$ as $x$ increases.
  + For $(d y)/(d x) = display(1/2) (6 - y)$, find the equilibrium solution and $lim_(x -> oo) y$ for the solutions through $(0, 2)$ and through $(0, 10)$.
  #grid(columns: (1fr, 28%), column-gutter: 14pt, align: horizon, [
  #block(below: 9pt)[Problems 6 to 8 use Field S, the slope field of $(d y)/(d x) = y - x$.]
  #set enum(start: 6)
  + On Field S, sketch the solution curves through $(0, 2)$, $(0, 1)$, and $(0, 0)$.
  + One of the curves in Problem 6 is a straight line. Which one? Show that the equation agrees.
  + Describe what happens to the solutions through $(0, 2)$ and through $(0, 0)$ as $x$ increases.
  ], fig("p04_pS", width: 100%, caption: [Field S.]))
  #set enum(start: 9)
  + The solution of $(d y)/(d x) = y(2 - y)$ through $(0, 1)$ is $y = f(x)$. Could $f(3) = 2.5$? Explain.
  + Which family solves $(d y)/(d x) = 2y$: $y = C e^(2x)$, $y = e^(2x) + C$, or $y = x^2 + C$? Explain with the rows-or-columns test, and check by differentiating.
  + In a slope field for $(d y)/(d x) = x^2 - y$, which of these segments is wrong: a rising segment at $(2, 5)$, a horizontal segment at $(-1, 1)$, a rising segment at $(0, -2)$?
  + *AP style.* A slope field has horizontal segments all along the line $y = x$, and its segments rise below that line. Which equation could it be?
    #choices([$(d y)/(d x) = x - y$], [$(d y)/(d x) = y - x$], [$(d y)/(d x) = x + y$], [$(d y)/(d x) = x y$])
  + For $(d y)/(d x) = (y - 1)^2$, find the equilibrium solution. Describe the solutions through $(0, 0)$ and through $(0, 2)$ as $x$ increases. Do nearby solutions approach $y = 1$ from both sides?
  #grid(columns: (1fr, 25%), column-gutter: 14pt, align: horizon, [
  #set enum(start: 14)
  + *AP style.* Field T at the right is the slope field of $(d y)/(d x) = x(3 - y)$. \ (a) Find the equilibrium solution. \ (b) On Field T, sketch the solution curves through $(0, 1)$ and through $(0, 4)$. \ (c) For the solution through $(0, 1)$, find $lim_(x -> oo) y$. \ (d) Is the solution through $(0, 1)$ increasing or decreasing for $x < 0$? Explain using the equation.
  ], fig("p04_pT", width: 100%, caption: [Field T.]))
]
