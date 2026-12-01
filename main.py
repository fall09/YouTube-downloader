import re
import subprocess
import tempfile
from datetime import date
from pathlib import Path

from pytubefix import YouTube

url = input("YouTube URL: ")
yt = YouTube(url)

# En yüksek çözünürlüklü, sadece görüntü içeren mp4 akışı
video = (yt.streams.filter(adaptive=True, only_video=True, file_extension="mp4")
         .order_by("resolution").desc().first())
# En iyi ses akışı
audio = yt.streams.get_audio_only()

if video is None or audio is None:
    print("Uygun akış bulunamadı:", yt.streams)
else:
    # proje klasörü / downloads
    hedef_klasor = Path(__file__).parent / "downloads"
    hedef_klasor.mkdir(exist_ok=True)

    # dosya adında sorun çıkaran karakterleri temizle
    baslik = re.sub(r'[\\/:*?"<>|]', "-", yt.title)
    hedef_dosya = hedef_klasor / f"{date.today().isoformat()}_{baslik}.mp4"

    # geçici dosyalar bu blok bitince otomatik silinir
    with tempfile.TemporaryDirectory() as gecici:
        video_yolu = video.download(output_path=gecici, filename="video.mp4")
        ses_yolu = audio.download(output_path=gecici, filename="ses.m4a")

        subprocess.run(
            ["ffmpeg", "-y", "-loglevel", "error",
             "-i", video_yolu, "-i", ses_yolu,
             "-c", "copy", str(hedef_dosya)],
            check=True,
        )

    print("İndirme tamamlandı:", hedef_dosya)