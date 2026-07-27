import re


def clean_text(text: str):

    # Remove new lines
    text = text.replace(
        "\n",
        " "
    )

    # Remove extra spaces
    text = re.sub(
        r"\s+",
        " ",
        text
    )

    # Remove unwanted characters
    text = re.sub(
        r"[^a-zA-Z0-9.,!?;:'\"()\-\s]",
        "",
        text
    )

    return text.strip()



def clean_transcript(segments):

    cleaned_segments = []


    for segment in segments:

        cleaned_text = clean_text(
            segment["text"]
        )


        if cleaned_text:

            start = segment.get(
                "start",
                0
            )


            if "end" in segment:

                end = segment["end"]

            else:

                end = start + segment.get(
                    "duration",
                    0
                )


            cleaned_segments.append(
                {
                    "text": cleaned_text,
                    "start": start,
                    "end": end
                }
            )


    return cleaned_segments