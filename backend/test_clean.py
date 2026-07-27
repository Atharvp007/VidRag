import json
import os

from services.cleaning_service import clean_transcript


input_folder = "data/transcripts"
output_folder = "data/cleaned"


os.makedirs(
    output_folder,
    exist_ok=True
)


for file_name in os.listdir(input_folder):

    if file_name.endswith(".json"):

        input_path = os.path.join(
            input_folder,
            file_name
        )


        # Extract video name
        video_id = os.path.splitext(
            file_name
        )[0]


        output_path = os.path.join(
            output_folder,
            f"{video_id}_cleaned.json"
        )


        with open(
            input_path,
            encoding="utf-8"
        ) as f:

            data = json.load(f)


        cleaned_data = clean_transcript(
            data["segments"]
        )


        with open(
            output_path,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                cleaned_data,
                f,
                indent=4,
                ensure_ascii=False
            )


        print(
            f"Saved: {output_path}"
        )