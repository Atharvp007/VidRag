from services.transcription_service import transcribe_chunks


chunks_dir = "data/audio/4bTt1JbAp3M/chunks"


transcript = transcribe_chunks(
    chunks_dir
)


print(
    "Total segments:",
    len(transcript)
)


for item in transcript[:5]:
    print(item)