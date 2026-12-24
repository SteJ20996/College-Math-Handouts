#import "tpl.typ": *

#part([Answers and Solutions], about: [Answers to every Check and Practice set, with short steps. The Mixed Review has full solutions at the end. Try each problem before you look.])

#let sub(t) = block(above: 9pt, below: 5pt, sticky: true, text(weight: "bold", fill: purple-c, size: 10pt, t))
#let subp(t) = block(above: 9pt, below: 5pt, sticky: true, text(weight: "bold", fill: rgb("#2c3e50"), size: 10pt, t))

#set text(size: 10pt)
#set par(justify: false)
#show math.equation.where(block: false): it => box(it)
#columns(2, gutter: 18pt)[

#anshead[Lesson 1]
#sub[Check 1.1]
#ans("1.")[$f(1) = -2$, $f(4) = 4$: $display((4 - (-2))/(4 - 1) = 2)$]
#ans("2.")[$display((3 - 2)/(9 - 4) = 1/5)$]
#ans("3.")[$display((70 - 88)/(5 - 2) = -6)$ liters per minute. Between minute $2$ and minute $5$, the tank lost $6$ liters per minute on average.]
#sub[Check 1.2]
#ans("1.")[$display((3(1 + h)^2 - 3)/h = 6 + 3h -> 6)$]
#ans("2.")[$display(((-2 + h)^2 + (-2 + h) - 2)/h = -3 + h -> -3)$]
#ans("3.")[$display((5(3 + h)^2 - 45)/h = 30 + 5h -> 30)$ meters per second]
#subp[Practice 1]
#ans("1.")[$display((16 - 0)/2 = 8)$]
#ans("2.")[$display((display(1/4) - 1)/3 = -1/4)$]
#ans("3.")[$display((1 - 0)/(display(pi/2)) = 2/pi)$]
#ans("4.")[(a) $display((35 - 20)/10 = 1.5)$ thousand people per year. \
  (b) $display((35 - 26)/5 = 1.8)$ thousand per year. \
  (c) Part (b): its interval contains $t = 7$ and is shorter.]
#ans("5.")[$display(((3 + h)^2 - 4(3 + h) + 3)/h = 2 + h -> 2)$]
#ans("6.")[$display(((1 + h)^3 - 1)/h = 3 + 3h + h^2 -> 3)$]
#ans("7.")[(a) $s(1) = 48$, $s(2) = 64$: $16$ ft/s. \
  (b) $display((s(1 + h) - 48)/h = 32 - 16h -> 32)$ ft/s. \
  (c) $display((s(3 + h) - 48)/h = -32 - 16h -> -32)$ ft/s. The negative sign means the ball is falling.]
#ans("8.")[No. $f$ falls from $1$ to $0$ on $[-1, 0]$ and rises back to $1$ on $[0, 1]$. The two changes cancel, so the net change is $0$.]

#anshead[Lesson 2]
#sub[Check 2.1]
#ans("1.")[$display((4(5 + h) - 7 - 13)/h = 4)$, so $f'(5) = 4$.]
#ans("2.")[$display((2(-1 + h)^2 + 1 - 3)/h = -4 + 2h -> -4)$]
#ans("3.")[$display((display(1/(2 + h)) - display(1/2))/h = -1/(2(2 + h)) -> -1/4)$]
#ans("4.")[$display((sqrt(9 + h) - 3)/h = 1/(sqrt(9 + h) + 3) -> 1/6)$]
#sub[Check 2.2]
#ans("1.")[$display(lim_(x -> 3) (x^2 - 9)/(x - 3) = lim_(x -> 3) (x + 3) = 6)$]
#ans("2.")[$display((display(1/x) - display(1/3))/(x - 3) = (3 - x)/(3x(x - 3)) = -1/(3x) -> -1/9)$]
#ans("3.")[$f(x) = sqrt(x)$, $a = 9$. The limit is $display(1/(sqrt(9 + h) + 3) -> 1/6)$.]
#subp[Practice 2]
#ans("1.")[$-2$]
#ans("2.")[$display(((1 + h)^2 + 4(1 + h) - 5)/h = 6 + h -> 6)$]
#ans("3.")[$f(-2 + h) = 14 - 13h + 3h^2$ and $f(-2) = 14$, so the quotient is $-13 + 3h -> -13$.]
#ans("4.")[$display(((-1 + h)^3 + 1)/h = 3 - 3h + h^2 -> 3)$]
#ans("5.")[$display((display(2/(1 + h)) - 2)/h = -2/(1 + h) -> -2)$]
#ans("6.")[$display((sqrt(9 + 2h) - 3)/h = 2/(sqrt(9 + 2h) + 3) -> 1/3)$]
#ans("7.")[$display((display(1/(1 + h)^2) - 1)/h = (-2 - h)/(1 + h)^2 -> -2)$]
#ans("8.")[(a) $f(x) = x^3$, $a = 2$: $12$. \
  (b) $f(x) = x^2$, $a = 5$: $10$. \
  (c) $f(x) = display(1/x)$, $a = 4$: $display(-1/16)$.]
#ans("9.")[$display((y(2 + h) - 16)/h = -64 - 16h -> -64)$. $y'(2) = -64$ ft/s: at $t = 2$ the stone is falling at $64$ feet per second.]

#anshead[Lesson 3]
#sub[Check 3.1]
#ans("1.")[$f(2) = -2$: $y + 2 = x - 2$, so $y = x - 4$.]
#ans("2.")[$display(y - 1/2 = -1/4 (x - 2))$, so $display(y = -1/4 x + 1)$.]
#ans("3.")[$y - 3 = -2(x - 5)$, so $y = -2x + 13$. $f(5.1) approx 2.8$.]
#sub[Check 3.2]
#ans("1.")[$display((f(a + h) - f(a))/h = 2a + 4 + h -> 2a + 4)$. Horizontal when $a = -2$: the point $(-2, -4)$.]
#ans("2.")[$f(2) = -2$, normal slope $-1$: $y + 2 = -(x - 2)$, so $y = -x$.]
#ans("3.")[$display(sqrt(9.6) approx 3 + 1/6 (0.6) = 3.1)$]
#subp[Practice 3]
#ans("1.")[$y - 8 = 12(x - 2)$, so $y = 12x - 16$.]
#ans("2.")[$y = 3x + 1$; $f(1.2) approx 4.6$.]
#ans("3.")[$f(-2) = 14$: $y - 14 = -13(x + 2)$, so $y = -13x - 12$.]
#ans("4.")[$y - 2 = -2(x - 1)$, so $y = -2x + 4$. It crosses the $x$-axis at $x = 2$.]
#ans("5.")[(a) $f'(a) = 2a - 2$. \
  (b) $(1, -1)$. \
  (c) $f(3) = 3$, $f'(3) = 4$: $y = 4x - 9$.]
#ans("6.")[Normal slope $-4$: $y - 2 = -4(x - 4)$, so $y = -4x + 18$.]
#ans("7.")[$2a = 6$, so $a = 3$: the point $(3, 9)$.]
#ans("8.")[Tangent line $y = -x + 2$ gives $display(1/1.05 approx 0.95)$. The true value is $0.95238...$, so the estimate is too small: near $x = 1$ the curve lies above its tangent line.]

#anshead[Lesson 4]
#sub[Check 4.1]
#ans("1.")[$display((5(x + h)^2 - 5x^2)/h = 10x + 5h -> 10x)$]
#ans("2.")[$2x - 4$]
#ans("3.")[$display((display(3/(x + h)) - display(3/x))/h = -3/(x(x + h)) -> -3/x^2)$]
#sub[Check 4.2]
#ans("1.")[$display((d y)/(d x) = 3x^2)$; at $x = -2$ it is $12$.]
#ans("2.")["The derivative of the square root of $x$, with respect to $x$, is one over two times the square root of $x$."]
#ans("3.")[Slope $f'(-3) = -6$. $2x = 5$ gives $x = display(5/2)$: the point $(display(5/2), display(25/4))$.]
#subp[Practice 4]
#ans("1.")[$7$]
#ans("2.")[$2x + 6$]
#ans("3.")[$-2x$]
#ans("4.")[$display((2(x + h)^3 - 2x^3)/h = 6x^2 + 6x h + 2h^2 -> 6x^2)$]
#ans("5.")[$ (display(1/(x + h - 2)) - display(1/(x - 2)))/h = -1/((x - 2)(x + h - 2)) \ -> -1/(x - 2)^2 $]
#ans("6.")[Conjugate: $display(1/(sqrt(x + h + 3) + sqrt(x + 3)) -> 1/(2 sqrt(x + 3)))$]
#ans("7.")[$3x^2 = 12$ gives $x = plus.minus 2$. Since $x^2 >= 0$, $3x^2$ is never negative.]
#ans("8.")[$x^2 > 0$ for $x != 0$, so $display(-1/x^2 < 0)$. $display(-1/x^2 = -4)$ gives $x = plus.minus display(1/2)$: the points $(display(1/2), 2)$ and $(display(-1/2), -2)$.]

#anshead[Lesson 5]
#sub[Check 5.1]
#ans("1.")[$display((63 - 58)/(6 - 4) = 2.5)$ gallons per minute]
#ans("2.")[$display((72 - 70)/(15 - 10) = 0.4)$ gallons per minute]
#ans("3.")[At $t = 5$ minutes, the water in the tank is increasing at about $2.5$ gallons per minute.]
#sub[Check 5.2]
#ans("1.")[$f'(0)$ is negative ($f$ is falling at $x = 0$). $f'(4)$ is positive.]
#ans("2.")[$f'(-1) < f'(1) < f'(3) < f'(5)$. (In fact they are $-1$, $0$, $1$, $2$.)]
#ans("3.")[On $(-1, 1)$, where the graph of $f$ falls.]
#subp[Practice 5]
#ans("1.")[$f'(2) approx display((10 - 5.5)/(2.5 - 1.5) = 4.5)$. #h(3pt) $f'(2.75) approx display((13 - 10)/0.5 = 6)$.]
#ans("2.")[(a) $display((150 - 95)/10 = 5.5)$ m/s. \
  (b) $display((200 - 95)/20 = 5.25)$ m/s.]
#ans("3.")[(a) $2$ #h(4pt) (b) $0$ #h(4pt) (c) $-2$ #h(4pt) (d) $2$ #h(4pt) (e) $x = -1$, $1$, $3$ (corners).]
#ans("4.")[A and II, B and III, C and I.]
#ans("5.")[$display((3^(0.001) - 3^(-0.001))/0.002 approx 1.099)$]
#ans("6.")[The graph passes through $(2, 5)$ and is falling there, like a line of slope $-3$. $f(2.1) approx 5 - 3(0.1) = 4.7$.]
#ans("7.")[(a) The horizontal line $y = 3$. \
  (b) $f'(x) = -1$ for $x < 0$ and $1$ for $x > 0$; $f'(0)$ does not exist. Two horizontal rays with a gap at $x = 0$.]

#anshead[Lesson 6]
#sub[Check 6.1]
#ans("1.")[$x = 0$ (removable) and $x = 4$ (jump).]
#ans("2.")[$x = -2$ (corner), $x = 0$ (not continuous), $x = 2$ (cusp), $x = 4$ (not continuous).]
#ans("3.")[$f'(-3) = 1$, #h(3pt) $f'(-1) = -1$, #h(3pt) $f'(4.5) = -1$.]
#sub[Check 6.2]
#ans("1.")[Continuous (both pieces give $0$). Slopes $0$ and $1$ differ: not differentiable (corner).]
#ans("2.")[Continuous (both give $3$). Slopes $2$ and $2$ match: differentiable.]
#ans("3.")[The pieces give $1$ and $2$: not continuous, so not differentiable.]
#subp[Practice 6]
#ans("1.")[(a) True (the theorem). \
  (b) False: $|x|$ at $0$. \
  (c) True. \
  (d) False: $|x|$ at $0$ is continuous.]
#ans("2.")[(a) Continuous, not differentiable (corner). \
  (b) Continuous, not differentiable (cusp). \
  (c) Continuous and differentiable: $display((h|h|)/h = |h| -> 0)$, so the derivative is $0$. \
  (d) Not continuous, so not differentiable.]
#ans("3.")[$display((|h| - 0)/h)$ is $1$ for $h > 0$ and $-1$ for $h < 0$. The one-sided limits differ, so $f'(3)$ does not exist.]
#ans("4.")[Pieces meet ($5 = 5$); slopes $2x = 4$ and $4$ match. Yes, $f'(2) = 4$.]
#ans("5.")[Pieces meet ($3 = 3$), but the slopes are $3$ and $2$. Not differentiable (corner).]
#ans("6.")[Slopes: $a = 6$. Meet: $9 = 3a + b$, so $b = -9$.]
#ans("7.")[(a) $4k = 7$, so $k = display(7/4)$. \
  (b) Left slope $2k x = 4k = 7$ at $x = 2$; right slope $3$. Not differentiable.]
#ans("8.")[One answer: $f(x) = |x - 1|$.]

#anshead[Lesson 7]
#sub[Check 7.1]
#ans("1.")[$10x^9$]
#ans("2.")[$display(-4x^(-5) = -4/x^5)$]
#ans("3.")[$display(3/4) x^(-1/4)$]
#ans("4.")[$x^(-1/3) -> display(-1/3) x^(-4/3)$]
#sub[Check 7.2]
#ans("1.")[$20x^3 - 6x$]
#ans("2.")[$display(-12x^(-3) - 2x^(-1/2) = -12/x^3 - 2/sqrt(x))$]
#ans("3.")[$4x^2 - 4x + 1 -> 8x - 4$]
#ans("4.")[$x - 4x^(-1) -> display(1 + 4/x^2)$]
#sub[Check 7.3]
#ans("1.")[$y' = 4x^3 - 2$, slope $2$, point $(1, -1)$: $y = 2x - 3$.]
#ans("2.")[$6x^2 - 6x - 12 = 6(x - 2)(x + 1) = 0$: the points $(2, -20)$ and $(-1, 7)$.]
#ans("3.")[$v(t) = 48 - 32t$. $v(1) = 16$ ft/s. $v = 0$ at $t = 1.5$ s.]
#subp[Practice 7]
#ans("1.")[$8x^7$]
#ans("2.")[$0$]
#ans("3.")[$-15x^4 + 2$]
#ans("4.")[$-2x^(-3) - x^(-2)$]
#ans("5.")[$display(2x^(-1/2) = 2/sqrt(x))$]
#ans("6.")[$display(2/3) t^(-1/3) - display(1/3) t^(-2/3)$]
#ans("7.")[$display(-6/x^4 + 1/(4x^2))$]
#ans("8.")[$x^3 - 3x^2 -> 3x^2 - 6x$]
#ans("9.")[$x^(3/2) - 5x^(1/2) + 2x^(-1/2) -> display(3/2) x^(1/2) - display(5/2) x^(-1/2) - x^(-3/2)$]
#ans("10.")[$y' = 4x - 3x^2 = -4$ at $x = 2$; $y(2) = 0$: $y = -4x + 8$.]
#ans("11.")[$3x^2 - 3 = 9$, so $x = plus.minus 2$: the points $(2, 2)$ and $(-2, -2)$.]
#ans("12.")[$a + b = 5$ and $2a + b = 8$: $a = 3$, $b = 2$.]

#anshead[Lesson 8]
#sub[Check 8.1]
#ans("1.")[$-4 sin x + 1$]
#ans("2.")[$e^x - 6x$]
#ans("3.")[$display(2/x + 1/(2 sqrt(x)))$]
#ans("4.")[$f'(x) = cos x - sin x$, so $f'(pi) = -1$.]
#sub[Check 8.2]
#ans("1.")[$f(x) = cos x$, $a = display(pi/3)$: $display(-sin pi/3 = -sqrt(3)/2)$.]
#ans("2.")[$f(x) = ln x$, $a = 1$ ($ln 1 = 0$): $display(1/1 = 1)$.]
#ans("3.")[$f(x) = e^x$, $a = 2$: $e^2$.]
#subp[Practice 8]
#ans("1.")[$6 cos x$]
#ans("2.")[$3x^2 + 2 sin x$]
#ans("3.")[$4e^t + e t^(e - 1)$ ($t^e$ is a power; $e$ is a constant)]
#ans("4.")[$display(1/x + 1/x^2)$]
#ans("5.")[$e^2 e^x = e^(x + 2)$]
#ans("6.")[$3 ln x -> display(3/x)$]
#ans("7.")[$-cos x$]
#ans("8.")[Point $(display(pi/2), 0)$, slope $-2 sin display(pi/2) = -2$: $y = -2x + pi$.]
#ans("9.")[$1 - 2 sin x = 0$: $x = display(pi/6)$ and $x = display((5pi)/6)$.]
#ans("10.")[$e^x - 2 = 0$ at $x = ln 2$: the point $(ln 2, 2 - 2 ln 2)$.]
#ans("11.")[(a) $f(x) = sin x$, $a = pi$: $cos pi = -1$. \
  (b) $f(x) = ln x$, $a = e$: $display(1/e)$.]
#ans("12.")[$ (cos(x + h) - cos x)/h = cos x dot (cos h - 1)/h - sin x dot (sin h)/h \ -> cos x dot 0 - sin x dot 1 = -sin x $]

#anshead[Lesson 9]
#sub[Check 9.1]
#ans("1.")[$3x^2 cos x - x^3 sin x$]
#ans("2.")[$e^x (sin x + cos x)$]
#ans("3.")[$display((ln x)/(2 sqrt(x)) + sqrt(x)/x = (ln x + 2)/(2 sqrt(x)))$]
#ans("4.")[$(3)(-1) + (2)(4) = 5$]
#sub[Check 9.2]
#ans("1.")[$y' = ln x + 1 = 1$ at $x = 1$; $y(1) = 0$: $y = x - 1$.]
#ans("2.")[$y' = x e^x (x + 2) = 0$ at $x = 0$ and $x = -2$: the points $(0, 0)$ and $(-2, display(4/e^2))$.]
#ans("3.")[$cos^2 x - sin^2 x$]
#subp[Practice 9]
#ans("1.")[$(x^2 - 3) + (x + 1)(2x) = 3x^2 + 2x - 3$]
#ans("2.")[$4x^3 e^x + x^4 e^x = x^3 e^x (x + 4)$]
#ans("3.")[$sin x + x cos x$]
#ans("4.")[$e^x (cos x - sin x)$]
#ans("5.")[$2t ln t + t$]
#ans("6.")[$display((x - 2)/(2 sqrt(x)) + sqrt(x) + 1 = (3x - 2)/(2 sqrt(x)) + 1)$]
#ans("7.")[(a) $h'(1) = (-1)(3) + (2)(4) = 5$; #h(3pt) $h'(3) = (5)(-2) + (0)(1) = -10$. \
  (b) $k'(3) = f(3) + 3 f'(3) = 15$.]
#ans("8.")[$y' = (x + 3) e^x = 3$ at $x = 0$; $y(0) = 2$: $y = 3x + 2$.]
#ans("9.")[$e^x (sin x + cos x) = 0$ means $tan x = -1$: $x = display((3pi)/4)$ and $display((7pi)/4)$.]
#ans("10.")[$2x e^x ln x + x^2 e^x ln x + x e^x$]
#ans("11.")[$display(g'(4) = 1/(2 sqrt(4)) dot 2 + sqrt(4) dot (-3) = 1/2 - 6 = -11/2)$]

#anshead[Lesson 10]
#sub[Check 10.1]
#ans("1.")[$display(((x + 1) - x)/(x + 1)^2 = 1/(x + 1)^2)$]
#ans("2.")[$display((2x(x - 2) - x^2)/(x - 2)^2 = (x^2 - 4x)/(x - 2)^2)$]
#ans("3.")[$display((display(1/x) dot x - ln x)/x^2 = (1 - ln x)/x^2)$]
#ans("4.")[$display(((3)(-1) - (2)(4))/(-1)^2 = -11)$]
#sub[Check 10.2]
#ans("1.")[Rewrite: $x^2 - 3x^(-1)$, so $y' = display(2x + 3/x^2)$.]
#ans("2.")[Quotient Rule: $display((0 - 7 dot 2x)/(x^2 + 1)^2 = (-14x)/(x^2 + 1)^2)$.]
#ans("3.")[Rewrite: $display(1/4) x^(1/2)$, so $y' = display(1/(8 sqrt(x)))$.]
#subp[Practice 10]
#ans("1.")[$display(((x + 1) - (x - 1))/(x + 1)^2 = 2/(x + 1)^2)$]
#ans("2.")[$display(3/2 - 1/(2x^2))$ (rewrite as $display(3/2) x + display(1/2) x^(-1)$, or use the rule)]
#ans("3.")[$display((2x e^x - x^2 e^x)/(e^x)^2 = (2x - x^2)/e^x)$]
#ans("4.")[$display((sin t - t cos t)/(sin^2 t))$]
#ans("5.")[$display((-x sin x - cos x)/x^2)$]
#ans("6.")[$display((display(1/x) dot x - (1 + ln x))/x^2 = -(ln x)/x^2)$]
#ans("7.")[$ (display(1/(2 sqrt(x))) (x + 1) - sqrt(x))/(x + 1)^2 = (1 - x)/(2 sqrt(x) (x + 1)^2) $]
#ans("8.")[$display(y' = (1 - x^2)/(x^2 + 1)^2 = 0)$ at $x = 1$; $y(1) = display(1/2)$: the tangent is $y = display(1/2)$.]
#ans("9.")[$ (f/g)'(1) = ((-1)(3) - (2)(4))/3^2 = -11/9 $ $ (g/f)'(1) = ((4)(2) - (3)(-1))/2^2 = 11/4 $]
#ans("10.")[$display(y' = (x^2 - 2x)/(x - 1)^2 = 0)$ at $x = 0$ and $x = 2$: the points $(0, 0)$ and $(2, 4)$.]

#anshead[Lesson 11]
#sub[Check 11.1]
#ans("1.")[$3 sec^2 x - 2 sec x tan x$]
#ans("2.")[$2x csc x - x^2 csc x cot x$]
#ans("3.")[$sec display(pi/3) tan display(pi/3) = 2 sqrt(3)$]
#ans("4.")[$display((-sin x dot sin x - cos x dot cos x)/(sin^2 x) = -1/(sin^2 x) = -csc^2 x)$]
#sub[Check 11.2]
#ans("1.")[$display((sin^2 x)/(sin x) = sin x)$, so $y' = cos x$.]
#ans("2.")[$e^x (x^2 - 2x + 2) + e^x (2x - 2) = x^2 e^x$]
#ans("3.")[$y = x^2 + 1$ (for $x != 0$), so $y' = 2x$.]
#ans("4.")[$y = 1$ (where $cos x != 0$), so $y' = 0$.]
#subp[Practice 11]
#ans("1.")[$sec^2 x - csc^2 x$]
#ans("2.")[$-4 csc x cot x$]
#ans("3.")[$sec x + x sec x tan x$]
#ans("4.")[$e^x (tan x + sec^2 x)$]
#ans("5.")[$display((x sec^2 x - tan x)/x^2)$]
#ans("6.")[$cos x tan x + sin x sec^2 x = sin x + sin x sec^2 x$]
#ans("7.")[$ (cos x (1 - cos x) - sin^2 x)/(1 - cos x)^2 = (cos x - 1)/(1 - cos x)^2 \ = -1/(1 - cos x) $]
#ans("8.")[Point $(display(pi/4), sqrt(2))$, slope $sqrt(2) dot 1 = sqrt(2)$:
  $ y - sqrt(2) = sqrt(2) (x - pi/4). $]
#ans("9.")[$display(sec^2 x = 1/(cos^2 x))$, and $cos^2 x > 0$ wherever $tan x$ is defined.]
#ans("10.")[$2 - sec^2 x = 0$ means $cos^2 x = display(1/2)$: $x = plus.minus display(pi/4)$.]
#ans("11.")[(a) $display(12x^3 + 2/x^2 + e^x)$ \
  (b) $2x ln x + x - x = 2x ln x$ \
  (c) $display((e^x (1 + e^x) - e^x dot e^x)/(1 + e^x)^2 = e^x/(1 + e^x)^2)$]
]

#pagebreak(weak: true)
#anshead[Mixed Review, Section I: Answer Key]

#align(center, table(
  columns: 9, inset: (x: 8pt, y: 6pt), align: center + horizon, stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if y == 0 or y == 2 { accent-light } else { none },
  [1], [2], [3], [4], [5], [6], [7], [8], [9],
  [C], [D], [B], [C], [D], [A], [B], [C], [D],
  [10], [11], [12], [13], [14], [15], [16], [17], [],
  [A], [A], [D], [C], [B], [A], [B], [D], [],
))

#block[
#ans("1.")[$f'(x) = 3x^2 - 4$, so $f'(2) = 8$. *(C)*]
#ans("2.")[This is $f'(2)$ for $f(x) = x^4$: $4 dot 2^3 = 32$. *(D)*]
#ans("3.")[This is $f'(display(pi/6))$ for $f(x) = sin x$: $display(cos pi/6 = sqrt(3)/2)$. *(B)*]
#ans("4.")[$2x e^x + x^2 e^x = x e^x (x + 2)$. *(C)*]
#ans("5.")[$display(((x + 3) - x)/(x + 3)^2 = 3/(x + 3)^2)$. *(D)*]
#ans("6.")[Point $(9, 3)$, slope $display(1/(2 sqrt(9)) = 1/6)$: $display(y = 3 + 1/6 (x - 9) = x/6 + 3/2)$. *(A)*]
#ans("7.")[The segment from $(2, 1)$ to $(4, 1)$ is horizontal. *(B)*]
#ans("8.")[Corners at $x = -1$ and $x = 2$. At $x = 0$ the graph is a straight segment. *(C)*]
#ans("9.")[$g'(x) = f(x) + x f'(x)$. $f(-2) = 0$ and $f'(-2) = -2$, so $g'(-2) = 0 + (-2)(-2) = 4$. *(D)*]
#ans("10.")[$|x - 2|$ has a corner at $x = 2$. (B) and (D) are not continuous at $2$; (C) is differentiable. *(A)*]
#ans("11.")[$sec^2 x - sec x tan x$. *(A)*]
#ans("12.")[Use the closest points on each side of $4$: $display((19 - 16)/(5 - 3) = 1.5)$. *(D)*]
#ans("13.")[Both pieces give $2$ at $x = 1$ and $f(1) = 2$; slopes $2x = 2$ and $2$ match. *(C)*]
#ans("14.")[$display(f'(x) = 5/x - 2 cos x)$, so $display(f'(pi) = 5/pi + 2)$. *(B)*]
#ans("15.")[$3x^2 - 12 = 0$ at $x = plus.minus 2$. *(A)*]
#ans("16.")[The calculator's numerical derivative at $x = 1$ gives $2.2471...$. *(B)*]
#ans("17.")[Tangent slope $e^0 = 1$, so normal slope $-1$, through $(0, 1)$: $y = -x + 1$. *(D)*]
]

#v(6pt)
#anshead[Mixed Review, Section II: Solutions]

#set enum(numbering: "(a)", spacing: 0.9em)
#block(sticky: true, above: 10pt, below: 4pt)[*Question 1*]
+ $f(x + h) - f(x) = (x + h)^2 - 5(x + h) + 3 - (x^2 - 5x + 3) = 2x h + h^2 - 5h$. So
  $ f'(x) = lim_(h -> 0) (2x h + h^2 - 5h)/h = lim_(h -> 0) (2x + h - 5) = 2x - 5. $
+ $f(1) = -1$ and $f'(1) = -3$: $y + 1 = -3(x - 1)$, or $y = -3x + 2$.
+ $2x - 5 = 0$ at $x = display(5/2)$. The point is $(display(5/2), display(-13/4))$.
+ $f(1.1) approx -3(1.1) + 2 = -1.3$. The true value is $f(1.1) = 1.21 - 5.5 + 3 = -1.29$, so the approximation is *less than* the true value. The graph is a parabola that opens up, so it lies above its tangent lines.

#block(sticky: true, above: 10pt, below: 4pt)[*Question 2*]
+ $h'(2) = f'(2) g(2) + f(2) g'(2) = (5)(-1) + (1)(3) = -2$.
+ $display(k'(1) = (f'(1) g(1) - f(1) g'(1))/[g(1)]^2 = ((-2)(4) - (3)(1))/4^2 = -11/16)$.
+ $p'(x) = 3 f'(x) - [2x g(x) + x^2 g'(x)]$. So $p'(4) = 3(2) - [8(2) + 16(-1)] = 6 - 0 = 6$.
+ At $x = 1$: $y = 1 dot f(1) = 3$. The slope is $f(1) + 1 dot f'(1) = 3 - 2 = 1$. Tangent line: $y - 3 = x - 1$, or #box[$y = x + 2$].

#block(sticky: true, above: 10pt, below: 4pt)[*Question 3*]
+ $lim_(x -> 1^(+)) 4 sqrt(x) = 4$.
+ *Continuity:* $g(1) = a + b$ must equal $4$, so $a + b = 4$. *Matching slopes:* the left piece has derivative $2a x$, which is $2a$ at $x = 1$. The right piece is $4x^(1/2)$ with derivative $display(2x^(-1/2) = 2/sqrt(x))$, which is $2$ at $x = 1$. So $2a = 2$, giving $a = 1$ and $b = 3$.
+ $g'(x) = cases(2x & "if" x <= 1, display(2/sqrt(x)) & "if" x > 1)$
+ Yes. $2x = 0$ at $x = 0$, which is in the first piece, so there is a horizontal tangent at $(0, 3)$. For $x > 1$, $display(2/sqrt(x) > 0)$, so there are no others.

#block(sticky: true, above: 10pt, below: 4pt)[*Question 4*]
+ $s(0) = 0$ and $s(2) = 8 - 24 + 18 = 2$. Average velocity $display(= (2 - 0)/(2 - 0) = 1)$ meter per second.
+ $v(t) = s'(t) = 3t^2 - 12t + 9$, so $v(2) = 12 - 24 + 9 = -3$ m/s. The negative sign means the particle is moving in the negative direction (to the left).
+ $v(t) = 3(t - 1)(t - 3) = 0$ at $t = 1$ and $t = 3$ seconds.
+ $v(t) > 0$ when both factors have the same sign: for $0 <= t < 1$ and for $t > 3$. Between $t = 1$ and $t = 3$, $v(t) < 0$. So the particle moves in the positive direction on $[0, 1)$ and $(3, oo)$.
