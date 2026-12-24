#import "tpl.typ": *

#anshead[Lesson 3]
#sub[Check 3.1]
#ans("1.")[$(1, 1)$: $3(1) - 1^2 = 2$. \ $(0, 2)$: $0 - 2^2 = -4$. \ $(-1, -1)$: $3(-1) - (-1)^2 = -4$.]
#ans("2.")[$(2, 3)$: $2(3) - 1 = 5$. \ $(-1, 2)$: $(-1)(2) - 1 = -3$.]
#ans("3.")[$2(1) - 3 = -1 < 0$, so the curve is falling at $(3, 1)$.]
#ans("4.")[$(1, 2)$: $1 - 4 = -3$. $(2, -3)$: $2 + 6 = 8$. \ Since $8 > abs(-3) = 3$, the segment at $(2, -3)$ is steeper.]
#block(breakable: false)[#ans("5.")[Slopes $y - x$ (row $y = 1$ on top):
#vtable(([$y backslash x$], [$-1$], [$0$], [$1$]), ([$1$], [$2$], [$1$], [$0$]), ([$0$], [$1$], [$0$], [$-1$]), ([$-1$], [$0$], [$-1$], [$-2$]))]]
#sub[Check 3.2]
#ans("1.")[(a) Equal in each column (only $x$). \ (b) Equal in each row (only $y$). \ (c) Neither (both $x$ and $y$). \ (d) Both: every segment has slope $5$, so all segments are parallel.]
#ans("2.")[$y = x^2 + C$. The slope $2x$ does not depend on $y$, and changing $C$ only moves the parabola $y = x^2$ up or down. So the curves are vertical shifts of each other.]
#ans("3.")[Both are $-2$. The slope $1 - y$ uses only $y$, so every point in the row $y = 3$ has slope $1 - 3 = -2$.]
#ans("4.")[$y = e^(x - 2)$ ($y = e^x$ moved $2$ units right). \ $y' = e^(x - 2) = y$, and $y(2) = e^0 = 1$.]
#sub[Check 3.3]
#ans("1.")[Horizontal on the line $y = 3x$. The segments rise where $y - 3x > 0$, that is, above the line ($y > 3x$).]
#ans("2.")[$x y = 0$ on both axes, so the segments on the $x$-axis and on the $y$-axis are horizontal. They rise in the first and third quadrants ($x y > 0$) and fall in the second and fourth ($x y < 0$).]
#ans("3.")[Horizontal on the parabola $y = x^2$. They fall where $x^2 - y < 0$, that is, above the parabola ($y > x^2$).]
#ans("4.")[No segment where $x = 0$ (on the $y$-axis), because the fraction is undefined there. Horizontal where $y - 1 = 0$: on the line $y = 1$, except at $(0, 1)$.]
#sub[Check 3.4]
#ans("1.")[Slope $x + 1$: $0$ in the column $x = -1$, $1$ in the column $x = 0$, $2$ in the column $x = 1$.
#fig("p03_a_c4_1", width: 85%, caption: [Grid (1): $(d y)/(d x) = x + 1$.])]
#ans("2.")[Slope $y - 1$: $-1$ in the row $y = 0$, $0$ in the row $y = 1$, $1$ in the row $y = 2$.
#fig("p03_a_c4_2", width: 85%, caption: [Grid (2): $(d y)/(d x) = y - 1$.])]
#block(breakable: false)[#ans("3.")[Slopes $x y$ (row $y = 1$ on top):
#vtable(([$y backslash x$], [$-1$], [$0$], [$1$], [$2$]), ([$1$], [$-1$], [$0$], [$1$], [$2$]), ([$0$], [$0$], [$0$], [$0$], [$0$]), ([$-1$], [$1$], [$0$], [$-1$], [$-2$]))]]
#block(below: 7pt)[#fig("p03_a_c4_3", width: 85%, caption: [Grid (3): $(d y)/(d x) = x y$.])]
#ans("4.")[It would not change. The slope $x + 1$ uses only $x$, so the slopes in each column are the same at every height: $0$, $1$, and $2$ again.]
#subp[Practice 3]
#ans("1.")[$(2, -1)$: $4 + 1 = 5$. \ $(0, 3)$: $0 - 3 = -3$. \ $(-3, 9)$: $9 - 9 = 0$.]
#ans("2.")[$3 - 2(4) = -5 < 0$: falling.]
#block(breakable: false)[#ans("3.")[Slopes $x + 2y$ (row $y = 1$ on top):
#vtable(([$y backslash x$], [$-1$], [$0$], [$1$]), ([$1$], [$1$], [$2$], [$3$]), ([$0$], [$-1$], [$0$], [$1$]), ([$-1$], [$-3$], [$-2$], [$-1$]))]]
#ans("4.")[Use the table of Problem 3.
#fig("p03_a_pa", width: 85%, caption: [Grid A: $(d y)/(d x) = x + 2y$.])]
#ans("5.")[(a) Equal in each column. \ (b) Equal in each row. \ (c) Neither. \ (d) Equal in each row.]
#ans("6.")[(a) On the line $y = 2$. \ (b) $2 - y > 0$ when $y < 2$: they rise below the line $y = 2$ and fall above it. \ (c) Slopes $2$, $1$, $0$, $-1$ in the rows $y = 0$, $1$, $2$, $3$.
#fig("p03_a_pb", width: 85%, caption: [Grid B: $(d y)/(d x) = 2 - y$.])]
#ans("7.")[$y = x^3 - 2x + C$. The slope uses only $x$, and changing $C$ moves the graph of $y = x^3 - 2x$ up or down: vertical shifts.]
#ans("8.")[$x(y - 2) = 0$ when $x = 0$ or $y = 2$: every point of the $y$-axis and of the line $y = 2$. \ They rise where $x$ and $y - 2$ have the same sign: $x > 0$ and $y > 2$, or $x < 0$ and $y < 2$.]
#ans("9.")[Slope $0$: $x - 2y = 0$, the line $y = display(x/2)$. \ Slope $1$: $x - 2y = 1$, the line $y = display((x - 1)/2)$.]
#ans("10.")[No segment on the $y$-axis ($x = 0$). \ On $y = 2x$ with $x != 0$: $display(y/x) = display((2x)/x) = 2$.]
#ans("11.")[At $(1, 3)$ the slope is $1 - 3 = -2 < 0$, so the segment must fall. (The student probably swapped $x$ and $y$: $3 - 1 = 2$.)]
#ans("12.")[$x^2 >= 0$ and $y^2 >= 0$, so the slope is never negative. It is $0$ only when $x = 0$ and $y = 0$: at the origin. Steepest at the four corners $(plus.minus 2, plus.minus 2)$, where the slope is $4 + 4 = 8$.]
#block(breakable: false)[#ans("13.")[(a) Slopes $y(x - y)$ (row $y = 1$ on top):
#vtable(([$y backslash x$], [$0$], [$1$], [$2$], [$3$]), ([$1$], [$-1$], [$0$], [$1$], [$2$]), ([$0$], [$0$], [$0$], [$0$], [$0$]), ([$-1$], [$-1$], [$-2$], [$-3$], [$-4$]))]]
#block(below: 7pt)[#fig("p03_a_pc", width: 85%, caption: [Grid C: $(d y)/(d x) = y(x - y)$.])
(b) Positive when $y$ and $x - y$ have the same sign: $y > 0$ and $y < x$, or $y < 0$ and $y > x$. These are the points between the $x$-axis and the line $y = x$. \ (c) For $y = 0$: $(d y)/(d x) = 0$, and $0(x - 0) = 0$ for every $x$. Both sides are $0$, so $y = 0$ is a solution.]
#ans("14.")[(a) Where $y = 0$ (on the $x$-axis). \ (b) Row $y = 1$: $2$, $0$, $-2$. Row $y = 2$: $1$, $0$, $-1$. \ Row $y = 3$: $display(2/3)$, $0$, $display(-2/3)$ (at $x = -1$, $0$, $1$).
#fig("p03_a_pd", width: 85%, caption: [Grid D: $(d y)/(d x) = -display((2x)/y)$.])
(c) Differentiate $2x^2 + y^2 = C$: $4x + 2y display((d y)/(d x)) = 0$, so $display((d y)/(d x)) = display((-4x)/(2y)) = -display((2x)/y)$.]
