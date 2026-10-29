
#set page(width: 410pt, height: 305pt, margin: 16pt, fill: rgb("#0f172a"))
#set text(font: ("Segoe UI", "Verdana"), fill: rgb("#f8fafc"), size: 10.5pt)

#block(
  width: 100%,
  stroke: (bottom: 1.5pt + rgb("#f59e0b")),
  inset: (bottom: 6pt),
  [#text(weight: "bold", size: 13pt, fill: rgb("#f59e0b"))[THE ROYAL FLYING CORPS (1916)] #h(1fr) #text(size: 9pt, fill: rgb("#94a3b8"))[TYPST TYPESET]]
)
#v(6pt)
- *Flight Lieutenant in WWI*, grounded by severe pulmonary illness
- Diagnosed with *bilateral tuberculosis* at age 19
- Confined to bed rest & artificial pneumothorax collapse therapy
- #text(fill: rgb("#ef4444"))[*Clinical Prognosis:* Given less than $Delta t < 12$ months to live]
- Observed physicians prescribing by authority rather than empirical data

#v(8pt)
#rect(
  width: 100%,
  fill: rgb("#1e293b"),
  stroke: 1pt + rgb("#f59e0b"),
  radius: 6pt,
  inset: 10pt,
  [
    #text(style: "italic", fill: rgb("#e2d9c8"), size: 10pt)[
      "In 1916, medicine had opinions, prestige, and hope — but almost no rigorous mathematical proof of efficacy:"
    ]
    #v(4pt)
    $ E[Y(1) - Y(0)] quad "vs." quad E[Y | X=1] - E[Y | X=0] $
  ]
)
