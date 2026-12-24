#let accent = rgb("#1f5fa8")
#let accent-light = rgb("#eef4fb")
#let green-c = rgb("#1e8449")
#let green-light = rgb("#eaf7ef")
#let red-c = rgb("#b03a2e")
#let red-light = rgb("#fdf0ee")
#let amber-c = rgb("#b9770e")
#let amber-light = rgb("#fef6e4")
#let gray-c = rgb("#5d6d7e")

#let fig(path, width: 80%, caption: none) = {
  align(center, block(breakable: false, {
    image("/fig/" + path + ".svg", width: width)
    if caption != none {
      v(-2pt)
      text(size: 9.5pt, fill: gray-c, caption)
    }
  }))
}

#let lesson(n, title, about, newpage: true) = {
  if newpage { pagebreak(weak: true) } else { v(22pt, weak: true) }
  block(width: 100%, fill: accent, inset: (x: 14pt, y: 12pt), radius: 4pt, below: 6pt, sticky: true)[
    #text(fill: white.darken(8%), size: 10pt, weight: "bold", tracking: 1pt)[LESSON #n]
    #v(-4pt)
    #set text(fill: white, hyphenate: false)
    #set par(justify: false)
    #heading(level: 1, outlined: true)[#title]
  ]
  block(width: 100%, inset: (x: 2pt, y: 2pt), below: 12pt, sticky: true, text(size: 10pt, fill: gray-c, style: "italic", about))
}

#let part(title, about: none) = {
  pagebreak(weak: true)
  block(width: 100%, fill: rgb("#2c3e50"), inset: (x: 14pt, y: 12pt), radius: 4pt, below: 10pt)[
    #set text(fill: white)
    #heading(level: 1, outlined: true)[#title]
  ]
  if about != none { block(below: 10pt, text(size: 10pt, fill: gray-c, style: "italic", about)) }
}

#let sec(title) = heading(level: 2, title)

#let colorbox(title, body, c, bg, breakable: false) = block(
  width: 100%, fill: bg, stroke: (left: 3pt + c), inset: (x: 11pt, y: 9pt),
  radius: (right: 3pt), breakable: breakable, above: 10pt, below: 10pt,
)[#block(sticky: true, below: 6pt, text(fill: c, weight: "bold", size: 10.5pt)[#title]) #body]

#let defbox(title: "Definition", body) = colorbox(title, body, accent, accent-light)
#let keybox(title: "Key Idea", body) = colorbox(title, body, green-c, green-light, breakable: true)
#let warnbox(title: "Common Mistakes", body) = colorbox(title, body, red-c, red-light, breakable: true)
#let tipbox(title: "Tip", body) = colorbox(title, body, amber-c, amber-light, breakable: true)

#let example(label, title, body, breakable: true) = block(
  width: 100%, stroke: 0.7pt + rgb("#b8c4d0"), inset: (x: 11pt, y: 9pt), radius: 3pt,
  breakable: breakable, above: 10pt, below: 10pt,
)[#block(sticky: true, below: 6pt)[#text(fill: accent, weight: "bold")[Example #label] #if title != none [#h(4pt) #text(weight: "bold")[#title]]] #body]

#let sol(body) = [#text(style: "italic", fill: gray-c)[Solution.] #body]

#let practice(n, body) = {
  v(6pt)
  block(width: 100%, fill: rgb("#f4f6f7"), inset: (x: 11pt, y: 7pt), radius: 3pt, below: 6pt, sticky: true,
    text(weight: "bold", fill: rgb("#2c3e50"))[Practice #n] + h(6pt) + text(size: 9.5pt, fill: gray-c)[Mixed practice on the whole lesson, easy to hard. Answers are in the back.])
  set enum(numbering: "1.", spacing: 1.05em)
  body
}

#let calc = box(inset: (x: 3pt, y: 1pt), radius: 2pt, fill: amber-light, stroke: 0.5pt + amber-c, text(size: 8.5pt, fill: amber-c, weight: "bold")[calculator])

// table of values: rows given as arrays of content
#let vtable(..rows) = {
  let rs = rows.pos()
  let n = rs.at(0).len()
  align(center, table(
    columns: n,
    align: center + horizon,
    inset: (x: 7pt, y: 6pt),
    stroke: 0.5pt + rgb("#9aa7b4"),
    fill: (x, y) => if x == 0 { accent-light } else { none },
    ..rs.flatten()
  ))
}

// Choices sit in one line of inline boxes, so every label shares one baseline,
// even when a choice holds a stacked fraction.
#let choices(a, b, c, d) = block(width: 100%, above: 6pt)[#{
  box(width: 25%)[(A) #a]; box(width: 25%)[(B) #b]; box(width: 25%)[(C) #c]; box(width: 25%)[(D) #d]
}]
#let choices2(a, b, c, d) = block(width: 100%, above: 6pt)[#set par(leading: 0.9em)
#{
  box(width: 50%)[(A) #a]; box(width: 50%)[(B) #b]; linebreak(); box(width: 50%)[(C) #c]; box(width: 50%)[(D) #d]
}]


#let ans(n, body) = block(below: 7pt, breakable: true)[#text(weight: "bold", fill: accent)[#n] #h(3pt) #body]
#let anshead(t) = block(sticky: true, above: 10pt, below: 6pt, width: 100%, stroke: (bottom: 0.8pt + accent), inset: (bottom: 3pt), text(weight: "bold", fill: accent, size: 11pt, t))

#let purple-c = rgb("#6c3483")
#let purple-light = rgb("#f7f1fa")
#let check(id, body, breakable: true) = block(
  width: 100%, fill: purple-light, stroke: 0.8pt + purple-c, radius: 3pt,
  inset: (x: 11pt, y: 8pt), above: 12pt, below: 12pt, breakable: breakable,
)[
  #block(sticky: true, below: 6pt)[#text(weight: "bold", fill: purple-c)[Check #id] #h(6pt) #text(size: 9.5pt, fill: gray-c)[Stop and try these before you read on. Answers are in the back.]]
  #set enum(numbering: "1.", spacing: 1.0em)
  #body
]

#let sec = math.op("sec")

#let arccot = math.op("arccot")
#let arcsec = math.op("arcsec")
#let arccsc = math.op("arccsc")

// answer-page sub headers (used by answers fragments ans_lNN.typ)
#let sub(t) = block(above: 9pt, below: 5pt, sticky: true, text(weight: "bold", fill: purple-c, size: 10pt, t))
#let subp(t) = block(above: 9pt, below: 5pt, sticky: true, text(weight: "bold", fill: rgb("#2c3e50"), size: 10pt, t))

// Handout 10: vector in angle brackets, used in math as $vt(x(t), y(t))$
#let vt(..xs) = math.lr($chevron.l$ + xs.pos().join($, $) + $chevron.r$)

#let floatfig(path, width: 80%, caption: none) = place(auto, float: true, clearance: 12pt, fig(path, width: width, caption: caption))
