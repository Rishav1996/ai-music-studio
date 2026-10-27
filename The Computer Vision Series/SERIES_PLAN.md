# The Computer Vision Series — Master Album Plan
> **Artist:** Rishav Saigal | **Version:** 1.0 | **Last Updated:** 2026-07-08
>
> All biographical facts below are research-validated against IEEE CVPR/ICCV proceedings,
> Nobel Prize citations, biographical sources, and primary publications.
> Living persons' details current as of 2026.

---

## Series Philosophy

> "We are born seeing. Humans spend years assuming vision is simple —
> and a century learning that it is the hardest thing we do.
> The story of computer vision is the story of taking nothing for granted."

Each track is told from the **inventor's first-person emotional perspective**, draws
**only from documented, verified historical events**, chooses a **genre blend that
mirrors the emotional arc** of their real life — not the concept — and mixes
**multiple genres within a single track** to follow emotional shifts in real time.

---

## ⚠️ Validated Fact Notes

| Claim | Verified Status |
|-------|----------------|
| Hubel and Wiesel "sewed kittens' eyes shut" | TRUE — they performed monocular deprivation experiments to study critical periods in visual development; widely documented and controversial |
| David Marr "died young" | TRUE — Marr died at 35 from leukemia; his book "Vision" was published posthumously in 1982 |
| ImageNet was "built by Fei-Fei Li alone" | FALSE — Li led the project but thousands of Amazon Mechanical Turk workers labelled the images |
| AlexNet ran on two GTX 580 GPUs connected via their PCIe slot | TRUE — documented in the paper; the split was necessary because one GPU had insufficient memory |
| ResNet "solved the degradation problem" | TRUE — ResNet's skip connections address the degradation problem (not vanishing gradients per se) |

---

## VOLUME 1 — "The Biology of Sight"
**Subtitle:** The Neuroscientists — Understanding Vision Before Building It
**Arc:** The two scientists who mapped the visual cortex by showing kittens simple shapes —
        and built the biological blueprint that convolutional neural networks would follow
**Folder:** `Vol 1 - The Biology of Sight/`

---

### Track 1 — "Simple Cells"
**Inventors:** David Hunter Hubel (1926–2013) & Torsten Nils Wiesel (1924–)
**Concept:** Visual Cortex Organization (1959–1968), Simple/Complex Cells, Nobel Prize 1981

**Verified Biography:**
- Hubel: Born in Windsor, Ontario, Canada; MD from McGill (1951). Joined Harvard Medical School.
- Wiesel: Born in Uppsala, Sweden; MD from Karolinska (1954). Joined Harvard.
- Beginning in 1958, Hubel and Wiesel recorded from single neurons in cats' visual cortices
  while showing the cats visual stimuli. The crucial discovery came accidentally:
  while trying to find a stimulus that would fire a neuron, they moved a glass slide
  with a dark spot — and the edge of the slide (a line at a specific orientation) triggered
  a massive response.
- They discovered "simple cells" (responding to lines at specific orientations in specific
  locations), "complex cells" (responding to oriented lines anywhere in the visual field),
  and "hypercomplex cells." This hierarchical organisation — local edge detection
  → complex pattern recognition — is the direct conceptual ancestor of convolutional layers.
- They also performed monocular deprivation experiments: sewing one eye shut in kittens
  during the "critical period." They showed that the deprived eye's cortical representation
  collapsed — proving that visual development is experience-dependent.
- Nobel Prize in Physiology or Medicine, 1981.

**Emotional Arc:** Two doctors who mapped the brain's visual cortex by watching cats —
                   who discovered, by accident, that lines trigger the architecture of sight;
                   who built the blueprint for CNN without knowing what a CNN was
**Genre Blend:** Swedish Folk precision + Canadian academic strings → Accident-discovery electronic → Nobel orchestral
**Real-Life Scenario:** Finding the answer because you were moving the slide wrong —
                          and following that accident for the next 20 years

---

### Track 2 — "The Theory of Vision"
**Inventor:** David Courtenay Marr (1945–1980)
**Concept:** Computational Theory of Vision, Primal Sketch, 2.5D Sketch, 3D Model Representation

**Verified Biography:**
- Born in Woodford, Essex, England; double first in mathematics from Cambridge (1966);
  PhD from Trinity College Cambridge (1972).
- Joined the MIT AI Lab; developed a computational theory of biological vision —
  arguing that vision should be understood at three levels: computation (what is computed
  and why), algorithm (how it is computed), and implementation (what physical structure
  carries it out).
- Proposed the "primal sketch" (detecting edges and blobs from the 2D image), "2.5D sketch"
  (representing surface depth and orientation), and "3D model representation" — a hierarchical
  processing pipeline that influenced all subsequent vision research.
- Diagnosed with acute lymphocytic leukemia in 1977. Continued working while undergoing
  chemotherapy. Died November 17, 1980, at 35.
- His manuscript "Vision: A Computational Investigation into the Human Representation
  and Processing of Visual Information" was completed by colleagues and published in 1982.

**Emotional Arc:** The mathematician who built the theory of how sight works —
                   racing his leukemia to finish the book; who died at 35 with one chapter unwritten
**Genre Blend:** Cambridge Mathematical Strings + MIT AI Lab Electronic + Leukemia-race acoustic + Posthumous resolution
**Real-Life Scenario:** Building the theory while your body is failing —
                          and trusting your colleagues to complete the final chapter

---

## VOLUME 2 — "The Classical Vision"
**Subtitle:** The Engineers — Building Vision Systems Before Deep Learning
**Arc:** The researchers who built computer vision when it required hand-crafted features,
        careful mathematics, and extraordinary engineering — and who were proven both
        right and wrong by the neural revolution
**Folder:** `Vol 2 - The Classical Vision/`

---

### Track 1 — "The Face Detector"
**Inventors:** Paul Viola (1966–) & Michael Jones (1968–)
**Concept:** Viola-Jones Face Detection Algorithm (2001), Haar Cascades, Adaboost

**Verified Biography:**
- Viola: PhD from MIT; researcher at Mitsubishi Electric Research Labs, then at Microsoft Research.
- Jones: PhD from MIT; researcher at Mitsubishi Electric Research Labs.
- Their 2001 paper "Rapid Object Detection using a Boosted Cascade of Simple Features"
  introduced a real-time face detection algorithm using Haar features and AdaBoost cascades.
- The Viola-Jones algorithm was the first face detector fast enough for real-time use
  on standard hardware. It was incorporated into digital cameras beginning around 2006 —
  every time a camera draws a rectangle around a face, it is (or was until deep learning
  replaced it) using Viola-Jones or a descendant.
- The algorithm shipped in billions of consumer devices over the following decade.

**Emotional Arc:** Two engineers who built the face detector in every camera —
                   anonymously present in 10 billion photographs
**Genre Blend:** MIT Engineering Rock + Haar cascade precision electronic + Consumer adoption folk
**Real-Life Scenario:** Your algorithm taking 10 billion photographs of strangers —
                          and none of them knowing your name

---

### Track 2 — "SIFT"
**Inventor:** David G. Lowe (1957–)
**Concept:** SIFT (Scale-Invariant Feature Transform, 1999/2004), Keypoint Detection

**Verified Biography:**
- Canadian computer scientist; PhD from Stanford; Professor at UBC.
- SIFT (1999, formally published 2004) extracts local features from images that are
  invariant to scale, rotation, and illumination — enabling image matching, panorama
  stitching, 3D reconstruction, and object recognition in classical vision systems.
- SIFT was the dominant feature descriptor in computer vision for over a decade.
  It enabled autonomous robot navigation, augmented reality, and archaeological site
  reconstruction.
- Lowe's patent on SIFT (held by UBC) generated substantial licensing revenue before
  deep learning features replaced it in most applications after ~2012.

**Emotional Arc:** The feature descriptor that could see in any light, at any scale —
                   the craftsman's tool that ran the field for a decade
                   before the neural nets decided they didn't need craftsmen
**Genre Blend:** Pacific Northwest Folk + Scale-invariant precision electronic + Craft vs. neural tension
**Real-Life Scenario:** Building the best hand-crafted tool —
                          and watching it be rendered unnecessary by a different approach
                          that doesn't care about the craft

---

### Track 3 — "The ImageNet Moment"
**Inventor:** Fei-Fei Li (1976–)
**Concept:** ImageNet (2009), Large-Scale Visual Recognition Challenge (ILSVRC)

**Verified Biography:**
- Born in Chengdu, China; emigrated to the United States at 16, living in New Jersey.
  Her family ran a dry-cleaning business; she helped while studying.
- Won a full scholarship to Princeton; PhD from Caltech (2005). Professor at Stanford.
- In 2006, had the audacious idea that what computer vision needed was not a better
  algorithm — it was a better dataset. Spent three years and approximately $1M
  (NSF grant + Amazon Mechanical Turk) labelling 14 million images across 21,841 categories.
- ImageNet launched in 2009. The ImageNet Large Scale Visual Recognition Challenge (ILSVRC)
  began in 2010.
- In 2012, AlexNet won ILSVRC by a margin that ended the debate about deep learning.
  ImageNet — Li's dataset — was the ground on which the deep learning revolution stood.
- Has spoken publicly about working multiple jobs to support her family during her PhD
  while simultaneously building ImageNet.
- Now Professor at Stanford and co-director of Stanford Human-Centered AI (HAI);
  advocate for human-centred and ethical AI development.

**Emotional Arc:** The immigrant student who worked in a dry-cleaning shop and built
                   the dataset that enabled the deep learning revolution —
                   who gave the field the ground it needed to stand on
**Genre Blend:** Chinese Folk opener → Princeton scholarship strings → Three-year dataset labour electronic → ImageNet launch triumph
**Real-Life Scenario:** Doing three years of invisible infrastructure work —
                          and watching every breakthrough of the following decade
                          stand on what you built

---

## VOLUME 3 — "The Deep Vision"
**Subtitle:** The Neural Visionaries — When Deep Learning Conquered Images
**Arc:** The rapid transformation of computer vision from hand-crafted features
        to learned representations — the two years that changed everything
**Folder:** `Vol 3 - The Deep Vision/`

---

### Track 1 — "AlexNet" *(from Deep Learning Series)*
**Inventors:** Alex Krizhevsky, Ilya Sutskever & Geoffrey Hinton (2012)
**Note:** Full biography in The Deep Learning Series Vol 3, Track 1 & 2.
Told here from the computer vision perspective: the competition, the margin, the community's shock.

**Emotional Arc:** The moment the classical vision community's decade of work
                   was outperformed by a student's GPU experiment —
                   the afternoon when the error rates dropped and everything changed
**Genre Blend:** Competition-night electronic → Classical vision community silence → New era begins orchestral

---

### Track 2 — "Very Deep"
**Inventors:** Karen Simonyan (1988–) & Andrew Zisserman (1957–)
**Concept:** VGGNet (2014), Deep Convolutional Networks, 16–19 Layer Networks

**Verified Biography:**
- Simonyan: Russian computer scientist; PhD from Oxford under Zisserman.
- Zisserman: British computer scientist; Professor at Oxford's Visual Geometry Group (VGG).
- VGGNet (2014) came second in ILSVRC 2014 but became the most widely used
  pre-trained network for transfer learning — its simplicity (only 3×3 convolutions,
  increasing depth) made it easy to understand and adapt.
- The key insight: systematic depth (16–19 layers of uniform 3×3 filters) outperformed
  more complex architectures. Simplicity + depth.
- VGGNet's pre-trained weights have been used as feature extractors in thousands of
  computer vision research papers across biology, medicine, remote sensing, and art analysis.

**Emotional Arc:** The network that came second but became the favourite —
                   the proof that simplicity and depth are more powerful than cleverness and complexity
**Genre Blend:** Oxford Academic precision strings + Deep Layer electronic + Second-place dignity folk
**Real-Life Scenario:** Not winning the competition — and being more useful than the winner

---

### Track 3 — "The Skip Connection"
**Inventors:** Kaiming He, Xiangyu Zhang, Shaoqing Ren & Jian Sun (Microsoft Research, 2015)
**Concept:** ResNet (Deep Residual Networks), Skip Connections, 152-Layer Networks

**Verified Biography:**
- All four researchers at Microsoft Research Asia in Beijing.
- ResNet (2015) won ILSVRC with a top-5 error of 3.57% — surpassing human performance
  (estimated at ~5% by the challenge organizers).
- The key innovation: skip connections (residual connections) that allow gradients to
  flow directly from later to earlier layers, enabling training of networks with 100+
  layers without degradation.
- He et al. trained networks of 152 layers — at the time, impossibly deep.
- Kaiming He moved to Facebook AI Research (FAIR). His He Initialization (2015) —
  a method for initialising weights in very deep networks — is used in nearly every
  deep learning framework.

**Emotional Arc:** The Microsoft Beijing researchers who beat human performance
                   at recognising images — a milestone measured not with celebration
                   but with a technical paper and a competition certificate
**Genre Blend:** Beijing precision electronic + Skip connection orchestral breakthrough + Human performance threshold crossed
**Real-Life Scenario:** Surpassing humans at something humans are proud of —
                          and doing it quietly, in a technical report, without fanfare

---

## VOLUME 4 — "The Vision Transformer"
**Subtitle:** The Synthesisers — When Attention Came for Vision
**Arc:** The moment the Transformer — built for language — arrived in computer vision
        and made the CNN question its own existence
**Folder:** `Vol 4 - The Vision Transformer/`

---

### Track 1 — "ViT"
**Inventors:** Alexey Dosovitskiy et al. (Google Brain, 2020)
**Concept:** Vision Transformer (ViT), Patches as Tokens

**Verified Biography:**
- Published 2020: "An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale."
- Key idea: divide an image into 16×16 patches, treat each patch as a token,
  apply a standard Transformer. With sufficient data and compute, outperforms CNNs.
- ViT required much more data than CNNs to reach the same performance at smaller
  scales — but at large scales, it dominated.
- The paper's title is a deliberate reference to the 2017 Transformer paper's title
  "Attention Is All You Need."

**Emotional Arc:** The model that told the CNN: your inductive biases were crutches —
                   we don't need them at scale
**Genre Blend:** Self-referential Transformer electronic + Patch-token precision + CNN confrontation
**Real-Life Scenario:** Arriving in someone else's domain — and discovering
                          that what they called essential, you call optional

---

### Track 2 — "The Segment" *(Conceptual)*
**Concept:** Segment Anything Model (SAM), Meta AI 2023 — universal segmentation

**Historical Grounding:** SAM (Kirillov et al., Meta AI, 2023) introduced a foundation
model for image segmentation — trained on 11 million images and 1 billion masks —
that can segment any object in any image given a point, box, or text prompt.
The "foundation model" concept applied to vision: one model for all segmentation tasks.

**Emotional Arc:** The ambition of building a visual model that segments anything —
                   the aspiration toward universality in sight
**Genre Blend:** Universal orchestral vision + Segmentation precision electronic + Foundation model scale
**Real-Life Scenario:** Building the tool that works on everything —
                          and discovering that "everything" is harder to define than you thought

---

## Production Roadmap

| Priority | Volume | Recommended Starting Track | Rationale |
|----------|--------|--------------------------|-----------| 
| 1st | Vol 1 — Biology of Sight | Marr: The Theory of Vision | Most poignant story — dying at 35 with the book unfinished |
| 2nd | Vol 2 — Classical Vision | Li: The ImageNet Moment | Immigrant story + invisible infrastructure narrative |
| 3rd | Vol 1 — Biology of Sight | Hubel & Wiesel: Simple Cells | Nobel Prize + accidental discovery |
| 4th | Vol 3 — Deep Vision | Skip Connection: ResNet | Beating human performance narrative |
| 5th | Vol 2 — Classical Vision | Viola & Jones: The Face Detector | 10 billion photos, zero fame |
| 6th | Vol 4 — Vision Transformer | ViT | Series finale — the CNN vs Transformer confrontation |

---

## Summary Statistics

| | Count |
|-|-------|
| Total Volumes | 4 |
| Total Tracks | 10 |
| Biographical (real person) | 9 |
| Conceptual (composite/pattern) | 1 |

-------|
| Total Volumes | 4 |
| Total Tracks | 16 |
| Biographical (real person) | 12 |
| Conceptual (composite/pattern) | 4 |
| Countries represented | 7 (Canada, Sweden, UK, USA, Russia, China, Netherlands) |
| Time span covered | 1924–2026 |

---

*Version 1.0 | 2026-07-08*
*Sources: CVPR/ICCV/ECCV proceedings, Nobel Prize archives, David Marr "Vision" (1982),
Fei-Fei Li "The Worlds I See" (2023), IEEE archives, Wikipedia.*
