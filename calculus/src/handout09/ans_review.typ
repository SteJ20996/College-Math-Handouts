#import "tpl.typ": *

#let pts(t) = text(size: 8.5pt, fill: gray-c)[\[#t\]]

#anshead[Mixed Review, Section I: Answer Key]

#block(breakable: false, align(center, table(
  columns: 9, inset: (x: 5pt, y: 5pt), align: center + horizon, stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if y == 0 or y == 2 { accent-light } else { none },
  [1], [2], [3], [4], [5], [6], [7], [8], [9],
  [A], [D], [A], [D], [B], [A], [C], [A], [D],
  [10], [11], [12], [13], [14], [15], [16], [17], [],
  [A], [C], [B], [D], [C], [B], [C], [B], [],
)))

#block[
#ans("1.")[*(A)* #h(3pt) $u = x$, $dif v = e^x dif x$, $dif u = dif x$, $v = e^x$. \ $integral x e^x dif x = x e^x - integral e^x dif x$ \ $= x e^x - e^x + C$. \ Check: $(x e^x - e^x)' = e^x + x e^x - e^x = x e^x$. (D leaves out $integral v dif u$. B has the wrong sign. C integrates each factor alone.)]
#ans("2.")[*(D)* #h(3pt) $3 = A(x + 2) + B(x - 1)$. \ $x = 1$: $3 = 3A$, $A = 1$. $x = -2$: $3 = -3B$, $B = -1$. \ $integral (display(1/(x - 1)) - display(1/(x + 2))) dif x$ \ $= ln abs(x - 1) - ln abs(x + 2) + C$ \ $= ln abs(display((x - 1)/(x + 2))) + C$. (A is the negative of the answer. C uses $B = 1$. B multiplies by $3$ instead of finding $A$ and $B$.)]
#ans("3.")[*(A)* #h(3pt) $lim_(b -> oo) integral_1^b x^(-3) dif x = lim_(b -> oo) [-display(1/(2x^2))]_1^b$ \ $= lim_(b -> oo) (-display(1/(2b^2)) + display(1/2)) = display(1/2)$. \ It converges, as the $p$-test says ($p = 3 > 1$). (B has a sign error. C uses $-display(1/x^2)$ as the antiderivative. D: $p > 1$, so it converges.)]
#ans("4.")[*(D)* #h(3pt) $Delta x = 0.5$. At $(0, 1)$ the slope is $0 + 1 = 1$, so $y_1 = 1 + 1(0.5) = 1.5$. At $(0.5, 1.5)$ the slope is $2$, so $y_2 = 1.5 + 2(0.5) = 2.5$. (A stops after one step. B takes one step of size $1$. C uses the slope $0.5 + 1$: the new $x$ with the old $y$.)]
#ans("5.")[*(B)* #h(3pt) $0.2P - 0.0004P^2 = 0.2P (1 - display(P/500))$, so $k = 0.2$ and $L = 500$. Since $P(0) = 800 > L$, $display((dif P)/(dif t)) < 0$ and $P$ falls toward $L$: the limit is $500$. (A is $display(L/2)$. C is $P(0)$. D: a logistic solution never grows without bound.)]
#ans("6.")[*(A)* #h(3pt) $f'(x) = display(1/x)$, so $(f'(x))^2 = display(1/x^2)$ and $s = integral_1^e sqrt(1 + display(1/x^2)) dif x$. (B uses $f$ in place of $f'$. C drops the square root and the square. D forgets to square $f'$.)]
#ans("7.")[*(C)* #h(3pt) Divide first: $display(x^2/(x^2 - 1)) = 1 + display(1/(x^2 - 1))$ \ $= 1 + display(1/2)(display(1/(x - 1)) - display(1/(x + 1)))$. \ $integral_2^3 display(x^2/(x^2 - 1)) dif x = 1 + display(1/2) [ln abs(display((x - 1)/(x + 1)))]_2^3$ \ $= 1 + display(1/2) (ln display(1/2) - ln display(1/3)) = 1 + display(1/2) ln display(3/2)$. (A forgets the $1$ from the division. B subtracts in the wrong order. D forgets the $display(1/2)$ from the partial fractions.)]
#ans("8.")[*(A)* #h(3pt) Tabular method: D: $x^2$, $2x$, $2$, $0$; I: $e^x$ each time; signs $+, -, +$. \ $integral x^2 e^x dif x = e^x (x^2 - 2x + 2) + C$. \ $[e^x (x^2 - 2x + 2)]_0^1 = e - 2$. (B forgets the value at $x = 0$. C subtracts in the wrong order; a positive integrand cannot give $2 - e < 0$. D uses $+$ on every term.)]
#ans("9.")[*(D)* #h(3pt) $display(1/x^2)$ blows up at $x = 0$, inside $[-1, 1]$. Split at $0$: \ $integral_0^1 x^(-2) dif x = lim_(a -> 0^+) [-display(1/x)]_a^1$ \ $= lim_(a -> 0^+) (-1 + display(1/a)) = oo$. \ One piece diverges, so the integral diverges. (A uses the FTC across the asymptote; a positive function cannot give a negative integral. C is the size of that wrong answer. B treats the two sides as if they cancel.)]
#ans("10.")[*(A)* #h(3pt) $Delta x = 0.5$. At $(0, 1)$: slope $1$, $y_1 = 1.5$. At $(0.5, 1.5)$: slope $0.25 + 1.5 = 1.75$, $y_2 = 1.5 + 0.875 = 2.375$. \ $display((dif^2 y)/(dif x^2)) = 2x + display((dif y)/(dif x)) = 2x + x^2 + y$. For $x >= 0$ the solution has $y > 0$ (it starts at $1$ and increases), so $display((dif^2 y)/(dif x^2)) > 0$: concave up. The tangent lines lie below the curve, so Euler underestimates. (C and D take one step of size $1$.)]
#ans("11.")[*(C)* #h(3pt) $f'(x) = 3x^2$: \ $s = integral_0^1 sqrt(1 + 9x^4) dif x approx 1.548$. (A uses $f$: $sqrt(1 + x^6)$. B is the straight-line distance $sqrt(2)$; the curve must be longer. D is $integral_0^1 (1 + 3x^2) dif x$, with no square root.)]
#ans("12.")[*(B)* #h(3pt) Discs with $R = ln x$, $1 <= x <= e$: \ $V = pi integral_1^e (ln x)^2 dif x approx 2.257$. (By parts twice, the exact value is $pi (e - 2)$.) (A leaves out $pi$. C forgets to square: $pi integral_1^e ln x dif x = pi$. D squares inside the log: $pi integral_1^e ln(x^2) dif x = 2 pi$.)]
#ans("13.")[*(D)* #h(3pt) $Delta x = 0.5$. At $(1, 3)$: slope $sqrt(4) = 2$, $y_1 = 3 + 1 = 4$. At $(1.5, 4)$: slope $sqrt(5.5) approx 2.3452$, $y_2 approx 4 + 1.1726 approx 5.173$. (A stops after one step. B takes one step of size $1$. C uses the slope at $(1.5, 3)$, the old $y$.)]
#ans("14.")[*(C)* #h(3pt) $A = display((1000 - 100)/100) = 9$. \ $P(2) = 200$: $1 + 9 e^(-2k) = 5$, $e^(-2k) = display(4/9)$, \ $k = ln display(3/2) approx 0.405465$ (stored). \ $P(t) = 800$: $9 e^(-k t) = display(1/4)$, $e^(-k t) = display(1/36)$, \ $t = display((ln 36)/k) approx 8.838$ #box[years]. (A is the time for $display(L/2) = 500$ fish. B uses the exponential model $100 dot 2^(t/2)$. D rounds $k$ to $0.4$ too early.)]
#ans("15.")[*(B)* #h(3pt) $y = root(3, x)$ has a vertical tangent at $(0, 0)$, so write $x = y^3$, $0 <= y <= 2$: \ $s = integral_0^2 sqrt(1 + 9y^4) dif y approx 8.630$. (A is the straight-line distance $sqrt(68)$. C is $integral_0^2 (1 + 3y^2) dif y$, with no square root. D uses $f$ in place of $f'$: $integral_0^8 sqrt(1 + x^(2/3)) dif x$.)]
#ans("16.")[*(C)* #h(3pt) The curve from $(-2, 4)$ to $(2, 4)$: \ $integral_(-2)^2 sqrt(1 + 4x^2) dif x approx 9.294$. \ The top segment has length $4$. \ Perimeter $approx 9.294 + 4 = 13.294$. (A forgets the segment. B uses $f$: $sqrt(1 + x^4)$. D uses $1 + |f'(x)|$ in place of $sqrt(1 + (f'(x))^2)$: $4 + 8 + 4 = 16$.)]
#ans("17.")[*(B)* #h(3pt) Solve $integral_0^b sqrt(1 + 4x^2) dif x = 5$ on the calculator: $b approx 2.084$. (C makes the straight-line distance $5$; the curve is longer than its chord, so the true $b$ is smaller. A uses $integral_0^b (1 + 2x) dif x = b + b^2$, with no square root. D uses $f$: $sqrt(1 + x^4)$.)]
]

#anshead[Mixed Review, Section II: Free Response]

#set enum(numbering: "(a)", spacing: 0.9em)
#block(sticky: true, above: 10pt, below: 4pt)[*Question 1*]
+ $u = x$, $dif v = f'(x) dif x$, $dif u = dif x$, $v = f(x)$. \ $integral_0^3 x f'(x) dif x = [x f(x)]_0^3 - integral_0^3 f(x) dif x$ \ $= (3 dot 11 - 0 dot 1) - 11 = 22$. #pts[1~pt: $u v - integral v dif u$; 1~pt: answer]
+ $u = x$, $dif v = f''(x) dif x$, $dif u = dif x$, $v = f'(x)$. \ $integral_1^3 x f''(x) dif x = [x f'(x)]_1^3 - integral_1^3 f'(x) dif x$ \ $= (3 dot 8 - 1 dot 2) - (f(3) - f(1))$ \ $= 22 - (11 - 2) = 13$. #pts[1~pt: parts with $v = f'(x)$; 1~pt: answer]
+ $u = ln x$, $dif v = x^(-2) dif x$, $dif u = display(1/x) dif x$, $v = -display(1/x)$. \ $integral display((ln x)/x^2) dif x = -display((ln x)/x) + integral x^(-2) dif x$ \ $= -display((ln x)/x) - display(1/x) + C$. \ $integral_1^oo h(x) dif x = lim_(b -> oo) [-display((ln x)/x) - display(1/x)]_1^b$ \ $= lim_(b -> oo) (1 - display((ln b)/b) - display(1/b))$. \ By L'Hôpital's rule (differentiate the top and the bottom), $lim_(b -> oo) display((ln b)/b) = lim_(b -> oo) display(1/b) = 0$. \ The integral converges to $1$. #pts[1~pt: limit notation; 1~pt: antiderivative; 1~pt: answer]
+ $h$ blows up at $x = 0$. With the antiderivative $-display((ln x + 1)/x)$ from part (c): \ $integral_0^1 h(x) dif x = lim_(a -> 0^+) [-display((ln x + 1)/x)]_a^1$ \ $= lim_(a -> 0^+) (-1 + display((ln a + 1)/a))$. \ As $a -> 0^+$, $ln a + 1 -> -oo$ and $a -> 0^+$, so $display((ln a + 1)/a) -> -oo$. The integral diverges. #pts[1~pt: limit with the antiderivative; 1~pt: diverges with reason]

#block(sticky: true, above: 10pt, below: 4pt)[*Question 2*]
+ At $(0, 3)$: $display((dif y)/(dif x)) = (1 + 0)(3 - 1) = 2$. \ Tangent line: $y = 3 + 2x$. \ $f(0.2) approx 3 + 2(0.2) = 3.4$. #pts[1~pt: tangent line; 1~pt: approximation]
+ $Delta x = 0.5$. \ #align(center, table(columns: 4, inset: (x: 5pt, y: 4pt), align: center + horizon, stroke: 0.5pt + rgb("#9aa7b4"), fill: (x, y) => if y == 0 { accent-light } else { none },
  [$x_n$], [$y_n$], [slope], [$Delta y$],
  [$0$], [$3$], [$2$], [$1$],
  [$0.5$], [$4$], [$4.5$], [$2.25$],
  [$1$], [$6.25$], [], []))
  The slope at $(0.5, 4)$ is $(1.5)(3) = 4.5$. \ $f(1) approx 6.25$. #pts[1~pt: Euler steps; 1~pt: answer]
+ $display((dif^2 y)/(dif x^2)) = (y - 1) + (1 + x) display((dif y)/(dif x))$ \ $= (y - 1) + (1 + x)^2 (y - 1)$ \ $= (y - 1)(1 + (1 + x)^2)$. \ For $0 <= x <= 1$, $f(x) > 1$, so both factors are positive and $display((dif^2 y)/(dif x^2)) > 0$. The graph of $f$ is concave up on $[0, 1]$, so the tangent lines used in Euler's method lie below the graph. The approximation $6.25$ is an *underestimate*.
  #fig("p13_frq2ans", width: 82%, caption: [The Euler path (red) lies below the concave-up solution.])
  #pts[1~pt: second derivative; 1~pt: underestimate with reason]
+ Separate: $display((dif y)/(y - 1)) = (1 + x) dif x$. \ $ln abs(y - 1) = x + display(x^2/2) + C$. \ At $(0, 3)$: $ln 2 = C$. \ $abs(y - 1) = 2 e^(x + x^2/2)$. Since $y - 1 = 2 > 0$ at the start, \ $f(x) = 1 + 2 e^(x + x^2/2)$. \ (Check: $f(1) = 1 + 2e^(3/2) approx 9.963 > 6.25$, as part (c) says.) #pts[1~pt: separates; 1~pt: antiderivatives; 1~pt: uses $f(0) = 3$ and solves]

#block(sticky: true, above: 10pt, below: 4pt)[*Question 3*]
+ $0.4P - 0.0002P^2 = 0.4P (1 - display(P/2000))$, so $k = 0.4$ and $L = 2000$. Since $P(0) = 500 > 0$, $lim_(t -> oo) P(t) = 2000$. \ If $P(0) = 2500 > 2000$, then $display((dif P)/(dif t)) < 0$ and $P$ decreases toward the carrying capacity: the limit is still $2000$. #pts[1~pt: $2000$; 1~pt: second limit with reason]
+ $display((dif P)/(dif t))$ is a downward parabola in $P$ with zeros $0$ and $2000$, so it is largest at the vertex, $P = 1000$. \ Largest rate: $0.4(1000) - 0.0002(1000)^2$ \ $= 400 - 200 = 200$ #box[fish per year]. #pts[1~pt: $P = 1000$; 1~pt: rate with units]
+ $display((dif^2 P)/(dif t^2)) = (0.4 - 0.0004P) display((dif P)/(dif t))$ \ $= (0.4 - 0.0004P)(0.4P - 0.0002P^2)$. \ At $P = 1500$: $0.4 - 0.6 = -0.2 < 0$ and $display((dif P)/(dif t)) = 600 - 450 = 150 > 0$, so $display((dif^2 P)/(dif t^2)) = -30 < 0$. The graph is concave down. #pts[1~pt: second derivative; 1~pt: concave down with reason]
+ $L = 2000$, $k = 0.4$, $A = display((2000 - 500)/500) = 3$. \ $P(t) = display(2000/(1 + 3e^(-0.4t)))$. \ Fastest growth at $P = 1000$: $1 + 3e^(-0.4t) = 2$, \ $e^(-0.4t) = display(1/3)$, $t = display((ln 3)/0.4) = display(5/2) ln 3 approx 2.747$ #box[years]. #pts[1~pt: $L$ and $k$; 1~pt: $A$; 1~pt: time]

#block(sticky: true, above: 10pt, below: 4pt)[*Question 4*]
+ $display(4/(x(x + 2))) = display(A/x) + display(B/(x + 2))$, so $4 = A(x + 2) + B x$. \ $x = 0$: $A = 2$. $x = -2$: $B = -2$. \ Area $= integral_1^3 (display(2/x) - display(2/(x + 2))) dif x$ \ $= [2 ln x - 2 ln(x + 2)]_1^3$ \ $= (2 ln 3 - 2 ln 5) - (0 - 2 ln 3)$ \ $= 4 ln 3 - 2 ln 5 = 2 ln display(9/5) approx 1.176$ #box[square units]. #pts[1~pt: $A$ and $B$; 1~pt: antiderivative; 1~pt: answer]
+ Discs with $R = f(x)$: \ $V = pi integral_1^3 (display(4/(x(x + 2))))^2 dif x approx 2.667$ #box[cubic units]. #pts[1~pt: integral; 1~pt: answer]
+ $f'(x) = -display((8x + 8)/(x^2 (x + 2)^2))$. \ Curve: $integral_1^3 sqrt(1 + (f'(x))^2) dif x approx 2.360$. \ Sides: bottom $2$, left $f(1) = display(4/3)$, right $f(3) = display(4/15)$. \ Perimeter $approx 2.360 + 2 + display(4/3) + display(4/15) approx 5.960$ #box[units]. #pts[1~pt: arc length integral; 1~pt: perimeter]
+ $integral_1^oo f(x) dif x = lim_(b -> oo) [2 ln display(x/(x + 2))]_1^b$ \ $= lim_(b -> oo) 2 ln display(b/(b + 2)) - 2 ln display(1/3)$ \ $= 0 + 2 ln 3 = 2 ln 3 approx 2.197$ #box[square units], \ because $display(b/(b + 2)) -> 1$ and $ln 1 = 0$. The area of $S$ is finite. #pts[1~pt: limit; 1~pt: answer]
