#import "tpl.typ": *

#lesson(10, [The Intermediate Value Theorem], [Goal: use continuity to prove that a function must take a certain value, and write the justification the way the AP exam expects.])

== The idea

Suppose the temperature was $50 degree$F at 6 AM and $75 degree$F at 2 PM. Temperature changes continuously; it cannot jump. So at some moment in between, the temperature must have been exactly $63 degree$F, and also exactly $70 degree$F, and every value between $50$ and $75$. This common-sense fact is a theorem.

#defbox(title: "Intermediate Value Theorem (IVT)")[
  If $f$ is *continuous on the closed interval $[a, b]$*, and $N$ is any number between $f(a)$ and $f(b)$, then there is at least one number $c$ in $(a, b)$ with
  $ f(c) = N. $
]

#fig("f18_ivt", width: 96%, caption: [Left: a continuous graph must cross every horizontal line between $f(a)$ and $f(b)$ (here it crosses $y = N$ more than once). Right: a graph with a jump can skip a value.])

Notes:
- The IVT says a value $c$ *exists*. It does not say where $c$ is or how many there are. There may be several.
- *Continuity is required.* Without it, the conclusion can fail (right graph).
- A very common use: if $f(a)$ and $f(b)$ have opposite signs, then $f(c) = 0$ for some $c$ in $(a, b)$. The equation $f(x) = 0$ has a solution there.

#check("10.1")[
  + A function $f$ is continuous on $[2, 5]$ with $f(2) = -3$ and $f(5) = 4$. Must $f(c) = 0$ for some $c$ in $(2, 5)$? Must $f(c) = 6$ for some $c$ in $(2, 5)$?
  + A function $h$ is continuous on $[1, 4]$ with $h(1) = 7$ and $h(4) = 1$. Which of the values $0$, $2$, $5$, $8$ must $h$ take on $(1, 4)$?
]

#keybox(title: "How to write an IVT justification")[
  "*Because $f$ is continuous on $[a, b]$ and $f(a) < N < f(b)$ (or $f(a) > N > f(b)$), by the Intermediate Value Theorem there is at least one $c$ in $(a, b)$ such that $f(c) = N$.*"

  All three pieces must appear: continuity on the closed interval, $N$ between the two endpoint values, and the conclusion.
]

#example("10.1", [Proving an equation has a root])[
  Show that $x^3 + x - 1 = 0$ has a solution between $0$ and $1$.

  #sol[ Let $f(x) = x^3 + x - 1$. It is a polynomial, so it is continuous on $[0, 1]$. Also $f(0) = -1$ and $f(1) = 1$, so $f(0) < 0 < f(1)$. By the IVT, there is a $c$ in $(0, 1)$ with $f(c) = 0$.]
]

#check("10.2")[
  + Show that $x^5 + x - 1 = 0$ has a solution in $(0, 1)$. Write a full IVT justification.
  + Can the IVT be used to show that $f(x) = display(1/(x - 2))$ has a zero on $[1, 3]$? Explain.
]

#example("10.2", [Using a table])[
  A function $g$ is continuous on $[0, 6]$, with values shown below. What is the least number of solutions the equation $g(x) = 0$ must have on $[0, 6]$?
  #vtable(([$x$], [$0$], [$2$], [$4$], [$6$]), ([$g(x)$], [$3$], [$-1$], [$2$], [$5$]))

  #sol[ $g$ changes sign from $0$ to $2$ (from $3$ to $-1$) and again from $2$ to $4$ (from $-1$ to $2$). By the IVT there is a zero in $(0, 2)$ and another in $(2, 4)$. From $4$ to $6$ there is no sign change, so the IVT promises nothing there. The least number is *2*.]
]

#example("10.3", [When the IVT cannot be used])[
  Let $f(x) = 1/x$. Then $f(-1) = -1$ and $f(1) = 1$. Does $f$ have a zero in $(-1, 1)$?

  #sol[ No: $1/x$ is never $0$. This does not contradict the IVT, because $f$ is not continuous on $[-1, 1]$ (it is undefined at $x = 0$), so the IVT does not apply.]
]

#warnbox[
  - Forgetting to state that the function is continuous on the *closed* interval.
  - Claiming the IVT tells you the exact value of $c$, or that $c$ is unique.
  - Using the IVT for a value $N$ that is *not* between $f(a)$ and $f(b)$.
  - Thinking "the IVT does not apply" means "the value is never reached." It only means the theorem gives no guarantee.
]

#practice(10)[
  + Show that $x^3 - 4x + 2 = 0$ has a solution in the interval $(1, 2)$.
  + Show that the equation $cos x = x$ has a solution in $(0, pi/2)$. _Hint:_ use $g(x) = cos x - x$.
  + A continuous function $g$ has the values in the table. What is the least number of zeros $g$ must have on $[1, 7]$? Justify.
    #vtable(([$x$], [$1$], [$3$], [$5$], [$7$]), ([$g(x)$], [$4$], [$-2$], [$-3$], [$6$]))
  + A function $f$ is continuous on $[0, 4]$ with $f(0) = 2$ and $f(4) = 10$. (a) Must there be a $c$ in $(0, 4)$ with $f(c) = 7$? (b) Must there be a $c$ with $f(c) = 12$? Explain.
  + Explain why the IVT cannot be used to say $f(x) = display(1/x)$ has a zero on $[-1, 1]$.
  + Let $f(x) = x^2 - x$. Use the IVT to show there is a $c$ in $(1, 3)$ with $f(c) = 4$. Then find $c$ exactly.
  + Let $display(f(x) = cases(x + 1 & "if" x < 2, x - 1 & "if" x >= 2))$ on $[0, 3]$. Here $f(0) = 1$ and $f(3) = 2$. (a) Does the IVT guarantee a $c$ in $(0, 3)$ with $f(c) = 1.5$? Explain. (b) Is there such a $c$ anyway? If so, find all of them.
  + At 6 AM the temperature was $50 degree$F, and at 2 PM it was $75 degree$F. Assume the temperature changes continuously. Must the temperature have been exactly $63 degree$F at some time between 6 AM and 2 PM? Justify with the IVT.
]
