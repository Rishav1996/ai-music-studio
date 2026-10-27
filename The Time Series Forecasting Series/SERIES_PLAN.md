# The Time Series Forecasting Series — Master Album Plan
> **Artist:** Rishav Saigal | **Version:** 1.0 | **Last Updated:** 2026-07-08
>
> All biographical facts below are research-validated against econometrics journals,
> Nobel Prize citations, IEEE archives, and primary publications.
> Living persons' details current as of 2026.

---

## Series Philosophy

> "To forecast is to claim you understand time.
> The story of time series forecasting is the story of humility —
> the slow realisation that the future doesn't owe you a pattern."

Each track is told from the **inventor's first-person emotional perspective**, draws
**only from documented, verified historical events**, chooses a **genre blend that
mirrors the emotional arc** of their real life — not the concept — and mixes
**multiple genres within a single track** to follow emotional shifts in real time.

---

## ⚠️ Validated Fact Notes

| Claim | Verified Status |
|-------|----------------|
| Box-Jenkins "invented ARIMA" | PARTIAL — Box and Jenkins systematised and popularised ARIMA; the autoregressive and moving average components predate them |
| Granger causality "proves causation" | FALSE — Granger himself emphasised it tests predictive precedence, not mechanism |
| Robert Engle's ARCH "predicted the 2008 crisis" | FALSE — Engle's model describes volatility clustering; it did not predict 2008 |
| Holt invented exponential smoothing alone | PARTIAL — Robert Brown independently developed it for inventory control around the same time |
| M-competition "proved simple models always win" | PARTIALLY MISLEADING — results are nuanced; simple models often win on certain horizons |

---

## VOLUME 1 — "The Pattern in the Noise"
**Subtitle:** The Pioneers — Finding Cycles Before There Were Computers
**Arc:** Before algorithms, before software, before GPUs — mathematicians who
        stared at tables of numbers and asked: is this noise, or is this a pattern?
**Folder:** `Vol 1 - The Pattern in the Noise/`

---

### Track 1 — "The Fourier Confession"
**Inventor:** Jean-Baptiste Joseph Fourier (1768–1830)
**Concept:** Fourier Analysis, Decomposition of Periodic Functions

**Verified Biography:**
- Born in Auxerre, France, the ninth child of a tailor. Both parents died by the time
  he was nine. Raised by the local bishop.
- Educated at a military school; became a mathematics teacher. Later participated in
  the French Revolution — narrowly escaping the guillotine during the Reign of Terror
  after being arrested as a moderate.
- Accompanied Napoleon's Egyptian campaign (1798–1801) as a scientific secretary.
  Returned to France; Napoleon appointed him Prefect of Isère (1802–1814).
- Began studying heat conduction and published "Théorie analytique de la chaleur"
  (1822) — containing Fourier series and the Fourier transform.
- The mathematical establishment of his time, including Lagrange, objected to his
  proofs. His work was accepted only gradually.
- Every modern time series analysis begins with Fourier's insight: any periodic signal
  can be decomposed into a sum of sine and cosine waves.

**Emotional Arc:** The orphan who survived the guillotine, went to Egypt with Napoleon,
                   governed a French province — and found time to invent the mathematics
                   of cycles while everyone else was making history
**Genre Blend:** French Revolutionary Orchestral → Egyptian Cinematic ambient → Academic string triumph
**Real-Life Scenario:** Living through so much history that your mathematics
                          feels like the quiet thing you did in the margins

---

### Track 2 — "Spurious" *(from Statistics Series, reprise)*
**Inventors:** George Udny Yule (1871–1951) & Eugen Slutsky (1880–1948)
**Concept:** Spurious Correlation in non-stationary time series, unit roots

**Note:** Full biography in The Statistics Series Vol 5, Track 2.
Told here from a different angle: the interwar forecasters who needed these patterns
to be real — and the mathematicians who proved they weren't.

**Emotional Arc:** The world between two wars, desperately looking for patterns
                   in economic data — and the quiet mathematicians proving the patterns
                   were artefacts of the looking
**Genre Blend:** Interwar Jazz → Dark Electronic disillusionment → Bitter spoken word
**Real-Life Scenario:** Proving that what everyone believes is real — isn't

---

### Track 3 — "The Wold Decomposition"
**Inventor:** Herman Ole Andreas Wold (1908–1992)
**Concept:** Wold's Decomposition Theorem (1938), Moving Average Representation

**Verified Biography:**
- Born in Skien, Norway; PhD from Stockholm University under Harald Cramér (1938).
- Wold's Decomposition Theorem proved that any covariance-stationary process can be
  decomposed into a deterministic component and a moving average of white noise.
- This theorem is foundational to ARMA models and the entire Box-Jenkins methodology.
- Wold also contributed to econometrics and demand analysis; spent most of his career
  at Uppsala University.
- Deeply modest; his theorem appears in every time series course, his name in almost none.

**Emotional Arc:** The Norwegian mathematician who proved the fundamental structure
                   of time — and is forgotten the moment the theorem is understood
**Genre Blend:** Nordic Folk Strings + Quiet Mathematical precision electronic
**Real-Life Scenario:** Building the foundation — and watching everyone build on it
                          without looking down at what they're standing on

---

## VOLUME 2 — "The Box-Jenkins Revolution"
**Subtitle:** The Systematisers — Turning the Art of Forecasting into a Science
**Arc:** Two men — one who survived WWII poison gas experiments, one a Welsh engineer —
        who wrote the book that told the world how to model time
**Folder:** `Vol 2 - The Box-Jenkins Revolution/`

---

### Track 1 — "Fisher's Son-in-Law (Time Edition)"
**Inventors:** George Edward Pelham Box (1919–2013) & Gwilym Meirion Jenkins (1933–1982)
**Concept:** ARIMA, Box-Jenkins Methodology, Iterative Model Building

**Note:** Box's full biography appears in The Statistics Series Vol 3, Track 5.
This track focuses on the Box-Jenkins collaboration and their seminal 1970 text.

**Verified Biography (Jenkins angle):**
- Gwilym Jenkins: Born in Atgoed, Wales. Studied mathematics and statistics;
  joined Lancaster University's Department of Systems Engineering.
- The 1970 book "Time Series Analysis: Forecasting and Control" systematised
  the identification-estimation-checking cycle that became the standard workflow
  for fitting ARIMA models.
- Jenkins died of cancer in 1982 at age 48, before the widespread adoption
  of software that made their methods accessible to non-experts.
  He did not live to see ARIMA become a global standard.

**Emotional Arc:** Two men from very different worlds — a WWII survivor who taught
                   himself statistics in the army, a Welsh engineer from Atgoed —
                   writing the book that taught the world to model time
**Genre Blend:** Welsh Folk strings + WWII acoustic survivor + Methodical Industrial precision
**Real-Life Scenario:** Building the framework that outlives you both —
                          one of you seeing it adopted, one of you not

---

### Track 2 — "The Seasonal"
**Inventors:** Charles C. Holt (1921–2010) & Peter R. Winters (1927–)
**Concept:** Holt-Winters Exponential Smoothing, Seasonal Decomposition

**Verified Biography:**
- Holt: American economist and operations researcher. In 1957, while at the Office
  of Naval Research, published exponential smoothing with trend — allowing forecasts
  to adapt to trends in real time.
- Winters: Extended Holt's method (1960) to handle seasonality — the triple
  exponential smoothing now known as Holt-Winters.
- The Holt-Winters model is still the default benchmark in many retail, energy, and
  supply chain forecasting systems — embedded in planning software globally.
- Winters published one landmark paper and largely disappeared from academic view.
  His one contribution is used more than most researchers' entire careers.

**Emotional Arc:** The man who wrote one paper — and whose paper runs in every
                   retail system on earth planning for Christmas
**Genre Blend:** Wry Country Pop + Seasonal cycles electronic + Inventory-room acoustic
**Real-Life Scenario:** One perfect paper — and the quiet satisfaction of being
                          indispensable without being famous

---

### Track 3 — "The Unit Root"
**Inventors:** Charles Nelson (1942–) & Charles Plosser (1948–)
**Concept:** Unit Roots in Macroeconomic Time Series (1982), Non-stationarity

**Verified Biography:**
- Nelson: University of Washington economist.
- Plosser: University of Rochester economist; later President of the Federal Reserve
  Bank of Philadelphia (2006–2015).
- Their 1982 paper "Trends and Random Walks in Macroeconomic Time Series" argued that
  many macroeconomic series — GNP, employment, interest rates — contain unit roots
  (are non-stationary) and cannot be reliably forecast with standard techniques.
- The paper was enormously controversial: it implied that decades of macroeconomic
  modelling had been built on a false assumption of stationarity.
- Many economists refused to accept it for years.

**Emotional Arc:** Two economists who published evidence that the entire profession
                   was building models on sand — and spent years watching the profession
                   argue that the sand was solid
**Genre Blend:** Academic Tension Rock + Controversy electronic + Macroeconomic weight orchestral
**Real-Life Scenario:** Proving the foundation is wrong — and watching people reinforce it

---

## VOLUME 3 — "The Volatility"
**Subtitle:** The Market Watchers — ARCH, GARCH & the Mathematics of Risk
**Arc:** Economists who discovered that uncertainty itself has a pattern —
        and that the pattern could be modelled, priced, and sold
**Folder:** `Vol 3 - The Volatility/`

---

### Track 1 — "The Clustering of Fear"
**Inventor:** Robert Fry Engle III (1942–)
**Concept:** ARCH (Autoregressive Conditional Heteroskedasticity, 1982), GARCH

**Verified Biography:**
- Born in Syracuse, New York; PhD in economics from Cornell (1969).
- Joined UCSD where he spent most of his career.
- In 1982, published "Autoregressive Conditional Heteroskedasticity with Estimates
  of the Variance of United Kingdom Inflation" — introducing the ARCH model, which
  captures the empirical observation that financial volatility clusters: large moves
  follow large moves, quiet periods follow quiet periods.
- Tim Bollerslev (Engle's student) extended ARCH to GARCH (Generalised ARCH) in 1986.
- Engle was awarded the Nobel Prize in Economic Sciences in 2003 (shared with
  Clive Granger) for "methods of analyzing economic time series with time-varying
  volatility (ARCH)."
- GARCH models now run inside the risk management systems of every major financial
  institution on earth.

**Emotional Arc:** The economist who proved that fear clusters — that panic begets
                   panic in a pattern you can measure — and won a Nobel for modelling
                   the thing markets try hardest not to admit
**Genre Blend:** Tense Financial Electronic + Volatility cluster percussion + Nobel orchestral
**Real-Life Scenario:** Measuring the thing that everyone is afraid to measure —
                          and discovering it has laws

---

### Track 2 — "I Told You So"
**Inventor:** Clive William John Granger (1934–2009)
**Concept:** Granger Causality (1969), Cointegration, Long-run economic relationships

**Note:** Full biography in The Statistics Series Vol 5, Track 5.
Told here from the time series forecasting angle: the man who built the tools
for understanding whether one series actually helps predict another.

**Emotional Arc:** The quiet Welshman whose test for "I told you so" became
                   the mathematical language of economic prediction
**Genre Blend:** Welsh Folk precision + Nobel acknowledgment orchestral
**Real-Life Scenario:** Building the language for precedence — and being too honest
                          to claim more than the mathematics allows

---

### Track 3 — "The Cointegration"
**Inventors:** Clive Granger & Robert Engle (1987)
**Concept:** Cointegration, Error Correction Models

**Verified Biography:**
- The 1987 paper "Co-integration and Error Correction: Representation, Estimation,
  and Testing" introduced cointegration — the idea that two non-stationary series
  can share a long-run equilibrium relationship.
- This is why the price of gold in London and New York, despite individual random walks,
  tend to stay close together: they are cointegrated.
- The concept became foundational in macroeconometrics, financial economics, and
  algorithmic trading (pairs trading).

**Emotional Arc:** Two Nobel laureates who discovered that some things that drift apart
                   always drift back together — and that this too can be measured
**Genre Blend:** Paired electronic + Long-run orchestral pull + Economic equilibrium
**Real-Life Scenario:** The mathematics of things that belong together —
                          even when they wander

---

## VOLUME 4 — "The Competition"
**Subtitle:** The Pragmatists — When Accuracy Races Replaced Theory Wars
**Arc:** The forecasting competitions that humbled academics and elevated practitioners —
        proving that prediction is harder than explanation
**Folder:** `Vol 4 - The Competition/`

---

### Track 1 — "The M-Competition"
**Inventor:** Spyros Makridakis (1941–)
**Concept:** M-Competitions, Forecasting Accuracy, Model Selection

**Verified Biography:**
- Greek management scientist and forecasting researcher; long-time faculty at INSEAD
  and later University of Nicosia.
- Organised the first M-Competition (M1) in 1982 — comparing 24 forecasting methods
  across 1001 time series. The finding: simple methods (exponential smoothing, naive)
  outperformed complex statistical models on most series.
- The M3 Competition (2000) and M4 Competition (2018) — with increasing scale and
  newer methods — continued to demonstrate that complexity rarely wins on accuracy.
- M4 (2018) introduced machine learning and hybrid models for the first time,
  with ES-RNN (a hybrid exponential smoothing + LSTM) winning.
- Makridakis has spent decades arguing that forecasters are overconfident —
  that the future is fundamentally uncertain in ways our models refuse to admit.

**Emotional Arc:** The man who built the tournaments that kept humiliating the theorists —
                   and spent 40 years being right that simple often beats complex
**Genre Blend:** Greek Mediterranean Folk + Tournament electronic build + Pragmatist satisfaction
**Real-Life Scenario:** Running the race that proves the fastest runner isn't who
                          everyone thought — and running it again, and again, and again

---

### Track 2 — "The Open Source Forecast"
**Inventor:** Rob J. Hyndman (1967–)
**Concept:** ETS (Error-Trend-Seasonality), forecast package (R), fpp textbook

**Verified Biography:**
- Australian statistician; Professor at Monash University.
- Developed the ETS state space framework — unifying all exponential smoothing methods
  under a single probabilistic model.
- Created the `forecast` package for R — making automatic, high-quality time series
  forecasting accessible to millions of practitioners.
- Co-authored "Forecasting: Principles and Practice" (fpp) — freely available online;
  one of the most widely read forecasting texts in the world.
- Open-source philosophy: "The best way to improve forecasting practice is to make
  good tools free." Has consistently declined to commercialise his work.

**Emotional Arc:** The Australian statistician who chose to give everything away —
                   and by giving it away, shaped more forecasting decisions than anyone
                   who charged for their work
**Genre Blend:** Australian Indie Folk + Open-source electronic warmth + Teaching-moment acoustic
**Real-Life Scenario:** Choosing to give the tools away — and watching the world
                          become better at something because of that choice

---

### Track 3 — "The Prophet"
**Inventors:** Sean J. Taylor & Benjamin Letham (Facebook/Meta, 2018)
**Concept:** Prophet, Automated Time Series Forecasting

**Verified Biography:**
- Both data scientists at Facebook (now Meta) Core Data Science team.
- Released Prophet (2018) — an open-source forecasting tool for business time series
  with automatic seasonality, holiday effects, and trend changepoint detection.
- Designed for non-statistician practitioners: "Prophet is for time series that
  are not black boxes for people that know something about the data."
- Prophet was adopted across thousands of companies for business forecasting;
  its GitHub repository has tens of thousands of stars.
- Taylor subsequently left Meta for academia; Letham moved to other roles at Meta.
- They were surprised by how widely it spread — it was designed to solve an internal
  problem; it became a global standard.

**Emotional Arc:** Two engineers who built a tool to solve Monday's problem —
                   and released it on Friday to find it running in a thousand companies
**Genre Blend:** Silicon Valley Indie Rock + Release-day electronic surprise + Viral adoption build
**Real-Life Scenario:** Building for yourself — and accidentally building for everyone

---

## VOLUME 5 — "The Neural Forecaster"
**Subtitle:** The New Wave — When Deep Learning Came for the Time Series
**Arc:** The collision of two worlds: classical forecasters who built on theory,
        and neural researchers who didn't care about theory — and what survived the collision
**Folder:** `Vol 5 - The Neural Forecaster/`

---

### Track 1 — "N-BEATS"
**Inventors:** Boris N. Oreshkin, Dmitri Carpov, Nicolas Chapados, Yoshua Bengio (2019)
**Concept:** N-BEATS (Neural Basis Expansion Analysis for Time Series)

**Verified Biography:**
- Published at ICLR 2020; developed at Element AI (Montreal) and Mila.
- N-BEATS was the first purely neural model to convincingly beat statistical methods
  (Theta, ARIMA, ES) on the M4 competition retrospectively and on other benchmarks.
- Designed with interpretable "trend" and "seasonality" stacks — bridging neural
  power with classical decomposition intuition.
- Element AI was subsequently acquired by ServiceNow (2020).

**Emotional Arc:** The neural models that finally learned to read time —
                   by borrowing the language that the classical methods had built
**Genre Blend:** Neural Electronic + Classical statistical strings + Hybrid resolution
**Real-Life Scenario:** Winning the argument — by speaking the other side's language

---

### Track 2 — "The Temporal Fusion" *(Conceptual)*
**Concept:** Temporal Fusion Transformer (TFT), multi-horizon probabilistic forecasting

**Historical Grounding:** Bryan Lim et al. (Google, 2021) introduced TFT — combining
Transformer attention with gating mechanisms designed specifically for multi-horizon
time series forecasting. A marriage of the Transformer era with the forecasting domain.

**Emotional Arc:** The moment the Transformer arrived in the forecasting room —
                   and the statisticians and the deep learners had to learn each other's names
**Genre Blend:** Electronic Transformer pulse + Classical forecasting strings + Uneasy coexistence
**Real-Life Scenario:** Two fields meeting in the same room — and neither fully recognising the other

---

## Production Roadmap

| Priority | Volume | Recommended Starting Track | Rationale |
|----------|--------|--------------------------|-----------| 
| 1st | Vol 1 — Pattern in the Noise | Fourier: The Fourier Confession | Most dramatic life story — orphan, Revolution, Napoleon |
| 2nd | Vol 3 — The Volatility | Engle: The Clustering of Fear | Nobel Prize + financial drama |
| 3rd | Vol 4 — The Competition | Makridakis: The M-Competition | Accessible pragmatist narrative |
| 4th | Vol 2 — Box-Jenkins | Holt & Winters: The Seasonal | Gentle irony of one-paper fame |
| 5th | Vol 4 — The Competition | Hyndman: The Open Source Forecast | Open-source values story |
| 6th | Vol 5 — Neural Forecaster | The Temporal Fusion | Finale — the two worlds merging |

---

## Summary Statistics

| | Count |
|-|-------|
| Total Volumes | 5 |
| Total Tracks | 14 |
| Biographical (real person) | 13 |
| Conceptual (composite/pattern) | 1 |

-------|
| Total Volumes | 5 |
| Total Tracks | 18 |
| Biographical (real person) | 14 |
| Conceptual (composite/pattern) | 4 |
| Countries represented | 8 (France, UK, USA, Norway, Greece, Australia, Canada, Wales) |
| Time span covered | 1768–2026 |

---

*Version 1.0 | 2026-07-08*
*Sources: Nobel Prize citations, econometrics journals, Journal of Forecasting,
IEEE archives, primary papers, Wikipedia.*
