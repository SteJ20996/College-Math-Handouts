#import "tpl.typ": *

#let setup(title-right, body) = {
  set page(
    paper: "us-letter",
    margin: (x: 0.85in, top: 0.95in, bottom: 0.85in),
    header: context {
      if counter(page).get().first() > 1 {
        set text(size: 8.5pt, fill: gray-c)
        [AP Calculus AB #h(1fr) #title-right]
        v(-6pt)
        line(length: 100%, stroke: 0.4pt + rgb("#c5ced6"))
      }
    },
    footer: context {
      if counter(page).get().first() > 1 {
        set text(size: 9pt, fill: gray-c)
        align(center, counter(page).display())
      }
    },
  )
  set text(font: "New Computer Modern", size: 11pt, lang: "en")
  set par(justify: true, leading: 0.78em, spacing: 1.05em)
  show math.equation.where(block: false): it => {
    if it.has("label") and it.label == <di> { it } else { box[#math.equation(math.display(it.body), block: false)<di>] }
  }
  show math.equation: set text(top-edge: "bounds", bottom-edge: "bounds")
  show math.equation.where(block: true): set block(above: 10pt, below: 10pt)
  show heading.where(level: 1): set text(size: 17pt, weight: "bold")
  show heading.where(level: 2): it => block(above: 14pt, below: 8pt, text(size: 12.5pt, weight: "bold", fill: accent, it.body))
  show grid: it => block(breakable: false, it)
  set enum(spacing: 0.9em)
  set list(spacing: 0.75em, indent: 4pt)
  show table: set text(size: 10.5pt)
  body
}

// one multiple-choice question; n is the question number. The number sits on the same
// baseline as the first line of the question (hanging indent), even when that line holds a
// stacked fraction. An optional figure goes in a right-hand column.
#let mcchoices(a, b, c, d, wide, stack) = if stack { grid(columns: 1, row-gutter: 7pt, [(A) #a], [(B) #b], [(C) #c], [(D) #d]) } else if wide { choices2(a, b, c, d) } else { choices(a, b, c, d) }
#let mc(n, q, a, b, c, d, wide: false, stack: false, figure: none, fw: 40%) = {
  let body = pad(left: 22pt)[#h(-22pt)#box(width: 22pt)[#text(weight: "bold")[#n.]]#q #v(3pt) #mcchoices(a, b, c, d, wide, stack)]
  block(breakable: false, width: 100%, above: 11pt, below: 11pt,
    if figure == none { body } else { grid(columns: (1fr, fw), column-gutter: 14pt, align: (top, horizon), body, figure) })
}

#let frq(n, pts, body) = block(width: 100%, above: 4pt, below: 8pt, breakable: true)[#block(sticky: true, below: 8pt, text(weight: "bold", fill: accent, size: 12pt)[Question #n #h(1fr) #text(size: 10pt, fill: gray-c, weight: "regular")[#pts points]]) #body]

#let sectionhead(title, about) = {
  pagebreak(weak: true)
  block(width: 100%, fill: rgb("#2c3e50"), inset: (x: 14pt, y: 11pt), radius: 4pt, below: 8pt)[
    #set text(fill: white)
    #text(size: 15pt, weight: "bold", title)
  ]
  block(below: 10pt, width: 100%, fill: amber-light, stroke: (left: 3pt + amber-c), inset: (x: 11pt, y: 8pt), text(size: 10.5pt, about))
}

#let nocalc = box(inset: (x: 3pt, y: 1pt), radius: 2pt, fill: accent-light, stroke: 0.5pt + accent, text(size: 8.5pt, fill: accent, weight: "bold")[no calculator])

// one lettered part of a free-response question, followed by working space
#let qp(l, body, space: 0pt) = {
  block(above: 10pt, below: 0pt, breakable: false, pad(left: 22pt)[#h(-22pt)#box(width: 22pt)[(#l)]#body])
  v(space)
}
