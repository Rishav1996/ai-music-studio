"""
Read-only YouTube Data API v3 auditor for @algorythmchronicles.

Reads GOOGLE_CLOUD_API from environment or repo .env without ever printing secrets,
fetches channel stats, playlists, and uploaded videos, and prints a concise summary.
"""

import argparse
import json
import os
import urllib.parse
import urllib.request
from pathlib import Path

CHANNEL_ID_DEFAULT = "UCh2FmsvvhBsu8L0HsJgh9-A"
SEED_VIDEO_ID = "0_1EuFoy4CA"
REPO_ROOT = Path(__file__).resolve().parents[2]


def load_google_api_key() -> str:
    """Loads GOOGLE_CLOUD_API from environment or repository .env."""
    env_val = os.environ.get("GOOGLE_CLOUD_API", "").strip()
    if env_val:
        return env_val

    env_path = REPO_ROOT / ".env"
    if env_path.is_file():
        for line in env_path.read_text(encoding="utf-8").splitlines():
            stripped = line.strip()
            if not stripped or stripped.startswith("#") or "=" not in stripped:
                continue
            k, v = stripped.split("=", 1)
            if k.strip() == "GOOGLE_CLOUD_API":
                cleaned = v.strip().strip('"').strip("'")
                if cleaned:
                    return cleaned

    raise RuntimeError("GOOGLE_CLOUD_API not found in environment or .env")


def yt_get(endpoint: str, params: dict, api_key: str) -> dict:
    """Executes a read-only YouTube Data API v3 GET request."""
    query = urllib.parse.urlencode({**params, "key": api_key})
    url = f"https://www.googleapis.com/youtube/v3/{endpoint}?{query}"
    with urllib.request.urlopen(url, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_channel_snapshot(api_key: str, channel_id: str = CHANNEL_ID_DEFAULT) -> dict:
    """Fetches channel details, all playlists, and all public uploaded videos."""
    ch_resp = yt_get(
        "channels",
        {"part": "snippet,contentDetails,statistics", "id": channel_id},
        api_key,
    )
    items = ch_resp.get("items", [])
    if not items:
        seed = yt_get("videos", {"part": "snippet", "id": SEED_VIDEO_ID}, api_key)
        seed_items = seed.get("items", [])
        if not seed_items:
            raise RuntimeError(f"Could not resolve channel {channel_id}")
        channel_id = seed_items[0]["snippet"]["channelId"]
        items = yt_get(
            "channels",
            {"part": "snippet,contentDetails,statistics", "id": channel_id},
            api_key,
        ).get("items", [])

    ch = items[0]
    uploads_pid = ch["contentDetails"]["relatedPlaylists"]["uploads"]

    playlists_raw = []
    page_token = None
    while True:
        params = {"part": "snippet,contentDetails,status", "channelId": channel_id, "maxResults": 50}
        if page_token:
            params["pageToken"] = page_token
        resp = yt_get("playlists", params, api_key)
        playlists_raw.extend(resp.get("items", []))
        page_token = resp.get("nextPageToken")
        if not page_token:
            break

    playlists = []
    for pl in playlists_raw:
        pl_items = yt_get(
            "playlistItems",
            {"part": "contentDetails", "playlistId": pl["id"], "maxResults": 50},
            api_key,
        ).get("items", [])
        playlists.append(
            {
                "id": pl["id"],
                "title": pl["snippet"]["title"],
                "description": pl["snippet"].get("description", ""),
                "itemCount": pl["contentDetails"]["itemCount"],
                "privacy": pl["status"]["privacyStatus"],
                "videoIds": [x["contentDetails"]["videoId"] for x in pl_items],
            }
        )

    upload_ids = []
    page_token = None
    while True:
        params = {"part": "contentDetails", "playlistId": uploads_pid, "maxResults": 50}
        if page_token:
            params["pageToken"] = page_token
        resp = yt_get("playlistItems", params, api_key)
        upload_ids.extend(x["contentDetails"]["videoId"] for x in resp.get("items", []))
        page_token = resp.get("nextPageToken")
        if not page_token:
            break

    videos = []
    for i in range(0, len(upload_ids), 50):
        batch = upload_ids[i : i + 50]
        v_resp = yt_get(
            "videos",
            {"part": "snippet,contentDetails,status,statistics", "id": ",".join(batch)},
            api_key,
        )
        videos.extend(v_resp.get("items", []))

    return {
        "channel": {
            "id": channel_id,
            "title": ch["snippet"]["title"],
            "customUrl": ch["snippet"].get("customUrl"),
            "statistics": ch.get("statistics", {}),
            "uploads": uploads_pid,
        },
        "playlists": playlists,
        "video_count": len(videos),
        "videos": videos,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Read-only @algorythmchronicles YouTube channel auditor")
    parser.add_argument("--channel-id", default=CHANNEL_ID_DEFAULT, help="YouTube channel ID")
    parser.add_argument("--summary", action="store_true", help="Print readable playlist and video summary")
    parser.add_argument("--json-out", help="Optional path to save full snapshot JSON")
    args = parser.parse_args()

    api_key = load_google_api_key()
    snapshot = fetch_channel_snapshot(api_key, args.channel_id)

    if args.json_out:
        out_path = Path(args.json_out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(snapshot, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"Saved snapshot JSON to: {out_path}")

    ch = snapshot["channel"]
    stats = ch["statistics"]
    print(
        f"Channel: {ch['title']} ({ch.get('customUrl')}) [{ch['id']}] | "
        f"Subscribers: {stats.get('subscriberCount')} | Views: {stats.get('viewCount')} | "
        f"Playlists: {len(snapshot['playlists'])} | Videos: {snapshot['video_count']}"
    )

    if args.summary or not args.json_out:
        print("\n=== PLAYLISTS ===")
        for pl in snapshot["playlists"]:
            print(f"- {pl['id']} | {pl['title']} | items={pl['itemCount']} | privacy={pl['privacy']}")

        print("\n=== VIDEOS (newest first) ===")
        for idx, vid in enumerate(snapshot["videos"], start=1):
            sn = vid["snippet"]
            st = vid["status"]
            cd = vid["contentDetails"]
            print(
                f"{idx:02d} | {vid['id']} | {sn['publishedAt'][:10]} | cat={sn.get('categoryId')} | "
                f"lang={sn.get('defaultLanguage')}/{sn.get('defaultAudioLanguage')} | "
                f"cap={cd.get('caption')} | kids={st.get('madeForKids')} | "
                f"tags={len(sn.get('tags', []))} | {sn['title']}"
            )


if __name__ == "__main__":
    main()
