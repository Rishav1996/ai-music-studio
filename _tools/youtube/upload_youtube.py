"""
Resumable YouTube Data API v3 uploader for @algorythmchronicles.

Implements Google's official Uploading a Video best practices:
- Resumable MediaFileUpload with strict 256 KB chunksize multiples (--chunk-mb)
- Jittered exponential backoff (MAX_RETRIES=10) on HTTP 500/502/503/504 & network errors
- notifySubscribers query parameter (--no-notify)
- Scheduled publishing (--publish-at) with mandatory privacyStatus='private' guard
- Optional containsSyntheticMedia disclosure (--synthetic-media)
- Duplicate-safe playlist insertion & post-upload videos.list verification
- Matches live Volume 3 metadata format while enforcing Vol 4 playlist separation
"""

import argparse
import http.client
import json
import random
import re
import time
from pathlib import Path

from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from googleapiclient.http import MediaFileUpload

YOUTUBE_DIR = Path(__file__).resolve().parent
DEFAULT_TOKEN_PATH = YOUTUBE_DIR / "youtube_token.json"
SCOPES = [
    "https://www.googleapis.com/auth/youtube.upload",
    "https://www.googleapis.com/auth/youtube",
]

CHUNK_UNIT_BYTES = 256 * 1024  # 256 KB mandatory resumable upload unit
MAX_RETRIES = 10
RETRIABLE_STATUS_CODES = {500, 502, 503, 504}
RETRIABLE_EXCEPTIONS = (
    http.client.HTTPException,
    IOError,
    ConnectionError,
    TimeoutError,
)

ISO_8601_UTC_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:\d{2})$")

VOL3_PLAYLIST_TITLE = "Statistics | Vol 3 - The Pattern Seekers"
DEFAULT_VOL4_PLAYLIST_TITLE = "Statistics | Vol 4 - The Bayesian Mind"

VOL4_PLAYLIST_DESCRIPTION = """🚀 Five minds across three centuries who overturned certainty itself—turning hidden drafts in a minister's drawer, wartime card games at Los Alamos, and mathematical survival into the engine of Bayesian AI.

Every modern diagnostic test, A/B decision engine, Monte Carlo simulation, and Bayesian neural network traces back to one radical shift: probability is not just the frequency of coins—it is rational belief updated step by step as evidence arrives.

Welcome to Volume 4 ("The Bayesian Mind") of The Statistics Series on Algorhythm Chronicles. Strictly separated into its own volume playlist from Volumes 1–3, this five-track journey follows Thomas Bayes, Richard Price, Pierre-Simon Laplace, Stanisław Ulam & John von Neumann, and Harold Jeffreys.

---
🎵 TRACKLIST & NARRATIVE CHAPTERS:

• Track 01: What the Minister Didn't Publish (Thomas Bayes) | Official Future R&B / Melodic House
An 18th-century minister rolls balls across a billiard table to solve inverse probability—and hides the secret of updating belief in his desk drawer.

• Track 02: The Friend Who Told the World (Richard Price) | Official Synth-Pop / Uplifting Pop-Country
When Bayes dies in 1761, his loyal friend rescues the unpublished papers and carries Bayes' Theorem to the Royal Society in 1763.

• Track 03: Napoleon's Mathematician (Pierre-Simon Laplace) | Official Dark Nu-Disco / French Electro-Pop
A cider farmer's son extends Bayesian inference across revolutions, empires, and celestial mechanics—updating his own odds to survive falling kings.

• Track 04: Solitaire (Stanisław Ulam & John von Neumann) | Official Future Bass / Driving Synth-Rock
Recovering from brain surgery with a deck of cards, Ulam invents Monte Carlo simulation—turning random sampling into scientific discovery.

• Track 05: Ninety-Eight Years of Being Right (Harold Jeffreys) | Official Melodic House / Uplifting Dance-Pop
Outnumbered for decades while frequentism ruled statistics, Jeffreys lives to ninety-eight to see modern science and computing vindicate objective Bayesianism.

---
🎬 VISUAL & PRODUCTION CREDITS:
• Composed & Produced by: Rishav Saigal
• Visual Concept: 1-Million Dot Pure Black & White Engine (Monochrome Binary Stardust)
• Animation & GPU Pipeline: ModernGL, Python Numba Parallel JIT, FFmpeg NVENC 1080p60
• Music Generation: Google Flow Music
• Master Series: The Statistics Series · Algorhythm Chronicles

---
📰 DEEP-DIVE NEWSLETTER:
Read the accompanying historical essays and mathematical breakdowns on the Algorhythm Chronicles newsletter:
https://www.linkedin.com/newsletters/algorhythm-chronicles-7215951838"""

PLAYLIST_DESCRIPTIONS = {
    DEFAULT_VOL4_PLAYLIST_TITLE: VOL4_PLAYLIST_DESCRIPTION,
}


def discover_client_secret(explicit_path: str | None = None) -> Path:
    """Finds the OAuth Desktop client secret JSON in _tools/youtube/."""
    if explicit_path:
        p = Path(explicit_path)
        if not p.is_file():
            raise FileNotFoundError(f"OAuth client secret not found: {p}")
        return p
    matches = sorted(YOUTUBE_DIR.glob("client_secret*.json"))
    if not matches:
        raise FileNotFoundError(
            f"No client_secret*.json found in {YOUTUBE_DIR}. Place your Google OAuth Desktop JSON there."
        )
    return matches[0]


def parse_youtube_metadata(meta_path: Path) -> tuple[str, str, list[str]]:
    """Extracts VIDEO TITLE, VIDEO DESCRIPTION, and TAGS from YOUTUBE_METADATA.md."""
    raw = meta_path.read_text(encoding="utf-8")

    def extract_section(heading: str) -> str:
        pat = rf"##\s+{re.escape(heading)}[^\n]*\n+```text\r?\n(.*?)\r?\n```"
        m = re.search(pat, raw, flags=re.S)
        if not m:
            raise ValueError(f"Could not find ```text``` block under '## {heading}' in {meta_path}")
        return m.group(1).strip()

    title = extract_section("VIDEO TITLE")
    description = extract_section("VIDEO DESCRIPTION")
    tags_raw = extract_section("TAGS")
    tags = [t.strip() for t in tags_raw.split(",") if t.strip()]
    return title, description, tags


def resolve_default_media(track_dir: Path, video_arg: str | None, thumb_arg: str | None) -> tuple[Path, Path]:
    """Resolves the master 1080p60 MP4 and 4K 16:9 cover PNG for a track directory."""
    if video_arg:
        video_path = Path(video_arg)
    else:
        candidates = sorted(
            p for p in track_dir.glob("*1080p60).mp4") if "[Web 320kbps]" not in p.name
        )
        if not candidates:
            candidates = sorted(p for p in track_dir.glob("*.mp4") if "[Web 320kbps]" not in p.name)
        if not candidates:
            raise FileNotFoundError(f"No master .mp4 found in {track_dir}")
        video_path = candidates[0]

    if thumb_arg:
        thumb_path = Path(thumb_arg)
    else:
        thumbs = sorted(track_dir.glob("*Cover (16x9 4K).png"))
        if not thumbs:
            thumbs = sorted(track_dir.glob("*16x9*.png"))
        if not thumbs:
            raise FileNotFoundError(f"No 16:9 4K cover .png found in {track_dir}")
        thumb_path = thumbs[0]

    return video_path, thumb_path


def resolve_chunk_bytes(chunk_mb: float) -> int:
    """Validates chunk_mb as a positive multiple of 256 KB per Google's resumable upload spec."""
    if chunk_mb <= 0:
        raise ValueError(f"--chunk-mb must be positive, got {chunk_mb}")
    chunk_bytes = int(round(chunk_mb * 1024 * 1024))
    if chunk_bytes < CHUNK_UNIT_BYTES or chunk_bytes % CHUNK_UNIT_BYTES != 0:
        raise ValueError(
            f"--chunk-mb {chunk_mb} ({chunk_bytes} bytes) is not an exact multiple of 256 KB "
            f"(262,144 bytes). Use multiples of 0.25 MB (e.g., 1, 2, 4, 8)."
        )
    return chunk_bytes


def validate_upload_payload(
    title: str,
    description: str,
    tags: list[str],
    video_path: Path,
    thumb_path: Path,
    playlist_title: str,
    privacy: str,
    publish_at: str | None,
    chunk_mb: float,
) -> dict:
    """Enforces YouTube API limits, Google resumable rules, and release standards."""
    chunk_bytes = resolve_chunk_bytes(chunk_mb)

    if publish_at:
        if not ISO_8601_UTC_RE.match(publish_at):
            raise ValueError(
                f"Invalid --publish-at '{publish_at}'. Expected ISO 8601 format like '2026-12-01T12:00:00Z'."
            )
        if privacy != "private":
            raise ValueError(
                f"YouTube API requires --privacy private when --publish-at is set (got --privacy {privacy})."
            )

    if not video_path.is_file():
        raise FileNotFoundError(f"Video file not found: {video_path}")
    if not thumb_path.is_file():
        raise FileNotFoundError(f"Thumbnail file not found: {thumb_path}")

    thumb_bytes = thumb_path.stat().st_size
    if thumb_bytes > 2_097_152:
        raise ValueError(f"Thumbnail exceeds YouTube 2 MB limit: {thumb_bytes} bytes ({thumb_path})")

    if len(title) > 100:
        raise ValueError(f"YouTube title exceeds 100 chars ({len(title)}): {title}")
    if "<" in description or ">" in description:
        raise ValueError("YouTube description contains forbidden '<' or '>' characters")
    for placeholder in ("[YouTube", "[Flow Music", "TBD"):
        if placeholder in description or placeholder in title:
            raise ValueError(f"Placeholder '{placeholder}' found in metadata")

    # YouTube treats multi-word tags as quoted in its 500-char calculation; enforce strict bound.
    joined_tags = ",".join(tags)
    yt_effective_len = sum(len(t) + (2 if " " in t else 0) + 1 for t in tags) - 1 if tags else 0
    if len(joined_tags) > 500 or yt_effective_len > 500:
        raise ValueError(
            f"Combined tags exceed YouTube 500-char budget: comma_len={len(joined_tags)}, yt_effective={yt_effective_len}"
        )

    if playlist_title.strip() == VOL3_PLAYLIST_TITLE:
        raise ValueError(f"Refusing to push Vol 4 track into Vol 3 playlist '{VOL3_PLAYLIST_TITLE}'")

    return {
        "title_len": len(title),
        "desc_len": len(description),
        "tag_count": len(tags),
        "tags_comma_len": len(joined_tags),
        "tags_yt_effective_len": yt_effective_len,
        "video_mb": round(video_path.stat().st_size / (1024 * 1024), 2),
        "thumb_kb": round(thumb_bytes / 1024.0, 2),
        "chunk_bytes": chunk_bytes,
    }


def get_authenticated_youtube(client_secret_path: Path, token_path: Path):
    """Performs or refreshes OAuth 2.0 credentials for YouTube Data API v3."""
    from google.auth.exceptions import RefreshError
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow

    creds = None
    if token_path.is_file():
        creds = Credentials.from_authorized_user_file(str(token_path), SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            try:
                creds.refresh(Request())
            except RefreshError:
                print("  Cached OAuth token was revoked or expired; launching fresh browser OAuth consent...", flush=True)
                creds = None
        if not creds or not creds.valid:
            flow = InstalledAppFlow.from_client_secrets_file(str(client_secret_path), SCOPES)
            creds = flow.run_local_server(port=0, prompt="consent")
        token_path.parent.mkdir(parents=True, exist_ok=True)
        token_path.write_text(creds.to_json(), encoding="utf-8")

    return build("youtube", "v3", credentials=creds)


def resumable_upload(request) -> dict:
    """Executes a resumable videos.insert request with jittered exponential backoff."""
    response = None
    error = None
    retry = 0
    last_pct = -1

    while response is None:
        try:
            status, response = request.next_chunk()
            if status:
                pct = int(status.progress() * 100)
                if pct >= last_pct + 10:
                    print(f"  Upload progress: {pct}%", flush=True)
                    last_pct = pct
            retry = 0
        except HttpError as e:
            if e.resp.status in RETRIABLE_STATUS_CODES:
                error = f"Retriable HTTP {e.resp.status}: {e.content}"
            else:
                raise
        except RETRIABLE_EXCEPTIONS as e:
            error = f"Retriable network error: {e}"

        if error is not None:
            retry += 1
            if retry > MAX_RETRIES:
                raise RuntimeError(f"Exceeded {MAX_RETRIES} retries during upload: {error}")
            sleep_s = random.random() * min(64, 2**retry)
            print(f"  {error} -> retrying in {sleep_s:.2f}s (attempt {retry}/{MAX_RETRIES})", flush=True)
            time.sleep(sleep_s)
            error = None

    if "id" not in response:
        raise RuntimeError(f"Upload finished with unexpected response payload: {response}")
    return response


def find_or_create_playlist(youtube, title: str, privacy: str) -> tuple[str, bool]:
    """Finds an existing channel playlist matching exact title, or creates a new separate one."""
    page_token = None
    while True:
        resp = (
            youtube.playlists()
            .list(part="snippet,status,contentDetails", mine=True, maxResults=50, pageToken=page_token)
            .execute()
        )
        for item in resp.get("items", []):
            if item["snippet"]["title"].strip() == title.strip():
                return item["id"], False
        page_token = resp.get("nextPageToken")
        if not page_token:
            break

    desc = PLAYLIST_DESCRIPTIONS.get(title, "")
    created = (
        youtube.playlists()
        .insert(
            part="snippet,status",
            body={
                "snippet": {
                    "title": title,
                    "description": desc,
                    "defaultLanguage": "en-IN",
                },
                "status": {"privacyStatus": privacy},
            },
        )
        .execute()
    )
    return created["id"], True


def playlist_contains_video(youtube, playlist_id: str, video_id: str) -> bool:
    """Checks whether video_id is already present in playlist_id to prevent duplicate inserts."""
    page_token = None
    while True:
        resp = (
            youtube.playlistItems()
            .list(part="contentDetails", playlistId=playlist_id, maxResults=50, pageToken=page_token)
            .execute()
        )
        for item in resp.get("items", []):
            if item.get("contentDetails", {}).get("videoId") == video_id:
                return True
        page_token = resp.get("nextPageToken")
        if not page_token:
            break
    return False


def update_metadata_file_urls(meta_path: Path, video_url: str, playlist_url: str) -> None:
    """Inserts or updates Live YouTube URL and Live Playlist URL inside YOUTUBE_METADATA.md."""
    text = meta_path.read_text(encoding="utf-8")
    url_block = f"**Live YouTube URL:** {video_url}  \n**Live Playlist URL:** {playlist_url}"

    if "**Live YouTube URL:**" in text:
        text = re.sub(
            r"\*\*Live YouTube URL:\*\*[^\n]*(?:\n\*\*Live Playlist URL:\*\*[^\n]*)?",
            url_block,
            text,
            count=1,
        )
    else:
        anchor = "\n---\n\n## VIDEO DESCRIPTION"
        if anchor in text:
            text = text.replace(anchor, f"\n{url_block}\n{anchor}", 1)
        else:
            text = text.rstrip() + f"\n\n{url_block}\n"

    meta_path.write_text(text, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Upload Track MP4 + 4K Thumbnail to YouTube & assign Volume playlist")
    parser.add_argument("--track-dir", required=True, help="Path to track folder containing YOUTUBE_METADATA.md")
    parser.add_argument("--video", help="Optional explicit path to .mp4 video file")
    parser.add_argument("--thumbnail", help="Optional explicit path to 16:9 4K cover .png")
    parser.add_argument("--playlist-title", default=DEFAULT_VOL4_PLAYLIST_TITLE, help="Exact target YouTube playlist title")
    parser.add_argument("--privacy", default="unlisted", choices=["private", "unlisted", "public"], help="Initial privacy status")
    parser.add_argument("--publish-at", help="Optional ISO 8601 schedule timestamp (requires --privacy private)")
    parser.add_argument("--chunk-mb", type=float, default=8.0, help="Resumable chunk size in MB (multiple of 0.25 MB)")
    parser.add_argument("--no-notify", action="store_true", help="Pass notifySubscribers=False on videos.insert")
    parser.add_argument("--synthetic-media", action="store_true", help="Set status.containsSyntheticMedia=True")
    parser.add_argument("--position", type=int, default=None, help="Optional 0-based playlist position (default: append in order)")
    parser.add_argument("--client-secret", help="Optional explicit path to Google OAuth client_secret*.json")
    parser.add_argument("--dry-run", action="store_true", help="Validate payload and print exact plan without calling write APIs")
    args = parser.parse_args()

    track_dir = Path(args.track_dir)
    meta_path = track_dir / "YOUTUBE_METADATA.md"
    if not meta_path.is_file():
        raise FileNotFoundError(f"YOUTUBE_METADATA.md not found in {track_dir}")

    title, description, tags = parse_youtube_metadata(meta_path)
    video_path, thumb_path = resolve_default_media(track_dir, args.video, args.thumbnail)
    metrics = validate_upload_payload(
        title=title,
        description=description,
        tags=tags,
        video_path=video_path,
        thumb_path=thumb_path,
        playlist_title=args.playlist_title,
        privacy=args.privacy,
        publish_at=args.publish_at,
        chunk_mb=args.chunk_mb,
    )

    status_obj = {
        "privacyStatus": args.privacy,
        "madeForKids": False,
        "selfDeclaredMadeForKids": False,
        "license": "youtube",
        "embeddable": True,
        "publicStatsViewable": True,
    }
    if args.publish_at:
        status_obj["publishAt"] = args.publish_at
    if args.synthetic_media:
        status_obj["containsSyntheticMedia"] = True

    body = {
        "snippet": {
            "title": title,
            "description": description,
            "tags": tags,
            "categoryId": "10",
            "defaultLanguage": "en-IN",
            "defaultAudioLanguage": "en-IN",
        },
        "status": status_obj,
    }
    notify_subscribers = not args.no_notify

    secret_path = discover_client_secret(args.client_secret)

    print("=== YOUTUBE UPLOAD VALIDATION SUMMARY ===")
    print(f"Track Dir         : {track_dir}")
    print(f"Video File        : {video_path} ({metrics['video_mb']} MB)")
    print(f"Thumbnail File    : {thumb_path} ({metrics['thumb_kb']} KB <= 2048 KB)")
    print(f"Playlist Target   : {args.playlist_title} (separate from Vol 3)")
    print(f"Privacy           : {args.privacy}")
    print(f"Publish At        : {args.publish_at or 'immediate'}")
    print(f"Notify Subscribers: {notify_subscribers}")
    print(f"Chunk Size        : {args.chunk_mb} MB ({metrics['chunk_bytes']} bytes, 256 KB multiple)")
    print(f"OAuth Client      : {secret_path.name}")
    print(f"Metrics           : {json.dumps(metrics)}")
    print(f"Title             : {title}")

    if args.dry_run:
        print("\n=== DRY-RUN PAYLOAD SNIPPET & STATUS ===")
        print(json.dumps(body, indent=2, ensure_ascii=False))
        print("DRY-RUN PASSED: Zero write calls made.")
        return

    youtube = get_authenticated_youtube(secret_path, DEFAULT_TOKEN_PATH)

    print("\n[1/5] Uploading video via resumable MediaFileUpload (exponential backoff enabled)...", flush=True)
    media = MediaFileUpload(
        str(video_path),
        mimetype="video/mp4",
        chunksize=metrics["chunk_bytes"],
        resumable=True,
    )
    req = youtube.videos().insert(
        part="snippet,status",
        body=body,
        media_body=media,
        notifySubscribers=notify_subscribers,
    )
    response = resumable_upload(req)

    video_id = response["id"]
    video_url = f"https://youtu.be/{video_id}"
    print(f"  Uploaded videoId={video_id} ({video_url})", flush=True)

    print("[2/5] Setting 4K custom thumbnail...", flush=True)
    thumb_media = MediaFileUpload(str(thumb_path), mimetype="image/png", resumable=False)
    thumb_resp = youtube.thumbnails().set(videoId=video_id, media_body=thumb_media).execute()
    print(f"  Thumbnail applied: {len(thumb_resp.get('items', []))} item(s)", flush=True)

    print(f"[3/5] Ensuring separate playlist '{args.playlist_title}'...", flush=True)
    playlist_id, created = find_or_create_playlist(youtube, args.playlist_title, args.privacy)
    playlist_url = f"https://www.youtube.com/playlist?list={playlist_id}"
    print(f"  Playlist {'CREATED' if created else 'REUSED'}: {playlist_id} ({playlist_url})", flush=True)

    print("[4/5] Adding video to playlist (duplicate-safe)...", flush=True)
    if playlist_contains_video(youtube, playlist_id, video_id):
        print(f"  Skipped insert: videoId={video_id} already in playlist {playlist_id}", flush=True)
    else:
        item_snippet = {
            "playlistId": playlist_id,
            "resourceId": {
                "kind": "youtube#video",
                "videoId": video_id,
            },
        }
        if args.position is not None:
            item_snippet["position"] = args.position
        youtube.playlistItems().insert(
            part="snippet",
            body={"snippet": item_snippet},
        ).execute()
        print(f"  Added videoId={video_id} to playlist {playlist_id}", flush=True)

    print("[5/5] Verifying uploaded video via videos.list...", flush=True)
    verify = youtube.videos().list(part="snippet,status", id=video_id).execute()
    items = verify.get("items", [])
    if items:
        st = items[0].get("status", {})
        sn = items[0].get("snippet", {})
        print(
            f"  Verified: uploadStatus={st.get('uploadStatus')} | privacy={st.get('privacyStatus')} | "
            f"categoryId={sn.get('categoryId')} | lang={sn.get('defaultLanguage')}",
            flush=True,
        )

    update_metadata_file_urls(meta_path, video_url, playlist_url)
    print(f"  Updated {meta_path} with Live YouTube URL and Playlist URL.", flush=True)
    print(f"DONE: videoId={video_id} | playlistId={playlist_id}", flush=True)


if __name__ == "__main__":
    main()
