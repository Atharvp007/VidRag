def format_timestamp(seconds):

    minutes = int(seconds // 60)

    secs = int(seconds % 60)

    return f"{minutes:02d}:{secs:02d}"



def build_context(chunks):

    context = ""


    for chunk in chunks:


        start = format_timestamp(
            chunk["start"]
        )


        end = format_timestamp(
            chunk["end"]
        )


        context += f"""

Chunk ID:
{chunk['chunk_id']}


Video Timestamp:
{start} - {end}


Content:
{chunk['text']}


--------------------

"""


    return context