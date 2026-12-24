#import "tpl.typ": *

#part([Mixed Review: AP-Style Questions], about: [Questions in the style of the AP Calculus AB exam, mixing all eleven lessons. No calculator unless a question carries the calculator label. Choose the best answer for each multiple-choice question.])

== Section I: Multiple Choice

#set enum(numbering: "1.", spacing: 1.3em)
#let mc(q, a, b, c, d, wide: false, stack: false) = block(breakable: false)[#q #v(2pt) #if stack { grid(columns: 1, row-gutter: 6pt, [(A) #a], [(B) #b], [(C) #c], [(D) #d]) } else if wide { choices2(a, b, c, d) } else { choices(a, b, c, d) }]

+ #mc([If $f(x) = x^3 - 4x + 1$, then $f'(2) =$], [$1$], [$4$], [$8$], [$12$])
+ #mc([$lim_(h -> 0) display(((2 + h)^4 - 16)/h)$ is], [$0$], [$8$], [$16$], [$32$])
+ #mc([$lim_(x -> pi/6) display((sin x - display(1/2))/(x - display(pi/6)))$ is], [$display(1/2)$], [$display(sqrt(3)/2)$], [$1$], [nonexistent])
+ #mc([If $y = x^2 e^x$, then $display((d y)/(d x)) =$], [$2x e^x$], [$x^2 e^x$], [$x e^x (x + 2)$], [$2x e^x + x^2$])
+ #mc([$display(d/(d x)) [display(x/(x + 3))] =$], [$display(-3/(x + 3)^2)$], [$1$], [$display((2x + 3)/(x + 3)^2)$], [$display(3/(x + 3)^2)$])
+ #mc([An equation of the line tangent to the graph of $y = sqrt(x)$ at $x = 9$ is], [$display(y = x/6 + 3/2)$], [$display(y = x/6 + 3)$], [$display(y = x/3)$], [$y = 6x - 51$], wide: true)

#block(breakable: false)[Questions 7 to 9 refer to the graph of $f$, which is made of line segments.
#fig("g14_graphF", width: 52%)]

#set enum(start: 7)
+ #mc([$f'(3) =$], [$-2$], [$0$], [$1$], [$3$])
+ #mc([On the open interval $(-3, 4)$, $f$ is not differentiable at], [$x = -1$ only], [$x = 2$ only], [$x = -1$ and $x = 2$], [$x = -1$, $x = 0$, and $x = 2$], wide: true)
+ #mc([If $g(x) = x f(x)$, then $g'(-2) =$], [$-4$], [$-2$], [$2$], [$4$])
+ #mc([Which function is continuous at $x = 2$ but not differentiable at $x = 2$?], [$|x - 2|$], [$display(1/(x - 2))$], [$(x - 2)^2$], [$display((x^2 - 4)/(x - 2))$])
+ #mc([$display(d/(d x)) [tan x - sec x] =$], [$sec^2 x - sec x tan x$], [$sec^2 x + sec x tan x$], [$sec x tan x - sec^2 x$], [$-csc^2 x + csc x cot x$], wide: true)
+ #block(breakable: false)[The table gives selected values of a differentiable function $f$. What is the best estimate of $f'(4)$ from the table?
  #vtable(([$t$], [$0$], [$3$], [$5$], [$8$]), ([$f(t)$], [$10$], [$16$], [$19$], [$27$]))
  #choices([$2$], [$2.25$], [$3$], [$1.5$])]
+ #mc([Let $f(x) = display(cases(x^2 + 1 & "if" x < 1, 2x & "if" x >= 1))$. Which statement is true?], [$f$ is not continuous at $x = 1$], [$f$ is continuous but not differentiable at $x = 1$], [$f$ is differentiable at $x = 1$], [$f'(1) = 1$], stack: true)
+ #mc([If $f(x) = 5 ln x - 2 sin x$, then $f'(pi) =$], [$display(5/pi - 2)$], [$display(5/pi + 2)$], [$5 pi + 2$], [$display(5/pi)$])
+ #mc([At which values of $x$ does the graph of $y = x^3 - 12x$ have a horizontal tangent line?], [$x = -2$ and $x = 2$], [$x = 2$ only], [$x = 0$ and $x = 2$], [$x = -2 sqrt(3)$ and $x = 2 sqrt(3)$], wide: true)
+ #mc([#calc #h(3pt) If $f(x) = 2^x sin x$, then $f'(1)$ is closest to], [$1.683$], [$2.247$], [$2.718$], [$3.084$])
+ #mc([An equation of the line normal to the graph of $y = e^x$ at $x = 0$ is], [$y = x + 1$], [$y = -x$], [$y = 1$], [$y = -x + 1$])

#pagebreak(weak: true)
== Section II: Free Response

#set enum(numbering: "(a)", spacing: 1.1em, start: 1)
#let frq(n, body) = block(width: 100%, above: 14pt, below: 10pt, breakable: false)[#text(weight: "bold", fill: accent, size: 11.5pt)[Question #n] #v(4pt) #body]

#frq(1)[
  Let $f(x) = x^2 - 5x + 3$.
  + Use the definition of the derivative to find $f'(x)$. Show the limit work.
  + Write an equation of the line tangent to the graph of $f$ at $x = 1$.
  + Find the point on the graph of $f$ where the tangent line is horizontal.
  + Use the tangent line from part (b) to approximate $f(1.1)$. Is the approximation greater than or less than the true value of $f(1.1)$? Explain.
]

#frq(2)[
  The functions $f$ and $g$ are differentiable for all real numbers. Selected values are given in the table.
  #align(center, table(
    columns: 5, align: center + horizon, inset: (x: 10pt, y: 6pt), stroke: 0.5pt + rgb("#9aa7b4"),
    fill: (x, y) => if y == 0 { accent-light } else { none },
    [$x$], [$f(x)$], [$f'(x)$], [$g(x)$], [$g'(x)$],
    [$1$], [$3$], [$-2$], [$4$], [$1$],
    [$2$], [$1$], [$5$], [$-1$], [$3$],
    [$4$], [$6$], [$2$], [$2$], [$-1$],
  ))
  + Let $h(x) = f(x) g(x)$. Find $h'(2)$.
  + Let $k(x) = display(f(x)/g(x))$. Find $k'(1)$.
  + Let $p(x) = 3 f(x) - x^2 g(x)$. Find $p'(4)$.
  + Write an equation of the line tangent to the graph of $y = x f(x)$ at $x = 1$.
]

#frq(3)[
  Let $g(x) = cases(a x^2 + b & "if" x <= 1, 4 sqrt(x) & "if" x > 1)$, where $a$ and $b$ are constants.
  + Find $lim_(x -> 1^(+)) g(x)$.
  + Find the values of $a$ and $b$ for which $g$ is differentiable at $x = 1$. Show the two conditions you use.
  + Using the values from part (b), write a piecewise formula for $g'(x)$.
  + Using the values from part (b), is there a point where the graph of $g$ has a horizontal tangent line? If so, find it.
]

#frq(4)[
  A particle moves along the $x$-axis. Its position at time $t >= 0$ seconds is $s(t) = t^3 - 6t^2 + 9t$ meters.
  + Find the average velocity of the particle over $0 <= t <= 2$.
  + Find the velocity of the particle at $t = 2$. What does the sign tell you?
  + At what times is the particle at rest?
  + For what values of $t$ is the particle moving in the positive direction? Justify your answer.
]
