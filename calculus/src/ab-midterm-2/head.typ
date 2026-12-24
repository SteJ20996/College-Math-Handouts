#import "tpl.typ": *
#let setup(title, body) = {
  set document(title: title)
  set page(
    paper: "us-letter",
    margin: (x: 0.85in, top: 0.95in, bottom: 0.85in),
    header: context {
      if counter(page).get().first() > 1 {
        set text(size: 8.5pt, fill: gray-c)
        [AP Calculus AB #h(1fr) #title]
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
  set list(spacing: 0.75em, indent: 4pt)
  show table: set text(size: 10.5pt)
  body
}
#let nocalc = box(inset: (x: 3pt, y: 1pt), radius: 2pt, fill: rgb("#f4f6f7"), stroke: 0.5pt + gray-c, text(size: 8.5pt, fill: gray-c, weight: "bold")[no calculator])
#let mc(n, q, a, b, c, d, wide: false, stack: false) = block(breakable: false, above: 11pt, below: 11pt)[
  #grid(columns: (22pt, 1fr), [#text(weight: "bold")[#n.]],
  [#q #v(2pt) #if stack { grid(columns: 1, row-gutter: 6pt, [(A) #a], [(B) #b], [(C) #c], [(D) #d]) } else if wide { choices2(a, b, c, d) } else { choices(a, b, c, d) }])]
#let space(h) = block(width: 100%, height: h, breakable: false)[]
#let frqhead(n, pts) = block(sticky: true, above: 6pt, below: 8pt, width: 100%, stroke: (bottom: 0.8pt + accent), inset: (bottom: 3pt))[#text(weight: "bold", fill: accent, size: 12.5pt)[Question #n] #h(1fr) #text(size: 10pt, fill: gray-c)[#pts points]]
#let pp(l, body) = { block(width: 100%, above: 8pt, below: 4pt, breakable: false)[#grid(columns: (24pt, 1fr), [(#l)], body)]; v(1fr) }
#let pp2(l, body, score) = block(width: 100%, above: 8pt, below: 8pt, breakable: true)[#grid(columns: (24pt, 1fr), [(#l)], [#body #linebreak() #text(size: 9.5pt, fill: gray-c)[Scoring:] #score])]
