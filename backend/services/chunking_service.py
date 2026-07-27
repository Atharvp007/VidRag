def create_chunks(
    segments,
    chunk_size=500,
    overlap=100
):

    chunks = []

    current_text = []
    current_start = None
    current_end = None
    current_length = 0


    for segment in segments:

        text = segment["text"]


        if current_start is None:
            current_start = segment["start"]


        current_text.append(text)

        current_length += len(text)

        current_end = segment["end"]



        # Create chunk when size reached
        if current_length >= chunk_size:


            chunk_text = " ".join(
                current_text
            )


            chunks.append(
                {
                    "chunk_id": len(chunks),
                    "text": chunk_text,
                    "start": current_start,
                    "end": current_end
                }
            )


            # Keep overlap for context
            overlap_text = chunk_text[-overlap:]


            current_text = [
                overlap_text
            ]


            current_length = len(
                overlap_text
            )


            # Approximate timestamp of overlap part
            if len(chunk_text) > 0:

                overlap_ratio = (
                    len(overlap_text)
                    /
                    len(chunk_text)
                )


                duration = (
                    current_end
                    -
                    current_start
                )


                current_start = (
                    current_end
                    -
                    duration * overlap_ratio
                )



    # Add remaining text

    if current_text:

        chunks.append(
            {
                "chunk_id": len(chunks),
                "text": " ".join(current_text),
                "start": current_start,
                "end": current_end
            }
        )


    return chunks