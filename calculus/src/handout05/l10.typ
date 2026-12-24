#import "tpl.typ": *

#lesson(10, [Introduction to Optimization], [Goal: turn a word problem into a function of one variable, and use derivatives to find its largest or smallest value.], newpage: false)

== What optimization means

To *optimize* a quantity means to make it as large as possible or as small as possible: the most area, the least cost, the biggest profit. In Lessons 5 and 7 you learned how to find the absolute maximum and minimum of a function. Optimization uses the same tools. The new part is building the function from the words.

#keybox(title: "The optimization plan")[
  + *Name the quantity* to make largest or smallest, such as area $A$ or cost $C$.
  + *Name the variables.* Draw a picture when there is a shape, and label the lengths.
  + *Write the quantity with the variables.* This is often a formula for area, volume, or money.
  + *Use the constraint* to remove all but one variable. A *constraint* is a fact that ties the variables together, such as "the perimeter is $40$~m".
  + *Find the domain:* the values of the variable that make sense (a length cannot be negative).
  + *Find the critical points* in the domain.
  + *Justify and answer.* Show that the value is the absolute maximum or minimum. Then answer the exact question, with units.
]

For step 7 you have two tools.
- *Closed interval* $[a, b]$: use the Candidates Test (Lesson 5). Compare the values at the critical points and at the endpoints.
- *Only one critical point in the domain:* if the First or Second Derivative Test gives a relative maximum there, it is the absolute maximum (Lesson 7). The same is true for a minimum.

== Number problems

The first problems are about numbers. They have no picture, so the steps of the plan are easy to see.

#example("10.1", [Largest product])[
  Two nonnegative numbers (zero or positive) have a sum of $20$. Find them if their product is largest.

  #sol[ *Quantity:* the product $P = x y$. *Constraint:* $x + y = 20$, so $y = 20 - x$. Then
  $ P(x) = x(20 - x) = 20x - x^2, quad 0 <= x <= 20 quad ("a closed interval"). $
  *Critical points:* $P'(x) = 20 - 2x = 0$ at $x = 10$.
  \
  *Candidates Test:* $P(0) = 0$, #h(0.3em) $P(10) = 100$, #h(0.3em) $P(20) = 0$.
  \
  The numbers are $10$ and $10$, and the largest product is $100$.]
]

#example("10.2", [A number plus four times its reciprocal])[
  Find the positive number $x$ for which $S(x) = x + display(4/x)$ is as small as possible. What is the smallest value?

  #sol[ *Domain:* $x > 0$. This interval is open, so there are no endpoints to check.
  $ S'(x) = 1 - 4/x^2 = 0 quad => quad x^2 = 4 quad => quad x = 2 #h(0.4em) ("since" x > 0). $
  #vtable(([Interval], [$0 < x < 2$], [$x > 2$]), ([Sign of $S'(x)$], [$-$], [$+$]), ([$S$], [decreasing], [increasing]))
  $S$ has a relative minimum at $x = 2$ because $S'$ changes from negative to positive there. It is the only critical point in the domain, so it is the absolute minimum. (Or: $S''(x) = display(8/x^3) > 0$.)
  \
  The number is $x = 2$, and the smallest value is $S(2) = 2 + 2 = 4$.]
]

#check("10.1")[
  + Two nonnegative numbers have a sum of $30$. Find them if their product is as large as possible. What is that product?
  + Find the positive number $x$ for which $x + display(9/x)$ is as small as possible. Give the smallest value.
  + Two numbers differ by $10$. Find them if their product is as small as possible.
  + Two positive numbers have a product of $50$. Find them if the first number plus twice the second number is as small as possible.
  + Two nonnegative numbers have a sum of $12$. Find them if the square of the first times the second is as large as possible.
]

== Fences and fixed perimeters

#grid(columns: (1fr, 34%), column-gutter: 16pt, align: horizon, [
Fence problems come in two kinds. If the *amount of fence* is fixed, the perimeter is the constraint and you make the area largest. If the *area* is fixed, the area is the constraint and you make the fence shortest.

In the picture a farmer fences a rectangular field next to a straight river. No fence is needed along the river. Let $x$ be the length of each side that meets the river at a right angle, and $y$ the length of the side parallel to the river. The fence used is $2x + y$.
], fig("m10_river", width: 100%, caption: [Three sides are fenced; the river is the fourth side.]))

#example("10.3", [Fence along a river])[
  The farmer has $600$~m of fence. Find the dimensions of the field with the largest area, and that area.

  #sol[ *Quantity:* area $A = x y$. *Constraint:* $2x + y = 600$, so $y = 600 - 2x$. Then
  $ A(x) = x(600 - 2x) = 600x - 2x^2. $
  *Domain:* $x >= 0$ and $y >= 0$, so $0 <= x <= 300$.
  \
  *Critical points:* $A'(x) = 600 - 4x = 0$ at $x = 150$.
  \
  *Candidates Test:* $A(0) = 0$, #h(0.3em) $A(150) = 150(300) = 45000$, #h(0.3em) $A(300) = 0$.
  \
  The largest area is $45000$~m#super[2]. The two sides that meet the river are $150$~m each, and the side parallel to the river is $y = 600 - 300 = 300$~m.]
]

#example("10.4", [Least fence for a fixed area])[
  A rectangular garden of area $200$~ft#super[2] is built against a wall. Fence is needed on the other three sides only. Find the dimensions that use the least fence, and the length of fence.

  #sol[ Let $x$ be each side that meets the wall at a right angle and $y$ the side parallel to the wall. *Constraint:* $x y = 200$, so $y = display(200/x)$. *Quantity:* the fence
  $ L(x) = 2x + y = 2x + 200/x, quad x > 0. $
  *Critical points:* $L'(x) = 2 - display(200/x^2) = 0$, so $x^2 = 100$ and $x = 10$.
  \
  *Justify:* $L''(x) = display(400/x^3) > 0$ for $x > 0$, so $L$ has a relative minimum at $x = 10$. It is the only critical point on the open interval, so it is the absolute minimum.
  \
  The sides that meet the wall are $10$~ft, the side along the wall is $y = 20$~ft, and the least fence is $L(10) = 20 + 20 = 40$~ft.]
]

#check("10.2")[
  + A rectangle has a perimeter of $60$~cm. Find the dimensions that give the largest area, and that area.
  + A rectangle has an area of $64$~in#super[2]. Find the dimensions that give the smallest perimeter, and that perimeter.
  + A farmer has $1200$~ft of fence for a rectangular field along a straight river, with no fence along the river. Find the dimensions that give the largest area, and that area.
  + A rectangular field along a straight river must have an area of $450$~m#super[2]. No fence is needed along the river. Find the dimensions that use the least fence, and the length of fence.
  + A farmer has $600$~m of fence to make a rectangular pen. A fence parallel to one side splits the pen into two parts. Find the dimensions that give the largest total area, and that area.
]

== Revenue and profit

*Revenue* is the money that comes in: $R = ("price per item") dot ("number sold")$. *Profit* is revenue minus cost: $P = R - C$.

When the price goes up, fewer items sell, so a higher price does not always bring in more money. A common setup says: "for each \$1 increase in price, $15$ fewer items are sold." Then a good variable is $x$, the number of \$1 increases.

#example("10.5", [Ticket price])[
  A theater sells $300$ tickets per show at \$12 each. A survey shows that for each \$1 increase in price, $15$ fewer tickets are sold. What price gives the largest revenue? What is that revenue?

  #sol[ Let $x$ be the number of \$1 increases ($x < 0$ means a price cut). The price is $12 + x$ dollars and the number sold is $300 - 15x$. So
  $ R(x) = (12 + x)(300 - 15x) = 3600 + 120x - 15x^2. $
  The price and the number sold cannot be negative, so the domain is $-12 <= x <= 20$.
  \
  *Critical points:* $R'(x) = 120 - 30x = 0$ at $x = 4$.
  \
  *Justify:* $R''(x) = -30 < 0$, so $R$ has a relative maximum at $x = 4$. It is the only critical point, so it is the absolute maximum.
  \
  The best price is \$16. Then $300 - 60 = 240$ tickets sell, and the revenue is $16 dot 240 = 3840$ dollars.]
]

#example("10.6", [Largest profit])[
  A company can sell $x$ items per week at a price of $p = 50 - 0.02x$ dollars each. The cost to make $x$ items is $C(x) = 2000 + 10x$ dollars. How many items give the largest profit? What is the price, and what is the largest profit?

  #sol[ Revenue: $R(x) = x p = 50x - 0.02x^2$. Profit:
  $ P(x) = R(x) - C(x) = 40x - 0.02x^2 - 2000, quad 0 <= x <= 2500. $
  *Critical points:* $P'(x) = 40 - 0.04x = 0$ at $x = 1000$.
  \
  *Justify:* $P''(x) = -0.04 < 0$ at the only critical point, so it is the absolute maximum.
  \
  Sell $1000$ items per week at a price of $p = 50 - 20 = 30$ dollars. The largest profit is $P(1000) = 40000 - 20000 - 2000 = 18000$ dollars.
  \
  Since $P' = R' - C'$, at the best level $R'(x) = C'(x)$: marginal revenue equals marginal cost (Handout 4). Here $R'(1000) = 10 = C'(1000)$.]
]

#check("10.3")[
  + The revenue from selling $x$ items is $R(x) = 80x - 0.5x^2$ dollars for $0 <= x <= 160$. How many items give the largest revenue, and what is it?
  + A store sells $200$ shirts a week at \$20 each. For each \$1 cut in price it sells $20$ more shirts. What price gives the largest revenue? What is that revenue?
  + When $x$ items are sold, the price is $p = 60 - 0.5x$ dollars each. The cost is $C(x) = 300 + 12x$ dollars. Find the number of items that gives the largest profit, the price, and the largest profit.
  + A company makes $x$ thousand units, $0 <= x <= 15$. Its profit is $P(x) = -x^3 + 12x^2 + 60x - 100$ thousand dollars. Find the production level that gives the largest profit, and that profit.
]

#warnbox[
  - *Two variables left.* Use the constraint to remove one variable before you differentiate.
  - *No domain.* Decide which values make sense. On a closed interval the endpoints are candidates too.
  - *Stopping at $Q' = 0$.* A critical point can be a minimum when you want a maximum. Always justify with the Candidates Test or a derivative test.
  - *Answering a different question.* If the problem asks for the area, give the area, not only $x$. Read the last sentence again before you answer.
  - *No units.* Lengths, areas, and money all need units.
]

#practice(10)[
  + Two nonnegative numbers have a sum of $50$. Find them if their product is as large as possible.
  + Two numbers differ by $14$. Find them if their product is as small as possible.
  + Find the positive number $x$ for which $x + display(16/x)$ is as small as possible, and give the smallest value.
  + Two numbers have a sum of $16$. Find them if the sum of their squares is as small as possible.
  + A rectangle has a perimeter of $100$~m. Find its largest possible area.
  + Two positive numbers have a product of $72$. Find them if the first number plus twice the second number is as small as possible.
  + A farmer has $2400$~ft of fence for a rectangular field along a straight river, with no fence along the river. Find the dimensions that give the largest area, and that area.
  + A rectangular field along a straight river must have an area of $5000$~m#super[2]. No fence is needed along the river. Find the dimensions that use the least fence, and the length of fence.
  + A rectangular pen of area $1800$~ft#super[2] is split into three equal pens by two fences parallel to one side. Find the dimensions of the large rectangle that use the least total fence, and that total.
  + A tour company charges \$60 per person and gets $40$ people. For each \$2 cut in price, $4$ more people sign up. What price gives the largest revenue? How many people come, and what is the revenue?
  + All $100$ apartments in a building are rented at \$1200 per month. For each \$50 increase in rent, $2$ more apartments stay empty. What rent gives the largest monthly revenue? How many apartments are rented, and what is the revenue?
  + When $x$ items are sold, the cost is $C(x) = 0.5x^2 + 20x + 300$ dollars and the price is $p = 100 - 1.5x$ dollars each. Find the number of items and the price that give the largest profit, and that profit. Check that marginal revenue equals marginal cost there.
  + *AP style.* A window is a rectangle with a half-circle on top. The diameter of the half-circle is the width of the rectangle. The whole outside edge (perimeter) is $12$~ft. Find the width and the height of the rectangle that let in the most light (largest total area), and that area.
  + *AP style.* A wire $20$~cm long is cut into two pieces. One piece is bent into a square and the other into a circle. Let $x$ be the length used for the square, $0 <= x <= 20$. (a) How should the wire be cut to make the total area as small as possible? (b) As large as possible? Give each area.
]
