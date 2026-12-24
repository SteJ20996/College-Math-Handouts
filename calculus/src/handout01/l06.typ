#import "tpl.typ": *

#lesson(6, [Algebraic Techniques for the Form 0/0], [Goal: when substitution gives $0/0$, rewrite the expression so that you can substitute. Choose the right technique for each kind of expression.])

== What $0/0$ means

If direct substitution gives $display(0/0)$, the limit is *not* automatically $0$, $1$, or "does not exist". The form $0/0$ is called *indeterminate*: it tells you nothing yet. The top and bottom both have a factor that becomes $0$ at $x = c$. If you can find and cancel that factor, the new expression agrees with the old one for every $x != c$, so it has the *same limit*, and usually you can substitute.

#fig("f08_cancel", width: 92%, caption: [Left: after canceling, the graph is the simpler function with a hole. Right: a limit that needs one-sided analysis.])

== The decision path

#keybox(title: "Strategy for evaluating a limit")[
  + *Substitute* $x = c$.
    - A real number? That is the limit.
    - $display("nonzero"/0)$? The limit is not a finite number. Check one-sided limits (Lesson 8).
    - $display(0/0)$? Go to step 2.
  + *Rewrite* using one of these:
    - *Factor and cancel* (polynomials).
    - *Multiply by the conjugate* (square roots).
    - *Combine into one fraction* (fractions inside fractions).
    - *Expand* (powers like $(a + h)^2$).
    - *Use a trig identity or a special trig limit* (Lesson 7).
  + *Substitute again* into the simplified expression.
  For absolute values and piecewise functions, find the *one-sided limits* separately.
]

#check("6.1")[
  First substitute. Say whether you get a real number, "nonzero over $0$", or $0/0$. If you get $0/0$, factor and finish.
  + $lim_(x -> 2) display((x + 3)/(x - 1))$
  + $lim_(x -> 1) display((x + 1)/(x - 1))$
  + $lim_(x -> -3) display((x^2 - 9)/(x + 3))$
]

== Worked examples

#example("6.1", [Factor and cancel])[
  Find $lim_(x -> 3) display((x^2 - 9)/(x^2 - x - 6))$.

  #sol[ Substitution gives $0/0$. Factor:
  $ lim_(x -> 3) ((x - 3)(x + 3))/((x - 3)(x + 2)) = lim_(x -> 3) (x + 3)/(x + 2) = 6/5. $]
]

#example("6.2", [Multiply by the conjugate])[
  Find $lim_(x -> 0) display((sqrt(x + 4) - 2)/x)$.

  #sol[ Substitution gives $0/0$. Multiply top and bottom by the conjugate $sqrt(x + 4) + 2$:
  $ lim_(x -> 0) ((sqrt(x + 4) - 2)(sqrt(x + 4) + 2))/(x (sqrt(x + 4) + 2)) = lim_(x -> 0) ((x + 4) - 4)/(x (sqrt(x + 4) + 2)) = lim_(x -> 0) 1/(sqrt(x + 4) + 2) = 1/4. $]
]

#check("6.2")[
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 4pt,
  [
  + $lim_(x -> -4) display((x^2 + 3x - 4)/(x + 4))$
  + $lim_(x -> 2) display((x^2 - 4)/(x^2 - 2x))$
  ],
  [
  #set enum(start: 3)
  + $lim_(x -> 0) display((sqrt(x + 1) - 1)/x)$
  + $lim_(x -> 1) display((x - 1)/(sqrt(x) - 1))$
  ])
]

#example("6.3", [Combine fractions])[
  Find $lim_(x -> 0) display((1/(x + 3) - 1/3)/x)$.

  #sol[ Combine the top into one fraction, then divide by $x$:
  $ 1/(x + 3) - 1/3 = (3 - (x + 3))/(3(x + 3)) = (-x)/(3(x + 3)), $
  $ lim_(x -> 0) (-x)/(3x(x + 3)) = lim_(x -> 0) (-1)/(3(x + 3)) = -1/9. $]
]

#example("6.4", [Expand])[
  Find $lim_(h -> 0) display(((2 + h)^3 - 8)/h)$.

  #sol[ Expand $(2 + h)^3 = 8 + 12h + 6h^2 + h^3$. Then
  $ lim_(h -> 0) (12h + 6h^2 + h^3)/h = lim_(h -> 0) (12 + 6h + h^2) = 12. $]
]

#check("6.3")[
  #grid(columns: (1fr, 1fr, 1fr), column-gutter: 12pt,
  [+ $lim_(x -> 0) display((1/(x + 1) - 1)/x)$],
  [#set enum(start: 2)
   + $lim_(h -> 0) display(((1 + h)^2 - 1)/h)$],
  [#set enum(start: 3)
   + $lim_(x -> 1) display((1/x - 1)/(x - 1))$])
]

#example("6.5", [Absolute value: check each side])[
  Find $lim_(x -> 2) display((|x - 2|)/(x - 2))$.

  #sol[ For $x > 2$, $|x - 2| = x - 2$, so the expression is $1$. For $x < 2$, $|x - 2| = -(x - 2)$, so it is $-1$. So the right-hand limit is $1$ and the left-hand limit is $-1$. The limit does not exist (see the right graph above).]
]

#example("6.6", [Piecewise function])[
  Let $display(f(x) = cases(x^2 + 1 & "if" x < 1, 3x - 1 & "if" x >= 1))$. Find $lim_(x -> 1) f(x)$.

  #sol[ Left: $lim_(x -> 1^(-)) (x^2 + 1) = 2$. Right: $lim_(x -> 1^(+)) (3x - 1) = 2$. Both sides agree, so $lim_(x -> 1) f(x) = 2$.]
]

#check("6.4")[
  + Find $lim_(x -> -1) display((|x + 1|)/(x + 1))$, or explain why it does not exist.
  + Let $display(f(x) = cases(x + 2 & "if" x < 0, x^2 + 2 & "if" x >= 0))$. Find $lim_(x -> 0) f(x)$.
  + Let $display(f(x) = cases(3x & "if" x < 1, x + 1 & "if" x >= 1))$. Find $lim_(x -> 1) f(x)$, or explain why it does not exist.
]

#warnbox[
  - *Canceling terms instead of factors.* In $(x^2 - 9)/(x - 3)$ you may not cancel the $x$'s. Only cancel a factor that multiplies the *whole* top and the *whole* bottom.
  - *Answering "0/0" or "DNE" after the first substitution.* $0/0$ means keep working.
  - *Losing the conjugate.* Multiply the top *and* the bottom by the same conjugate, and leave the bottom factored; it usually cancels.
  - *Dropping "$lim$".* Write $lim_(x -> c)$ on every line until the final substitution.
  - *Writing $sqrt(x^2) = x$.* It is $|x|$.
]

#practice(6)[
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 4pt,
  [
  + $lim_(x -> 5) display((x^2 - 25)/(x - 5))$
  + $lim_(x -> -2) display((x^2 + 5x + 6)/(x + 2))$
  + $lim_(x -> 1) display((x^2 - 1)/(x^2 + 2x - 3))$
  + $lim_(x -> 4) display((x - 4)/(sqrt(x) - 2))$
  + $lim_(x -> 0) display((sqrt(9 + x) - 3)/x)$
  + $lim_(x -> 2) display((x^3 - 8)/(x - 2))$
  + $lim_(h -> 0) display(((3 + h)^2 - 9)/h)$
  ],
  [
  #set enum(start: 8)
  + $lim_(x -> 0) display((1/(x + 2) - 1/2)/x)$
  + $lim_(x -> 3) display((|x - 3|)/(x - 3))$
  + $lim_(x -> 1) display((sqrt(x + 3) - 2)/(x^2 - 1))$
  + $lim_(x -> -1) display((x^3 + 1)/(x + 1))$
  + $lim_(x -> 0) display((sqrt(x + 1) - sqrt(1 - x))/x)$
  ])
  #set enum(start: 13)
  + Let $display(f(x) = cases(2x + 1 & "if" x < 2, x^2 + k & "if" x >= 2))$. Find the value of $k$ for which $lim_(x -> 2) f(x)$ exists.
  + *Challenge.* For a fixed number $x != 0$, find $lim_(h -> 0) display((1/(x + h) - 1/x)/h)$. Your answer will contain $x$. (This kind of limit is the main idea of the next handout.)
]
