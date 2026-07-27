import json
import os

from services.chunking_service import create_chunks



def create_and_save_chunks(
    cleaned_file
):


    with open(
        cleaned_file,
        encoding="utf-8"
    ) as f:

        data = json.load(f)



    chunks = create_chunks(
        data["segments"]
    )



    os.makedirs(
        "data/chunks",
        exist_ok=True
    )



    video_id = data["video_id"]



    chunk_file = (
        f"data/chunks/{video_id}_chunks.json"
    )



    with open(
        chunk_file,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            {
                "video_id": video_id,
                "chunks": chunks
            },
            f,
            indent=4,
            ensure_ascii=False
        )



    return chunk_file