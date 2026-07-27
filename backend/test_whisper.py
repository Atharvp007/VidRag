from services.whisper_service import transcribe_audio


audio = "data/audio/4bTt1JbAp3M/chunks/chunk_000.wav"


result = transcribe_audio(audio)


print("Segments:", len(result))


for item in result[:5]:
    print(item)