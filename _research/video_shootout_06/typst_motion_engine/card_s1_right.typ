
#set page(width: 410pt, height: 305pt, margin: 16pt, fill: rgb("#0f172a"))
#set text(font: ("Segoe UI", "Verdana"), fill: rgb("#f8fafc"), size: 10.5pt)

#block(
  width: 100%,
  stroke: (bottom: 1.5pt + rgb("#06b6d4")),
  inset: (bottom: 6pt),
  [#text(weight: "bold", size: 13pt, fill: rgb("#06b6d4"))[MEDICINE BEFORE STATISTICS] #h(1fr) #text(size: 9pt, fill: rgb("#94a3b8"))[EPISTEMOLOGY]]
)
#v(6pt)
+ *Anecdotal Authority:* Cures claimed by senior clinical eminence
+ *Post Hoc Fallacy:* Assuming recovery was caused by the intervention
+ #text(fill: rgb("#ef4444"))[*No Control Groups:* Untreated baseline $Y(0)$ never measured]
+ #text(fill: rgb("#ef4444"))[*Confounding by Indication:* Sicker patients receive experimental drugs]
+ *Natural Remission:* Mild tuberculosis cases recover spontaneously

#v(8pt)
#rect(
  width: 100%,
  fill: rgb("#1e293b"),
  stroke: 1.2pt + rgb("#06b6d4"),
  radius: 6pt,
  inset: 10pt,
  [
    #text(weight: "bold", fill: rgb("#f59e0b"), size: 10pt)[THE CORE STATISTICAL QUESTION:]
    #v(3pt)
    How do we isolate the true causal treatment effect $tau = E[Y(1) - Y(0)]$ from baseline severity $Z$, physician bias, and spontaneous healing?
  ]
)
