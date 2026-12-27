---
name: lyrics-creator
description: Framework for writing dynamically adapted, structured, and rhythmically optimized lyrics about statistics and inventors.
---

# Biographical & Educational Lyrics Creation Framework (lyrics-creator)

## Pipeline Position & Handoff
- **Phase:** `Phase 1` (Script & Lyrics Writing)
- **Entry Gate:** Explicit user request for target track/volume + verified entry in `SERIES_PLAN.md` (and optional `Phase 0` analytics brief)
- **Exit Gate:** `LYRICS.md` written using the approved 5-genre palette and musical-first standard
- **Next Phase Handoff:** `Phase 2` (User generates audio in Google Flow Music & shares `.mp3`/`.wav` + Flow Music URL) → `Phase 3` (`audio_timeline.json`) → `Phase 4` [`lyrics-to-hyperframes-video`](../lyrics-to-hyperframes-video/SKILL.md) *(or optional Phase 4A provisional storyboard directly from `LYRICS.md`)*

This skill establishes a repeatable, advanced songwriting framework for writing song lyrics that blend historical biography, deep human emotion, and rigorous mathematical teaching, optimized for AI music generation.

---

## 1. The Dynamic Adaptation Principle

Before writing any lyrics, the agent **MUST** locate the target track in the project's master plan (e.g., [`SERIES_PLAN.md`](../../../The%20Statistics%20Series/SERIES_PLAN.md)). The lyric script must be custom-tailored to the target track's unique parameters:

*   **Historical Fidelity**: Draw story beats *only* from the target track's *Verified Biography* and the `Fact Corrections` table. Never invent or hallucinate historical details.
*   **Genre-Driven Structure**: Adapt the musical structure to match the target *Genre Blend*:
    *   **High-Energy / Heavy (Metal, Rock, Cyberpunk)**: Integrate a `[Pre-Chorus]` (the "lift") to build tension, fast-tempo rhythmic verses, and structural instrumentals like `[Guitar Solo]`, `[Build]`, or `[Drop]`.
    *   **Melodic / Spacious (Baroque Pop, Folk, Piano Ballad)**: Use a classic structure, spacious stanzas, and acoustic/orchestral cues (e.g., `[Chamber Strings Interlude]`). Avoid overly dense word lists.
*   **Theme & Emotional Arc**: Align the narrative perspective (always first-person) with the track's defined *Emotional Arc* and *Real-Life Scenario*.

---

## 2. Advanced Songwriting Mechanics

To write professional-grade lyrics, follow these rhythmic and phonetic guidelines:

### Rhythmic Cadence & Meter
*   **Syllable Matching**: Corresponding lines across stanzas (e.g., Line 1 of Verse 1 and Line 1 of Verse 2) should have similar syllable counts (typically within 1-2 syllables). This ensures the AI engine fits them to a natural musical rhythm.
*   **Downbeat Stress**: Align the natural vocal stresses of the words with the musical downbeats. Read the lines aloud to a steady tempo.
*   **Word Density Control**: Avoid cramming too many multi-syllabic statistical terms into a single line. Distribute complex terminology evenly to allow the singer "room to breathe," unless designing a rapid hip-hop/rap section.

### Rhyme Theory & Phrasing
*   **Rhyme Variety**: Avoid predictable, repetitive perfect rhymes (AABB). Use a mix of ABAB, ABCB, or AAAX (unbalanced) patterns.
*   **Slant & Family Rhymes**: Use slant/near rhymes (e.g., *mean / screen*, *trend / end*, *line / align*) or family rhymes to allow for more natural, sophisticated scientific and emotional vocabulary.
*   **Internal Rhymes & Assonance**: Incorporate internal rhymes and assonance (matching vowel sounds) within lines to increase rhythmic velocity, especially in rap-heavy or fast-tempo sections.

### Phonetics & Singability
*   **Chorus Vowel Selection**: Sustained notes at the end of chorus lines should end on open, singable vowels (e.g., long "o", "a", "e" sounds) rather than harsh closed consonants (like "t", "k", "p") which choke the vocal delivery.

---

## 3. Pedagogical Lyric Integration (The "Formula-to-Flow" Method)

In the educational sections (typically Verse 3 / Application), do not speak in vague generalities. Convert abstract equations into rhythmic, precise lyrics using this three-step method:

1.  **The Analogy**: Anchor the mathematical concept to a physical or emotional state (e.g., representing the Normal Distribution as a balance of nature's imprecision).
2.  **The Operation**: Describe the computation sequentially using active verbs (e.g., "Subtract the mean from every point, square those differences, then sum the squares...").
3.  **The Application**: Explicitly detail *how, where, and when* the tool operates under real-world constraints (e.g., "Use it in regression models to separate the signal from the drift").

---

## 4. AI Bracket Prompting & Tags (Flow Music / Suno / Udio)

AI music engines parse bracketed tags `[ ]` to structure the arrangement and vocal styles. Format the scripts using these conventions:

*   **Structure Tags**: Place tags on their own lines.
    *   `[Intro]`, `[Verse 1]`, `[Pre-Chorus]` (the tension lift), `[Chorus]`, `[Post-Chorus]` (rhythmic hook or vocal tag), `[Bridge]`, `[Outro]`.
*   **Dynamic Vocal Cues**: Direct the vocal style in the tag.
    *   *Example:* `[Chorus: soaring, anthemic, stacked harmonies]` or `[Verse 2: rapid rap delivery, gritty tone]`.
*   **Dynamic Instrumental Cues**: Inject spacing for the instrumentation to breathe.
    *   *Example:* `[Guitar Solo: soaring, high-gain]`, `[Drop]`, `[Synth Breakdown]`, `[Outro: fade out]`.
*   **Backing Vocals**: Place background harmonies, echoes, or call-and-response vocals in `(parentheses)` next to or below the main lyrics.

---

## 5. Storytelling Principles (Default House Style — apply to every track)

These four principles are the confirmed house standard for what makes a lyric *land*. Apply them by default unless the user asks otherwise:

1. **Clear chronological arc.** Tell the life like a short film with a beginning, middle, and end the listener can follow on first pass — young/origin → the turning point → the consequence → the ending. The listener should always know *where they are* in the subject's life. Do not fragment the timeline or jump around unless the user explicitly wants that.
2. **Vivid but clear language.** Use concrete images and real feeling in everyday words. It should be understandable on first listen, with nothing the listener has to re-read to parse. Favor a memorable, plain turn of phrase over dense literary metaphor. If a line needs decoding, rewrite it.
3. **Math kept, but as *feeling* (not a lecture).** Keep the concept (via the Formula-to-Flow method, Section 3) but express it *through the subject's emotion and story* — never as a classroom explanation. Translate the equation into a felt human metaphor. *Example that works (Expected Value + combinatorics):* "take what might happen, times how likely it comes — that's all a life really is, one long column of maybes, and you weigh every one by the odds that it's true." Avoid textbook framings like "Let us write down the math of the expected state…".
4. **One clear emotional spine.** Every song hangs on a single human dilemma or tension (e.g. *faith vs. reason*, *ambition vs. cost*, *the secret carried*). State that tension plainly in the **chorus hook** so it recurs as the emotional question of the whole song. *Example hook:* "Do I follow the proof, or follow the flame? God, or the numbers — they don't feel the same."

**Worked reference:** "The Night of Fire" (Pascal) —
`The Statistics Series/Vol 1 - The Foundation/05 - The Night of Fire/LYRICS.md` is the
canonical example of all four principles applied together.

---

## 6. New-Generation Musical-First & Danceable Standard (Mandatory from Vol 4 Onward)

Starting with **The Statistics Series — Volume 4** and applying permanently to **all future music across every series**, lyrics must prioritize **musicality, groove, danceability, and future-forward energy** over dense word count.

1. **Less Lyrics, More Music (The Breathing-Room Rule):**
   * **Line Length:** Target **5–9 syllables per line**. Never write 12–16 syllable rhyming textbook couplets.
   * **Stanza Budget:** Keep verses to **4–6 short lines** (not 12-line walls of text) and choruses to **4 punchy, infectious hook lines**.
   * **Zero Spoken-Word Prose Intros:** Never write multi-line spoken exposition in `[Intro]`. Use instrumental mood cues and optional short vocal hooks/chops (e.g., `[Intro: pulsing synth bass, 8 bars, filtered vocal chop]`).
   * **Mandatory Dance & Groove Space:** Every track **must** include dedicated instrumental sections so the music breathes and listeners can dance:
     * `[Pre-Chorus: snare build, rising synth]` (2–4 short lines max)
     * `[Drop: driving bassline, euphoric synth lead, vocal chops]` (Pure instrumental or 1–2 word rhythmic chant)
     * `[Dance Break]` / `[Instrumental Groove]`
2. **Groove-to-Flow (Compact Storytelling + Math as Feeling):**
   * Tell the chronological story in **razor-sharp snapshots** (1–2 concrete images per verse) instead of lengthy biography recitations.
   * Express the mathematical insight in **4 tight, rhythmic, felt lines** in Verse 3/Bridge — never a classroom lecture.
3. **New-Generation Sonic Palette (Within the 5 Approved Genres):**
   * Strictly use the 5 approved genres (**EDM, Pop, Rock, R&B/Soul, Country**) expressed through **modern, playlist-ready, future-thinking sub-styles** (e.g., Melodic House, Future Bass, Dark Nu-Disco, Afro-House, Synth-Pop, Alt-Pop, Driving Synth-Rock, Future R&B, Modern Pop-Country Crossover).
   * Always specify a **danceable BPM & groove pocket** in the genre header and bracket tags (e.g., `114–128 BPM`, `four-on-the-floor`, `bouncy sub-bass`, `sidechained synth pads`).
4. **Future-Thinking Resonance:**
   * Connect the historical story subtly to tomorrow's world (AI, simulation, updating truth, decision-making) so every track feels built for the next generation.

---

## Reference Template

```markdown
# [Song Title]
**Inventor:** [Name] ([Birth]–[Death])
**Album:** [Album Name]
**Statistics Topics:** [Topic 1] · [Topic 2]
**Genre:** [New-Gen Blend from 5-Genre Palette + BPM / Groove]
**Theme:** [One-sentence summary (adapted from SERIES_PLAN.md)]

---

## NARRATIVE STRUCTURE

| Section | Story Beat (Compact & Musical-First) |
|---------|--------------------------------------|
| Intro | Instrumental groove + atmosphere (no prose monologue) |
| Verse 1 (Backstory) | 4–6 punchy lines: origin & human tension |
| Pre-Chorus | 2–4 short lines: rising tension & beat build |
| Chorus | 4 infectious hook lines: emotional spine + open vowels |
| Drop / Dance Break | Pure instrumental groove + optional 1–2 word vocal chop |
| Verse 2 (Discovery) | 4–6 punchy lines: the turning point |
| Pre-Chorus | 2–4 short lines: rising tension |
| Chorus | Repeated emotional hook |
| Drop / Dance Break | Full-energy instrumental drop |
| Verse 3 (Groove-to-Flow) | 4–6 rhythmic lines: math as felt metaphor & future link |
| Chorus | Final anthemic hook |
| Bridge | 2–4 minimal lines: reflective breakdown |
| Outro | Danceable fade / lingering vocal hook |

---

[Intro]
(Tone: [Pulsing synth bass, 8 bars, crisp percussion, no prose speech])

[Verse 1: Backstory]
(Tone: [Groovy, intimate, rhythmic pocket])
[4-6 short lines, 5-9 syllables each]

[Pre-Chorus]
(Tone: [Snare roll build, rising synth tension])
[2-4 short lines]

[Chorus]
(Tone: [Infectious, danceable, soaring hook, open vowels])
[4 punchy hook lines]

[Drop]
(Tone: [Driving bassline, synth lead, rhythmic vocal chops — let the music breathe])
(Optional 1-2 word chant)

[Verse 2: Discovery]
(Tone: [Groovy, rhythmic, syllable-matched to Verse 1])
[4-6 short lines]

[Pre-Chorus]
(Tone: [Snare roll build, rising tension])
[2-4 short lines]

[Chorus]
(Tone: [Infectious, danceable, full energy])
[4 punchy hook lines]

[Dance Break]
(Tone: [Instrumental groove, bassline & synth interplay])

[Verse 3: Groove-to-Flow]
(Tone: [Rhythmic, felt mathematical metaphor])
[4-6 tight lines]

[Chorus]
(Tone: [Anthemic peak])
[4 punchy hook lines]

[Bridge]
(Tone: [Half-time breakdown, atmospheric pads])
[2-4 minimal lines]

[Outro]
(Tone: [Hypnotic groove fade out, lingering vocal hook])
```
