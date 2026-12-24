#import "tpl.typ": *

#part([Mixed Review: AP-Style Questions], about: [Questions in the style of the AP Calculus BC exam, mixing all twelve lessons. No calculator unless a question carries the calculator label. Choose the best answer for each multiple-choice question.])

== Section I: Multiple Choice

#set enum(numbering: "1.", spacing: 1.0em)
#let mc(q, a, b, c, d, wide: false, stack: false) = block(breakable: false)[#q #v(2pt) #if stack { grid(columns: 1, row-gutter: 6pt, [(A) #a], [(B) #b], [(C) #c], [(D) #d]) } else if wide { choices2(a, b, c, d) } else { choices(a, b, c, d) }]

+ #mc([A function $f$ has $f(0) = 3$, $f'(0) = -2$, $f''(0) = 5$, and $f'''(0) = 12$. What is the third-degree Maclaurin polynomial for $f$?], [$3 - 2x + 5x^2 + 12x^3$], [$3 - 2x + display(5/2) x^2 + 6x^3$], [$3 - 2x + display(5/2) x^2 + 2x^3$], [$3 - 2x + display(5/2) x^2 + 4x^3$], wide: true)
+ #mc([What is the second-degree Taylor polynomial for $f(x) = x ln x$ about $x = e$?], [$e + 2(x - e) + display(1/(2e)) (x - e)^2$], [$e + 2(x - e) + display(1/e) (x - e)^2$], [$e + (x - e) + display(1/(2e)) (x - e)^2$], [$e + 2x + display(1/(2e)) x^2$], wide: true)
+ #mc([The third-degree Taylor polynomial for a function $f$ about $x = -1$ is $P_3(x) = 4 + 3(x + 1)^2 - 2(x + 1)^3$. Which of the following is true?], [$f$ has a local maximum at $x = -1$.], [$f$ has a local minimum at $x = -1$.], [$f''(-1) = 3$], [$f'''(-1) = -2$], wide: true)
+ #mc([A function $f$ has derivatives of all orders, and $abs(f^((4)) (x)) <= 15$ for $0 <= x <= 1$. The third-degree Maclaurin polynomial for $f$ is used to approximate $f(display(1/2))$. What upper bound for the error does the Lagrange error bound give?], [$display(15/16)$], [$display(5/64)$], [$display(1/256)$], [$display(5/128)$])
+ #mc([A function $f$ has $f^((n)) (0) = display(2^n/(n + 1))$ for $n = 0, 1, 2, dots$ What is the coefficient of $x^3$ in the Maclaurin series for $f$?], [$display(1/3)$], [$display(1/12)$], [$display(4/3)$], [$2$])
+ #mc([The first two nonzero terms of the Maclaurin series for $e^x$ are used to approximate $e^(-1/3)$. What upper bound for the error does the alternating series error bound give?], [$display(1/3)$], [$display(1/9)$], [$display(1/18)$], [$display(1/162)$])
+ #mc([The power series $sum_(n = 0)^oo c_n (x - 4)^n$ converges at $x = 7$ and diverges at $x = -1$. Which of the following must be true?], [The series converges at $x = 1$.], [The series converges at $x = 6$.], [The series diverges at $x = 8$.], [The series converges at $x = 9$.], wide: true)
+ #mc([What is the radius of convergence of the power series $sum_(n = 0)^oo display(((n + 3) x^(2n + 1))/16^n)$?], [$display(1/16)$], [$display(1/4)$], [$16$], [$4$])
+ #mc([What is the interval of convergence of the power series $sum_(n = 1)^oo display((5x + 1)^n/(3n))$?], [$(-display(2/5), 0)$], [$[-display(2/5), 0)$], [$(-display(2/5), 0]$], [$[-display(2/5), 0]$])
+ #mc([Which of the following is a power series for $f(x) = display(x^3/(9 + x^2))$, together with the interval where it equals $f(x)$?], [$sum_(n = 0)^oo display(((-1)^n x^(2n + 3))/9^(n + 1))$ for $-3 < x < 3$], [$sum_(n = 0)^oo display(((-1)^n x^(2n + 3))/9^n)$ for $-3 < x < 3$], [$sum_(n = 0)^oo display(((-1)^n x^(2n + 3))/9^(n + 1))$ for $-9 < x < 9$], [$sum_(n = 0)^oo display(x^(2n + 3)/9^(n + 1))$ for $-3 < x < 3$], wide: true)
+ #mc([What is the sum of the series $sum_(n = 1)^oo n (display(2/3))^(n - 1)$?], [$3$], [$6$], [$9$], [The series diverges.])
+ #mc([What is $lim_(x -> 0) display((2 cos x - 2 + x^2)/x^4)$?], [$-display(1/12)$], [$0$], [$display(1/2)$], [$display(1/12)$])
+ #mc([#calc #h(3pt) A function $f$ has $f(5) = 2.5$, $f'(5) = -1.4$, $f''(5) = 3.2$, and $f'''(5) = -4.8$. What is the approximation of $f(4.7)$ given by the third-degree Taylor polynomial for $f$ about $x = 5$?], [$3.086$], [$2.202$], [$3.107$], [$3.338$])
+ #mc([#calc #h(3pt) The Maclaurin series for $ln(1 + x)$ is used to approximate $ln(1.3)$. What is the least number of terms of the series for which the alternating series error bound guarantees an error less than $0.001$?], [$2$], [$3$], [$4$], [$5$])
+ #mc([#calc #h(3pt) The first two nonzero terms of the Maclaurin series for $cos(x^3)$ are used to approximate $integral_0^1 cos(x^3) dif x$. What is the approximation?], [$0.500$], [$0.929$], [$0.976$], [$1.000$])
+ #mc([#calc #h(3pt) What is the sum of the series $sum_(n = 0)^oo display(3^n/(2^n n!))$?], [$0.223$], [$1.948$], [$3.482$], [$4.482$])
+ #mc([#calc #h(3pt) For which values of $x$ does the series $sum_(n = 0)^oo (ln x)^n$ converge?], [$0.368 < x < 2.718$], [$-1 < x < 1$], [$0 < x < 2.718$], [$0.368 <= x <= 2.718$], wide: true)

#set enum(spacing: 1.0em)

== Section II: Free Response

#set enum(numbering: "(a)", spacing: 0.85em, start: 1)
#let frq(n, body) = block(width: 100%, above: 12pt, below: 8pt, breakable: true)[#block(sticky: true, below: 8pt, text(weight: "bold", fill: accent, size: 11.5pt)[Question #n]) #body]

#frq(1)[
  #grid(columns: (1fr, auto), column-gutter: 14pt, align: (left + horizon, center + horizon),
  [A function $f$ has derivatives of all orders for all real numbers. The table gives some values of $f$ and its derivatives at $x = 3$. It is also known that $abs(f^((4)) (x)) <= 50$ for $3 <= x <= 3.2$.],
  table(columns: 5, align: center + horizon, inset: (x: 7pt, y: 6pt), stroke: 0.5pt + rgb("#9aa7b4"),
    fill: (x, y) => if y == 0 { accent-light } else { none },
    [$x$], [$f(x)$], [$f'(x)$], [$f''(x)$], [$f'''(x)$],
    [$3$], [$2$], [$0$], [$-6$], [$12$],
  ))
  + Write the third-degree Taylor polynomial $P_3(x)$ for $f$ about $x = 3$. Use it to approximate $f(3.2)$.
  + Use the Lagrange error bound to show that the approximation in part (a) differs from $f(3.2)$ by less than $0.004$.
  + Does $f$ have a local maximum, a local minimum, or neither at $x = 3$? Justify your answer.
  + Let $g(x) = integral_3^x f(t) dif t$. Write the fourth-degree Taylor polynomial for $g$ about $x = 3$, and use it to approximate $g(3.2)$.
]

#frq(2)[
  Let $f(x) = x arctan(display(x/2))$.
  + Write the first four nonzero terms and the general term of the Maclaurin series for $f$.
  + Find the interval of convergence of the Maclaurin series for $f$. Justify your answer.
  + Find the value of $f^((6)) (0)$.
  + Use the first two nonzero terms of the Maclaurin series for $f$ to approximate $integral_0^1 f(x) dif x$. Show that this approximation differs from $integral_0^1 f(x) dif x$ by less than $display(1/1000)$.
]

#frq(3)[
  The function $f$ is defined by the power series
  $ f(x) = sum_(n = 0)^oo ((-1)^n (x - 2)^n)/((n + 1) 5^n) = 1 - (x - 2)/10 + (x - 2)^2/75 - dots.c + ((-1)^n (x - 2)^n)/((n + 1) 5^n) + dots.c $
  for all $x$ where the series converges.
  + Find the radius of convergence and the interval of convergence of the series. Justify your answer.
  + Write the first three nonzero terms and the general term of the power series for $f'(x)$. Does this series converge at $x = 7$? Give a reason for your answer.
  + Use the first three nonzero terms of the series for $f$ to approximate $f(3)$. Show that this approximation differs from $f(3)$ by less than $display(1/400)$. Is the approximation greater than or less than $f(3)$? Explain.
]

#frq(4)[
  #calc #h(3pt) A graphing calculator is allowed for this question. Let $y = f(x)$ be the solution of the differential equation $display((dif y)/(dif x)) = x y^2 - 1$ with the initial condition $f(0) = 2$. The function $f$ has derivatives of all orders.
  + Find $f'(0)$. Find an expression for $display((dif^2 y)/(dif x^2))$ in terms of $x$, $y$, and $display((dif y)/(dif x))$, and find $f''(0)$.
  + Find $f'''(0)$. Write the third-degree Taylor polynomial for $f$ about $x = 0$, and use it to approximate $f(0.2)$.
  + It is known that $abs(f^((4)) (x)) <= 60$ for $0 <= x <= 0.2$. Use the Lagrange error bound to show that the approximation in part (b) differs from $f(0.2)$ by less than $0.005$.
  + Use Euler's method, starting at $x = 0$ with two steps of equal size, to approximate $f(0.2)$.
]
