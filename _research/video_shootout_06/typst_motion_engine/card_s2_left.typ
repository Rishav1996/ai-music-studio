
#set page(width: 410pt, height: 305pt, margin: 16pt, fill: rgb("#0f172a"))
#set text(font: ("Segoe UI", "Verdana"), fill: rgb("#f8fafc"), size: 10.5pt)

#block(
  width: 100%,
  stroke: (bottom: 1.5pt + rgb("#ef4444")),
  inset: (bottom: 6pt),
  [#text(weight: "bold", size: 13pt, fill: rgb("#ef4444"))[THE OBSERVATIONAL TRAP] #h(1fr) #text(size: 9pt, fill: rgb("#94a3b8"))[SELECTION BIAS]]
)
#v(6pt)
- Physicians allocate therapy based on baseline severity $Z$:
  $ P(X = 1 | Z = "Severe") >> P(X = 1 | Z = "Mild") $
- Severe patients receive experimental treatment ($X=1$)
- Mild patients receive standard bed rest ($X=0$)
- #text(fill: rgb("#ef4444"))[*Paradoxical Result:* Treated arm exhibits higher mortality!]

#v(6pt)
#rect(
  width: 100%,
  fill: rgb("#2a121a"),
  stroke: 1.2pt + rgb("#ef4444"),
  radius: 6pt,
  inset: 10pt,
  [
    #text(weight: "bold", fill: rgb("#ef4444"), size: 9.5pt)[SPURIOUS CONFOUNDING INEQUALITY:]
    $ P("Mortality" | X=1) = sum_z P(M | X=1, z) P(z | X=1) > P("Mortality" | X=0) $
    #text(size: 9.5pt, fill: rgb("#e2d9c8"))[Backdoor path $X <- Z -> Y$ contaminates naive comparison.]
  ]
)
