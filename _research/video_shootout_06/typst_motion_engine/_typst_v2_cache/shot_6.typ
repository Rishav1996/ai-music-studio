
#set page(width: 430pt, height: 42pt, margin: 4pt, fill: rgb("#1e160d"))
#set text(fill: rgb("#f5e6c8"), size: 12.5pt)
#align(center + horizon)[
  #box(stroke: 1.2pt + rgb("#d4af37"), inset: (x: 10pt, y: 6pt), radius: 5pt, fill: rgb("#271c10"))[
    $PP(Y | X = 1) != PP(Y | "do"(X = 1)) quad "under Confounder" Z arrow.r (X, Y)$
  ]
]
