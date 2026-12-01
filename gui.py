import re
import subprocess
import tempfile
import tkinter as tk
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path
from tkinter import messagebox, ttk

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


# ---------- User interface ----------
def on_download_click(event=None):
    # don't start a new download if Enter is pressed while one is running
    if str(download_button["state"]) == "disabled":
        return

    url = url_entry.get().strip()
    if not url:
        messagebox.showwarning("Missing URL", "Please paste a YouTube link first.")
        return

    download_button.config(state="disabled")
    status_label.config(text="Downloading, please wait...")
    progress_bar.start()

    # run the download in the background, otherwise the window freezes
    future = executor.submit(download_video, url)
    window.after(200, check_download, future)


def check_download(future):
    # if not finished, check again in 200 ms
    if not future.done():
        window.after(200, check_download, future)
        return

    progress_bar.stop()
    download_button.config(state="normal")

    try:
        file_path = future.result()  # raises here if download_video() failed
    except Exception as error:
        status_label.config(text="Download failed.")
        messagebox.showerror("Error", str(error))
    else:
        status_label.config(text=f"Completed: {file_path.name}")
        url_entry.delete(0, tk.END)
        messagebox.showinfo("Download complete", f"Saved to:\n{file_path}")


executor = ThreadPoolExecutor(max_workers=1)

window = tk.Tk()
window.title("YouTube Downloader")
window.resizable(False, False)

frame = ttk.Frame(window, padding=20)
frame.grid()

ttk.Label(frame, text="YouTube URL:").grid(row=0, column=0, sticky="w")

url_entry = ttk.Entry(frame, width=50)
url_entry.grid(row=1, column=0, pady=8)
url_entry.focus()
url_entry.bind("<Return>", on_download_click)  # pressing Enter also downloads

download_button = ttk.Button(frame, text="Download", command=on_download_click)
download_button.grid(row=2, column=0)

progress_bar = ttk.Progressbar(frame, mode="indeterminate", length=300)
progress_bar.grid(row=3, column=0, pady=10)

status_label = ttk.Label(frame, text="Ready", wraplength=360)
status_label.grid(row=4, column=0)

window.mainloop()
