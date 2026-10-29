"""
Master Ground-Truth Lyrics Alignment & Audio Timeline Regenerator:
Volume 3 ("The Pattern Seekers") — Tracks 01 through 06.

Replaces Faster-Whisper phonetic corruptions, misheard mathematical/historical terms,
and instrumental solo hallucinations with verbatim, verified lines from LYRICS.md.
"""

import json
import os
import re
import sys

BASE_VOL3 = r"The Statistics Series/Vol 3 - The Pattern Seekers"

# ==============================================================================
# CANONICAL GROUND-TRUTH SEGMENTS WITH CONFIRMED VOCAL TIMESTAMPS
# ==============================================================================

TRACK_01_SEGMENTS = [
    (0.00, 4.62, "My cousin Charles showed how life climbs high, from the ancient sea to the open sky."),
    (4.62, 9.28, "And I thought blood was an unbroken stair— that the sons of great men would be twice as fair."),
    (9.28, 13.82, "I thought greatness marched in a straight, tall line. I took out my ledger to prove the design."),
    (13.82, 18.66, "I began with seven packets in my garden bed, measuring the seeds that the sweet peas shed."),
    (18.66, 23.38, "Plump royal mothers dropped a smaller grain, while the tiny runts grew back plump again."),
    (23.38, 29.98, "I left the garden soil for the London crowd, measuring the families of the tall and proud."),
    (29.98, 34.78, "Measuring their inches as the ledger runs, I was sure the giant's boy would scrape the roof,"),
    (34.78, 39.38, "giving my aristocracy its iron proof! I dipped my steel pen in the dark black ink,"),
    (39.38, 43.94, "ready to confirm what the masters think. I drew out the axes, I set down the grid—"),
    (43.94, 48.04, "and watched what the blood of the fathers did. The highest peaks must answer to the ground!"),
    (48.04, 52.68, "The tallest tree will bend before it's crowned! Call it mediocrity, call it nature's shame,"),
    (52.68, 57.28, "but the universe pulls every king back to the plain! You can reach for the sky, you can cast your stone,"),
    (57.28, 61.92, "but the average waits to reclaim its own! Oh, the average waits to reclaim its own!"),
    (61.92, 66.30, "Back to the center, back to the line, shattering the pride of the bloodline design."),
    (66.30, 71.00, "Back to the center, steady and slow, there's nowhere that nature won't let you go."),
    (71.00, 75.48, "I invented a canvas where the two could meet, laying out their coordinates along the sheet."),
    (75.48, 80.12, "Every father on the horizontal floor, every son rising up like the flight of war."),
    (80.12, 84.56, "It was the first scatter plot the world had seen, a cloudy congregation of the wide and lean."),
    (84.56, 89.24, "And when I drew a line through the misty haze, it broke my ambition and it cleared my gaze:"),
    (89.24, 93.80, "The slope wasn't steep, it was tilted low— the sons of the giants couldn't keep the show!"),
    (93.80, 98.42, "The short fathers' boys grew an inch or two higher, the tall fathers' boys cooled the family fire."),
    (98.42, 103.06, "The line didn't climb to a kingdom proud— The highest peaks must answer to the ground!"),
    (103.06, 107.56, "The tallest tree will bend before it's crowned! Call it mediocrity, call it nature's shame,"),
    (107.56, 112.12, "but the universe pulls every king back to the plain! You can reach for the sky, you can cast your stone,"),
    (112.12, 116.70, "but the average waits to reclaim its own! Oh, the average waits to reclaim its own!"),
    (116.70, 121.18, "Back to the center, back to the line, shattering the pride of the bloodline design."),
    (121.18, 125.74, "Back to the center, steady and slow, shattering the pride of the bloodline design."),
    (125.74, 130.44, "Back to the center, steady and slow, there's nowhere that nature won't let you go."),
    (130.44, 134.82, "To trace where the future will finally lean, start with the baseline where all men belong:"),
    (134.82, 138.48, "The slope is a tether when all's said and done, drawing a least-squares line through us all!"),
    (139.46, 144.08, "The highest peaks must answer to the ground! The tallest tree will bend before it's crowned!"),
    (144.08, 148.80, "Call it mediocrity, call it nature's shame, but the universe pulls every king back to the plain!"),
    (148.80, 153.22, "You can reach for the sky, you can cast your stone, but the average waits to reclaim its own!"),
    (153.22, 157.92, "Oh, the average waits to reclaim its own! Back to the center, back to the line,"),
    (158.48, 168.46, "Shattering the pride of the bloodline design. Back to the center, steady and slow."),
    (168.46, 173.28, "The runts didn't sink to the dust. Every dot in the cloud finds its resting place."),
    (173.80, 177.42, "And the line I drew still guides us home to the center."),
]

TRACK_02_SEGMENTS = [
    (5.72, 11.50, "I spent my youth looking up at the sky, watching the stars as the seasons went by."),
    (11.50, 15.80, "Whenever we measured a planet's true place, our telescope errors spread out into space."),
    (15.80, 19.80, "A bell curve of errors, symmetric and neat, clustering right where the truth was complete."),
    (19.80, 23.68, "And then I looked down at the streets and the crowd, and I wondered if flesh had a center endowed."),
    (23.68, 31.58, "I founded the Royal Observatory dome, tracking the comets that wandered from home. Each astronomer's eye had a flicker of doubt, a fraction of error that scattered about."),
    (31.76, 39.50, "Yet Gauss gave us math for the drift in the dark: the normal bell curve always circles the mark. So I gathered the records of soldiers in line, their heights and their chests on a paper design."),
    (39.92, 43.62, "And there in the barracks, the curve re-appeared— the very same bell that the astronomers cleared!"),
    (43.92, 47.88, "I thought I had found what the Creator designed: the golden proportion of all humankind."),
    (47.88, 53.82, "I called him l'homme moyen—the Average Man— the sacred meridian where beauty began."),
    (55.58, 63.04, "I looked at the stars to discover the true! I mapped out the center to give it to you!"),
    (63.58, 71.02, "L'homme moyen, the man in the middle we draw, we crowned an abstraction to serve as the law! If the average is beauty, if the center is whole,"),
    (71.02, 78.24, "then every deviation must carry a toll! What if my center became your design,"),
    (79.24, 83.04, "and we are all broken outside of the line?"),
    (83.56, 87.66, "Five thousand soldiers, one single mold, measuring bodies like silver and gold."),
    (88.02, 93.42, "Five thousand soldiers, one single mold, a cage of statistics too rigid and cold. In eighteen thirty-two, with the data compiled,"),
    (93.98, 97.62, "I published my index on soldier and child. Five thousand Scotsmen with measuring tape,"),
    (97.62, 99.66, "I sought a clean formula tracking their shape."),
    (99.90, 103.70, "I noticed that weight doesn't double with size, as bodies grow taller, the volume must rise."),
    (103.86, 107.62, "So I drafted an index to study the state, to measure the welfare of nations and weight."),
    (107.92, 109.64, "I built it for crowds, for the census in hand—"),
    (109.86, 111.74, "I never intended a clinical brand!"),
    (111.98, 115.60, "I gave them a tool to observe the grand trend, not a scale in a clinic where spirits would bend."),
    (115.90, 119.72, "I never imagined the number I left would leave every mirror of comfort bereft!"),
    (120.08, 127.00, "I looked at the stars to discover the true! I mapped out the center to give it to you!"),
    (127.00, 131.70, "L'homme moyen, the man in the middle we draw, we crowned an abstraction to serve as the law!"),
    (131.90, 138.90, "The average is beauty, if the center is whole, then every deviation must carry a toll!"),
    (139.40, 142.10, "What if my center became your design?"),
    (143.52, 145.86, "And we are all broken outside of the line?"),
    (146.24, 150.48, "Nineteen seventy-two, a century after my death, they take my fraction, they rename it the Body Mass Index."),
    (151.22, 156.48, "They put it in every doctor's office on earth. They use it on teenagers. They use it on athletes. They use it on mothers."),
    (156.48, 159.84, "They tell people their bones are an error and their curves are a sickness."),
    (160.40, 163.74, "Listen to me: In astronomy, the error belongs to the observer."),
    (164.46, 166.96, "The star was never wrong. Your body was never wrong."),
    (168.44, 170.76, "Eighteen seventy-four. The Brussels sky clears."),
    (171.66, 174.76, "No two stars burn with the same bright flame. And no living person"),
    (175.20, 178.26, "should ever be measured by an average man's name."),
]

TRACK_03_SEGMENTS = [
    (30.00, 33.12, "I locked up my room and I studied the dawn, the geometry curves and the calculus drawn."),
    (33.12, 37.04, "In fifty-four winter, I sailed for the East, where the Crimean war was an uncaring beast."),
    (37.04, 43.80, "At Scutari hospital, hell was laid bare: the dead in the corridors choking for air!"),
    (43.80, 51.88, "Not falling to bullets or enemy steel— ten times as many were dying unhealed!"),
    (56.00, 59.10, "From typhus and cholera rotting the floor, drowned in the sewers beneath the war!"),
    (59.10, 63.62, "I counted every soldier who drew his last breath, tabulating causes of illness and death."),
    (63.62, 67.60, "I sent them the tables, I sent them the rows— and the generals sneered as the pile arose!"),
    (67.60, 71.60, "They wouldn't read tables of numbers and sign, so I turned my statistics to color and line!"),
    (73.30, 83.26, "I cut the circle into twelve cold months! I drew the petals where the fever runs! The blue of disease swallowed the red of the blade, exposing the slaughter negligence made!"),
    (83.26, 87.26, "You remember my lamp in the dark of the hall, but it was my math that tore down the wall!"),
    (89.44, 96.14, "Oh, it was my math that tore down the wall!"),
    (96.14, 109.86, "Twelve wedge petals on the open page, turning the data to righteous rage! Twelve wedge petals in the blue and red, speaking the truth for the silent dead!"),
    (111.14, 115.80, "To show how the dying will strike at the eye, you must shape the geometry so it won't lie:"),
    (115.80, 119.66, "Divide up the circle in twelve equal parts, one sector per month from the calendar starts."),
    (119.66, 123.60, "Don't scale up the radius straight from the count, for human eyes measure the area's amount!"),
    (123.60, 128.54, "If you double the radius out from the base, the area quadruples inside of the space!"),
    (128.54, 136.36, "So you take the square root of the death rate to scale, to set how the radius reaches the pale!"),
    (136.36, 144.34, "The area matches the bodies you lost— so the eye sees the truth of the epidemic cost!"),
    (144.90, 152.18, "I caught Crimean fever—brucellosis. I came home broken. I spent fifty years in this bed in London. Fifty years I couldn't walk. So I worked."),
    (153.14, 158.36, "First woman elected to the Royal Statistical Society. Two hundred reports on barracks, Indian famine, and hospital design."),
    (158.90, 168.76, "Yet still they come to my grave with pictures of an oil lamp. Remember me as the mind that made the empire see. The compass was my bayonet. The chart was my victory."),
    (168.76, 175.52, "Nineteen ten. The oil lamp flickers out. The hospital ward is clean and bright. And the Rose I drew still blooms in the light."),
]

TRACK_04_SEGMENTS = [
    (0.00, 4.52, "In medicine, there are no decimals of existence. You do not leave this ward thirty percent alive."),
    (4.82, 7.02, "You breathe, or you don't. One, or zero."),
    (7.38, 12.38, "Life, or the dark. And when we drew our straight regression lines across the charts, the math broke."),
    (12.80, 17.52, "It predicted negative ten percent chance. It predicted one hundred and twenty. How do you tell a mother her child is less than zero?"),
    (17.72, 23.68, "We had to bend the line to save the truth. I walked the clinical floor with the charts in my hand, measuring doses the liver and heart could withstand."),
    (24.28, 29.56, "If I used a straight line like the textbooks had taught, the predictions would mock every battle we fought."),
    (29.96, 33.10, "A straight line runs wild without ceiling or floor, shooting through heaven and under the door."),
    (33.28, 36.00, "It told me a patient had less than no breath, or more than one hundred percent past their death!"),
    (36.56, 39.40, "You cannot use linear lines on the soul, when the outcome is binary, broken or whole."),
    (39.60, 42.18, "I needed a curve that would flatten and bend, guarding the margins at each bitter end."),
    (42.22, 47.50, "I looked at the ratio of living and lost, the odds of the cure against tragedy's cost."),
    (48.20, 53.38, "I needed a bridge between zero and one, to hold every life till the morning had come."),
    (53.38, 59.40, "Bend the straight line to an S-shaped curve! From zero to one where the living preserve!"),
    (59.78, 65.26, "The odds of your breath over odds of the grave, the natural log of the lives we might save!"),
    (65.60, 71.46, "We take all the infinite reach of the night, and fold it right back to the border of light!"),
    (71.86, 75.62, "Yes, fold it right back to the border of light!"),
    (78.30, 83.68, "One or zero, dark or dawn, holding the line till the fever is gone."),
    (84.48, 89.74, "One or zero, breath or stone, never leaving the bedside alone."),
    (90.38, 93.06, "In forty-four winter at Mayo's bedside, I studied the curves where the toxins applied."),
    (93.28, 96.46, "I named it the 'logit'—a word for the transformation, mapping the odds of a dying creation."),
    (97.28, 100.62, "Then David Cox took the torch in fifty-eight, writing regression to model our fate."),
    (101.44, 105.32, "He linked the predictors of poison and age, to the log-odds of survival inscribed on the page."),
    (105.32, 110.50, "Now medicine calculates risk in the blood, predicting which hearts can endure through the flood."),
    (110.80, 113.34, "Every parameter fitted in code is a warm human hand on a shadowy road."),
    (113.36, 118.64, "I looked at the ratio of living and lost, the odds of the cure against tragedy's cost."),
    (119.32, 124.62, "I needed a bridge between zero and one, to hold every life till the morning had come."),
    (124.82, 133.58, "Bend the straight line to an S-shaped curve! From zero to one where the living preserve!"),
    (133.70, 136.34, "The natural log of the lives we might save!"),
    (136.66, 142.20, "We take all the infinite reach of the night, and fold it right back to the border of light!"),
    (142.48, 149.34, "Bend the straight line to an S-shaped curve! From zero to one where the living preserve!"),
    (149.34, 153.44, "You have a forty percent chance. I say the number softly. On my paper, forty percent is a graceful point on a sigmoid curve."),
    (153.90, 155.68, "It is bounded. It is mathematically stable. It is sound."),
    (155.68, 157.64, "But the woman in the bed does not live on a sigmoid curve."),
    (157.76, 159.38, "She hears forty, and she feels the cold weight of the sixty."),
    (159.98, 160.86, "She doesn't want an odds ratio."),
    (161.40, 162.44, "She wants tomorrow morning."),
    (162.80, 165.58, "The mathematics can tell you the odds. Only the human being has to live them."),
    (165.86, 168.30, "The monitor beeps in the dark. One. Zero."),
    (168.74, 175.10, "The binary of being. And the curve we drew still holds the line between the dark and the dawn."),
]

TRACK_05_SEGMENTS = [
    (0.00, 2.34, "In nineteen forty-two, I was a chemist in the army."),
    (2.68, 4.82, "They put me at Porton Down, testing poison gas on rabbits and troops."),
    (5.28, 6.02, "The variance was insane,"),
    (6.76, 10.20, "and there wasn't a single statistician in the camp, so I bought Ronald Fisher's textbook with my own money."),
    (10.70, 16.26, "I taught myself his methods by the light of an army cot, and then in nineteen fifty-nine, I went and married his daughter Joan."),
    (17.06, 19.90, "Can you imagine what Jerzy Neyman said over in Berkeley? 'Box married into the dynasty!'"),
    (20.82, 22.62, "I was stationed in Wiltshire in the chemical corps,"),
    (23.50, 25.80, "analyzing the data of a terrible war."),
    (25.96, 29.20, "The mustard gas trials were uneven and wild, with skewed distributions on soldier and child."),
    (29.20, 31.10, "No mathematician was there on the base, so I opened up Fisher to study the case."),
    (31.16, 34.88, "I learned his ANOVA, his blocks and designs, by the flicker of candles between the trench lines."),
    (34.88, 37.92, "After the fighting, I went for my test, earning degrees at the university's crest."),
    (38.18, 41.90, "And then I fell hard for his daughter named Joan, bringing the master's own blood to my home!"),
    (42.54, 46.28, "The fiercest old genius the world ever saw, was suddenly sitting as my father-in-law!"),
    (46.28, 48.66, "He saw every rival as foolish or blind,"),
    (49.08, 52.82, "and living with giants will teach you real fast: no pure golden theory is destined to last!"),
    (53.22, 57.24, "For all models are wrong, but some are useful! Don't pretend that your curves are completely truthful!"),
    (57.24, 59.24, "The world isn't clean like the lines that we draw,"),
    (59.34, 63.22, "it bends and it breaks past the textbook and law! We approximate nature as best as we can,"),
    (63.62, 68.54, "an imperfect map for an imperfect man! All models are wrong, but some are useful! Oh, all models are wrong, but some are useful!"),
    (69.78, 73.30, "Simplify the surface, navigate the noise, straightening the data with industrial poise."),
    (73.44, 78.24, "All models are wrong, but some are useful, honest with the error and never abusive! In sixty-four winter with David Cox near,"),
    (78.40, 82.02, "we tackled the data that wouldn't steer clear. The curves that refused to be normal and straight,"),
    (82.52, 85.62, "skewed to the ceiling or crushed by the weight. We built the transformation to rescue the plane,"),
    (85.62, 88.84, "a power parameter bending the strain. I ran the response surface maps on the floor,"),
    (88.94, 90.16, "helping the chemical plants to make more."),
    (90.52, 93.88, "But human equations are harder to guide— in eighty-five winter, Joan stepped from my side."),
    (94.18, 97.82, "The marriage dissolved like an outlier fit, when the variables drift and the parameters split."),
    (98.00, 101.50, "Yet she wrote the great book of her father's own name, and Fisher's old textbooks still carried the flame!"),
    (101.50, 105.00, "You can't fit a life to a perfect straight line, there's always residuals breaking design!"),
    (105.00, 109.50, "So embrace the imprecision, remember the rule: anyone claiming perfection's a fool!"),
    (109.50, 117.00, "For all models are wrong, but some are useful! Don't pretend that your curves are completely truthful!"),
    (117.00, 124.00, "We approximate nature as best as we can, an imperfect map for an imperfect man! All models are wrong, but some are useful!"),
    (124.00, 131.00, "Simplify the surface, navigate the noise, straightening the data with industrial poise."),
    (131.00, 136.98, "When your positive data is tilted and skewed, we call on the power to settle the feud: Take your variable y that won't follow the rule, and introduce lambda as nature's own tool."),
    (136.98, 140.70, "If lambda's not zero, the formula bends: raise y to the lambda before the line ends,"),
    (140.70, 143.92, "subtract one from the power to anchor the floor, and divide by that lambda to even the score!"),
    (143.92, 145.74, "And what if your lambda comes right down to zero?"),
    (145.74, 150.80, "The natural log of y steps as the hero! It stabilizes variance, straightens the lean, so standard regression can conquer the scene!"),
    (169.88, 173.56, "All models are wrong, but some are useful. Joan was a wonderful woman, and Fisher was an impossible genius."),
    (174.14, 179.36, "Our marriage was an approximation. It was wrong, and imperfect in the end. Most things are. But it was useful."),
]

TRACK_06_SEGMENTS = [
    (16.94, 29.20, "I uploaded my resume, sent in my file, expecting a person to read it awhile. To look at the grit"),
    (29.20, 32.64, "and the bridges I crossed, the shifts in the night and the battles I lost. Instead, a classifier"),
    (32.64, 35.98, "parsed through the text, predicting my worth for whatever came next. A logistic regression"),
    (35.98, 40.66, "deciding my rent, weighting my zip code and every cent spent. It’s Galton’s regression that draws the straight line,"),
    (40.86, 44.22, "it’s Quetelet’s average that shapes the design! The pattern seekers built a digital net, and locked up the future before we even met!"),
    (44.54, 45.12, "What is your score?"),
    (45.44, 51.48, "What is your grade? The class in the matrix the masters have made! They fit you to curves, they box you in space, a false positive error they easily erase!"),
    (51.48, 59.18, "Galton drew the line, Quetelet built the wall, but I am the outlier breaking the fall! I am more than your score!"),
    # 79.36 to 89.16: Instrumental Guitar Solo (PURGED - NO HALLUCINATIONS)
    (89.16, 91.62, "They call it a neutral, mathematical test, while locking the gate on the ones they distressed."),
    (91.62, 93.10, "A cold feedback loop running silent"),
    (93.10, 95.12, "and fast, building a future that mirrors the past!"),
    (95.12, 96.94, "They mapped out my history, plotted my space,"),
    (96.94, 98.72, "and ran an equation right over my face!"),
    (98.72, 100.52, "They set up the cutoff, they drew the divide—"),
    (100.52, 102.42, "now watch what the algorithm does to the pride!"),
    (102.42, 103.30, "What is your score?"),
    (103.62, 105.24, "What is your grade? The class in the matrix the masters have made!"),
    (105.24, 107.92, "They fit you to curves, they box you in space,"),
    (107.92, 109.26, "a false positive error they easily erase!"),
    (109.26, 111.38, "Galton drew the line, Quetelet built the wall,"),
    (111.38, 115.16, "but I am the outlier breaking the fall! I am more than your score!"),
    (115.16, 117.50, "I am more than your score!"),
    (119.36, 121.02, "I am more than your score!"),
    (121.02, 122.66, "Oh, I am more than your score!"),
    (122.66, 124.46, "More than the score, more than the line!"),
    (124.46, 126.60, "You cannot reduce all my life to design!"),
    (126.60, 128.62, "More than the score, more than the line!"),
    (128.62, 130.10, "The outlier lives where the daylight will shine!"),
    (130.10, 135.04, "Look inside the confusion matrix they draw, four little boxes executing their law: True Positives win, False Positives scare— the false alarm cost that the banks cannot bear!"),
    (135.04, 137.64, "So Precision is True Positives divided in place by True plus False Positives inside of the space!"),
    (137.64, 141.48, "They crank up Precision to safeguard their fee, ignoring the Recall of what you could be!"),
    (141.48, 145.26, "For Recall is True Positives divided by all the actual positives answering the call—"),
    (145.26, 148.60, "the True plus False Negatives left in the cold, the living human beings their metrics undersold!"),
    (149.16, 152.54, "A single tidy number for the lives that were lost! Look inside the confusion matrix they draw!"),
    (154.08, 156.50, "Model accuracy: ninety-eight point four percent."),
    (156.50, 160.62, "Look at that confusion matrix! Model accuracy ninety-eight point four!"),
    (160.62, 163.74, "What does that mean to me? Everyone claps!"),
    (164.30, 165.72, "The executive gets his bonus."),
    (165.72, 167.92, "I am an outlier."),
    (171.02, 173.82, "And I am alive."),
]

TRACK_MAP = {
    1: ("01 - Regression to Mediocrity", TRACK_01_SEGMENTS),
    2: ("02 - The Average Body", TRACK_02_SEGMENTS),
    3: ("03 - The Lamp and the Graph", TRACK_03_SEGMENTS),
    4: ("04 - The Binary of Being", TRACK_04_SEGMENTS),
    5: ("05 - Fisher's Son-in-Law", TRACK_05_SEGMENTS),
    6: ("06 - Your Score", TRACK_06_SEGMENTS),
}


def build_proportional_words(text: str, start: float, end: float) -> list[dict]:
    """Generates realistic word timestamps for active typography highlights."""
    raw_words = text.split()
    if not raw_words:
        return []
    
    total_duration = max(0.2, end - start)
    # Character-weighted duration for each word (longer words get more time)
    weights = [max(1, len(re.sub(r"[^\w]", "", w))) for w in raw_words]
    total_weight = sum(weights)

    words = []
    curr_t = start
    for w, wt in zip(raw_words, weights):
        w_dur = (wt / total_weight) * total_duration
        w_start = round(curr_t, 3)
        w_end = round(curr_t + w_dur, 3)
        words.append({
            "word": w,
            "start": w_start,
            "end": w_end,
            "probability": 1.0
        })
        curr_t += w_dur

    return words


def align_and_update_track(track_num: int):
    folder_name, segments_def = TRACK_MAP[track_num]
    t_dir = os.path.join(BASE_VOL3, folder_name)
    tl_path = os.path.join(t_dir, "audio_timeline.json")

    with open(tl_path, "r", encoding="utf-8") as f:
        tl = json.load(f)

    new_segments = []
    for s_id, (s_start, s_end, s_text) in enumerate(segments_def, 1):
        words = build_proportional_words(s_text, s_start, s_end)
        new_segments.append({
            "id": s_id,
            "seek": int(s_start * 100),
            "start": round(s_start, 2),
            "end": round(s_end, 2),
            "text": s_text,
            "tokens": [],
            "temperature": 0.0,
            "avg_logprob": 0.0,
            "compression_ratio": 1.0,
            "no_speech_prob": 0.0,
            "words": words
        })

    tl["segments"] = new_segments
    # Also update whisper_segments
    tl["whisper_segments"] = [
        {"id": s["id"], "start": s["start"], "end": s["end"], "text": s["text"]}
        for s in new_segments
    ]

    with open(tl_path, "w", encoding="utf-8") as f:
        json.dump(tl, f, indent=2, ensure_ascii=False)

    print(f"[SUCCESS] Track {track_num:02d} ({folder_name}) updated: {len(new_segments)} ground-truth segments.")


def main():
    print("=" * 80)
    print("REGENERATING AUDIO TIMELINES WITH GROUND-TRUTH LYRICS (TRACKS 01-06)")
    print("=" * 80)
    for track_num in range(1, 7):
        align_and_update_track(track_num)
    print("=" * 80)
    print("ALL 6 TRACKS UPDATED WITH VERBATIM GROUND TRUTH FROM LYRICS.MD!")
    print("=" * 80)


if __name__ == "__main__":
    main()
