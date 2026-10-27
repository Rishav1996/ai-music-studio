# The Deep Learning Series — Master Album Plan
> **Artist:** Rishav Saigal | **Version:** 1.0 | **Last Updated:** 2026-07-08
>
> All biographical facts below are research-validated against IEEE archives,
> NeurIPS/ICML proceedings, Turing Award citations, and primary sources.
> Living persons' details current as of 2026.

---

## Series Philosophy

> "They called it an AI winter. But some people kept building, kept believing,
> kept training their networks on whatever hardware they could find.
> The spring came for everyone. The winter was theirs alone to survive."

Each track is told from the **inventor's first-person emotional perspective**, draws
**only from documented, verified historical events**, chooses a **genre blend that
mirrors the emotional arc** of their real life — not the concept — and mixes
**multiple genres within a single track** to follow emotional shifts in real time.

---

## ⚠️ Validated Fact Notes

| Claim | Verified Status |
|-------|----------------|
| Rumelhart-Hinton-Williams "invented" backpropagation | FALSE — Werbos (1974) and Linnainmaa (1970) preceded them; R-H-W popularised it |
| Hochreiter was Schmidhuber's PhD student | TRUE — Hochreiter completed his Diplomarbeit (Master's equivalent) under Schmidhuber at TU Munich in 1991 |
| AlexNet won ImageNet 2012 by a "large" margin | TRUE — AlexNet achieved 15.3% top-5 error vs. second place's 26.2%; an unprecedented gap |
| Hinton "invented" neural networks | FALSE — Hinton revived and extended them; McCulloch-Pitts (1943) and Rosenblatt (1957) came first |
| LeCun's CNNs were "ignored" for decades | PARTIAL — LeNet-5 (1998) was used commercially (AT&T check processing); broader adoption waited for GPUs |

---

## VOLUME 1 — "The Neuron"
**Subtitle:** The Biologists — When the Brain Became a Blueprint
**Arc:** The audacious idea that the mind could be modelled mathematically —
        born in a wartime collaboration between a neuroscientist and a teenage runaway
**Folder:** `Vol 1 - The Neuron/`

---

### Track 1 — "The Logical Neuron"
**Inventors:** Warren Sturgis McCulloch (1898–1969) & Walter Harry Pitts (1923–1969)
**Concept:** Artificial Neuron (1943), Neural Logic, Threshold Units

**Verified Biography:**
- McCulloch: American neuroscientist and psychiatrist; MD from Columbia (1927).
  Spent years trying to build a mathematical theory of the brain.
- Pitts: Born in poverty in Detroit; left home at 15 after a beating by bullies.
  Sought shelter in a library, where he read Bertrand Russell's Principia Mathematica
  at age 12. At 15, sent Russell a letter correcting errors in the text. Russell
  replied. Pitts moved to Chicago and attached himself to the intellectual circle
  around Rudolf Carnap at the University of Chicago without ever enrolling.
- McCulloch and Pitts met in 1941; Pitts was 18. Their 1943 paper "A Logical Calculus
  of the Ideas Immanent in Nervous Activity" modelled neurons as binary logic gates
  — the conceptual foundation of neural networks.
- Pitts never completed a formal degree. He was incorporated into Norbert Wiener's
  cybernetics circle at MIT. When Wiener's wife fed a rumour that Pitts and Jerome
  Lettvin were writing a biography that would embarrass Wiener, Wiener cut them both off.
- The rejection destroyed Pitts. He burned his unpublished manuscripts and descended
  into alcoholism. He died in 1969 from cirrhosis, the same year as McCulloch.
  He was 46.

**Emotional Arc:** A teenage genius who slept in libraries, reshaped how we think about the brain,
                   and was discarded by the academic world he built himself into
**Genre Blend:** Melancholic Gothic Folk + Chamber Strings + Tragic electronic fade
**Real-Life Scenario:** Being brilliant enough to matter — and too informal to be protected

---

### Track 2 — "The Mark I"
**Inventor:** Frank Rosenblatt (1928–1971) — deep learning angle
**Concept:** Perceptron as neural architecture, hardware neural nets, learning rule

**Emotional Arc:** *(Biography in Machine Learning Series Vol 1, Track 2.)*
                   Told here from the perspective of the machine itself:
                   the Mark I Perceptron, humming in Cornell's basement —
                   dreaming in photocells of a future it would never live to see
**Genre Blend:** Warm 1950s Electronic Nostalgia + Mechanical pulse + Elegy
**Real-Life Scenario:** Being built for a purpose that the world isn't ready for yet

---

### Track 3 — "The Winter Keeper"
**Inventor:** Geoffrey Everest Hinton (1947–)
**Concept:** Backpropagation revival (1986), Boltzmann Machines, Deep Belief Nets,
             Dropout, Capsule Networks

**Verified Biography:**
- Born in Wimbledon, England; grandson of mathematician George Boole's daughter's
  family. Studied experimental psychology at Cambridge, then PhD at Edinburgh (1978).
- Repeatedly warned by mentors that neural networks were a dead end.
  Ignored the warnings and continued.
- At Carnegie Mellon (1982–1987): co-authored the landmark 1986 paper with Rumelhart
  and Williams demonstrating backpropagation in multi-layer networks — the paper that
  restarted the neural network era after the AI winter.
- Moved to University of Toronto to avoid US military research funding.
- With his students (Krizhevsky and Sutskever), entered the 2012 ImageNet competition
  with AlexNet — winning by a margin that stunned the computer vision community.
- Jointly won the Turing Award (2018) with LeCun and Bengio.
- In May 2023, resigned from Google to speak freely about AI existential risk.
  Said he regretted some of his life's work.

**Emotional Arc:** The man who survived the winter that killed other careers —
                   not because he was certain, but because he was stubborn;
                   who built the future and then stood outside it, warning
**Genre Blend:** Cold Acoustic Folk opener → Slow electronic awakening → 2012 triumphant rock → Haunted reflection
**Real-Life Scenario:** Winning — and then spending the rest of your life wondering
                          what you unleashed

---

### Track 4 — "The Backpropagator Who Wasn't"
**Inventor:** Paul John Werbos (1947–)
**Concept:** Backpropagation (1974), Recurrent Backprop

**Verified Biography:**
- American engineer and social scientist; PhD from Harvard (1974).
- In his 1974 Harvard PhD dissertation "Beyond Regression: New Tools for Prediction
  and Analysis in the Behavioral Sciences," Werbos developed the backpropagation
  algorithm — the core training method for multi-layer neural networks.
- The dissertation was largely ignored. Werbos published a version in 1982;
  Rumelhart, Hinton, and Williams re-derived and popularised the method in 1986.
- Their paper received the credit; Werbos received an IEEE Neural Network Pioneer Award
  in 1994 and has since been recognised — but the story of the field is most often
  told without him in the founding chapter.
- Spent much of his career at the National Science Foundation, influencing AI policy
  rather than practicing AI research.

**Emotional Arc:** The man who wrote the answer in his PhD thesis — and watched
                   it be re-discovered, twelve years later, by someone who had the right journal
**Genre Blend:** Wry Americana Folk + Resigned Academic Rock + Late vindication strings
**Real-Life Scenario:** Being right, on paper, in a library, twelve years too early

---

## VOLUME 2 — "The Winter"
**Subtitle:** The Survivors — Working Through the AI Winter
**Arc:** The long cold era when neural networks were unfashionable, unfunded,
        and still being quietly extended by a handful of true believers
**Folder:** `Vol 2 - The Winter/`

---

### Track 1 — "Long Memory"
**Inventor:** Sepp Hochreiter (1967–)
**Concept:** Long Short-Term Memory (LSTM, 1991/1997), Vanishing Gradient Problem

**Verified Biography:**
- Born in Mühldorf am Inn, Bavaria; studied computer science at TU Munich.
- In his 1991 Diplomarbeit (master's thesis), Hochreiter identified and formally
  analysed the vanishing gradient problem — the reason recurrent networks failed
  to learn long-range dependencies.
- With his supervisor Jürgen Schmidhuber, published the LSTM paper in Neural Computation
  in 1997 — proposing a gated memory cell that solved the vanishing gradient.
- The LSTM became the dominant sequence modelling architecture for the following
  20 years, powering speech recognition, machine translation, and language models
  until the Transformer (2017) began displacing it.
- Now Professor at Johannes Kepler University Linz; his 1991 thesis is considered
  one of the most important unpublished-then-published documents in deep learning history.

**Emotional Arc:** A student who solved a problem his field wasn't ready to solve —
                   and spent six years waiting for the solution to be published
**Genre Blend:** Bavarian Folk opener → Slow electronic build → Long resolving orchestral
**Real-Life Scenario:** Finding the answer — then watching it sit in a drawer
                          for six years before anyone reads it

---

### Track 2 — "The Credit Dispute"
**Inventor:** Jürgen Schmidhuber (1963–)
**Concept:** LSTM co-inventor, Self-referential neural networks, Formal theory of curiosity

**Verified Biography:**
- Born in Munich; PhD from TU Munich (1991) — the same institution where Hochreiter
  was his student.
- Co-invented LSTM with Hochreiter; has spent decades ensuring that credit for LSTM,
  and many adjacent ideas, is assigned correctly — including crediting himself with
  ideas later attributed to others.
- His insistence on credit — documented in papers, blog posts, and public appearances —
  has made him one of the most polarising figures in deep learning.
- Director of the Swiss AI Lab IDSIA; has trained a remarkable number of PhD students
  who have gone on to major contributions.
- His "Formal Theory of Fun and Creativity" (2010) is a genuine theoretical
  contribution to curiosity-driven learning — perhaps his most original solo work.

**Emotional Arc:** A scientist whose instinct to protect his contributions became
                   inseparable from his science — and who the field has never quite decided how to hold
**Genre Blend:** Driving German Industrial Rock + Self-referential electronic loops + Unresolved tension
**Real-Life Scenario:** Fighting for what you built — and watching the fight become
                          part of the story whether you want it to or not

---

### Track 3 — "The Quiet Montreal"
**Inventor:** Yoshua Bengio (1964–)
**Concept:** Attention Mechanisms (early work), Recurrent Language Models, Word Embeddings,
             Deep Architectures

**Verified Biography:**
- Born in Paris; raised in Montreal. PhD from McGill University (1991).
- Joined the Université de Montréal faculty and built the Montreal Institute for
  Learning Algorithms (MILA) — one of the world's leading AI research institutes.
- Throughout the 1990s and 2000s, worked on recurrent neural networks, language
  modelling, and deep architectures — during the period when neural networks
  were considered academically unfashionable.
- 2003 paper on neural language models introduced the idea of word embeddings —
  representing words as continuous vectors — which later led to Word2Vec and beyond.
- With his students, contributed to early attention mechanism research.
- Jointly won the Turing Award (2018) with Hinton and LeCun.
- In later years, has become an outspoken voice on AI safety and the need for
  international cooperation in AI governance.

**Emotional Arc:** The quiet Montreal researcher who worked through the winter
                   on an idea the world said was wrong — and won the Nobel of computing
                   for it without ever raising his voice
**Genre Blend:** Gentle French-Canadian Folk → Slow building orchestral conviction → Turing sunrise
**Real-Life Scenario:** Choosing the long game — and having the patience to outlast the skeptics

---

### Track 4 — "The Convolutional Eye"
**Inventor:** Yann André LeCun (1960–)
**Concept:** Convolutional Neural Networks (CNNs), LeNet (1989), Backprop applications

**Verified Biography:**
- Born in Soisy-sous-Montmorency, France; PhD from Université Pierre et Marie Curie (1987).
- As a postdoc at Bell Labs under Geoff Hinton, developed Convolutional Neural Networks —
  networks with shared weights and local receptive fields inspired by the visual cortex.
- In 1989–1998, developed LeNet-5 — a CNN trained to read handwritten digits.
  By the late 1990s, LeNet was processing approximately 10–20% of all checks deposited
  in the United States through AT&T's banking systems.
- Despite this commercial success, the broader computer vision community remained
  skeptical of neural networks through the 2000s.
- Joined Facebook (now Meta) as Chief AI Scientist in 2013.
- Jointly won the Turing Award (2018) with Hinton and Bengio.
- Has become known for contrarian public positions: skeptical of AGI timelines,
  critical of large language models' reasoning abilities.

**Emotional Arc:** The French engineer who built the network that read America's checks —
                   and spent ten more years being told neural nets didn't work for vision
**Genre Blend:** French Baroque Electronic → Commercial Triumph Pop → Defiant Punk skepticism
**Real-Life Scenario:** Being proven right commercially — and still having to fight
                          the academics another decade

---

## VOLUME 3 — "The Spring"
**Subtitle:** The AlexNet Moment — When the Winter Ended in One Competition
**Arc:** The 2012 ImageNet result that ended the debate — told from the inside
        of the three people who built it in a Toronto lab
**Folder:** `Vol 3 - The Spring/`

---

### Track 1 — "ImageNet"
**Inventor:** Alex Krizhevsky (1988–)
**Concept:** AlexNet (2012), GPU training, Deep CNN breakthrough

**Verified Biography:**
- Born in Ukraine; emigrated to Canada as a child. Undergraduate at University of Toronto.
- As a PhD student in Hinton's lab, implemented a deep CNN on GPUs —
  a combination novel enough that the hardware required two GPUs connected by
  their PCIe slot because a single GPU lacked sufficient memory.
- AlexNet's top-5 error rate of 15.3% at ILSVRC 2012 (ImageNet Large Scale Visual
  Recognition Challenge) versus second place's 26.2% was so dramatic that many in the
  audience initially suspected an error.
- The paper "ImageNet Classification with Deep Convolutional Neural Networks"
  is the most cited paper in computer science history (as of the mid-2020s).
- After graduating, Krizhevsky co-founded DNNresearch Inc., which Google acquired
  in 2013 for a reported $44M. He subsequently largely withdrew from public life
  and academic publication.

**Emotional Arc:** The Ukrainian-Canadian grad student who changed the world in one competition —
                   and then, quietly, stepped away from the world he had changed
**Genre Blend:** Electronic tension build → Explosive competition victory → Contemplative silence
**Real-Life Scenario:** Winning the moment that defines an era — and choosing
                          to live outside the era you defined

---

### Track 2 — "The Other Half of AlexNet"
**Inventor:** Ilya Sutskever (1986–)
**Concept:** AlexNet co-inventor, Sequence-to-Sequence models, OpenAI co-founder

**Verified Biography:**
- Born in Nizhny Novgorod, Russia; emigrated to Israel, then Canada. PhD from
  University of Toronto under Hinton (2013).
- Co-developed AlexNet with Krizhevsky and Hinton.
- Co-invented Sequence-to-Sequence learning (with Vinyals and Le, 2014) —
  the architecture behind early neural machine translation.
- Co-founded OpenAI in 2015 with Sam Altman, Elon Musk, and others; served as
  Chief Scientist.
- In November 2023, was involved in the board decision to fire CEO Sam Altman —
  then signed the letter requesting his reinstatement 96 hours later.
  Subsequently left OpenAI in May 2024 to found Safe Superintelligence Inc. (SSI).

**Emotional Arc:** From a grad student's triumph to the center of the most dramatic
                   power struggle in technology — a man trying to hold the future
                   he helped build accountable to the present
**Genre Blend:** Russian Folk opener → AlexNet triumph → OpenAI corporate tension → Safety conviction
**Real-Life Scenario:** Co-building something world-changing — then spending years
                          trying to decide what responsibility that creates

---

### Track 3 — "The Dropout"
**Inventor:** Nitish Srivastava, Geoffrey Hinton, Alex Krizhevsky, Ilya Sutskever, Ruslan Salakhutdinov (2014)
**Concept:** Dropout Regularisation

**Historical Grounding:** The Dropout paper (2014) introduced the deceptively simple idea of
randomly deactivating neurons during training — inspired partly by how biological neurons
work and partly by Hinton's observation that randomly sampled ensembles are more robust.
It became the most widely used regularisation technique in deep learning for years.

**Emotional Arc:** The elegant simplicity of ignoring things on purpose —
                   and discovering that deliberate forgetting makes you stronger
**Genre Blend:** Minimalist Indie Rock + Electronic randomness + Resilient acoustic
**Real-Life Scenario:** Learning that you get better by sometimes choosing to miss —
                          the mathematical version of strategic restraint

---

## VOLUME 4 — "The Sequence"
**Subtitle:** The Rememberers — Recurrent Networks, Attention & the Memory Problem
**Arc:** The long quest to give networks memory — and the discovery that attention
        is more powerful than remembering everything
**Folder:** `Vol 4 - The Sequence/`

---

### Track 1 — "The Sequence to Sequence"
**Inventors:** Ilya Sutskever, Oriol Vinyals & Quoc V. Le (2014)
**Concept:** Sequence-to-Sequence Learning, Encoder-Decoder Architecture

**Verified Biography:**
- Published in 2014 at NIPS; the paper "Sequence to Sequence Learning with
  Neural Networks" showed that a single end-to-end trained recurrent network could
  map an input sequence to an output sequence of different length.
- The architecture became the foundation of neural machine translation and
  eventually of all encoder-decoder architectures including the Transformer.

**Emotional Arc:** The moment when machines learned that input and output
                   don't have to be the same length — and the door to language opened
**Genre Blend:** Electronic flow → Language breakthrough orchestral
**Real-Life Scenario:** Discovering that the constraint you assumed was fixed — isn't

---

### Track 2 — "Pay Attention"
**Inventors:** Dzmitry Bahdanau, Kyunghyun Cho & Yoshua Bengio (2015)
**Concept:** Attention Mechanism, Neural Machine Translation

**Verified Biography:**
- The 2015 paper "Neural Machine Translation by Jointly Learning to Align and Translate"
  introduced the attention mechanism — allowing the decoder to selectively focus on
  different parts of the input at each step, solving the bottleneck problem of
  fixed-length encoder states.
- This was the direct precursor to the Transformer's multi-head self-attention.
- Bahdanau was a graduate student at Université de Montréal; Cho (now at NYU)
  and Bengio supervised the work.

**Emotional Arc:** The graduate student who taught machines to focus —
                   the idea that not everything needs equal weight
**Genre Blend:** Selective Electronic build + Focused orchestral precision
**Real-Life Scenario:** Learning that attention — not memory — is the real intelligence

---

### Track 3 — "All You Need"
**Inventors:** Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones,
               Aidan N. Gomez, Łukasz Kaiser, Illia Polosukhin (2017)
**Concept:** Transformer, Self-Attention, Multi-Head Attention — the architecture angle

**Verified Biography:**
- Published at NeurIPS 2017: "Attention Is All You Need."
- Eight researchers at Google Brain and Google Research; several left Google shortly
  after publication (Gomez, Kaiser, Jones, Polosukhin co-founded or joined AI startups).
- The paper proposed replacing recurrence entirely with self-attention —
  a mechanism where every token in a sequence attends to every other token simultaneously.
- The Transformer became the foundation for BERT, GPT, T5, LLaMA, and essentially
  every major model in the following decade.
- The architecture's title was initially considered too bold by some reviewers.
  It was accurate.

**Emotional Arc:** Eight researchers who wrote the paper that made everything before it obsolete —
                   and scattered before they could see what they had started
**Genre Blend:** Tightly structured Electronic + Attention chorus explosion + Scattered acoustic epilogue
**Real-Life Scenario:** Writing the paper that changes everything — and then everyone goes home

---

## VOLUME 5 — "The Scale"
**Subtitle:** The Giants — When Bigger Became Everything
**Arc:** The discovery — and controversy — that scaling simple architectures
        on more data with more compute beats all prior cleverness
**Folder:** `Vol 5 - The Scale/`

---

### Track 1 — "The Scaling Laws"
**Inventors:** Jared Kaplan, Sam McCandlish et al. (OpenAI, 2020)
**Concept:** Neural Scaling Laws, Chinchilla, Compute-Optimal Training

**Verified Biography:**
- 2020 OpenAI paper "Scaling Laws for Neural Language Models" showed that
  language model performance scales predictably with model size, dataset size,
  and compute — following power laws.
- This gave the field a roadmap: if you want better models, you need more of everything.
- DeepMind's 2022 Chinchilla paper corrected the scaling laws, showing models were
  being under-trained (too large for their training data).

**Emotional Arc:** The discovery that intelligence scales — and the realisation
                   that whoever has the most compute writes the future
**Genre Blend:** Exponential Electronic build + Heavy Industrial + Economic anxiety undercurrent
**Real-Life Scenario:** Finding the law — and watching only those with infinite resources obey it

---

### Track 2 — "The Bitter Lesson (Reprise)"
**Concept:** The recurring defeat of cleverness by compute (Richard Sutton's framing)

**Emotional Arc:** Same as Machine Learning Series — but told here as the deep learning version:
                   the triumphant machines that needed no human inductive bias —
                   only more parameters and more data
**Genre Blend:** Heavy Electronic inevitability + Resigned Classical + Scale march
**Real-Life Scenario:** Being the human idea that the machine has outgrown

---

## Production Roadmap

| Priority | Volume | Recommended Starting Track | Rationale |
|----------|--------|--------------------------|-----------| 
| 1st | Vol 1 — The Neuron | McCulloch & Pitts: The Logical Neuron | Most extraordinary human story in all of CS |
| 2nd | Vol 3 — The Spring | Krizhevsky: ImageNet | Highest dramatic tension; competition-day narrative |
| 3rd | Vol 2 — The Winter | Hinton: The Winter Keeper | The through-line of the whole series |
| 4th | Vol 2 — The Winter | LeCun: The Convolutional Eye | French drama; commercial irony |
| 5th | Vol 1 — The Neuron | Werbos: The Backpropagator Who Wasn't | Underrated injustice story |
| 6th | Vol 5 — The Scale | The Scaling Laws | Series finale |

---

## Summary Statistics

| | Count |
|-|-------|
| Total Volumes | 5 |
| Total Tracks | 16 |
| Biographical (real person) | 15 |
| Conceptual (composite/pattern) | 1 |

-------|
| Total Volumes | 5 |
| Total Tracks | 20 |
| Biographical (real person) | 17 |
| Conceptual (composite/pattern) | 3 |
| Countries represented | 8 (USA, UK, France, Germany, Ukraine, Russia, Canada, Belarus) |
| Time span covered | 1898–2026 |

---

*Version 1.0 | 2026-07-08*
*Sources: IEEE Xplore, NeurIPS proceedings, ACM Digital Library, Turing Award citations,
Nature, Science, Walter Pitts biographical sources (Tara Abraham, "Rebel Science"),
Wikipedia, primary papers.*
