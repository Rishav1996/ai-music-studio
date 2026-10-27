"""Audio Synchronization and Cue Helper for 'The Drug That Saved Me'.
Loads exact sentence and word boundaries from audio_timeline.json.
"""

import json
from pathlib import Path

TIMELINE_PATH = Path(__file__).resolve().parent.parent / "audio_timeline.json"


class AudioSync:
    def __init__(self, timeline_path=TIMELINE_PATH):
        with open(timeline_path, "r", encoding="utf-8") as f:
            self.data = json.load(f)
        self.segments = self.data["segments"]
        self.track_info = self.data["track_info"]
        self.bpm = self.track_info["tempo_bpm"]
        self.total_duration = self.track_info["duration_sec"]

    def get_segment(self, index):
        """Get segment by 0-based index."""
        if 0 <= index < len(self.segments):
            return self.segments[index]
        return None

    def get_time_range(self, start_idx, end_idx):
        """Get total start, end, and duration between segment indices (inclusive)."""
        s0 = self.segments[start_idx]
        s1 = self.segments[end_idx]
        t_start = s0["start"]
        t_end = s1["end"]
        return t_start, t_end, round(t_end - t_start, 2)

    def print_scene_breakdown(self):
        print(f"Total track duration: {self.total_duration}s | BPM: {self.bpm}")
        for i, s in enumerate(self.segments):
            print(f"[{i:02d}] {s['start']:6.2f}s - {s['end']:6.2f}s: {s['text'][:50]}...")


audio_sync = AudioSync()

if __name__ == "__main__":
    audio_sync.print_scene_breakdown()
