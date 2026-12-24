#import "tpl.typ": *

#lesson(3, [Limits from Graphs, One-Sided Limits, and When Limits Do Not Exist], [Goal: read limits from a graph, use left-hand and right-hand limits, and recognize the three ways a limit can fail to exist.])

== One-sided limits

Sometimes the graph behaves differently on the two sides of $x = c$. So we also look at each side separately.

#fig("f06_onesided", width: 70%)

#defbox(title: "One-sided limits")[
  - *Left-hand limit:* $lim_(x -> c^(-)) f(x) = L$ means $f(x)$ approaches $L$ as $x$ approaches $c$ *from the left* (using $x < c$).
  - *Right-hand limit:* $lim_(x -> c^(+)) f(x) = L$ means $f(x)$ approaches $L$ as $x$ approaches $c$ *from the right* (using $x > c$).
]

The small "$-$" or "$+$" is not a negative or positive number. It only tells you the direction.

#keybox(title: "The two-sided limit test")[
  $ lim_(x -> c) f(x) = L quad "exactly when" quad lim_(x -> c^(-)) f(x) = L "and" lim_(x -> c^(+)) f(x) = L. $
  If the two one-sided limits are different numbers, the two-sided limit does not exist.
]

#check("3.1")[
  + If $lim_(x -> 2^(-)) f(x) = 5$ and $lim_(x -> 2^(+)) f(x) = 5$, what is $lim_(x -> 2) f(x)$?
  + If $lim_(x -> 2^(-)) f(x) = 1$ and $lim_(x -> 2^(+)) f(x) = 4$, what is $lim_(x -> 2) f(x)$?
  + Let $display(g(x) = cases(x + 1 & "if" x < 1, 3x & "if" x >= 1))$. Find $lim_(x -> 1^(-)) g(x)$, $lim_(x -> 1^(+)) g(x)$, and $lim_(x -> 1) g(x)$.
]

== Reading limits from a graph

To find $lim_(x -> c) f(x)$ from a graph, put a finger on the curve to the left of $x = c$ and slide it toward $c$. Note the height it approaches. Do the same from the right. *Ignore the dot at $x = c$ itself*: a filled dot shows $f(c)$, an open circle shows a missing point.

#fig("f03_graphA", width: 66%, caption: [Graph A, used in Example 3.1.])

#example("3.1", [Reading Graph A])[
  Use Graph A to find each value, or write DNE.

  #sol[
  #table(
    columns: (auto, 1fr),
    inset: (x: 8pt, y: 6pt),
    stroke: 0.5pt + rgb("#9aa7b4"),
    align: (center + horizon, left + horizon),
    fill: (x, y) => if y == 0 { accent-light } else { none },
    [*At*], [*What the graph shows*],
    [$x = -2$], [From both sides the curve heads to height $2$, so $lim_(x -> -2) f(x) = 2$. The filled dot gives $f(-2) = 4$.],
    [$x = 0$], [$lim_(x -> 0^(-)) f(x) = 0$ and $lim_(x -> 0^(+)) f(x) = 1$. They differ, so $lim_(x -> 0) f(x)$ DNE. The filled dot gives $f(0) = 1$.],
    [$x = 1$], [Nothing unusual happens: $lim_(x -> 1) f(x) = 2 = f(1)$.],
    [$x = 2$], [Both sides approach $3$, so $lim_(x -> 2) f(x) = 3$. There is only an open circle, so $f(2)$ is undefined.],
    [$x = 3$], [The graph shoots up on the left and down on the right: $lim_(x -> 3^(-)) f(x) = oo$ and $lim_(x -> 3^(+)) f(x) = -oo$. The limit DNE.],
  )]
]

#check("3.2")[
  Use Graph A.
  + Find $lim_(x -> -1) f(x)$ and $f(-1)$.
  + Find $lim_(x -> 4) f(x)$.
  + List every $c$ in the open interval $(-4, 5)$ where $lim_(x -> c) f(x)$ does not exist.
]

== Three ways a limit can fail to exist

#fig("f04_dne", width: 96%)

+ *Jump.* The left-hand and right-hand limits are different numbers (graph (a)).
+ *Unbounded behavior.* The values grow without bound, as with $1/x^2$ near $x = 0$ (graph (b)). We write $lim_(x -> 0) 1/x^2 = oo$ to *describe how* the limit fails, but $oo$ is not a number, so the limit still does not exist.
+ *Oscillation.* The values keep moving between two heights and never settle down. For $sin(1/x)$ near $0$, the graph wiggles between $-1$ and $1$ faster and faster (graph (c)).

#example("3.2", [A limit that does not exist])[
  Explain why $lim_(x -> 0) (|x|)/x$ does not exist.

  #sol[ For $x > 0$, $|x| = x$, so $(|x|)/x = 1$. For $x < 0$, $|x| = -x$, so $(|x|)/x = -1$. Therefore
  $ lim_(x -> 0^(-)) (|x|)/x = -1 quad "and" quad lim_(x -> 0^(+)) (|x|)/x = 1. $
  The one-sided limits are different, so $lim_(x -> 0) (|x|)/x$ does not exist.]
]

#check("3.3")[
  + Does each limit exist? If not, name the way it fails (jump, unbounded, or oscillation). \
    (a) $lim_(x -> 2) display(1/(x - 2)^2)$ #h(1.5em) (b) $lim_(x -> 0) cos(1/x)$ #h(1.5em) (c) $lim_(x -> 1) g(x)$ for the function $g$ in Check 3.1
  + Let $h(x) = x^2$ for $x < 0$ and $h(x) = x$ for $x > 0$ ($h(0)$ is not defined). Find $lim_(x -> 0) h(x)$.
]

#warnbox[
  - Reading the filled dot instead of the curve. The limit comes from where the curve is heading, not from the dot at $x = c$.
  - Saying a limit "equals $oo$" and treating it as existing. $oo$ only describes the way it fails.
  - Checking only one side. A two-sided limit needs both sides to agree.
]

#practice(3)[
  Problems 1 to 6 use Graph B.

  #fig("f05_graphB", width: 62%, caption: [Graph B])

  + Find $f(-2)$ and $lim_(x -> -2) f(x)$.
  + Find $lim_(x -> -1^(-)) f(x)$, $lim_(x -> -1^(+)) f(x)$, $lim_(x -> -1) f(x)$, and $f(-1)$.
  + Find $lim_(x -> 1) f(x)$ and $f(1)$.
  + Find $lim_(x -> 3^(-)) f(x)$, $lim_(x -> 3^(+)) f(x)$, and $lim_(x -> 3) f(x)$.
  + Find $lim_(x -> 0) f(x)$.
  + For which values of $c$ in the open interval $(-3, 4)$ does $lim_(x -> c) f(x)$ fail to exist?
  + Sketch a graph of a function with $f(2) = 1$, $lim_(x -> 2^(-)) f(x) = 3$, and $lim_(x -> 2^(+)) f(x) = 3$. What is $lim_(x -> 2) f(x)$?
  + Explain why $lim_(x -> 5) display((|x - 5|)/(x - 5))$ does not exist.
]
