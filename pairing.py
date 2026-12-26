#!/usr/bin/env python3
"""Alfred Script Filter: check whether a still + movie pair as one Live Photo.

Usage: livephoto <still-path> <movie-path>
Reads the Apple content identifier from both files locally (XMP
ContentIdentifier in the still, com.apple.quicktime.content.identifier
in the movie) and reports whether they match. No uploads, no network.
"""
import json, os, re, shlex, sys

UUID_RE = re.compile(rb"[0-9A-Fa-f]{8}-[0-9A-Fa-f]{4}-[0-9A-Fa-f]{4}-[0-9A-Fa-f]{4}-[0-9A-Fa-f]{12}")
MARKERS = (b"com.apple.quicktime.content.identifier", b"content.identifier",
           b"ContentIdentifier", b"contentIdentifier")
CONVERT_URL = "https://livephotopro.com/video-to-live-photo"

def find_id(path):
    try:
        with open(path, "rb") as f:
            data = f.read(8 * 1024 * 1024)
    except OSError:
        return None
    for marker in MARKERS:
        idx = data.find(marker)
        while idx != -1:
            m = UUID_RE.search(data[idx:idx + 512])
            if m:
                return m.group(0).decode("ascii").upper()
            idx = data.find(marker, idx + 1)
    return None

def item(title, subtitle, arg, valid=True):
    return {"title": title, "subtitle": subtitle, "arg": arg, "valid": valid}

def main():
    query = sys.argv[1] if len(sys.argv) > 1 else ""
    try:
        parts = [os.path.expanduser(p) for p in shlex.split(query)]
    except ValueError:
        parts = []
    if len(parts) != 2:
        items = [item("Live Photo Pairing Check",
                      "Type two file paths: still (HEIC/JPG) then movie (MOV) — drag files in or paste paths",
                      CONVERT_URL, valid=False),
                 item("Need to make a Live Photo from a video?",
                      "Free in-browser converter, files stay on your device — Enter opens it",
                      CONVERT_URL)]
        print(json.dumps({"items": items})); return
    still, movie = parts
    for p in (still, movie):
        if not os.path.isfile(p):
            print(json.dumps({"items": [item("File not found", p, CONVERT_URL, valid=False)]})); return
    sid, mid = find_id(still), find_id(movie)
    if sid and mid and sid == mid:
        items = [item("✓ They pair as one Live Photo",
                      f"Matching content identifier {sid} — Enter copies it", sid)]
    elif sid and mid:
        items = [item("✗ Content identifiers differ — they will not pair",
                      f"Still {sid} vs movie {mid}. Re-export the pair, or rebuild a Live Photo from the video (Cmd+Enter)",
                      f"still={sid} movie={mid}")]
    elif not sid and not mid:
        items = [item("No content identifier found in either file",
                      "A static photo alone cannot become a Live Photo; you need the paired movie. Cmd+Enter: convert a video instead",
                      "no-identifier")]
    else:
        missing = "still" if not sid else "movie"
        items = [item(f"Identifier missing in the {missing}",
                      f"Found: {sid or mid}. The pair is incomplete — Photos will likely import them separately",
                      sid or mid)]
    items.append(item("Convert a video to a Live Photo (free, in-browser)",
                      "livephotopro.com — local conversion, no upload", CONVERT_URL))
    print(json.dumps({"items": items}))

if __name__ == "__main__":
    main()
