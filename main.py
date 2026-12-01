import re
import subprocess
import tempfile
from datetime import date
from pathlib import Path

from pytubefix import YouTube


# ---------- Download logic ----------
def download_video(url):
    yt = YouTube(url)

    # Highest-resolution, video-only mp4 stream
    video = (yt.streams.filter(adaptive=True, only_video=True, file_extension="mp4")
             .order_by("resolution").desc().first())
    # Best audio stream
    audio = yt.streams.get_audio_only()

    if video is None or audio is None:
        raise RuntimeError("No suitable stream found.")

    # project folder / downloads
    output_dir = Path(__file__).parent / "downloads"
    output_dir.mkdir(exist_ok=True)

    # replace characters that are not allowed in file names
    title = re.sub(r'[\\/:*?"<>|]', "-", yt.title)
    output_file = output_dir / f"{date.today().isoformat()}_{title}.mp4"

    # temporary files are deleted automatically when this block ends
    with tempfile.TemporaryDirectory() as temp_dir:
        video_path = video.download(output_path=temp_dir, filename="video.mp4")
        audio_path = audio.download(output_path=temp_dir, filename="audio.m4a")

        subprocess.run(
            ["ffmpeg", "-y", "-loglevel", "error",
             "-i", video_path, "-i", audio_path,
             "-c", "copy", str(output_file)],
            check=True,
        )

    return output_file


url = input("YouTube URL: ")
try:
    print("Download complete:", download_video(url))
except Exception as error:
    print("Download failed:", error)