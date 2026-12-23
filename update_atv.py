#!/usr/bin/env python3
"""Resolve ATV's official livestream page into a single-channel M3U playlist."""
import subprocess
from pathlib import Path
from urllib.parse import urlsplit

SOURCE = "https://www.atv.com.tr/canli-yayin"
OUTPUT = Path("ATV.m3u")

def main():
    proc = subprocess.run(
        ["streamlink", "--stream-url", SOURCE, "best"],
        text=True, capture_output=True, timeout=90, check=True,
    )
    stream_url = proc.stdout.strip()
    parsed = urlsplit(stream_url)
    if (not stream_url.startswith("https://")
        or "\n" in stream_url
        or not parsed.hostname
        or not parsed.path.endswith(".m3u8")):
        raise ValueError("Streamlink did not return a single valid HTTPS HLS URL")

    playlist = (
        '#EXTM3U\n'
        '#EXTINF:-1 tvg-id="ATV.tr" group-title="Ulusal",ATV\n'
        + stream_url + '\n'
    )
    if OUTPUT.exists() and OUTPUT.read_text(encoding="utf-8") == playlist:
        print("ATV.m3u unchanged")
    else:
        OUTPUT.write_text(playlist, encoding="utf-8")
        print("ATV.m3u updated (stream address withheld from logs)")

if __name__ == "__main__":
    main()
