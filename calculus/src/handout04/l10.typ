#import "tpl.typ": *

#lesson(10, [L'Hôpital's Rule], [Goal: evaluate limits of the forms $display(0/0)$ and $display(oo/oo)$ by comparing derivatives.])

== Limits that algebra cannot open

In Handout 1 you met limits where direct substitution gives $display(0/0)$. For example,
$ lim_(x -> 2) (x^2 - 4)/(x - 2) = lim_(x -> 2) ((x - 2)(x + 2))/(x - 2) = lim_(x -> 2) (x + 2) = 4. $
The form $display(0/0)$ does not tell you the answer. It could be $4$, $0$, $-7$, or anything else. That is why it is called an *indeterminate form*. The form $display(oo/oo)$ is indeterminate too.

Factoring and conjugates work for some of these limits, but not for
$ lim_(x -> 0) (e^x - 1)/x quad "or" quad lim_(x -> 0) (sin(3x))/(sin x). $
There is nothing to factor. We need a new tool, and it comes from Lesson 9.

*Why the tool works.* Suppose $f(a) = 0$ and $g(a) = 0$. Near $a$, each graph looks like its tangent line (local linearity):
$ f(x) approx f'(a)(x - a) quad "and" quad g(x) approx g'(a)(x - a). $
So for $x$ near $a$,
$ f(x)/g(x) approx (f'(a)(x - a))/(g'(a)(x - a)) = (f'(a))/(g'(a)). $
The ratio of the functions is close to the ratio of their slopes.

#fig("k10_ratio", width: 50%, caption: [Both graphs pass through $(a, 0)$. Near $a$, the ratio $display(f(x)/g(x))$ is close to the ratio of the tangent slopes.])

#defbox(title: [L'Hôpital's Rule])[
  Suppose $f$ and $g$ are differentiable near $a$, and $g'(x) != 0$ near $a$ (except maybe at $a$). If
  $ lim_(x -> a) f(x) = 0 "and" lim_(x -> a) g(x) = 0, quad "or" quad lim_(x -> a) f(x) = plus.minus oo "and" lim_(x -> a) g(x) = plus.minus oo, $
  then
  $ lim_(x -> a) f(x)/g(x) = lim_(x -> a) (f'(x))/(g'(x)), $
  as long as the limit on the right exists (or is $oo$ or $-oo$). The rule also works for one-sided limits and for $x -> oo$ or $x -> -oo$.
]

Take the derivative of the top and the derivative of the bottom *separately*. This is *not* the Quotient Rule.

#example("10.1", [Using the rule])[
  Find (a) $display(lim_(x -> 0) (e^x - 1)/x)$ #h(1em) (b) $display(lim_(x -> 2) (x^3 - 8)/(x - 2))$.

  #sol[ (a) At $x = 0$ the top is $e^0 - 1 = 0$ and the bottom is $0$. The form is $display(0/0)$, so the rule applies:
  $ lim_(x -> 0) (e^x - 1)/x = lim_(x -> 0) (e^x)/1 = 1. $
  (b) At $x = 2$ the top is $8 - 8 = 0$ and the bottom is $0$. The form is $display(0/0)$:
  $ lim_(x -> 2) (x^3 - 8)/(x - 2) = lim_(x -> 2) (3x^2)/1 = 12. $
  Check by factoring: $x^3 - 8 = (x - 2)(x^2 + 2x + 4)$, and $4 + 4 + 4 = 12$. Same answer.]
]

== Check the form first

The rule only works for $display(0/0)$ and $display(oo/oo)$. If you use it on any other limit, you can get a wrong answer.

#example("10.2", [When the rule does not apply])[
  Find $display(lim_(x -> 1) (x^2 + 1)/(x + 1))$.

  #sol[ Substitute first: the top is $2$ and the bottom is $2$. The form is $display(2/2)$, which is *not* indeterminate. The limit is simply $display(2/2) = 1$.
  \
  If we used the rule anyway, we would get $display(lim_(x -> 1) (2x)/1 = 2)$, which is wrong.]
]

#check("10.1")[
  + Find $display(lim_(x -> 1) (ln x)/(x - 1))$.
  + Find $display(lim_(x -> 0) (sin(4x))/x)$.
  + Find $display(lim_(x -> 0) (e^(2x) - 1)/(sin x))$.
  + Find $display(lim_(x -> 2) (x^2 + 1)/(x - 1))$. Check the form first.
  + A student writes $display(lim_(x -> 0) (sin x)/(x + 1) = lim_(x -> 0) (cos x)/1 = 1)$. What went wrong? Find the correct limit.
]

== Using the rule more than once

Sometimes $display((f')/(g'))$ is still $display(0/0)$. Then use the rule again. Check the form before *each* use.

#example("10.3", [Two steps])[
  Find (a) $display(lim_(x -> 0) (1 - cos x)/x^2)$ #h(1em) (b) $display(lim_(x -> 0) (e^x - 1 - x)/x^2)$.

  #sol[ (a) The form is $display(0/0)$. After one use of the rule we get $display((sin x)/(2x))$, which is still $display(0/0)$. So use the rule again:
  $ lim_(x -> 0) (1 - cos x)/x^2 = lim_(x -> 0) (sin x)/(2x) = lim_(x -> 0) (cos x)/2 = 1/2. $
  (b) The form is $display(0/0)$. After one use of the rule we get $display((e^x - 1)/(2x))$, which is still $display(0/0)$. So use the rule again:
  $ lim_(x -> 0) (e^x - 1 - x)/x^2 = lim_(x -> 0) (e^x - 1)/(2x) = lim_(x -> 0) (e^x)/2 = 1/2. $]
]

#check("10.2")[
  + Find $display(lim_(x -> 0) (x - sin x)/x^3)$.
  + Find $display(lim_(x -> 0) (e^(3x) - 1 - 3x)/x^2)$.
  + Find $display(lim_(x -> 1) (x^3 - 3x + 2)/(x^2 - 2x + 1))$. Then check your answer by factoring.
]

== Limits at infinity and growth rates

The rule also handles $display(oo/oo)$ as $x -> oo$. This lets us compare how fast functions grow.

#example("10.4", [Who grows faster?])[
  Find (a) $display(lim_(x -> oo) x^2/e^x)$ #h(1em) (b) $display(lim_(x -> oo) (ln x)/x)$.

  #sol[ (a) Both $x^2$ and $e^x$ go to $oo$, so the form is $display(oo/oo)$. After one use, $display((2x)/e^x)$ is still $display(oo/oo)$, so apply the rule again:
  $ lim_(x -> oo) x^2/e^x = lim_(x -> oo) (2x)/e^x = lim_(x -> oo) 2/e^x = 0. $
  (b) The form is $display(oo/oo)$. The derivative of the top is $display(1/x)$ and the derivative of the bottom is $1$, so
  $ lim_(x -> oo) (ln x)/x = lim_(x -> oo) 1/x = 0. $]
]

The same steps work for any power. For any $n > 0$, the limits $display(x^n/e^x)$ and $display((ln x)/x^n)$ both go to $0$ as $x -> oo$.

#keybox(title: [Growth ranking as $x -> oo$])[
  $ ln x quad << quad x^n " " (n > 0) quad << quad e^x $
  Here $A << B$ means $B$ grows much faster: $display(A/B -> 0)$. In a fraction, the faster function wins. For example, $display(x^(100)/e^x -> 0)$, but $display(e^x/x^(100) -> oo)$.
]

#check("10.3")[
  #grid(columns: (1.25fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
  + Find $display(lim_(x -> oo) (3x^2 + 1)/(5x^2 - x))$ with the rule. Compare with the method from Handout 1.
  + Find $display(lim_(x -> oo) x^3/e^x)$.
  ],
  [
  #set enum(start: 3)
  + Find $display(lim_(x -> oo) (ln x)/sqrt(x))$.
  + Find $display(lim_(x -> oo) e^x/x^5)$.
  ])
]

== Limits from given values and tables

On the AP exam, you may get only values of $f$, $g$, and their derivatives. You must also *show* that the rule applies: name the form $display(0/0)$ (or $display(oo/oo)$) and say why.

#example("10.5", [AP style, with a table], breakable: true)[
  #grid(columns: (1fr, auto), column-gutter: 14pt, align: horizon,
  [The functions $f$ and $g$ have continuous derivatives. Some values are given in the table.

  Find $display(lim_(x -> 2) f(x)/g(x))$. Show that L'Hôpital's Rule applies.],
  [#vtable(([$x$], [$1$], [$2$], [$3$]), ([$f(x)$], [$-2$], [$0$], [$4$]), ([$f'(x)$], [$1$], [$3$], [$5$]), ([$g(x)$], [$5$], [$0$], [$-7$]), ([$g'(x)$], [$-4$], [$-6$], [$-8$]))])

  #sol[ $f$ and $g$ are differentiable, so they are continuous. So $display(lim_(x -> 2) f(x) = f(2) = 0)$ and $display(lim_(x -> 2) g(x) = g(2) = 0)$. The form is $display(0/0)$.
  \
  $f'$ and $g'$ are continuous and $g'(2) = -6 != 0$, so $display(lim_(x -> 2) (f'(x))/(g'(x)) = 3/(-6) = -1/2)$. By L'Hôpital's Rule,
  $ lim_(x -> 2) f(x)/g(x) = -1/2. $]
]

#check("10.4")[
  + $f$ and $g$ have continuous derivatives, $f(3) = g(3) = 0$, $f'(3) = 4$, and $g'(3) = 10$. Find $display(lim_(x -> 3) f(x)/g(x))$, and say why the rule applies.
  + $f$ has a continuous derivative, $f(0) = 5$, and $f'(0) = 2$. Find $display(lim_(x -> 0) (f(x) - 5)/(sin x))$.
  + Use the table in Example 10.5 to find $display(lim_(x -> 2) (f(x) + g(x))/(x - 2))$.
]

#tipbox(title: "Extension (not on the AP Calculus AB exam)")[
  Other forms, such as $0 dot oo$ and $1^oo$, are also indeterminate, but AP Calculus AB only uses the rule for $display(0/0)$ and $display(oo/oo)$. The trick for $0 dot oo$ is to rewrite the product as a fraction. For example, as $x -> 0^+$, $x -> 0$ and $ln x -> -oo$. Write $x ln x = display((ln x)/(display(1/x)))$, which has the form $display((-oo)/oo)$. The derivatives of the top and bottom are $display(1/x)$ and $display(-1/x^2)$, and their ratio simplifies to $-x$. So
  $ lim_(x -> 0^+) x ln x = lim_(x -> 0^+) (-x) = 0. $
]

#block(breakable: false)[#warnbox[
  - *Using the Quotient Rule.* Differentiate the top and the bottom separately.
  - *Skipping the form check.* Substitute first. If the form is not $display(0/0)$ or $display(oo/oo)$, the rule can fail (Example 10.2).
  - *Using the rule one time too many.* In Example 10.3(a), stop at $display((cos x)/2)$. It is not $display(0/0)$ at $0$.
  - *Thinking $display(oo/oo)$ is $1$, or $display(0/0)$ is $0$.* These forms can be anything.
  - *No reason on the AP exam.* Write the form and name the rule.
]]

#practice(10)[
  #block(breakable: false)[Find each limit in Problems 1 to 10. Check the form first.
  #grid(columns: (1fr, 1fr), column-gutter: 16pt, row-gutter: 2pt,
  [
  + $display(lim_(x -> 0) (sin(7x))/(3x))$
  + $display(lim_(x -> 4) (x^2 - 16)/(x - 4))$
  + $display(lim_(x -> 0) (1 - e^(-x))/x)$
  + $display(lim_(x -> 1) (x^5 - 1)/(x^3 - 1))$
  + $display(lim_(x -> 0) (tan x)/x)$
  ],
  [
  #set enum(start: 6)
  + $display(lim_(x -> 0) (1 - cos(2x))/x^2)$
  + $display(lim_(x -> oo) (ln x)/x^2)$
  + $display(lim_(x -> oo) x^2/e^(2x))$
  + $display(lim_(x -> 0) (sqrt(1 + x) - 1)/x)$
  + $display(lim_(x -> 0) (arctan x)/x)$
  ])]
  #set enum(start: 11)
  + Find $display(lim_(x -> 0) (cos x)/(x + 1))$. Does L'Hôpital's Rule apply?
  + Find $display(lim_(x -> display(pi/2)) (cos x)/(x - display(pi/2)))$.
  + Find $display(lim_(x -> 0) (e^x + e^(-x) - 2)/x^2)$.
  + *AP style.* $f$ and $g$ have continuous derivatives, with $f(1) = 0$, $g(1) = 0$, $f'(1) = -2$, and $g'(1) = 8$. \
    (a) Find $display(lim_(x -> 1) f(x)/g(x))$. Show that L'Hôpital's Rule applies. \
    (b) Find $display(lim_(x -> 1) f(x)/(x^3 - 1))$.
  + *AP style.* $k$ has a continuous derivative, with $k(0) = 2$ and $k'(0) = -4$. Find $display(lim_(x -> 0) (k(x) - 2 cos x)/(e^x - 1))$. Show that L'Hôpital's Rule applies.
]
