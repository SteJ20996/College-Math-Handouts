#import "tpl.typ": *

#part([Mixed Review: AP-Style Questions], about: [Questions in the style of the AP Calculus AB exam, mixing all ten lessons. No calculator unless a question carries the calculator label. Choose the best answer for each multiple-choice question.])

== Section I: Multiple Choice

#set enum(numbering: "1.", spacing: 1.3em)
#let mc(q, a, b, c, d, wide: false) = block(breakable: false)[#q #v(2pt) #if wide { choices2(a, b, c, d) } else { choices(a, b, c, d) }]

+ #mc([$lim_(x -> 3) display((x^2 - 2x - 3)/(x - 3))$ is], [$0$], [$2$], [$3$], [$4$])
+ #mc([$lim_(x -> oo) display((3 - 2x^2)/(5x^2 + x))$ is], [$display(-2/5)$], [$0$], [$display(3/5)$], [$-oo$])
+ #mc([$lim_(x -> 0) display((sin 3x)/(2x))$ is], [$0$], [$display(2/3)$], [$1$], [$display(3/2)$])

Questions 4 and 5 refer to the graph of the function $f$ shown below.
#fig("f19_graphC", width: 56%, caption: [Graph C])

#set enum(start: 4)
+ #mc([Which of the following statements is true?], [$lim_(x -> 1) f(x) = 2$], [$lim_(x -> 3) f(x) = 0$], [$lim_(x -> 3^(-)) f(x) = 2$], [$f$ is continuous at $x = 1$], wide: true)
+ #mc([On the open interval $(-2, 4)$, $f$ is discontinuous at], [$x = 1$ only], [$x = 3$ only], [$x = 1$ and $x = 3$], [$x = 0$, $1$, and $3$], wide: true)
+ #mc([Which function has a removable discontinuity at $x = 2$?], [$display(1/(x - 2))$], [$display((x^2 - 4)/(x - 2))$], [$display((|x - 2|)/(x - 2))$], [$display((x + 2)/(x^2 - 4))$])
+ #mc([If $display(f(x) = cases(x^2 + a & "if" x <= 1, 3x - 1 & "if" x > 1))$ is continuous at $x = 1$, then $a =$], [$-2$], [$-1$], [$0$], [$1$])
+ #mc([The vertical asymptotes of the graph of $y = display((x - 1)/(x^2 - 1))$ are], [$x = 1$ only], [$x = -1$ only], [$x = 1$ and $x = -1$], [there are none], wide: true)
+ #mc([$lim_(x -> 0) display((sqrt(x + 16) - 4)/x)$ is], [$0$], [$display(1/16)$], [$display(1/8)$], [$display(1/4)$])
+ #mc([$lim_(x -> 2^(-)) display((x + 3)/(x - 2))$ is], [$-oo$], [$0$], [$1$], [$oo$])
+ #mc([The graph of $y = display((4e^x + 3)/(e^x + 1))$ has which horizontal asymptote(s)?], [$y = 4$ only], [$y = 3$ only], [$y = 3$ and $y = 4$], [$y = 7$ only], wide: true)
+ #block(breakable: false)[The function $f$ is continuous on $[0, 4]$ with the values shown. What is the least number of zeros $f$ must have on $[0, 4]$?
  #vtable(([$x$], [$0$], [$1$], [$2$], [$3$], [$4$]), ([$f(x)$], [$2$], [$-1$], [$1$], [$3$], [$-2$]))
  #choices([$0$], [$1$], [$2$], [$3$])]
+ #mc([If $1 - x^2 <= g(x) <= cos x$ for all $x$ near $0$, then $lim_(x -> 0) g(x)$ is], [$-1$], [$0$], [$display(1/2)$], [$1$])
+ #mc([$lim_(x -> -oo) display(sqrt(x^2 + 5)/(3x - 1))$ is], [$display(-1/3)$], [$0$], [$display(1/3)$], [$-oo$])
+ #mc([$lim_(h -> 0) display((display(1/(2 + h)) - display(1/2))/h)$ is], [$display(-1/4)$], [$display(-1/2)$], [$0$], [$display(1/4)$])
+ #mc([#calc #h(3pt) $lim_(x -> 0) display((2^x - 1)/x)$ is closest to], [$0.500$], [$0.693$], [$1.000$], [$1.443$])
+ #mc([The function $f$ is continuous on $[1, 5]$ with $f(1) = 6$ and $f(5) = -2$. Which of the following must be true?], [$f(3) = 2$], [$f(c) = 0$ for some $c$ in $(1, 5)$], [$f(x) > -2$ for all $x$ in $(1, 5)$], [$f$ is decreasing on $[1, 5]$], wide: true)

#pagebreak(weak: true)
== Section II: Free Response

#set enum(numbering: "(a)", spacing: 1.1em, start: 1)
#let frq(n, body) = block(width: 100%, above: 14pt, below: 10pt, breakable: true)[#text(weight: "bold", fill: accent, size: 11.5pt)[Question #n] #v(4pt) #body]

#frq(1)[
  Let $f$ be the function defined by
  $ f(x) = cases(display((x^2 - x - 6)/(x - 3)) & "if" x < 3, 5 & "if" x = 3, k x - 1 & "if" x > 3) $
  where $k$ is a constant.
  + Find $lim_(x -> 3^(-)) f(x)$. Show your work.
  + Find the value of $k$ for which $lim_(x -> 3) f(x)$ exists.
  + Using the value of $k$ from part (b), is $f$ continuous at $x = 3$? Justify your answer using the definition of continuity.
  + Suppose instead $k = 3$. What type of discontinuity does $f$ have at $x = 3$? Explain.
]

#frq(2)[
  Let $g(x) = display((2x^2 - 2)/(x^2 - 4x + 3))$.
  + Find the domain of $g$.
  + Find $lim_(x -> 1) g(x)$. What type of discontinuity does $g$ have at $x = 1$, and what value of $g(1)$ would remove it?
  + Find $lim_(x -> 3^(-)) g(x)$ and $lim_(x -> 3^(+)) g(x)$. What does this tell you about the graph of $g$?
  + Find $lim_(x -> oo) g(x)$ and $lim_(x -> -oo) g(x)$. Write the equation of every horizontal asymptote.
]

#frq(3)[
  A pot of water is cooling. Its temperature $W(t)$, in degrees Celsius, is a continuous function of time $t$, in minutes. Selected values are shown.
  #vtable(([$t$ (minutes)], [$0$], [$5$], [$10$], [$15$], [$20$]), ([$W(t)$ ($degree$C)], [$80$], [$62$], [$50$], [$55$], [$41$]))
  + Find the average rate of change of $W$ over $0 <= t <= 10$. Include units, and explain what the number means.
  + Must there be a time $t$ in $(0, 20)$ at which $W(t) = 60$? Justify your answer.
  + What is the least number of times in $[0, 20]$ at which $W(t) = 52$? Justify your answer.
  + A student says, "Since $W$ is continuous, there must be a time when $W(t) = 85$." Is the student correct? Explain.
]

#frq(4)[
  + Find $lim_(x -> 0) display((sin 6x)/(2x))$.
  + Find $lim_(x -> 0) display((1 - cos x)/(x sin x))$. Show the algebra.
  + Use the Squeeze Theorem to find $lim_(x -> oo) display((3x + cos x)/x)$.
  + Let $display(h(x) = cases((sin(a x))/x & "if" x != 0, 4 & "if" x = 0))$, where $a$ is a constant. Find the value of $a$ for which $h$ is continuous at $x = 0$. Justify your answer.
]
