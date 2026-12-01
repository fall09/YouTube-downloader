# YouTube Video Downloader

A small Python app that downloads a YouTube video as an MP4 file. It can be used through a simple Tkinter window or from the terminal.

## Features

- Picks the highest-resolution video-only MP4 stream and the best audio stream
- Merges them with FFmpeg without re-encoding
- Saves files as `YYYY-MM-DD_Video Title.mp4` (download date) in the `downloads/` folder
- Deletes temporary files automatically
- GUI with a progress indicator and pop-up messages

## Requirements

- Python 3
- [pytubefix](https://pypi.org/project/pytubefix/)
- [FFmpeg](https://ffmpeg.org/), available on your `PATH`
- Tkinter (for the GUI; included with most Python installations)

## Installation

Install the Python package:

```bash
pip install pytubefix
```

Install FFmpeg:

```bash
# macOS
brew install ffmpeg

# Windows
winget install Gyan.FFmpeg

# Ubuntu / Debian
sudo apt install ffmpeg
```

If Tkinter is missing:

```bash
# macOS (Homebrew Python)
brew install python-tk

# Ubuntu / Debian
sudo apt install python3-tk
```

## Usage

### GUI

```bash
python gui.py
```

Paste a YouTube link, then click **Download** or press Enter.

### Terminal

```bash
python main.py
```

Paste a YouTube link when prompted.

## Project Structure

```
.
├── gui.py        # Tkinter interface
├── main.py       # Terminal version
└── downloads/    # Created automatically on first download
```

## Disclaimer

This project is for learning purposes. Download only content you own or have permission to download, and follow YouTube's Terms of Service.
