#import "tpl.typ": *
#let setup(title, doc) = {
  set document(title: title)
  set page(
    paper: "us-letter",
    margin: (x: 0.85in, top: 0.95in, bottom: 0.85in),
    header: context {
      if counter(page).get().first() > 1 {
        set text(size: 8.5pt, fill: gray-c)
        [AP Calculus BC #h(1fr) #title]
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
  show heading.where(level: 3): it => block(above: 10pt, below: 6pt, text(size: 11pt, weight: "bold", it.body))
  show grid: it => block(breakable: false, it)
  set enum(spacing: 0.9em)
  set list(spacing: 0.75em, indent: 4pt)
  show table: set text(size: 10.5pt)
  doc
}

// multiple-choice item: question, four choices; wide = two per line, stack = one per line
#let mc(q, a, b, c, d, wide: false, stack: false, gap: 16pt) = block(breakable: false, below: gap)[#q #v(2pt) #if stack { grid(columns: 1, row-gutter: 7pt, [(A) #a], [(B) #b], [(C) #c], [(D) #d]) } else if wide { choices2(a, b, c, d) } else { choices(a, b, c, d) }]

#let sectionhead(title, sub) = {
  pagebreak(weak: true)
  block(width: 100%, fill: rgb("#2c3e50"), inset: (x: 14pt, y: 11pt), radius: 4pt, below: 8pt)[
    #set text(fill: white)
    #text(size: 15pt, weight: "bold")[#title]
    #v(-3pt)
    #text(size: 10pt)[#sub]
  ]
}

#let frq(n, pts, body) = block(width: 100%, above: 6pt, below: 8pt, breakable: true)[#block(sticky: true, below: 8pt, text(weight: "bold", fill: accent, size: 12pt)[Question #n] + h(6pt) + text(size: 9.5pt, fill: gray-c)[(#pts points)]) #body]
#let space(h) = v(h)
#let pts(t) = text(size: 8.5pt, fill: gray-c)[\[#t\]]

// a lettered part of a free-response question, set as a hanging block so that page breaks may fall between parts
#let qpart(l, body) = block(above: 10pt, below: 8pt, par(hanging-indent: 1.75em, justify: false)[(#l)#h(0.55em)#body])
