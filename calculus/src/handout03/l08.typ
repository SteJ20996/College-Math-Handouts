#import "tpl.typ": *

#lesson(8, [Derivatives of Inverse Functions], [Goal: find the derivative of an inverse function at a point, even when you cannot write a formula for the inverse.])

== Inverse functions swap $x$ and $y$

Two functions $f$ and $g$ are *inverses* when each one undoes the other:
$ f(g(x)) = x quad "and" quad g(f(x)) = x. $
We write $g = f^(-1)$. If $f(a) = b$, then $f^(-1)(b) = a$. So the point $(a, b)$ is on the graph of $f$ exactly when $(b, a)$ is on the graph of $f^(-1)$, and the two graphs are mirror images across the line $y = x$.

The mirror also swaps rise and run. A tangent line with slope $display("rise"/"run")$ on $f$ becomes a tangent line with slope $display("run"/"rise")$ on $f^(-1)$. So the slopes at matching points are *reciprocals*.

#fig("h08_inverse", width: 56%, caption: [$f(x) = 2^x$ and $f^(-1)(x) = log_2 x$. The tangent slopes at $(1, 2)$ and $(2, 1)$ are reciprocals.])

== The formula

Let $g = f^(-1)$. Differentiate both sides of $f(g(x)) = x$ with the Chain Rule:
$ f'(g(x)) dot g'(x) = 1, quad "so" quad g'(x) = 1/(f'(g(x))). $

#defbox(title: "Derivative of an inverse function")[
  If $f$ is differentiable and has an inverse $g = f^(-1)$, and $f(a) = b$ with $f'(a) != 0$, then
  $ g'(b) = 1/(f'(a)) quad "where" a = g(b). $
  *Recipe:* to find $g'(b)$, first find the $a$ with $f(a) = b$. Then take the reciprocal of $f'(a)$.
]

#example("8.1", [No formula needed])[
  Let $f(x) = x^3 + x + 1$ and let $g = f^(-1)$. Find $g(3)$ and $g'(3)$.

  #sol[ Solving $x^3 + x + 1 = y$ for $x$ is hard, but we only need one point. Try small numbers: $f(1) = 3$. So $g(3) = 1$.
  \
  $f'(x) = 3x^2 + 1$, so $f'(1) = 4$. Therefore $display(g'(3) = 1/(f'(1)) = 1/4)$.]
]

#example("8.2", [From a table])[
  The function $f$ is differentiable and has an inverse $g$. Find $g'(4)$ and $g'(6)$.
  #vtable(([$x$], [$1$], [$2$], [$4$]), ([$f(x)$], [$4$], [$6$], [$9$]), ([$f'(x)$], [$3$], [$5$], [$2$]))

  #sol[ For $g'(4)$: look for $4$ in the $f(x)$ row. $f(1) = 4$, so $g(4) = 1$ and $display(g'(4) = 1/(f'(1)) = 1/3)$.
  \
  For $g'(6)$: $f(2) = 6$, so $display(g'(6) = 1/(f'(2)) = 1/5)$.
  \
  *Trap:* $display(1/(f'(4)) = 1/2)$ is wrong for $g'(4)$. The $4$ is an *output* of $f$, not an input.]
]

#example("8.3", [Old derivatives, new way])[
  Use the formula to find the derivative of $ln x$, the inverse of $e^x$.

  #sol[ With $f(x) = e^x$ and $g(x) = ln x$: $display(g'(x) = 1/(f'(g(x))) = 1/e^(ln x) = 1/x)$. This matches what you learned in Handout 2.]
]

#check("8.1")[
  + Let $f(x) = x^5 + 2x - 1$ and $g = f^(-1)$. Find $g(2)$ and $g'(2)$.
  + Let $f(x) = x^3 + 4x$ and $g = f^(-1)$. Find $g'(16)$.
  + Use the table in Example 8.2 to find $g'(9)$.
  + Let $f(x) = e^(2x)$ and $g = f^(-1)$. Find $g'(e^2)$. Then check by writing $g(x) = display(1/2) ln x$.
]

== Tangent lines to an inverse

#example("8.4", [Tangent line to $f^(-1)$])[
  For $f(x) = x^3 + x + 1$, write the tangent line to $y = f^(-1)(x)$ at $x = 3$.

  #sol[ From Example 8.1, the point is $(3, f^(-1)(3)) = (3, 1)$ and the slope is $display(1/4)$. The line is
  $ y - 1 = 1/4 (x - 3). $]
]

If $f'(a) = 0$, the formula breaks down: the graph of $f$ has a horizontal tangent at $(a, b)$, so the graph of $f^(-1)$ has a *vertical* tangent at $(b, a)$.

#check("8.2")[
  + For $f(x) = x^5 + 2x - 1$, write the tangent line to $y = f^(-1)(x)$ at $x = 2$.
  + Let $f(x) = 2x + cos x$ and $g = f^(-1)$. Find $g'(1)$.
  + Suppose $f(3) = 7$ and $f'(3) = -2$, and $f$ has an inverse $g$. Find $g'(7)$.
]

#warnbox[
  - *Plugging in the wrong number.* $(f^(-1))'(b) = display(1/(f'(a)))$ where $f(a) = b$. It is not $display(1/(f'(b)))$.
  - *Confusing the inverse with the reciprocal.* $f^(-1)(x)$ is the inverse function, not $display(1/(f(x)))$.
  - *Finding $f'$ but not $a$.* The hard step is finding the input $a$ with $f(a) = b$. Try small integers, or read it from the table.
]

#practice(8)[
  #block(breakable: false)[In Problems 1 to 4, $g$ is the inverse of $f$. Find the requested value.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
  + $f(x) = x^3 + 2$; #h(3pt) $g'(10)$
  + $f(x) = x^5 + x^3 + x$; #h(3pt) $g'(3)$
  ],
  [
  #set enum(start: 3)
  + $f(x) = 3x + sin x$; #h(3pt) $g'(0)$
  + $f(x) = e^x + x$; #h(3pt) $g'(1)$
  ])]
  #block(breakable: false)[
  #set enum(start: 5)
  + The function $f$ is differentiable and has an inverse $g$. Use the table.
    #vtable(([$x$], [$0$], [$1$], [$2$], [$3$]), ([$f(x)$], [$1$], [$3$], [$4$], [$7$]), ([$f'(x)$], [$2$], [$5$], [$1$], [$4$]))
    Find (a) $g(3)$ #h(1em) (b) $g'(3)$ #h(1em) (c) $g'(4)$ #h(1em) (d) $g'(7)$.]
  #set enum(start: 6)
  + Use the table in Problem 5 to write the tangent line to $y = g(x)$ at $x = 7$.
  + Let $f(x) = x^3 + 3x - 2$. Write the tangent line to $y = f^(-1)(x)$ at $x = 2$.
  + Let $f(x) = ln x + x$ and $h = f^(-1)$. Find $h'(1)$.
  + Let $f(x) = x^2$ for $x >= 0$, so $f^(-1)(x) = sqrt(x)$. Use the inverse formula to find $(f^(-1))'(9)$, and check with $display(d/(d x)) [sqrt(x)]$.
  + Let $f(x) = x^3$. Use the formula to explain why $f^(-1)(x) = root(3, x)$ has no derivative at $x = 0$. What does its graph look like there?
]
