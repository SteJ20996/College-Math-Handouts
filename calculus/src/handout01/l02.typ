#import "tpl.typ": *

#lesson(2, [The Idea of a Limit and Limit Notation], [Goal: understand what a limit means, read limit notation out loud, and see why a limit does not care about the value at the point itself.])

== A function with a hole

Consider
$ f(x) = (x^2 - 1)/(x - 1). $
We cannot plug in $x = 1$: that gives $0/0$. So $1$ is not in the domain. But for every other $x$ we can factor and cancel:
$ f(x) = ((x - 1)(x + 1))/(x - 1) = x + 1 quad "for" x != 1. $
So the graph of $f$ is the line $y = x + 1$ with one point missing, a *hole* at $(1, 2)$. Look at what happens near $x = 1$:

#vtable(
  ([$x$], [$0.9$], [$0.99$], [$0.999$], [$1$], [$1.001$], [$1.01$], [$1.1$]),
  ([$f(x)$], [$1.9$], [$1.99$], [$1.999$], [undefined], [$2.001$], [$2.01$], [$2.1$]),
)

The values of $f(x)$ get as close to $2$ as we like when $x$ is close enough to $1$, even though $f(1)$ does not exist. We write
$ lim_(x -> 1) (x^2 - 1)/(x - 1) = 2. $

#defbox(title: "Definition (informal) of a limit")[
  We write
  $ lim_(x -> c) f(x) = L $
  and say "*the limit of $f(x)$ as $x$ approaches $c$ is $L$*" if we can make $f(x)$ as close to $L$ as we want by taking $x$ close enough to $c$, *from both sides*, but *not equal to* $c$.
]

Three facts follow from this definition:
+ *$x$ never equals $c$.* The limit only looks at inputs *near* $c$.
+ *The value $f(c)$ does not matter.* $f(c)$ can equal $L$, be a different number, or not exist at all. The limit is the same in all three cases (see the figure).
+ *A limit is one number.* If the values do not settle on a single real number, the limit *does not exist* (DNE). Lesson 3 shows how this happens.

#fig("f02_three_cases", width: 96%, caption: [In all three graphs, $lim_(x -> c) f(x) = L$. Only the value $f(c)$ is different.])

#example("2.1", [Reading notation])[
  Write the statement $lim_(x -> 4) g(x) = -3$ in words, and describe what it says about the graph of $g$.

  #sol[ "The limit of $g(x)$ as $x$ approaches $4$ is $-3$." On the graph, as you trace the curve toward $x = 4$ from the left and from the right, the height of the curve gets closer and closer to $y = -3$. It says nothing about the point at $x = 4$ itself.]
]

#check("2.1")[
  + Write in symbols: "the limit of $g(x)$ as $x$ approaches $-1$ is $8$."
  + Write in words: $lim_(t -> 0) p(t) = 5$.
  + Let $f(x) = display((x^2 - 4)/(x - 2))$. Complete the table, estimate $lim_(x -> 2) f(x)$, and say whether $f(2)$ is defined.
    #vtable(([$x$], [$1.9$], [$1.99$], [$2.01$], [$2.1$]), ([$f(x)$], [], [], [], []))
]

#example("2.2", [Limit of a function that is undefined at a point])[
  Find $lim_(x -> -3) (x^2 + 3x)/(x + 3)$.

  #sol[ Direct substitution gives $0/0$, so we simplify first. For $x != -3$,
  $ (x^2 + 3x)/(x + 3) = (x(x + 3))/(x + 3) = x. $
  As $x$ approaches $-3$, $x$ approaches $-3$. So $lim_(x -> -3) (x^2 + 3x)/(x + 3) = -3$.]
]

#example("2.3", [The limit ignores one changed point])[
  Let $h(x) = 5$ for every $x != 2$, and let $h(2) = -1$. Find $lim_(x -> 2) h(x)$ and $h(2)$.

  #sol[ For every $x$ near $2$ (but not equal to $2$), $h(x) = 5$. So $lim_(x -> 2) h(x) = 5$. The value $h(2) = -1$ is a different number, and that is allowed.]
]

#check("2.2")[
  + Find $lim_(x -> 2) display((x^2 - 2x)/(x - 2))$.
  + Find $lim_(x -> -1) display((x^2 - 1)/(x + 1))$.
  + Let $f(x) = x^2$ for $x != 3$, and $f(3) = 0$. Find $lim_(x -> 3) f(x)$ and $f(3)$.
]

#warnbox[
  - Thinking the limit is always $f(c)$. It often is, but not always (see Example 2.3).
  - Writing "the limit is $0/0$." The expression $0/0$ is never an answer. It is a signal to do more work.
  - Dropping the "$lim$" in the middle of a calculation. Each line that still has $x -> c$ in it must keep the limit notation until you substitute.
]

#practice(2)[
  + Write $lim_(x -> 3) f(x) = 7$ in words.
  + Suppose $f(4) = 10$ and $lim_(x -> 4) f(x) = 6$. Is this possible? Describe what the graph looks like near $x = 4$.
  + Let $g(x) = display((x^2 - 9)/(x - 3))$. Simplify $g(x)$ for $x != 3$, then find $lim_(x -> 3) g(x)$.
  + Find $lim_(x -> 0) display((x^2 + x)/x)$.
  + Suppose $f(x) = 5$ for all $x != 2$ and $f(2) = -1$. Find $lim_(x -> 2) f(x)$.
  + True or false: If $f(c)$ is undefined, then $lim_(x -> c) f(x)$ does not exist. Explain.
  + True or false: If $lim_(x -> c) f(x) = L$, then $f(c) = L$. Explain.
]
