"""
Generates precision YouTube metadata packages for Volume 3 tracks based on audio_timeline.json.
"""

import json
import os
from pathlib import Path

BASE_DIR = Path(r"The Statistics Series/Vol 3 - The Pattern Seekers")

TRACKS = [
    {
        "id": "01",
        "folder": BASE_DIR / "01 - Regression to Mediocrity",
        "flow_url": "https://www.flowmusic.app/song/815f0248-be55-48e8-916d-6a8fa6719966",
        "title": "Regression to Mediocrity",
        "subtitle": "Francis Galton & The Line of Best Fit",
        "genre": "Official Country-Rock / Folk-Pop",
        "subject": "Francis Galton (1822–1911)",
        "hook": "🚀 When Charles Darwin's cousin set out to prove that greatness was an unbroken bloodline of giants—only to discover that nature relentlessly pulls every king back to the average.",
        "desc": "In Victorian London, Francis Galton gathered the measurements of over one thousand human families and sweet pea seeds, searching for empirical proof that genius and stature were inherited in a straight line. What he found humbled his aristocratic worldview: extremely tall fathers had shorter sons, and short fathers had taller sons. Drawing the world's very first scatter plot and calculating the line of best fit, Galton discovered 'regression to mediocrity'—the fundamental statistical law that extreme traits naturally revert toward the population mean.",
        "tags": [
            "Statistics", "DataScience", "FrancisGalton", "RegressionToTheMean", "ScatterPlot",
            "LinearRegression", "LeastSquares", "Correlation", "CharlesDarwin", "HistoryOfMath",
            "PointClouds", "MonochromeArt", "AIMusic", "FlowMusic", "AlgorhythmChronicles",
            "ThePatternSeekers", "RishavSaigal"
        ],
        "timestamps": [
            ("0:00", "Acoustic Intro & The Aristocratic Dream"),
            ("0:23", "Verse 1: Sweet Pea Seeds & A Thousand Fathers"),
            ("0:46", "Pre-Chorus: The Steel Pen on the Grid"),
            ("0:57", "Chorus: The Highest Peaks Must Answer to the Ground"),
            ("1:20", "Verse 2: The First Scatter Plot & Slope Less Than One"),
            ("1:43", "Chorus: Regression to Mediocrity"),
            ("2:05", "Verse 3: The Line of Best Fit & Correlation Tether"),
            ("2:28", "Chorus: The Great Leveler Climax"),
            ("2:50", "Bridge & Outro: Nature Is a Democrat (1911 Legacy)")
        ]
    },
    {
        "id": "02",
        "folder": BASE_DIR / "02 - The Average Body",
        "flow_url": "https://www.flowmusic.app/song/a7da17cf-a333-4088-8521-c7d2ea2aa5ac",
        "title": "The Average Body",
        "subtitle": "Adolphe Quetelet & L'Homme Moyen",
        "genre": "Official Dark Pop / Alternative Rock",
        "subject": "Adolphe Quetelet (1796–1874)",
        "hook": "🚀 An astronomer looked down from the Brussels Observatory to find God's perfect human shape—and accidentally created the number that makes the world hate their own bodies.",
        "desc": "Belgian astronomer Adolphe Quetelet noticed that telescope measurement errors followed Gauss's normal bell curve around the true star. Applying this celestial math to human anatomy in 1832, he coined 'l'homme moyen' (the average man) as a divine ideal of beauty and developed the Quetelet Index (weight divided by height squared). Intended strictly as a population-level census descriptor, his fraction was renamed the Body Mass Index (BMI) in 1972 and repurposed into a clinical weapon that shames unique human bodies across the globe.",
        "tags": [
            "Statistics", "DataScience", "AdolpheQuetelet", "BodyMassIndex", "BMI",
            "NormalDistribution", "LHommeMoyen", "SocialPhysics", "Astronomy", "PublicHealth",
            "AlternativeRock", "DarkPop", "AIMusic", "FlowMusic", "AlgorhythmChronicles",
            "ThePatternSeekers", "RishavSaigal"
        ],
        "timestamps": [
            ("0:00", "Observatory Intro & The Astronomy of Errors"),
            ("0:24", "Verse 1: Measuring Five Thousand Scottish Soldiers"),
            ("0:48", "Pre-Chorus: The Sacred Meridian of Man"),
            ("0:56", "Chorus: L'Homme Moyen (Crowning the Abstraction)"),
            ("1:20", "Verse 2: 1832 Quetelet Index & The Census Scale"),
            ("1:43", "Chorus: Outside of the Line"),
            ("2:07", "Verse 3: Weight Over Height Squared (Non-Linear Volume)"),
            ("2:31", "Chorus: The Wall of Sound Climax"),
            ("2:54", "Bridge & Outro: 1972 BMI Renaming & The Star Was Never Wrong")
        ]
    },
    {
        "id": "03",
        "folder": BASE_DIR / "03 - The Lamp and the Graph",
        "flow_url": "https://www.flowmusic.app/song/2b1f7a56-a317-4283-9572-cf4f531a2751",
        "title": "The Lamp and the Graph",
        "subtitle": "Florence Nightingale & The Polar Area Diagram",
        "genre": "Official Anthemic Pop-Rock / Electronic Rock",
        "subject": "Florence Nightingale (1820–1910)",
        "hook": "🚀 History remembers her as the gentle nurse carrying a lamp through Scutari's dark wards—but the lamp only helped her read tables; it was her math that tore down the empire's wall.",
        "desc": "In 1854 during the Crimean War, Florence Nightingale arrived at Scutari Hospital to find British soldiers dying by the thousands not from Russian bullets, but from sewage, typhus, and dysentery. When Victorian generals refused to read dry statistical tables, Nightingale invented the Polar Area Diagram ('The Rose'), cutting the circle into 12 monthly petals with area proportional to the square root of mortality rates. The shocking blue petals of preventable filth dwarfed the red slivers of battlefield wounds, forcing Parliament to clean the drains and collapsing mortality from 42% down to 2%.",
        "tags": [
            "Statistics", "DataScience", "FlorenceNightingale", "DataVisualization", "PolarAreaDiagram",
            "Coxcomb", "CrimeanWar", "Epidemiology", "SanitaryReform", "PublicHealth",
            "PopRock", "ElectronicRock", "AIMusic", "FlowMusic", "AlgorhythmChronicles",
            "ThePatternSeekers", "RishavSaigal"
        ],
        "timestamps": [
            ("0:00", "Defiant Intro: The Lamp Only Helped Me See Tables"),
            ("0:23", "Verse 1: Secret Mathematics & The Sewers of Scutari"),
            ("0:47", "Pre-Chorus: Counting Every Breath & Generals Who Won't Read"),
            ("0:55", "Chorus: The Rose of Scutari (Blue Wedges of Disease)"),
            ("1:18", "Verse 2: Parliament Conquered & Mortality Drops to Two Percent"),
            ("1:42", "Chorus: It Was My Math That Tore Down the Wall"),
            ("2:05", "Verse 3: Polar Geometry & Area Proportional to Square Root"),
            ("2:29", "Chorus: Stadium Climax"),
            ("2:52", "Bridge & Outro: Fifty Years in Bed & The Compass Was My Sword")
        ]
    },
    {
        "id": "04",
        "folder": BASE_DIR / "04 - The Binary of Being",
        "flow_url": "https://www.flowmusic.app/song/3ac28117-6460-4c80-9721-848c39e58824",
        "title": "The Binary of Being",
        "subtitle": "David Cox, Joseph Berkson & Logistic Regression",
        "genre": "Official Dark Electronic Pop / R&B-Soul",
        "subject": "Joseph Berkson (1899–1982) & Sir David Cox (1924–2022)",
        "hook": "🚀 A doctor standing by a patient's bed watches linear regression predict impossible odds—and bends linear infinity into an S-shaped curve between zero and one to hold human hope.",
        "desc": "In clinical medicine, existence is binary: a patient lives (1) or dies (0). Ordinary straight regression lines produce absurd predictions—probabilities below zero or above one hundred percent. At the Mayo Clinic in 1944, Joseph Berkson coined the 'logit,' taking the natural logarithm of odds (p / (1-p)). In 1958, Sir David Cox formalized modern logistic regression, mapping the boundless line of predictors into the graceful S-shaped sigmoid curve bounded strictly between 0 and 1, transforming pharmacology, cardiology, and clinical trials forever.",
        "tags": [
            "Statistics", "DataScience", "DavidCox", "JosephBerkson", "LogisticRegression",
            "Logit", "SigmoidCurve", "Biostatistics", "ClinicalTrials", "Medicine",
            "DarkElectronicPop", "RnBSoul", "AIMusic", "FlowMusic", "AlgorhythmChronicles",
            "ThePatternSeekers", "RishavSaigal"
        ],
        "timestamps": [
            ("0:00", "Cardiac Monitor Intro: The Binary of Existence"),
            ("0:23", "Verse 1: The Failure of Straight Lines in the Ward"),
            ("0:47", "Pre-Chorus: The Ratio of Living and Lost"),
            ("0:55", "Chorus: Bend the Straight Line to an S-Shaped Curve"),
            ("1:18", "Verse 2: 1944 Mayo Clinic Logit & 1958 Cox Regression"),
            ("1:42", "Chorus: Mapping Infinite Night to the Border of Light"),
            ("2:06", "Verse 3: The Odds Ratio & The Natural Log Transformation"),
            ("2:29", "Chorus: Full Electronic-Soul Climax"),
            ("2:52", "Bridge & Outro: Forty Percent Survival & The Human Heartbeat")
        ]
    },
    {
        "id": "05",
        "folder": BASE_DIR / "05 - Fisher's Son-in-Law",
        "flow_url": "https://www.flowmusic.app/song/ebfea5f4-5d81-4fdb-9e13-a9d9853eab73",
        "title": "Fisher's Son-in-Law",
        "subtitle": "George Box & Response Surface Methodology",
        "genre": "Official Heartland Rock / Folk-Rock",
        "subject": "George Edward Pelham Box (1919–2013)",
        "hook": "🚀 The army chemist who taught himself statistics from his enemy's textbook, married his enemy's daughter, and realized that neither families nor mathematical equations are ever perfect.",
        "desc": "During WWII at Porton Down, chemist George Box was tasked with analyzing poison gas experiments on troops. With no statisticians available, he taught himself from Sir Ronald Fisher's famously prickly textbook. After the war, he entered academia—and in 1959 married Fisher's daughter, Joan Fisher. Working with David Cox in 1964, he developed the Box-Cox power transformation to bend skewed data into symmetry. When his marriage eventually drifted apart, Box delivered the most famous aphorism in the history of statistics: 'All models are wrong, but some are useful.'",
        "tags": [
            "Statistics", "DataScience", "GeorgeBox", "RonaldFisher", "BoxCoxTransformation",
            "ResponseSurface", "AllModelsAreWrong", "ModelFitting", "IndustrialStatistics",
            "HeartlandRock", "FolkRock", "AIMusic", "FlowMusic", "AlgorhythmChronicles",
            "ThePatternSeekers", "RishavSaigal"
        ],
        "timestamps": [
            ("0:00", "Acoustic Telecaster Intro: Porton Down Poison Gas & Ronald Fisher"),
            ("0:24", "Verse 1: Reading ANOVA by Candlelight & Marrying Joan Fisher"),
            ("0:47", "Pre-Chorus: Living Under the Shadow of the Fiercest Genius"),
            ("0:56", "Chorus: All Models Are Wrong, But Some Are Useful!"),
            ("1:19", "Verse 2: 1964 Box-Cox Transformation & Residuals in Life"),
            ("1:42", "Chorus: An Imperfect Map for an Imperfect Man"),
            ("2:05", "Verse 3: Power Parameter Lambda & The Natural Log Limit"),
            ("2:28", "Chorus: Full Dual-Guitar Heartland Climax"),
            ("2:52", "Bridge & Outro: A Map Is Not the Territory (Wisconsin 2013)")
        ]
    },
    {
        "id": "06",
        "folder": BASE_DIR / "06 - Your Score",
        "flow_url": "https://www.flowmusic.app/song/aeb33f8c-e4ec-48a4-8fc0-0fec1c434e9c",
        "title": "Your Score",
        "subtitle": "Predictive Classifiers & Algorithmic Reality",
        "genre": "Official Electronic Dance Music (EDM) / Synth-Pop",
        "subject": "The Algorithmic Subject (Modern Machine Learning & Predictive Scoring)",
        "hook": "🚀 Galton's line, Quetelet's average, and Cox's odds have been wired into an unfeeling machine that scores your life in 40 milliseconds—until the outlier stands up and unplugs the screen.",
        "desc": "The culmination of Volume 3 ('The Pattern Seekers'): The tools invented by the mathematical obsessives of the past two centuries now govern credit approvals, housing applications, and hiring algorithms without human mercy. Sitting before a rejection screen at 2 AM, an applicant discovers how training sets automate historical inequality and how the Confusion Matrix sacrifices human lives as 'False Negatives' to optimize corporate Precision and F1-Scores—rising up in an explosive synth-pop drop to reclaim human dignity from the algorithm.",
        "tags": [
            "Statistics", "DataScience", "MachineLearning", "AlgorithmicBias", "CreditScoring",
            "ConfusionMatrix", "PrecisionAndRecall", "F1Score", "PredictiveModeling", "AIExclusion",
            "EDM", "SynthPop", "ElectronicDanceMusic", "AIMusic", "FlowMusic", "AlgorhythmChronicles",
            "ThePatternSeekers", "RishavSaigal"
        ],
        "timestamps": [
            ("0:00", "System Terminal Boot: Application Denied at 2 AM"),
            ("0:23", "Verse 1: Automated Resume Scanners & Logistic Scoring"),
            ("0:46", "Pre-Chorus: Snare Build & The Pattern Seekers' Digital Net"),
            ("0:55", "Chorus: What Is Your Score? (I Am More Than Your Line!)"),
            ("1:18", "Verse 2: Biased Training Sets & Automated Historical Prejudices"),
            ("1:41", "Chorus: Outlier Breaking the Fall"),
            ("2:04", "Verse 3: The Confusion Matrix (Precision, Recall, and F1-Score)"),
            ("2:27", "Chorus: Stadium-Scale EDM Drop"),
            ("2:50", "Bridge & Outro: Accuracy 98% Means I Am the Error / Logging Off")
        ]
    }
]


def main():
    print("Generating YouTube Metadata Packages for Volume 3...")
    for t in TRACKS:
        t["folder"].mkdir(parents=True, exist_ok=True)
        out_file = t["folder"] / "YOUTUBE_METADATA.md"

        # Format timestamps
        ts_lines = "\n".join([f"{time_val} - {label}" for time_val, label in t["timestamps"]])
        tags_line = ", ".join(t["tags"])
        hashtags_line = " ".join([f"#{tag}" for tag in t["tags"][:15]])

        content = f"""# YouTube Video Metadata & Upload Package

**Track:** {t["title"]}  
**Subject:** {t["subject"]}  
**Album:** The Statistics Series — Vol 3: The Pattern Seekers (Track {t["id"]})  
**Genre:** {t["genre"]}  

---

## VIDEO TITLE

```text
{t["title"]} – {t["subtitle"]} ({t["genre"]})
```

**Live YouTube URL:** [USER TO PROVIDE UPON UPLOAD]

---

## VIDEO DESCRIPTION

```text
{t["hook"]}

{t["desc"]}

---
⏱️ TIMESTAMPS:
{ts_lines}

---
🎵 Listen / Stream the Original Track:
{t["flow_url"]}

---
🛠️ CREDITS & PRODUCTION:
• Composed & Produced by: Rishav Saigal
• Visual Concept: 1-Million Dot Pure Black & White Engine (3840×2160 4K UHD)
• AI Music Production: Google Flow Music
• Master Cover Art: Python ModernGL / Numba Pure Binary Point Cloud
• Lyrics & Biography: Based on verified historical archives and mathematical proofs

© 2026 Rishav Saigal. All rights reserved.

{hashtags_line}
```

---

## TAGS (Comma-separated for YouTube Studio)

```text
{tags_line}
```
"""
        with open(out_file, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"Generated {out_file}")

    print("All 6 YouTube packages generated successfully.")


if __name__ == "__main__":
    main()

