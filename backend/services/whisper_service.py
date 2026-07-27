from faster_whisper import WhisperModel

from config import settings


model = WhisperModel(
    settings.WHISPER_MODEL,
    device="cpu",
    compute_type="int8"
)


def transcribe_audio(audio_path: str):
    """
    Convert audio into text using Whisper.
    """


    segments, info = model.transcribe(
        audio_path,
        beam_size=5
    )


    transcript = []


    for segment in segments:

        transcript.append(
            {
                "text": segment.text.strip(),
                "start": segment.start,
                "end": segment.end
            }
        )


    return transcript