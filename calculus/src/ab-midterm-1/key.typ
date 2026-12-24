#import "common.typ": *
#set document(title: "AP Calculus AB Midterm Exam: Units 1-4, Answer Key")
#show: setup.with([Midterm Exam: Units 1 to 4, Answer Key])

#let pt(n) = box(inset: (x: 3pt, y: 1pt), radius: 2pt, fill: green-light, stroke: 0.5pt + green-c, text(size: 8.5pt, fill: green-c, weight: "bold")[#n pt])
#let a(n, l, body) = block(below: 8pt, breakable: false, pad(left: 30pt)[#h(-30pt)#box(width: 30pt)[#text(weight: "bold", fill: accent)[#n.]]#text(weight: "bold")[(#l)] #h(4pt) #body])
#let fp(l, body) = block(above: 8pt, below: 4pt, pad(left: 22pt)[#h(-22pt)#box(width: 22pt)[(#l)]#body])

#v(0.3in)
#align(center)[
  #text(size: 13pt, fill: gray-c, tracking: 2pt, weight: "bold")[AP CALCULUS AB]
  #v(8pt)
  #text(size: 26pt, weight: "bold", fill: accent)[Midterm Exam: Answer Key]
  #v(2pt)
  #text(size: 15pt, weight: "bold", fill: accent)[Units 1 to 4: Limits, Derivatives, and Rates of Change]
  #v(12pt)
  #line(length: 50%, stroke: 1pt + accent)
]
#v(8pt)

== Section I: Answers at a Glance
#let cell(n, l) = [#text(fill: gray-c)[#n] #h(3pt) *#l*]
#align(center, table(columns: 8, inset: (x: 9pt, y: 6pt), stroke: 0.5pt + rgb("#9aa7b4"), align: left,
  ..(("B","C","D","A","C","C","D","A","B","D","A","B","A","C","D","B","C","A","C","B","A","B","D","D").enumerate().map(((i, l)) => cell(i + 1, l)))))
#text(size: 10pt, fill: gray-c)[Questions 1 to 16: no calculator. Questions 17 to 24: calculator. Each question is worth 1 point.]

== Scoring
Section I is out of 24 points and Section II is out of 36 points (9 per question). Each section counts for half of the score:
$ "score out of 100" = 50 times ("Section I points")/24 + 50 times ("Section II points")/36. $
On calculator questions, a correct set-up earns credit even when the final decimal is slightly off. Answers should be correct to three decimal places.

*Figures and problems.* All four figures in this exam (the graphs in Questions 2 and 7, the cone in Question 24, and the balloon in Free-Response Question 1) are original drawings made for this exam. All problems are original.

== Section I, Part A: Solutions
#a(1, "B")[Factor: $display((x^2 - 9)/(x^2 - x - 6) = ((x - 3)(x + 3))/((x - 3)(x + 2)) = (x + 3)/(x + 2))$ for $x != 3$, so the limit is $display(6/5)$.]
#a(2, "C")[As $x -> -1$ the graph approaches $1$ (the filled dot at height $3$ is $g(-1)$ and does not affect the limit). As $x -> 2^+$ the graph approaches $3$. The filled dot gives $g(2) = 1$. The sum is $1 + 3 + 1 = 5$.]
#a(3, "D")[$display((sin(4x))/(3x) = 4/3 dot (sin(4x))/(4x))$, and $display((sin(4x))/(4x) -> 1)$, so the limit is $display(4/3)$.]
#a(4, "A")[Both top and bottom have degree $3$. The limit is the ratio of the leading coefficients: $display(5/(-2) = -5/2)$.]
#a(5, "C")[The limit is the derivative of $sin x$ at $x = display(pi/3)$, which is $cos display(pi/3) = display(1/2)$.]
#a(6, "C")[Continuity at $2$ needs $lim_(x -> 2^-) f(x) = f(2) = lim_(x -> 2^+) f(x)$: $4k - 3 = 8 + k$, so $3k = 11$ and $k = display(11/3)$.]
#a(7, "D")[$f$ is not differentiable at $x = -2$ (corner), $x = 1$ (jump, so not continuous), $x = 3$ (corner: the two pieces meet with different slopes), and $x = 4$ (vertical tangent). That is $4$ values.]
#a(8, "A")[Product rule and chain rule: $display((dif y)/(dif x) = 2x e^(3x) + x^2 dot 3 e^(3x) = x e^(3x)(2 + 3x))$.]
#a(9, "B")[Quotient rule: $display(f'(x) = (cos x (1 + cos x) + sin^2 x)/(1 + cos x)^2 = (1 + cos x)/(1 + cos x)^2 = 1/(1 + cos x))$. So $display(f'(pi/3) = 1/(1 + 1/2) = 2/3)$.]
#a(10, "D")[$h'(1) = f'(g(1)) dot g'(1) = f'(2) dot 6 = 5 dot 6 = 30$.]
#a(11, "A")[$2x + y + x display((dif y)/(dif x)) + 3y^2 display((dif y)/(dif x)) = 0$. At $(2, 1)$: $4 + 1 + 2 display((dif y)/(dif x)) + 3 display((dif y)/(dif x)) = 0$, so $display((dif y)/(dif x) = -1)$.]
#a(12, "B")[$f(1) = 5$, so $g(5) = 1$. Since $f'(x) = 3x^2 + 3$, $display(g'(5) = 1/(f'(1)) = 1/6)$.]
#a(13, "A")[$display((dif y)/(dif x) = (1\/2)/sqrt(1 - x^2\/4))$. At $x = 1$: $display((1\/2)/sqrt(3\/4) = (1\/2)/(sqrt(3)\/2) = 1/sqrt(3) = sqrt(3)/3)$.]
#a(14, "C")[$v(t) = e^(-t)(1 - t)$ and $a(t) = e^(-t)(t - 2)$. Speed increases when $v$ and $a$ have the same sign. $v < 0$ for $t > 1$ and $a < 0$ for $t < 2$, so both are negative on $1 < t < 2$. They are never both positive ($v > 0$ needs $t < 1$, $a > 0$ needs $t > 2$).]
#a(15, "D")[The form is $display(0/0)$. L'Hôpital's Rule twice: $display(lim_(x -> 0) (3e^(3x) - 3)/(2x) = lim_(x -> 0) (9e^(3x))/2 = 9/2)$.]
#a(16, "B")[$display(f'(x) = 1/(3 x^(2\/3)))$, so $display(f'(8) = 1/12)$ and the tangent line is $display(L(x) = 2 + 1/12 (x - 8))$. Then $display(L(8.6) = 2 + 0.6/12 = 2.05)$. Since $display(f''(x) = -2/(9 x^(5\/3)) < 0)$ for $x > 0$, the graph is concave down and lies below its tangent line, so $2.05$ is greater than $root(3, 8.6)$.]

== Section I, Part B: Solutions
#a(17, "C")[The limit is the derivative of $2^x$ at $x = 0$, which is $ln 2 approx 0.693$.]
#a(18, "A")[Use the two measurements closest to $t = 7$ on each side: $display(H'(7) approx (10.0 - 7.6)/(9 - 5) = 0.6)$ cm per day.]
#a(19, "C")[$f$ changes sign on $[0, 1]$, on $[1, 2]$, and on $[3, 4]$. By the Intermediate Value Theorem there is a zero in each of these three intervals, so at least $3$.]
#a(20, "B")[$f(3) = sqrt(3) ln 4 approx 2.40113$ and $f'(3) approx 0.83320$. The tangent line is $0$ when $display(x = 3 - f(3)/(f'(3)) approx 0.118)$.]
#a(21, "A")[$A'(t) = 40 e^(-0.3 t)(1 - 0.3 t)$, so $A'(5) = -20 e^(-1.5) approx -4.463$ mg per hour.]
#a(22, "B")[Solve $x^3 + x + e^x = 5$: $x approx 1.04084$, so $g(5) approx 1.04084$. Then $display(g'(5) = 1/(f'(1.04084)) = 1/(3(1.04084)^2 + 1 + e^(1.04084)) approx 0.141)$.]
#a(23, "D")[$s'(t) = display(t/2) + 3 cos t$. Its first zero after $t = 0$ is $t approx 1.89152$, where $s'$ changes from positive to negative. There $s(1.89152) approx 3.741$ m.]
#a(24, "D")[By similar triangles $display(r = (3h)/5)$, so $display(V = 1/3 pi (9h^2)/25 h = (3 pi h^3)/25)$ and $display((dif V)/(dif t) = (9 pi h^2)/25 (dif h)/(dif t))$. With $display((dif V)/(dif t) = -0.8)$ and $h = 2.4$: $display((dif h)/(dif t) = (-0.8 dot 25)/(9 pi (2.4)^2) approx -0.123)$. The depth falls at about $0.123$ m per minute.]

== Section II, Part A: Solutions and Scoring
#frq(1, 9)[
  #fp("a")[$display(h'(t) = (60t)/(1 + t^2))$, so $display(h'(4) = 240/17 approx 14.118)$. #h(4pt) #pt(1) \
  At time $t = 4$ minutes, the height of the balloon is increasing at a rate of $14.118$ meters per minute. #h(4pt) #pt(1)]
  #fp("b")[$display(h''(t) = (60(1 - t^2))/(1 + t^2)^2)$, so $h''(4) approx -3.114$. #h(4pt) #pt(1) \
  Since $h''(4) < 0$, the upward velocity $h'$ is decreasing at $t = 4$. #h(4pt) #pt(1)]
  #fp("c")[$display(tan theta = h/150)$. #h(4pt) #pt(1) \
  Differentiate with respect to $t$: $display(sec^2 theta (dif theta)/(dif t) = 1/150 (dif h)/(dif t))$. #h(4pt) #pt(1) \
  At $t = 4$: $h(4) = 30 ln 17 approx 84.996$, so $display(sec^2 theta = 1 + (84.996/150)^2 approx 1.32109)$ and $display((dif theta)/(dif t) approx 14.118/(150 dot 1.32109) approx 0.071)$ radians per minute. #h(4pt) #pt(1)]
  #fp("d")[$h(4.2) approx h(4) + h'(4)(0.2) approx 84.996 + 2.824 = 87.820$ meters. #h(4pt) #pt(1) \
  $h''(t) < 0$ for $t > 1$, so the graph of $h$ is concave down on $[4, 4.2]$ and lies below its tangent line. The approximation is greater than $h(4.2)$. #h(4pt) #pt(1)]
]

== Section II, Part B: Solutions and Scoring
#frq(2, 9)[
  #fp("a")[$p'(2) = f'(2) g(2) + f(2) g'(2)$ #h(4pt) #pt(1) $= 2 dot 2 + 1 dot (-2) = 2$. #h(4pt) #pt(1)]
  #fp("b")[$k'(3) = f'(g(3)) dot g'(3)$ #h(4pt) #pt(1) $= f'(1) dot 1 = 4$. #h(4pt) #pt(1)]
  #fp("c")[$f(3) = 4$, so $f^(-1)(4) = 3$. #h(4pt) #pt(1) \
  $display((f^(-1))'(4) = 1/(f'(3)) = 1/3)$. #h(4pt) #pt(1)]
  #fp("d")[$g$ is differentiable, so it is continuous on $[1, 2]$. Since $g(1) = 5$ and $g(2) = 2$, and $3$ is between $2$ and $5$, the Intermediate Value Theorem gives a value $c$ with $1 < c < 2$ and $g(c) = 3$. #h(4pt) #pt(1)]
  #fp("e")[Since $f$ and $g$ are continuous, $lim_(x -> 2) (f(x) - 1) = f(2) - 1 = 0$ and $lim_(x -> 2) (g(x) - 2) = g(2) - 2 = 0$, so L'Hôpital's Rule applies. ($f'$ and $g'$ are continuous because $f$ and $g$ are twice differentiable, and $g'(2) != 0$.) #h(4pt) #pt(1) \
  $display(lim_(x -> 2) (f(x) - 1)/(g(x) - 2) = lim_(x -> 2) (f'(x))/(g'(x)) = (f'(2))/(g'(2)) = 2/(-2) = -1)$. #h(4pt) #pt(1)]
]

#frq(3, 9)[
  #fp("a")[$v(t) = x'(t) = 6t^2 - 54t + 84 = 6(t - 2)(t - 7)$. #h(4pt) #pt(1) \
  The particle is at rest at $t = 2$ and $t = 7$. #h(4pt) #pt(1)]
  #fp("b")[$v(3) = 6(1)(-4) = -24$, and $a(t) = 12t - 54$, so $a(3) = -18$. #h(4pt) #pt(1) \
  The speed is increasing at $t = 3$ because $v(3)$ and $a(3)$ have the same sign. #h(4pt) #pt(1)]
  #fp("c")[The particle changes direction at $t = 2$ and $t = 7$ ($v$ goes from positive to negative to positive). #h(4pt) #pt(1) \
  $x(0) = 5$, $x(2) = 81$, $x(7) = -44$, $x(8) = -27$. #h(4pt) #pt(1) \
  Total distance $= |81 - 5| + |-44 - 81| + |-27 - (-44)| = 76 + 125 + 17 = 218$ meters. #h(4pt) #pt(1)]
  #fp("d")[$a(t) = 12t - 54 = 0$ at $display(t = 9/2)$, and $a$ changes from negative to positive there, so $v$ is least at $display(t = 9/2)$. (Also $v(0) = 84$ and $v(8) = 36$ are larger.) #h(4pt) #pt(1) \
  $display(v(9/2) = 6(5/2)(-5/2) = -75/2)$, so the speed is $display(75/2)$ meters per second. #h(4pt) #pt(1)]
]

#frq(4, 9)[
  #fp("a")[$display(2x y + x^2 (dif y)/(dif x) + 3y^2 (dif y)/(dif x) = 0)$ #h(4pt) #pt(1) \
  $display((x^2 + 3y^2) (dif y)/(dif x) = -2x y)$, so $display((dif y)/(dif x) = (-2x y)/(x^2 + 3y^2))$. #h(4pt) #pt(1)]
  #fp("b")[At $(1, 2)$: $display((dif y)/(dif x) = (-4)/(1 + 12) = -4/13)$. Tangent line: $display(y = 2 - 4/13 (x - 1))$. #h(4pt) #pt(1) \
  $display(y approx 2 - 4/13 (0.1) = 2 - 2/65 = 128/65 approx 1.969)$. #h(4pt) #pt(1)]
  #fp("c")[$display((dif y)/(dif x) = 0)$ when $-2x y = 0$, so $x = 0$ or $y = 0$. If $y = 0$, the equation gives $0 = 10$, which is false. #h(4pt) #pt(1) \
  If $x = 0$, then $y^3 = 10$, so $y = root(3, 10)$, and there the denominator $3 root(3, 100)$ is not $0$. The point is $(0, root(3, 10))$. #h(4pt) #pt(1)]
  #fp("d")[A vertical tangent needs $x^2 + 3y^2 = 0$, which happens only at $(0, 0)$. But $(0, 0)$ is not on the curve, because $0 != 10$. #h(4pt) #pt(1)]
  #fp("e")[$display((dif y)/(dif t) = (dif y)/(dif x) dot (dif x)/(dif t))$ #h(4pt) #pt(1) $display(= -4/13 dot 3 = -12/13)$ units per second. #h(4pt) #pt(1)]
]

