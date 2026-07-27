import os
import json


TRANSCRIPT_DIR = "data/transcripts"
CLEANED_DIR = "data/cleaned"


def save_transcript(
    video_id: str,
    transcript: list,
    source: str
):

    os.makedirs(
        TRANSCRIPT_DIR,
        exist_ok=True
    )


    file_path = os.path.join(
        TRANSCRIPT_DIR,
        f"{video_id}.json"
    )


    data = {
        "video_id": video_id,
        "source": source,
        "segments": transcript
    }


    with open(
        file_path,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            data,
            file,
            indent=4,
            ensure_ascii=False
        )


    return file_path



def load_transcript(
    video_id: str
):

    file_path = os.path.join(
        TRANSCRIPT_DIR,
        f"{video_id}.json"
    )


    if not os.path.exists(file_path):

        raise FileNotFoundError(
            "Transcript file not found"
        )


    with open(
        file_path,
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)



def save_cleaned_transcript(
    video_id: str,
    segments: list
):

    os.makedirs(
        CLEANED_DIR,
        exist_ok=True
    )


    file_path = os.path.join(
        CLEANED_DIR,
        f"{video_id}_cleaned.json"
    )


    data = {
        "video_id": video_id,
        "segments": segments
    }


    with open(
        file_path,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            data,
            file,
            indent=4,
            ensure_ascii=False
        )


    return file_path



def load_cleaned_transcript(
    video_id: str
):

    file_path = os.path.join(
        CLEANED_DIR,
        f"{video_id}_cleaned.json"
    )


    if not os.path.exists(file_path):

        raise FileNotFoundError(
            "Cleaned transcript file not found"
        )


    with open(
        file_path,
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)