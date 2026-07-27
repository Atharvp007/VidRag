import json
import os

from youtube_transcript_api import YouTubeTranscriptApi



def save_transcript(youtube_url):

    video_id = youtube_url.split("v=")[1]


    api = YouTubeTranscriptApi()


    transcript = api.fetch(
        video_id
    )


    segments = []


    for item in transcript:

        segments.append(
            {
                "text": item.text,
                "start": item.start,
                "duration": item.duration
            }
        )


    os.makedirs(
        "data/transcripts",
        exist_ok=True
    )


    transcript_path = (
        f"data/transcripts/{video_id}.json"
    )


    with open(
        transcript_path,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            {
                "video_id": video_id,
                "segments": segments
            },
            f,
            indent=4,
            ensure_ascii=False
        )


    return transcript_path