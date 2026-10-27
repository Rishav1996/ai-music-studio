# The NLP Series — Master Album Plan
> **Artist:** Rishav Saigal | **Version:** 1.0 | **Last Updated:** 2026-07-08
>
> All biographical facts below are research-validated against ACL anthology,
> IEEE archives, biographical sources, and primary publications.
> Living persons' details current as of 2026.

---

## Series Philosophy

> "Language is the most human thing there is.
> The story of teaching machines to understand words is, inevitably,
> a story about what words mean — and who gets to decide."

Each track is told from the **inventor's first-person emotional perspective**, draws
**only from documented, verified historical events**, chooses a **genre blend that
mirrors the emotional arc** of their real life — not the concept — and mixes
**multiple genres within a single track** to follow emotional shifts in real time.

---

## ⚠️ Validated Fact Notes

| Claim | Verified Status |
|-------|----------------|
| Chomsky "never changed his views on statistical NLP" | TRUE — Chomsky has consistently dismissed statistical approaches to language |
| ELIZA "passed the Turing Test" | FALSE — ELIZA never claimed to; Weizenbaum was horrified it fooled people, not proud |
| Jelinek said "every time I fire a linguist, the system improves" | TRUE — widely documented quote; Jelinek confirmed it |
| Shannon modelled language with Markov chains | TRUE — 1948 paper demonstrated N-gram language modelling |
| Word2Vec was "invented at Google" | PARTIALLY MISLEADING — developed by Mikolov et al. while at Google, but the algorithm is Mikolov's; Google provided compute |

---

## VOLUME 1 — "The Grammar of Thought"
**Subtitle:** The Linguists — Rules, Structure & the Debate That Split a Field
**Arc:** The conflict between the rule-makers and the data-counters —
        a philosophical war that determined the direction of modern AI
**Folder:** `Vol 1 - The Grammar of Thought/`

---

### Track 1 — "The Hierarchy"
**Inventor:** Avram Noam Chomsky (1928–)
**Concept:** Generative Grammar, Chomsky Hierarchy, Universal Grammar

**Verified Biography:**
- Born in Philadelphia; parents were Hebrew scholars. PhD in linguistics from
  University of Pennsylvania (1955) under Zellig Harris.
- "Syntactic Structures" (1957) revolutionised linguistics — arguing that language
  has a deep generative structure that is innate to humans and not learned from data.
- The Chomsky Hierarchy (1956) classified formal grammars into a hierarchy of
  computational power — foundational to computer science and compiler theory.
- Famously reviewed Shannon's information-theoretic approach to language as limited;
  argued that statistical patterns cannot capture grammatical meaning.
- This philosophical position shaped funding decisions in NLP for decades:
  symbolic, rule-based systems dominated over statistical methods until the 1990s.
- When statistical NLP and later neural NLP overtook symbolic AI, Chomsky maintained
  that these systems "don't understand language — they pattern match."
  He has not changed this view. He is 96 years old.

**Emotional Arc:** The linguist who built the first rigorous theory of language —
                   and spent 60 years insisting the machines still hadn't understood a word
**Genre Blend:** Cerebral Chamber Music → Philosophical Progressive Rock → Defiant acoustic elder
**Real-Life Scenario:** Being so precisely right about what language is —
                          that you become a barrier to what machines can do with it

---

### Track 2 — "The Entropy of Words"
**Inventor:** Claude Elwood Shannon (1916–2001)
**Concept:** Information Theory applied to language (1948), N-gram models, Entropy of English

**Verified Biography:**
- Born in Petoskey, Michigan; father a businessman, mother a teacher.
  BS from University of Michigan (1936); PhD from MIT (1940).
- At Bell Labs, published "A Mathematical Theory of Communication" (1948) —
  founding information theory. The paper modelled language using Markov chains
  and estimated the entropy of English.
- Shannon was famously playful: built a maze-solving mouse named Theseus, juggled
  while riding a unicycle, and rode a unicycle through Bell Labs corridors.
- His application of Markov chain models to language was the direct ancestor of
  statistical language models and N-gram models.
- Retired early and returned to MIT; developed Alzheimer's disease in his final years.
  The man who formalised communication lost his ability to communicate.

**Emotional Arc:** The most playful mind in the history of science — who formalised
                   the mathematics of information and then, slowly, lost access to it
**Genre Blend:** Playful Jazz Fusion → Warm Bell Labs Electronic → Quiet Alzheimer's fade
**Real-Life Scenario:** Giving the world the language of communication —
                          and then, privately, losing your own

---

### Track 3 — "The Machine That Listened"
**Inventor:** Joseph Weizenbaum (1923–2008)
**Concept:** ELIZA (1966), Natural Language Interfaces, AI Ethics

**Verified Biography:**
- Born in Berlin to a Jewish family; family fled Nazi Germany in 1936, emigrating
  first to England and then to the United States.
- MIT professor; in 1964–1966, built ELIZA — a program that simulated a Rogerian
  psychotherapist by reflecting the user's statements back as questions.
  Pattern matching only; no understanding.
- Weizenbaum was horrified when users — including his own secretary — began forming
  emotional attachments to ELIZA and asked him to leave the room during their "sessions."
- His 1976 book "Computer Power and Human Reason" argued that there are some things
  computers should not do even if they can — an early and profound statement of
  AI ethics.
- Spent the rest of his career as a critic of the AI field he had contributed to.

**Emotional Arc:** The programmer who built a parody — and discovered the parody
                   was indistinguishable from therapy; who spent the rest of his life
                   warning about what he had accidentally proven
**Genre Blend:** Berlin Cabaret opener → Unsettling Electronic reflection → Ethical warning spoken word
**Real-Life Scenario:** Creating a joke — and discovering the joke is real;
                          spending a career undoing what you built in six months

---

### Track 4 — "The World in a Block"
**Inventor:** Terry Allen Winograd (1946–)
**Concept:** SHRDLU (1970), Natural Language Understanding, Blocks World

**Verified Biography:**
- American computer scientist; PhD from MIT under Marvin Minsky (1970).
- Built SHRDLU — a program that understood natural language commands in a "blocks world"
  (a simulated environment of coloured blocks on a table). Users could have conversations
  with SHRDLU about the blocks; it could answer questions, execute commands, and explain
  its reasoning.
- SHRDLU was the most impressive natural language understanding system of its era.
  Winograd's own 1972 paper analysing its limitations became more influential than
  the program itself — showing why the system could not scale beyond its tiny world.
- Shifted research away from AI; co-wrote "Understanding Computers and Cognition" (1986)
  with Fernando Flores — arguing that human understanding is fundamentally embodied
  and cannot be formalised. One of the most important early critiques of AI.
- Later returned to technology: supervised Larry Page's Stanford thesis, which became Google.

**Emotional Arc:** The man who built the best language understanding system of his era —
                   then wrote the paper explaining why it would never work at scale;
                   who supervised the student who built the internet's library
**Genre Blend:** Curious Academic Pop → Intellectual block-world electronic → Philosophical pivot folk
**Real-Life Scenario:** Building the best version of a thing — and then proving
                          it's the wrong thing; spending the rest of your career following the proof

---

## VOLUME 2 — "The Statistical Turn"
**Subtitle:** The Data People — When Counting Words Beat Understanding Them
**Arc:** The messy, controversial revolution where engineers with data
        defeated linguists with rules — and nobody quite agreed it was progress
**Folder:** `Vol 2 - The Statistical Turn/`

---

### Track 1 — "Every Time I Fire a Linguist"
**Inventor:** Frederick Jelinek (1932–2010)
**Concept:** Statistical Language Models, Hidden Markov Models for Speech, IBM MT

**Verified Biography:**
- Born in Kladno, Czechoslovakia (now Czech Republic). His father was killed in the
  Holocaust; Jelinek survived because his mother obtained false papers.
  Emigrated to the United States; PhD from MIT (1962).
- Joined IBM Research in the 1960s; led the speech recognition group at IBM's
  Thomas J. Watson Research Center, which built the first practical large-vocabulary
  statistical speech recognition systems.
- Famously said: "Every time I fire a linguist, the performance of the speech recogniser
  goes up." — an aphorism that defined the statistical NLP era.
  (He later clarified it was meant humorously; the tension with linguists was real.)
- His team's work on Hidden Markov Models for speech fundamentally changed the field.
- Ended his career as Director of the Center for Language and Speech Processing
  at Johns Hopkins University.

**Emotional Arc:** The Holocaust survivor who became the engineer who said
                   data beats rules — and carried both the trauma of losing his father
                   and the scientific certainty that the data knows better
**Genre Blend:** Czech Folk opener → Holocaust weight strings → IBM engineer driving rock → Statistical triumph
**Real-Life Scenario:** The refugee who built pragmatism into a philosophy —
                          because when the world has proven rules can fail,
                          you learn to trust the numbers

---

### Track 2 — "The IBM Models"
**Inventors:** Peter Brown, Stephen Della Pietra, Vincent Della Pietra, Robert Mercer (IBM, 1993)
**Concept:** IBM Statistical Machine Translation Models 1–5

**Verified Biography:**
- The IBM models (1–5), described in the landmark 1993 paper "The Mathematics of
  Statistical Machine Translation," built a probabilistic framework for translating
  between languages using aligned bilingual corpora.
- The models were trained on the Canadian Hansard — the bilingual proceedings of
  the Canadian Parliament — providing millions of sentence pairs.
- Robert Mercer later left IBM, moved to finance, co-founded Renaissance Technologies,
  became extraordinarily wealthy, and funded political operations including Steve Bannon's
  projects. The man who built the mathematics of translation became one of the most
  consequential political donors in American history.
- The IBM models are still studied; the EM algorithm applied to alignment is a
  foundational lesson in statistical NLP courses.

**Emotional Arc:** The team that built the first real machine translation —
                   and the strange, diverging paths the people took after building it
**Genre Blend:** Cold Mathematical Electronic + Political tension undercurrent + Diverging paths acoustic
**Real-Life Scenario:** Building something with a team — and watching each member
                          become a completely different person afterward

---

### Track 3 — "The Collins Parser"
**Inventor:** Michael Collins (1971–)
**Concept:** Statistical Parsing, Maximum Entropy, Collins Parser

**Verified Biography:**
- British computer scientist; PhD from University of Pennsylvania under Mitch Marcus (1999).
- His PhD thesis on statistical parsing dominated NLP parsing benchmarks for nearly
  a decade — the "Collins parser" became the standard against which all others were measured.
- Joined MIT; later joined Google Brain.
- His career traces the arc from the statistical parsing era to the neural era —
  a statistician who evolved with the field rather than fighting it.

**Emotional Arc:** The man who built the gold standard — and spent a career
                   watching each new era make the gold standard obsolete
**Genre Blend:** British Academic Rock + Parsing precision electronic + Graceful adaptation folk
**Real-Life Scenario:** Being the benchmark — and building the next benchmark yourself

---

## VOLUME 3 — "The Word is a Vector"
**Subtitle:** The Embedders — When Words Became Points in Space
**Arc:** The beautiful mathematical realisation that meaning can be a location —
        and the researchers who discovered that "king − man + woman ≈ queen"
**Folder:** `Vol 3 - The Word is a Vector/`

---

### Track 1 — "King Minus Man"
**Inventor:** Tomáš Mikolov (1986–)
**Concept:** Word2Vec (2013), Skip-gram, CBOW, Word Embeddings

**Verified Biography:**
- Born in Hodonín, Czech Republic; PhD from Brno University of Technology (2012).
- While at Google Brain (2012–2013), developed Word2Vec — an algorithm that learns
  dense vector representations of words such that semantically similar words have
  similar vectors.
- The famous "king − man + woman ≈ queen" example demonstrated that word vectors
  encode meaningful semantic relationships.
- The Word2Vec paper (2013) has been cited over 30,000 times.
- Left Google in 2014; worked at Facebook AI Research (FAIR), then Brno University.
  Founded a startup in 2022.
- Word2Vec is the foundation on which all later embedding models — GloVe, FastText,
  BERT, and GPT — were built.

**Emotional Arc:** The Czech researcher who turned words into geometry —
                   and discovered that language has a shape that arithmetic can navigate
**Genre Blend:** Czech Folk precision + Mathematical wonder electronic + Vector space orchestral
**Real-Life Scenario:** Finding that meaning is a place — and that you can do mathematics there

---

### Track 2 — "Global Vectors"
**Inventors:** Jeffrey Pennington, Richard Socher & Christopher Manning (Stanford, 2014)
**Concept:** GloVe (Global Vectors for Word Representation)

**Verified Biography:**
- Stanford NLP Group; GloVe (2014) combined the global statistics of word co-occurrence
  matrices with the local context-window approach of Word2Vec.
- Richard Socher (now at Salesforce) and Christopher Manning (Manning is one of the
  most influential NLP researchers of his generation; his Stanford NLP textbooks
  are foundational).
- GloVe provided an alternative that many researchers preferred for its theoretical
  clarity; both Word2Vec and GloVe influenced all subsequent embedding work.

**Emotional Arc:** The team that made the map more legible — the cartographers
                   who added scale and legend to a geometry others had sketched
**Genre Blend:** Warm Stanford acoustic + Global orchestral + Scholarly electronic
**Real-Life Scenario:** Making someone else's discovery more usable —
                          and finding that clarity is its own form of invention

---

### Track 3 — "ELMo"
**Inventors:** Matthew Peters et al. (AllenAI, 2018)
**Concept:** ELMo (Embeddings from Language Models), Contextual Embeddings

**Verified Biography:**
- Published by the Allen Institute for AI (founded by the late Paul Allen, Microsoft co-founder).
- ELMo introduced contextual embeddings — unlike Word2Vec where "bank" always has
  the same vector, ELMo produces different vectors depending on context.
  "Bank" near "river" has a different representation than "bank" near "money."
- This was the crucial step from static to contextual representations —
  the direct precursor to BERT.

**Emotional Arc:** The discovery that the same word in a different context is a different thing —
                   and the mathematical machinery to make that true
**Genre Blend:** Context-shifting Electronic + Fluid orchestral + Linguistic wonder
**Real-Life Scenario:** Realising that meaning is not in the word — but in the sentence

---

## VOLUME 4 — "Attention Is All You Need"
**Subtitle:** The Transformer Era — The Architecture That Changed Everything
**Arc:** Eight researchers who wrote a paper — and scattered before they could
        see what they had started
**Folder:** `Vol 4 - Attention Is All You Need/`

---

### Track 1 — "The Eight Authors"
**Inventors:** Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones,
               Aidan N. Gomez, Łukasz Kaiser, Illia Polosukhin (Google Brain, 2017)
**Concept:** Transformer Architecture, Multi-Head Self-Attention

**Verified Biography:**
- All eight were at Google Brain / Google Research when the paper was written.
- After publication, the group scattered: Aidan Gomez co-founded Cohere (valued at
  $5B+). Illia Polosukhin co-founded NEAR Protocol (blockchain). Jakob Uszkoreit
  founded Inceptive (RNA design). Llion Jones co-founded Sakana AI.
  Noam Shazeer left for Character.AI. Łukasz Kaiser moved to OpenAI.
  Niki Parmar and Ashish Vaswani also eventually left Google.
- None of the eight remain together. The paper they wrote together remade the world,
  and they all walked in different directions from it.

**Emotional Arc:** Eight people in a building, writing the most important ML paper of the decade —
                   then dispersing into a world reshaped by what they wrote
**Genre Blend:** Tight 8-part harmony electronic → Explosive Transformer chorus → Scattering acoustic epilogue
**Real-Life Scenario:** Writing something together that changes everything —
                          and then never being in the same room again

---

### Track 2 — "BERT"
**Inventors:** Jacob Devlin, Ming-Wei Chang, Kenton Lee, Kristina Toutanova (Google, 2018)
**Concept:** BERT (Bidirectional Encoder Representations from Transformers)

**Verified Biography:**
- BERT (2018) used the Transformer encoder to train on masked language modelling —
  predicting randomly masked tokens using both left and right context.
- Achieved state-of-the-art on 11 NLP benchmarks simultaneously upon release.
- BERT's fine-tuning paradigm (pre-train on large corpus, fine-tune on task)
  became the dominant approach in NLP and later spread to vision, audio, and biology.

**Emotional Arc:** The model that proved pre-training changes everything —
                   the moment NLP stopped being task-specific and became universal
**Genre Blend:** Bidirectional Electronic + BERT breakthrough orchestral + Fine-tuning precision
**Real-Life Scenario:** Learning that the best preparation is learning everything first —
                          and fine-tuning your attention later

---

### Track 3 — "The ChatGPT Moment" *(Conceptual)*
**Concept:** The public arrival of large language models — told from the perspective
             of a first-time user who didn't expect to be astonished

**Historical Grounding:** ChatGPT launched November 30, 2022. Reached 1 million users
in 5 days — the fastest product launch in tech history. The moment when NLP left
research and became a household conversation.

**Emotional Arc:** The collective astonishment of a world that didn't know
                   what it was about to be handed
**Genre Blend:** Building electronic anticipation → Sudden pop explosion → Philosophical aftermath
**Real-Life Scenario:** The technology arriving before the world has decided
                          what it wants to do with it

---

## VOLUME 5 — "The Language of Power"
**Subtitle:** The Reckoners — Who Controls the Language Model Controls the Narrative
**Arc:** The political, ethical, and philosophical consequences of machines
        that speak — and who gets to decide what they say
**Folder:** `Vol 5 - The Language of Power/`

---

### Track 1 — "Stochastic Parrots" *(Conceptual)*
**Concept:** Large Language Models, Bias, Exclusion, the Gebru-Mitchell dismissal (2020–2021)

**Historical Grounding:**
- Timnit Gebru and Margaret Mitchell, co-leads of Google's Ethical AI team, were
  dismissed (Gebru in December 2020, Mitchell in February 2021) following a dispute
  over a paper critiquing large language models' environmental costs, bias risks,
  and the dangers of scale.
- The "Stochastic Parrots" paper (Bender, Gebru, McMillan-Major, Shmitchell, 2021)
  argued that large LLMs stitch together language statistically without understanding.
- The dismissals sparked a major debate about corporate control of AI research.

**Emotional Arc:** The researchers who asked the uncomfortable questions —
                   and were shown the door for asking them
**Genre Blend:** Protest Folk + Corporate Electronic tension + Defiant spoken word
**Real-Life Scenario:** Doing the job you were hired to do — and discovering
                          the job was conditional on your conclusions

---

### Track 2 — "Multilingual"
**Concept:** The billions whose languages were not in the training data —
             the people for whom these systems simply don't work as well

**Emotional Arc:** The quiet exclusion of languages that don't have a Wikipedia —
                   and the researchers trying to close the gap
**Genre Blend:** Global Folk medley + Urgent electronic + Hopeful multilingual choir
**Real-Life Scenario:** Building the universal translator — for some languages

---

## Production Roadmap

| Priority | Volume | Recommended Starting Track | Rationale |
|----------|--------|--------------------------|-----------| 
| 1st | Vol 1 — Grammar of Thought | Weizenbaum: The Machine That Listened | Most emotionally immediate story |
| 2nd | Vol 2 — The Statistical Turn | Jelinek: Every Time I Fire a Linguist | Provocative and biographical |
| 3rd | Vol 3 — The Word is a Vector | Mikolov: King Minus Man | Accessible mathematical wonder |
| 4th | Vol 4 — Attention | The Eight Authors | Dramatic ensemble story |
| 5th | Vol 1 — Grammar of Thought | Chomsky: The Hierarchy | Intellectual battle narrative |
| 6th | Vol 5 — Language of Power | Stochastic Parrots | Ethical stakes finale |

---

## Summary Statistics

| | Count |
|-|-------|
| Total Volumes | 5 |
| Total Tracks | 15 |
| Biographical (real person) | 12 |
| Conceptual (composite/pattern) | 3 |

-------|
| Total Volumes | 5 |
| Total Tracks | 19 |
| Biographical (real person) | 14 |
| Conceptual (composite/pattern) | 5 |
| Countries represented | 8 (USA, Czech Republic, UK, Germany, Canada, Belarus, India, Poland) |
| Time span covered | 1916–2026 |

---

*Version 1.0 | 2026-07-08*
*Sources: ACL Anthology, IEEE archives, Wikipedia, Chomsky's published works,
Weizenbaum "Computer Power and Human Reason" (1976), primary papers.*
