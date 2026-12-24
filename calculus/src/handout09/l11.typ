#import "tpl.typ": *

#lesson(11, [Arc Length of a Curve $y = f(x)$], [Goal: find the length of a curve $y = f(x)$ from $x = a$ to $x = b$ with an integral, by hand when the square root simplifies and with a calculator when it does not.], newpage: false)

== Measuring a curve with straight pieces

So far, integrals have given us areas, volumes, and amounts. In this lesson they give us a *length*. Picture a string laid along a curve, then pulled straight and measured with a ruler. The length of a piece of a curve is called its *arc length*. (An *arc* is simply a piece of a curve.)

For a straight segment we already know the answer. The segment from $(x_1, y_1)$ to $(x_2, y_2)$ is the long side of a right triangle with legs $Delta x = x_2 - x_1$ and $Delta y = y_2 - y_1$. By the Pythagorean theorem, its length is
$ d = sqrt((Delta x)^2 + (Delta y)^2) = sqrt((x_2 - x_1)^2 + (y_2 - y_1)^2). $
A curve is not straight, but we can still measure it in steps. Mark some points on the curve and join them with straight segments. This gives a *broken line* that follows the curve. Add the lengths of its segments. Each segment cuts straight across its piece of the curve, so it is a little shorter than that piece. The total is a little too small, and it gets closer to the true length as we use more points.

#example("11.1", [A broken line on $y = x^2$])[
  #grid(columns: (1fr, 33%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  Estimate the length of the curve $y = x^2$ from $x = 0$ to $x = 2$ with a broken line made of (a) $2$ equal pieces, (b) $4$ equal pieces.

  #sol[ (a) The points are $(0, 0)$, $(1, 1)$, and $(2, 4)$.
  $ sqrt(1^2 + 1^2) + sqrt(1^2 + 3^2) = sqrt(2) + sqrt(10) approx 4.576. $
  (b) Now $Delta x = 0.5$, and the points have $x = 0$, $0.5$, $1$, $1.5$, $2$ and $y = 0$, $0.25$, $1$, $2.25$, $4$.]
  ], fig("p11_pieces", width: 100%, caption: [Four straight pieces on $y = x^2$. The last piece has legs $Delta x$ and $Delta y$.]))
  #vtable(([Piece], [$1$], [$2$], [$3$], [$4$]), ([$Delta x$], [$0.5$], [$0.5$], [$0.5$], [$0.5$]), ([$Delta y$], [$0.25$], [$0.75$], [$1.25$], [$1.75$]), ([Length], [$0.559$], [$0.901$], [$1.346$], [$1.820$]))
  Each length is $sqrt((Delta x)^2 + (Delta y)^2)$. The total is about $0.559 + 0.901 + 1.346 + 1.820 = 4.626$. (Adding the unrounded lengths gives $4.627$.) The estimate grew from $4.576$ to $4.627$. The arc length formula later in this lesson, with a calculator, gives the true length, about $4.647$. More pieces give a better estimate, and every estimate is a little too small.
]

#check("11.1")[
  + Find the length of the segment from $(0, 0)$ to $(6, 8)$.
  + Find the length of the segment from $(-1, 3)$ to $(2, -1)$.
  + Estimate the length of $y = x^3$ from $x = 0$ to $x = 2$ with a broken line of $2$ equal pieces. Give an exact answer and a decimal.
  + Is the estimate in item 3 larger or smaller than the true length of the curve? Explain in one sentence.
]

== The arc length formula

Now let the number of pieces grow, exactly as we did with Riemann sums in Handout 6. Cut $[a, b]$ into $n$ pieces of width $Delta x$. Over one piece, the curve rises by $Delta y$, and the straight segment has length
$ sqrt((Delta x)^2 + (Delta y)^2) = sqrt((Delta x)^2 (1 + ((Delta y)/(Delta x))^2)) = sqrt(1 + ((Delta y)/(Delta x))^2) dot Delta x. $
The fraction $display((Delta y)/(Delta x))$ is the slope of that segment. By the Mean Value Theorem (Handout 5), the slope of a secant segment equals $f'(c)$ for some point $c$ inside the piece. So the length of the broken line is
$ sum_(k = 1)^n sqrt(1 + (f'(c_k))^2) dot Delta x. $
This is a Riemann sum for the function $sqrt(1 + (f'(x))^2)$. As $n -> oo$, it becomes a definite integral, and the broken line becomes the curve.

#defbox(title: [Arc length of $y = f(x)$])[
  #set par(justify: false)
  A function $f$ is *smooth* on $[a, b]$ if its derivative $f'$ is continuous on $[a, b]$. Its graph has no corners, no cusps, and no vertical tangent lines there. If $f$ is smooth on $[a, b]$, the *arc length* of the curve $y = f(x)$ from $x = a$ to $x = b$ is
  $ s = integral_a^b sqrt(1 + (f'(x))^2) dif x. $
  We use the letter $s$ for arc length. (In Lessons 9 and 10, $L$ was the carrying capacity.)
]

The steps are always the same: find $f'(x)$, square it, add $1$, take the square root, and integrate from $a$ to $b$. Let us test the formula on two curves whose lengths we can find with geometry.

#example("11.2", [Testing the formula on a line and a circle])[
  (a) Use the formula to find the length of $y = 2x + 1$ from $x = 0$ to $x = 3$. Check with the distance formula.

  #sol[ (a) $f'(x) = 2$, so $sqrt(1 + (f'(x))^2) = sqrt(1 + 4) = sqrt(5)$, a constant.
  $ s = integral_0^3 sqrt(5) dif x = 3 sqrt(5) approx 6.708. $
  The end points are $(0, 1)$ and $(3, 7)$. Their distance is $sqrt(3^2 + 6^2) = sqrt(45) = 3 sqrt(5)$. The two answers agree.]

  #grid(columns: (1fr, 23%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  (b) The top half of the circle of radius $2$ centered at the origin is $y = sqrt(4 - x^2)$. Use the formula to find the length of this curve from $x = 0$ to $x = 1$. Check with geometry.
  ], fig("p11_circle", width: 100%, caption: [The arc is $display(1/12)$ of the circle.]))

  #sol[ (b) By the chain rule, $f'(x) = display((-x)/sqrt(4 - x^2))$, so $(f'(x))^2 = display(x^2/(4 - x^2))$ and
  $ 1 + (f'(x))^2 = (4 - x^2)/(4 - x^2) + x^2/(4 - x^2) = 4/(4 - x^2). $
  The square root is $display(2/sqrt(4 - x^2))$. With the arcsine rule from Handout 6,
  $ s = integral_0^1 2/sqrt(4 - x^2) dif x = 2 [arcsin(x/2)]_0^1 = 2 dot pi/6 = pi/3 approx 1.047. $
  *Geometry check.* The arc runs from $(0, 2)$ to $(1, sqrt(3))$. These points are at angles $display(pi/2)$ and $display(pi/3)$, so the arc spans $display(pi/6)$ radians, and its length is $r theta = 2 dot display(pi/6) = display(pi/3)$. The formula works.
  \
  On the whole quarter circle, from $x = 0$ to $x = 2$, the tangent line at $(2, 0)$ is vertical, $f'(2)$ does not exist, and $f$ is not smooth on $[0, 2]$. The integral $integral_0^2 display(2/sqrt(4 - x^2)) dif x$ is then improper (Lesson 6). It converges to $2 arcsin(1) = pi$, which is one quarter of the circumference $4 pi$. Lesson 12 shows a simpler way to deal with vertical tangents.]
]

#check("11.2")[
  + Use the arc length formula to find the length of $y = 3x - 2$ from $x = 1$ to $x = 5$. Check your answer with the distance formula.
  + Write, but do not evaluate, an integral for the length of $y = x^3$ from $x = 0$ to $x = 2$.
  + Write, but do not evaluate, an integral for the length of $y = sin x$ from $x = 0$ to $x = pi$.
  + Find the length of $y = sqrt(9 - x^2)$ from $x = 0$ to $x = display(3/2)$. Check with $r theta$.
]

== Arc lengths you can find exactly

The square root in the formula is what makes arc length hard. You can find an exact answer by hand only when $1 + (f'(x))^2$ turns into something whose square root you can integrate. On the AP exam this happens in two common ways.

*Way 1: $1 + (f'(x))^2$ is a linear expression.* Curves like $y = x^(3/2)$ have $f'(x) = display(3/2) x^(1/2)$, so $(f'(x))^2$ is a multiple of $x$. Then $sqrt(1 + (f'(x))^2)$ is the square root of a linear expression, and a $u$-substitution finishes the job.

#example("11.3", [Curves with $x^(3/2)$])[
  Find the length of (a) $y = display(2/3) x^(3/2)$ from $x = 0$ to $x = 3$, #h(0.4em) (b) $y = x^(3/2)$ from $x = 0$ to $x = 4$.

  #sol[ (a) $f'(x) = display(2/3 dot 3/2) x^(1/2) = x^(1/2)$, so $(f'(x))^2 = x$ and $1 + (f'(x))^2 = 1 + x$.
  $ s = integral_0^3 (1 + x)^(1/2) dif x = [2/3 (1 + x)^(3/2)]_0^3 = 2/3 (4^(3/2) - 1) = 2/3 (8 - 1) = 14/3. $
  (b) $f'(x) = display(3/2) x^(1/2)$, so $(f'(x))^2 = display(9/4) x$ and $1 + (f'(x))^2 = 1 + display(9/4) x$. Let $u = 1 + display(9/4) x$. Then $dif u = display(9/4) dif x$, so $dif x = display(4/9) dif u$. When $x = 0$, $u = 1$, and when $x = 4$, $u = 10$.
  $ s = 4/9 integral_1^10 u^(1/2) dif u = 4/9 dot 2/3 [u^(3/2)]_1^10 = 8/27 (10 sqrt(10) - 1) = (80 sqrt(10) - 8)/27 approx 9.073. $]
]

*Way 2: $1 + (f'(x))^2$ is a perfect square.* Some curves are built so that adding $1$ turns $(f'(x))^2$ into the square of something simple. Then the square root just removes the square.

#example("11.4", [The square root disappears])[
  Find the length of $y = display(1/3) (x^2 + 2)^(3/2)$ from $x = 0$ to $x = 3$.

  #sol[ By the chain rule, $f'(x) = display(1/3 dot 3/2) (x^2 + 2)^(1/2) dot 2x = x (x^2 + 2)^(1/2)$. Square it:
  $ (f'(x))^2 = x^2 (x^2 + 2) = x^4 + 2x^2, #h(2em) 1 + (f'(x))^2 = x^4 + 2x^2 + 1 = (x^2 + 1)^2. $
  So $sqrt(1 + (f'(x))^2) = x^2 + 1$ (it is positive, so no absolute value is needed), and
  $ s = integral_0^3 (x^2 + 1) dif x = [x^3/3 + x]_0^3 = 9 + 3 = 12. $]
]

Many textbook and AP curves use the same trick. Look for a derivative that is a *difference* of two terms whose product is $display(1/4)$.

#keybox(title: "The perfect square trick")[
  #set par(justify: false)
  Suppose $f'(x) = P - Q$, where the product $P Q = display(1/4)$. Then
  $ 1 + (f'(x))^2 = 1 + P^2 - 2 P Q + Q^2 = P^2 + 1/2 + Q^2 = (P + Q)^2. $
  So $sqrt(1 + (f'(x))^2) = P + Q$ when $P + Q > 0$. *Adding $1$ flips the minus sign in the middle to a plus sign.*
]

#example("11.5", [Using the perfect square trick])[
  Find the length of each curve.
  \
  (a) $y = display(x^3/6 + 1/(2x))$ from $x = 1$ to $x = 2$. #h(1em) (b) $y = display(x^2/8) - ln x$ from $x = 1$ to $x = e$.
  \
  (c) $y = display((e^x + e^(-x))/2)$ from $x = 0$ to $x = ln 2$. (This curve is the shape of a hanging chain. It is called a *catenary*.)

  #sol[ (a) $f'(x) = display(x^2/2 - 1/(2x^2))$. Here $P = display(x^2/2)$ and $Q = display(1/(2x^2))$, with $P Q = display(1/4)$. So
  $ s = integral_1^2 (x^2/2 + 1/(2x^2)) dif x = [x^3/6 - 1/(2x)]_1^2 = (4/3 - 1/4) - (1/6 - 1/2) = 13/12 + 1/3 = 17/12. $
  (b) $f'(x) = display(x/4 - 1/x)$, and $display(x/4 dot 1/x = 1/4)$. On $[1, e]$, $x > 0$, so $ln abs(x) = ln x$:
  $ s = integral_1^e (x/4 + 1/x) dif x = [x^2/8 + ln x]_1^e = (e^2/8 + 1) - (1/8 + 0) = (e^2 + 7)/8 approx 1.799. $
  (c) $f'(x) = display((e^x - e^(-x))/2) = display(e^x/2 - e^(-x)/2)$, and $display(e^x/2 dot e^(-x)/2 = 1/4)$. So $sqrt(1 + (f'(x))^2) = display((e^x + e^(-x))/2)$:
  $ s = integral_0^(ln 2) (e^x + e^(-x))/2 dif x = [(e^x - e^(-x))/2]_0^(ln 2) = (2 - 1/2)/2 - 0 = 3/4. $]
]

#check("11.3")[
  Find the exact length of each curve.
  + $y = display(2/3) x^(3/2)$ from $x = 0$ to $x = 8$
  + $y = display(1/3) (x^2 + 2)^(3/2)$ from $x = 0$ to $x = 1$
  + $y = display(x^3/3 + 1/(4x))$ from $x = 1$ to $x = 3$
  + $y = display(x^2/4 - (ln x)/2)$ from $x = 1$ to $x = e$
]

== When you need a calculator

Most arc length integrals cannot be done by hand with the methods of Handouts 6 and 9. Even the simple parabola $y = x^2$ gives $integral sqrt(1 + 4x^2) dif x$, which none of our techniques can finish. On the AP exam, these questions are calculator questions. Set up the integral by hand, then let the calculator find the value, and round to three decimal places.

#example("11.6", [Three calculator lengths])[
  #calc Find the length of (a) $y = x^2$ from $x = 0$ to $x = 1$, #h(0.3em) (b) $y = sin x$ from $x = 0$ to $x = pi$, #h(0.3em) (c) $y = ln x$ from $x = 1$ to $x = e$.

  #sol[ (a) $f'(x) = 2x$, so $s = integral_0^1 sqrt(1 + 4x^2) dif x approx 1.479$.
  \
  (b) $f'(x) = cos x$, so $s = integral_0^pi sqrt(1 + cos^2 x) dif x approx 3.820$.
  \
  (c) $f'(x) = display(1/x)$, so $s = integral_1^e sqrt(1 + display(1/x^2)) dif x approx 2.003$.]

  #grid(columns: (1fr, 36%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  *A quick check.* Each length should be at least the straight-line distance between the end points: $sqrt(2) approx 1.414$ in (a), $pi approx 3.142$ in (b), and $sqrt((e - 1)^2 + 1) approx 1.988$ in (c). All three answers pass. Lesson 12 says more about this check.
  ], fig("p11_sine", width: 100%, caption: [In (b), the curve is longer than the straight segment under it.]))
]

#tipbox(title: [Write, but do not evaluate])[
  #set par(justify: false)
  Free-response questions often say "Write, but do not evaluate, an integral expression for the length of the curve." Then the answer is the integral itself, with the correct integrand, limits, and $dif x$, for example $integral_0^pi sqrt(1 + cos^2 x) dif x$. Do not try to find its value. If the question gives $f$, write $f'(x)$ out in terms of $x$ inside the integral.
]

#check("11.4")[
  + #calc Find the length of $y = x^3$ from $x = 0$ to $x = 1$.
  + #calc Find the length of $y = cos x$ from $x = 0$ to $x = display(pi/2)$.
  + Write, but do not evaluate, an integral for the length of $y = tan x$ from $x = 0$ to $x = display(pi/4)$.
  + Write, but do not evaluate, an integral for the length of $y = display(1/x)$ from $x = 1$ to $x = 3$.
]

#warnbox[
  - *Taking the square root term by term.* $sqrt(1 + 4x^2)$ is *not* $1 + 2x$. A square root of a sum cannot be split. Only a perfect square, such as $sqrt((x^2 + 1)^2) = x^2 + 1$, comes out of the root.
  - *Squaring a difference wrongly.* $(display(x^2/2 - 1/(2x^2)))^2$ is not $display(x^4/4 - 1/(4x^4))$. Keep the middle term: $(P - Q)^2 = P^2 - 2 P Q + Q^2$. The middle term is what makes the perfect square trick work.
  - *Using the formula where $f$ is not smooth.* If $f'$ does not exist somewhere in $[a, b]$ (a corner, a cusp, or a vertical tangent), you cannot use the formula on $[a, b]$ as it stands. Split the curve at a corner, or use the method of Lesson 12 for a vertical tangent.
  - *A negative or too-small length.* Arc length is always positive, and it is at least the straight-line distance between the end points. If your answer breaks either rule, look for a sign error or limits in the wrong order.
]

#practice(11)[
  + Find the length of the segment from $(2, -1)$ to $(8, 7)$.
  + Use the arc length formula to find the length of $y = display(3/4) x + 1$ from $x = 0$ to $x = 4$. Check with the distance formula.
  + Write, but do not evaluate, an integral for the length of $y = x^4$ from $x = -1$ to $x = 2$.
  + Write, but do not evaluate, an integral for the length of $y = e^(-x)$ from $x = 0$ to $x = 2$.
  + Find the length of $y = display(2/3) (x - 1)^(3/2)$ from $x = 1$ to $x = 4$.
  + Find the length of $y = 2 x^(3/2)$ from $x = 0$ to $x = 1$.
  + Explain why the arc length formula cannot be used as it stands for $y = 3 x^(1/3)$ on $[-1, 1]$.
  + Find the length of $y = display(x^4/8 + 1/(4x^2))$ from $x = 1$ to $x = 2$.
  + Find the length of $y = display(1/3) sqrt(x) (x - 3)$ from $x = 1$ to $x = 4$. (Hint: first write $y = display(1/3) x^(3/2) - x^(1/2)$.)
  + Find the length of $y = display((e^(2x) + e^(-2x))/4)$ from $x = 0$ to $x = ln 2$.
  + Find the length of the arc of the circle $y = sqrt(16 - x^2)$ from $x = 0$ to $x = 2$. Check your answer with $r theta$.
  + #calc Find the length of $y = sqrt(x)$ from $x = 1$ to $x = 4$.
  + #block(breakable: false)[*AP style.* Which integral gives the length of the curve $y = cos(2x)$ from $x = 0$ to $x = pi$?
    #choices2([$integral_0^pi sqrt(1 + cos^2 (2x)) dif x$], [$integral_0^pi sqrt(1 + 4 sin^2 (2x)) dif x$], [$integral_0^pi sqrt(1 + 2 sin^2 (2x)) dif x$], [$integral_0^pi (1 + 4 sin^2 (2x)) dif x$])]
  + #calc *AP style.* A thin wire is bent into the shape of the curve $y = 3 sin(display(x/2))$ for $0 <= x <= 2 pi$, where $x$ and $y$ are measured in centimeters. (a) Write an integral expression for the length of the wire. (b) Find the length of the wire.
]
