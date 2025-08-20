#!/usr/bin/env python3

import argparse
import re
import sys
from typing import Dict, Any

try:
    from yt_dlp import YoutubeDL
    from yt_dlp.utils import DownloadError
except ImportError as e:
    print("Error: Missing dependency 'yt-dlp'.\n"
          "Install it first, e.g.: pip install -r requirements.txt", file=sys.stderr)
    sys.exit(1)

YOUTUBE_URL_RE = re.compile(r"^(https?://)?(www\.)?(youtube\.com|youtu\.be)/.+", re.IGNORECASE)


def validate_url(url: str) -> bool:
    return bool(YOUTUBE_URL_RE.match(url))


def build_opts(output_type: str) -> Dict[str, Any]:
    common_opts: Dict[str, Any] = {
        # Save to current directory using the video title as filename
        'outtmpl': '%(title)s.%(ext)s',
        'noplaylist': True,
        'quiet': False,
        'no_warnings': True,
        'restrictfilenames': True,
        # Simple progress output
        'progress_hooks': [progress_hook],
    }

    if output_type == 'mp3':
        opts = {
            'format': 'bestaudio/best',
            'postprocessors': [
                {
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': '192',
                }
            ],
            'postprocessor_args': [
                '-ar', '44100'
            ],
        }
        common_opts.update(opts)
        return common_opts
    elif output_type == 'mp4':
        # Prefer MP4 containers when possible
        opts = {
            'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
            'merge_output_format': 'mp4',
        }
        common_opts.update(opts)
        return common_opts
    else:
        raise ValueError("Unsupported format. Choose 'mp3' or 'mp4'.")


def progress_hook(d):
    if d.get('status') == 'downloading':
        # Minimal inline progress feedback
        total = d.get('total_bytes') or d.get('total_bytes_estimate')
        downloaded = d.get('downloaded_bytes')
        if total and downloaded:
            pct = downloaded / total * 100
            sys.stdout.write(f"\rDownloading: {pct:5.1f}%")
            sys.stdout.flush()
    elif d.get('status') == 'finished':
        sys.stdout.write("\rDownload complete. Processing...\n")
        sys.stdout.flush()


def download(url: str, output_type: str) -> int:
    try:
        ydl_opts = build_opts(output_type)
        with YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        print(f"Saved as {output_type.upper()} in current directory.")
        return 0
    except DownloadError as de:
        msg = str(de)
        if 'ffmpeg' in msg.lower():
            print("Error: ffmpeg is required for this operation but was not found.\n"
                  "Please install ffmpeg and try again.", file=sys.stderr)
        else:
            print(f"Download error: {msg}", file=sys.stderr)
        return 2
    except ValueError as ve:
        print(str(ve), file=sys.stderr)
        return 3
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        return 4


def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        description='Download a YouTube video as MP3 (default) or MP4.',
    )
    parser.add_argument('url', help='YouTube URL to download')
    parser.add_argument('-f', '--format', dest='fmt', default='mp3', choices=['mp3', 'mp4'],
                        help='Output format (mp3 or mp4). Default: mp3')
    return parser.parse_args(argv)


def main(argv=None) -> int:
    args = parse_args(argv)

    if not validate_url(args.url):
        print('Error: Please provide a valid YouTube URL (youtube.com or youtu.be).', file=sys.stderr)
        return 1

    output_type = args.fmt.lower()
    return download(args.url, output_type)


if __name__ == '__main__':
    sys.exit(main())

