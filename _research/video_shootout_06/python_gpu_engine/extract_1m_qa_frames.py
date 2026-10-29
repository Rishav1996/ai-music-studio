"""
Extract 10 QA Frames across all 10 Acts from the Master 1-Million Dot Monochrome Video
to certify compliance with Rule 15 (Zero-Overlap & Pure Binary Standard).
"""
import os
import subprocess

VIDEO_PATH = r"e:\Workspace\AI Music Studio\_research\video_shootout_06\outputs_1m_dot_monochrome\02_FINAL_1M_Dot_Monochrome_Lyric_Video.mp4"
ARTIFACT_DIR = r"C:\Users\risha\.gemini\antigravity\brain\8e7e0b74-9850-4df8-8e12-b1a2f4b56760"

ACTS = [
    ("act01_biplane_t005", 5.5, "Act I: 1916 Sopwith Biplane & Royal Flying Corps"),
    ("act02_lungs_t012", 12.0, "Act II: Anatomical Bronchial Lungs & Sanatorium"),
    ("act03_phoenix_t016", 16.6, "Act III: Kintsugi Supernova & I SURVIVED"),
    ("act04_scales_t034", 34.0, "Act IV: Balance Scales of Bias & Gaussian Curve"),
    ("act05_envelopes_t048", 48.0, "Act V: Sealed Envelopes & Tumbling Dice"),
    ("act06_murmuration_t065", 65.0, "Act VI: Starling Murmuration Chorus 1"),
    ("act07_cigarette_t098", 98.0, "Act VII: Cigarette Smoke & UK Doctor Map"),
    ("act08_globe_t135", 135.0, "Act VIII: 3D Point-Cloud Rotating Globe Chorus 2"),
    ("act09_beacons_t158", 158.0, "Act IX: Nine-Pointed Beacon Radial Constellation"),
    ("act10_stillwater_t175", 175.0, "Act X: Antique Watch & Still Water Line Outro"),
]

def main():
    if not os.path.exists(VIDEO_PATH):
        print(f"Error: Video file not found at {VIDEO_PATH}")
        return

    print("Extracting 10 QA frames across all 10 Acts...")
    for slug, timestamp, label in ACTS:
        out_png = os.path.join(ARTIFACT_DIR, f"qa_1m_{slug}.png")
        cmd = [
            "ffmpeg", "-y",
            "-ss", str(timestamp),
            "-i", VIDEO_PATH,
            "-vframes", "1",
            "-q:v", "2",
            out_png
        ]
        res = subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if res.returncode == 0:
            print(f"[OK] Extracted {slug}.png at {timestamp}s ({label})")
        else:
            print(f"[FAILED] Could not extract frame at {timestamp}s")

if __name__ == "__main__":
    main()

