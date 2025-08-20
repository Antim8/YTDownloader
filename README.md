# YTDownloader

A simple command-line utility to download YouTube content as MP3 (default) or MP4 using yt-dlp.

## Requirements
- Python 3.8+
- yt-dlp (installed via requirements.txt)
- ffmpeg (required for audio extraction and muxing)

On macOS (Homebrew):

```
brew install ffmpeg
```

## Installation
```
cd YTDownloader
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Usage
Basic (MP3 default):
```
python ytdownloader.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
```

Explicit MP4:
```
python ytdownloader.py -f mp4 "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
```

Options:
- url (positional): YouTube link
- -f, --format: mp3 or mp4 (default: mp3)

Files are saved in the current directory, using the video title as the filename.

## Notes
- Some videos may have restrictions that prevent downloading.
- If you see an error mentioning ffmpeg, ensure it is installed and available in your PATH.

