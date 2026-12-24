#import "tpl.typ": *

#lesson(2, [Limits of Sequences], [Goal: decide whether a sequence converges or diverges and find its limit, using the matching function $f(x)$, L'Hôpital's rule, geometric sequences, the order of growth, and the squeeze theorem.], newpage: false)

== Converging and diverging

In Lesson 1 the dots of $a_n = n/(n + 1)$ crept up toward the line $y = 1$. We now give this a name.

#defbox(title: "Limit of a sequence")[
  #set par(justify: false)
  A sequence ${a_n}$ *converges* to the number $L$ if the terms $a_n$ get as close to $L$ as we like, and stay that close, for all large enough $n$. We write
  $ lim_(n -> oo) a_n = L $
  and call $L$ the *limit* of the sequence. A sequence that does not converge *diverges*.
]

A sequence can diverge in three ways:
- the terms grow without bound, and we write $lim_(n -> oo) a_n = oo$ (for example $a_n = n^2$);
- the terms go down without bound, and we write $lim_(n -> oo) a_n = -oo$;
- the terms keep jumping around and never settle near one number (for example $(-1)^n$). We say the limit *does not exist*.

Writing $lim_(n -> oo) a_n = oo$ tells *how* the sequence diverges. It does not mean the sequence converges: $oo$ is not a number.

#example("2.1", [Reading the terms])[
  Decide whether each sequence converges or diverges. Give the limit if it converges.

  (a) $a_n = n/(n + 1)$ (from Lesson 1) #h(1.5em) (b) $a_n = 3 - n^2$ #h(1.5em) (c) $a_n = (-1)^n$ #h(1.5em) (d) $a_n = 7$

  #sol[ (a) Write $display(n/(n + 1) = 1 - 1/(n + 1))$. As $n$ grows, $display(1/(n + 1))$ gets as small as we like, so $a_n$ gets as close to $1$ as we like. The sequence converges to $1$.

  (b) The terms $2, -1, -6, -13, dots$ go down without bound. The sequence diverges to $-oo$.

  (c) The terms are $-1, 1, -1, 1, dots$. They never settle near one number, so the sequence diverges.

  (d) Every term is $7$, so the sequence converges to $7$.]
]

== Using the function $f(x)$

Recall from Lesson 1 that the dots of $a_n = f(n)$ sit on the graph of $y = f(x)$. If the whole curve levels off at height $L$ as $x -> oo$, then the dots on it must level off at $L$ too.

#keybox(title: "From functions to sequences")[
  #set par(justify: false)
  If $lim_(x -> oo) f(x) = L$ and $a_n = f(n)$ for every whole number $n$, then $lim_(n -> oo) a_n = L$. The same holds when the limit of $f$ is $oo$ or $-oo$.
]

So all the limit rules of Handout 1 work for sequences. In particular, the *degree rule* for rational expressions (see the Toolkit) gives many limits at a glance: compare the highest powers of $n$ on top and bottom.

The rule goes one way only. The function $f(x) = sin(pi x)$ has no limit as $x -> oo$, but the sequence $a_n = sin(n pi)$ is $0, 0, 0, dots$, which converges to $0$. If $f(x)$ has no limit, look at the sequence itself.

*Limit laws.* If $a_n -> A$ and $b_n -> B$, then $a_n + b_n -> A + B$, $c a_n -> c A$, $a_n b_n -> A B$, and $a_n/b_n -> A/B$ when $B != 0$. Also, a continuous function can be moved through the limit: for example, $e^(a_n) -> e^A$ and $ln(a_n) -> ln A$ when $A > 0$.

#example("2.2", [The degree rule and the limit laws])[
  Find each limit, or show that the sequence diverges.

  (a) $a_n = (3n^2 - n)/(5n^2 + 2)$ #h(1.5em) (b) $a_n = (n + 4)/(n^2 + 3)$ #h(1.5em) (c) $a_n = (n^3 - 2)/(n^2 + 1)$
  \ (d) $a_n = sqrt(4n^2 + n)/(5n + 1)$ #h(1.5em) (e) $a_n = e^(1/n) + ln((2n + 1)/n)$

  #sol[ (a) Top and bottom both have degree $2$, so the limit is the ratio of the leading coefficients: $display(3/5)$. The sequence converges to $display(3/5)$.

  (b) The top has the lower degree, so the limit is $0$. The sequence converges to $0$.

  (c) The top has the higher degree, and both leading coefficients are positive, so $a_n -> oo$. The sequence diverges.

  (d) For large $n$, $sqrt(4n^2 + n) approx sqrt(4n^2) = 2n$. Keep only the dominant terms: $display((2n)/(5n) = 2/5)$. The sequence converges to $display(2/5)$.

  (e) $display(1/n -> 0)$, so $e^(1/n) -> e^0 = 1$. Also $display((2n + 1)/n = 2 + 1/n -> 2)$, so the logarithm tends to $ln 2$. By the sum law, the limit is $1 + ln 2$.]
]

#check("2.1", breakable: false)[
  Find the limit, or explain why the sequence diverges.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $a_n = (2n + 5)/(7n - 1)$
    + $a_n = (4 - n^3)/(2n^3 + n)$
  ],
  [
    #set enum(start: 3)
    + $a_n = sqrt(n^2 + 3n)/(2n)$
    + $a_n = ln((3n + 1)/(n + 2))$
  ])
]

== L'Hôpital's rule: switch to $x$ first

Some limits have the form $display(oo/oo)$ or $display(0/0)$ but are not rational expressions, for example $display((ln n)/n)$. L'Hôpital's rule (Handout 4, Lesson 10; see the Toolkit) can help, with one extra step. The rule uses derivatives, and we *cannot differentiate with respect to $n$*, because $n$ only takes whole number values and jumps by $1$. So first replace $n$ by $x$, find $lim_(x -> oo) f(x)$, and then use the keybox above to go back to the sequence.

#example("2.3", [L'Hôpital's rule for sequences])[
  Find the limit. #h(1em) (a) $a_n = (ln n)/n$ #h(1.5em) (b) $a_n = n^2/e^n$ #h(1.5em) (c) $a_n = n sin(1/n)$

  #sol[ (a) Let $f(x) = display((ln x)/x)$. This has the form $display(oo/oo)$, so
  $ lim_(x -> oo) (ln x)/x = lim_(x -> oo) (1 \/ x)/1 = 0. $
  Since $a_n = f(n)$, $display(lim_(n -> oo) (ln n)/n = 0)$.

  (b) Let $f(x) = display(x^2/e^x)$, form $display(oo/oo)$. Use the rule twice:
  $ lim_(x -> oo) x^2/e^x = lim_(x -> oo) (2x)/e^x = lim_(x -> oo) 2/e^x = 0. $
  So $a_n -> 0$.

  (c) This is $oo dot 0$, not a fraction. Rewrite it as a fraction: $display(x sin(1/x) = (sin(1 \/ x))/(1 \/ x))$, which has the form $display(0/0)$. By the chain rule the derivative of $sin(1/x)$ is $cos(1/x) dot (-1/x^2)$, so
  $ lim_(x -> oo) (sin(1 \/ x))/(1 \/ x) = lim_(x -> oo) (cos(1 \/ x) dot (-1 \/ x^2))/(-1 \/ x^2) = lim_(x -> oo) cos(1/x) = cos 0 = 1. $
  So $a_n -> 1$.]
]

#check("2.2", breakable: false)[
  Find the limit, or explain why the sequence diverges. Switch to $x$ first.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $a_n = (ln n)/sqrt(n)$
    + $a_n = ((ln n)^2)/n$
  ],
  [
    #set enum(start: 3)
    + $a_n = n (e^(1/n) - 1)$
    + $a_n = e^n/n^3$
  ])
]

== Geometric sequences

A *geometric sequence* multiplies by the same number $r$ at each step, as in Lesson 1. Its main part is $r^n$, so we need to know what $r^n$ does for large $n$.

#align(center, table(
  columns: (auto, auto, auto),
  align: (center + horizon, left + horizon, left + horizon),
  inset: (x: 9pt, y: 6pt),
  stroke: 0.5pt + rgb("#9aa7b4"),
  fill: (x, y) => if y == 0 { accent-light } else { none },
  [*Value of $r$*], [*What $r^n$ does*], [*Example*],
  [$-1 < r < 1$], [converges to $0$], [$(1/2)^n$: $1/2, 1/4, 1/8, dots$],
  [$r = 1$], [converges to $1$], [$1^n$: $1, 1, 1, dots$],
  [$r > 1$], [diverges to $oo$], [$2^n$: $2, 4, 8, 16, dots$],
  [$r = -1$], [diverges (bounces)], [$(-1)^n$: $-1, 1, -1, 1, dots$],
  [$r < -1$], [diverges (bounces and grows)], [$(-2)^n$: $-2, 4, -8, 16, dots$],
))

*Why.* Each step multiplies the size of the term by $abs(r)$. If $abs(r) < 1$, the size shrinks by the same fraction again and again, so it goes to $0$. If $abs(r) > 1$, the size grows without bound. A negative $r$ also flips the sign at every step. In short: *$r^n$ converges exactly when $-1 < r <= 1$.*

#example("2.4", [Powers with the same exponent])[
  Find the limit, or explain why the sequence diverges.

  (a) $(2/3)^n$ #h(1.5em) (b) $(-0.9)^n$ #h(1.5em) (c) $5^n/4^n$ #h(1.5em) (d) $((-3)^n)/2^(2n)$ #h(1.5em) (e) $(2^n + 3^n)/3^n$

  #sol[ (a) $r = display(2/3)$ is between $-1$ and $1$, so the limit is $0$.

  (b) $r = -0.9$ is between $-1$ and $1$. The terms switch sign but shrink in size, so the limit is $0$.

  (c) $display(5^n/4^n = (5/4)^n)$ with $r = display(5/4) > 1$. The sequence diverges to $oo$.

  (d) $2^(2n) = (2^2)^n = 4^n$, so $display(((-3)^n)/4^n = (-3/4)^n)$. Here $-1 < r < 1$, so the limit is $0$.

  (e) Split the fraction: $display((2^n + 3^n)/3^n = (2/3)^n + 1 -> 0 + 1 = 1)$.]
]

== Which part grows fastest?

When $n$ is large, the standard expressions grow at very different speeds. Each one in this list is eventually *much* smaller than the one after it, so that the quotient of an earlier one over a later one goes to $0$.

#keybox(title: [Order of growth for large $n$])[
  #set par(justify: false)
  $ ln n, quad quad n^p #h(0.4em) (p > 0), quad quad b^n #h(0.4em) (b > 1), quad quad n!, quad quad n^n $
  Each is eventually much smaller than the next. For example, $display((ln n)/n^(1/2) -> 0)$, $display(n^5/2^n -> 0)$, $display(10^n/(n!) -> 0)$, and $display((n!)/n^n -> 0)$.
]

The first two steps are the Toolkit's growth facts for $f(x)$. Here is why factorials beat powers like $b^n$. Going from $n$ to $n + 1$ multiplies $b^n$ by $b$, a fixed number, but multiplies $n!$ by $n + 1$, which keeps growing. Once $n + 1$ is larger than $b$, the factorial gains on the power at every step. And $n^n$ beats $n!$ because $n^n$ multiplies $n$ by itself $n$ times, while $n!$ multiplies $n$ by smaller and smaller numbers.

#example("2.5", [Limits at a glance])[
  Find the limit. #h(1em) (a) $n^5/2^n$ #h(1.5em) (b) $3^n/(n!)$ #h(1.5em) (c) $100^n/(n!)$ #h(1.5em) (d) $(2^n + n^10)/(2^n + n)$

  #sol[ (a) A power of $n$ over an exponential with base $2 > 1$: the exponential wins, so the limit is $0$. (L'Hôpital's rule five times would also show this.)

  (b) An exponential over a factorial: the factorial wins, so the limit is $0$.

  (c) The first terms are huge: $a_1 = 100$, $a_2 = 5000$, and the terms keep growing up to $a_99 = a_100$. But a factorial still beats an exponential *eventually*: after $n = 100$ each step multiplies the term by $display(100/(n + 1)) < 1$, and these factors get smaller and smaller. The limit is $0$.

  (d) In both top and bottom, $2^n$ is the dominant term, since an exponential beats any power of $n$. Divide top and bottom by $2^n$:
  $ (2^n + n^10)/(2^n + n) = (1 + n^10 \/ 2^n)/(1 + n \/ 2^n) -> (1 + 0)/(1 + 0) = 1. $]
]

#check("2.3", breakable: false)[
  Find the limit, or explain why the sequence diverges.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $a_n = 3^(n + 1)/7^n$
    + $a_n = (-5/4)^n$
  ],
  [
    #set enum(start: 3)
    + $a_n = (4^n - 1)/(4^n + 2^n)$
    + $a_n = n^20/(n!)$
  ])
]

== The squeeze theorem and absolute values

Some sequences hold $sin n$ or $cos n$, which keep moving between $-1$ and $1$ and have no limit. For these, trap the sequence between two simpler ones.

#keybox(title: "Squeeze theorem for sequences")[
  #set par(justify: false)
  If $b_n <= a_n <= c_n$ for all $n$ from some point on, and $lim_(n -> oo) b_n = lim_(n -> oo) c_n = L$, then $lim_(n -> oo) a_n = L$.

  *Absolute value fact.* If $lim_(n -> oo) abs(a_n) = 0$, then $lim_(n -> oo) a_n = 0$. (Reason: $-abs(a_n) <= a_n <= abs(a_n)$, and both sides go to $0$.)
]

#example("2.6", [Trapping a sequence])[
  #grid(columns: (1fr, 40%), column-gutter: 14pt, align: horizon, [
  #set par(justify: false)
  Find the limit. \ (a) $a_n = ((-1)^n)/n$ #h(1em) (b) $a_n = (sin n)/n$ #h(1em) (c) $a_n = (cos^2 n)/2^n$

  #sol[ (a) $abs(a_n) = display(1/n -> 0)$, so by the absolute value fact $a_n -> 0$. The figure shows the dots trapped between $display(-1/n)$ and $display(1/n)$.

  (b) Since $-1 <= sin n <= 1$, dividing by $n > 0$ gives
  $ -1/n <= (sin n)/n <= 1/n. $
  Both outside sequences go to $0$, so by the squeeze theorem $display((sin n)/n -> 0)$.]
  ], fig("q02_squeeze", width: 100%, caption: [#set par(justify: false)
The dots of $display(((-1)^n)/n)$ lie between $y = display(-1/x)$ and $y = display(1/x)$.]))
  (c) Since $0 <= cos^2 n <= 1$, we get $display(0 <= (cos^2 n)/2^n <= 1/2^n)$. Both outside sequences go to $0$ (the right one is geometric with $r = display(1/2)$), so the limit is $0$.
]

#grid(columns: (1fr, 36%), column-gutter: 14pt, align: horizon, [
#set par(justify: false)
*The absolute value fact works only for the limit $0$.* The sequence $a_n = (-1)^n$ has $abs(a_n) = 1 -> 1$, but $a_n$ itself diverges.

*A sequence that bounces between two values.* Let $a_n = display((-1)^n n/(n + 1))$. The size $display(n/(n + 1))$ goes to $1$, so for even $n$ the terms are close to $1$, and for odd $n$ they are close to $-1$. The terms do not settle near *one* number, so the sequence diverges, even though $abs(a_n) -> 1$.
], fig("q02_bounce", width: 100%, caption: [#set par(justify: false)
Even terms are near $1$ and odd terms near $-1$. The sequence diverges.]))

== A special limit: the number $e$

The sequence $a_n = (1 + 1/n)^n$ is a contest: the base $1 + display(1/n)$ goes down to $1$, but the exponent $n$ goes up. Neither side wins. The terms climb and level off at the number $e approx 2.71828$:

#vtable(
  ([$n$], [$1$], [$10$], [$100$], [$1000$], [$10 space 000$]),
  ([$(1 + display(1/n))^n$], [$2$], [$2.594$], [$2.705$], [$2.717$], [$2.718$]),
)

#keybox(title: [The limit that gives $e$])[
  $ lim_(n -> oo) (1 + 1/n)^n = e. $
]

#tipbox(title: [Going further: why the limit is $e$])[
  #set par(justify: false)
  Let $y = (1 + display(1/x))^x$ and take the natural logarithm: $ln y = x ln(1 + display(1/x)) = display((ln(1 + 1 \/ x))/(1 \/ x))$, which has the form $display(0/0)$. By L'Hôpital's rule,
  $ lim_(x -> oo) (ln(1 + 1 \/ x))/(1 \/ x) = lim_(x -> oo) ((1 + 1 \/ x)^(-1) dot (-1 \/ x^2))/(-1 \/ x^2) = lim_(x -> oo) 1/(1 + 1 \/ x) = 1. $
  So $ln y -> 1$, and $y = e^(ln y) -> e^1 = e$.
]

#check("2.4")[
  + Find $lim_(n -> oo) display(((-1)^n)/(n^2 + 1))$.
  + Use the squeeze theorem to find $lim_(n -> oo) display((3 - cos n)/n^2)$.
  + Use the squeeze theorem to find $lim_(n -> oo) display((n + sin n)/(2n))$.
  + Does $a_n = display((-1)^n (2n)/(n + 5))$ converge? Explain.
  + Use $(1 + display(1/n))^n -> e$ and a limit law to find $lim_(n -> oo) (1 + display(1/n))^(3n)$.
]

#warnbox[
  - *Differentiating with respect to $n$.* L'Hôpital's rule needs a function of a real variable. Write $f(x)$, find its limit, then go back to $a_n = f(n)$.
  - *Saying a sequence "converges to $oo$".* A limit of $oo$ means the sequence *diverges*. Only a finite limit means convergence.
  - *Using the absolute value fact for a limit other than $0$.* If $abs(a_n) -> 1$, the sequence $a_n$ may still bounce between values near $1$ and $-1$ and diverge.
  - *Forgetting the sign of $r$.* $(-0.9)^n$ converges to $0$, but $(-1.1)^n$ diverges. Look at $abs(r)$ first, and treat $r = 1$ and $r = -1$ on their own.
  - *Judging by the first few terms.* $display(100^n/(n!))$ grows for the first hundred terms but still converges to $0$. Use the order of growth, not a short table.
]

#practice(2)[
  Find the limit, or explain why the sequence diverges.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    + $a_n = (5n - 2)/(2n + 7)$
    + $a_n = (2n^3 + n)/(n^2 + 6)$
    + $a_n = (-0.8)^n$
  ],
  [
    #set enum(start: 4)
    + $a_n = (3^n + 5)/4^n$
    + $a_n = sqrt(16n^2 + n)/(n + 9)$
    + $a_n = (ln n)/(ln(2n))$ #h(0.5em) (Hint: $ln(2n) = ln 2 + ln n$.)
  ])
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
    #set enum(start: 7)
    + $a_n = n^10/1.1^n$
    + $a_n = (n!)/(n^4 dot 3^n)$
    + $a_n = (sin^2 n)/sqrt(n)$
  ],
  [
    #set enum(start: 10)
    + $a_n = (cos(n pi)(3n + 1))/n$
    + $a_n = n ln(1 + 3/n)$
    + $a_n = (n/(n + 1))^n$ #h(0.5em) (Hint: flip the fraction.)
  ])
  #set enum(start: 13)
  + #block(breakable: false)[*AP style.* Which sequence converges?
    #choices([$(-1)^n$], [$display(n^2/(n + 1))$], [$(1.01)^n$], [$display(7^n/(n!))$])]
  + #block(breakable: false)[*AP style.* What is $lim_(n -> oo) display((3n^2 + 2^n)/(5 dot 2^n + n^3))$?
    #choices2([$0$], [$display(1/5)$], [$display(3/5)$], [The limit does not exist.])]
]
