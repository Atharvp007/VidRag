import os
import yt_dlp


AUDIO_DIR = "data/audio"


def download_audio(video_url: str, video_id: str):

    os.makedirs(
        AUDIO_DIR,
        exist_ok=True
    )

    output_path = os.path.join(
        AUDIO_DIR,
        video_id
    )


    ydl_options = {
        "format": "bestaudio/best",

        "outtmpl": output_path,

        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
            }
        ],

        "quiet": True
    }


    with yt_dlp.YoutubeDL(ydl_options) as ydl:
        ydl.download([video_url])


    return f"{output_path}.mp3"