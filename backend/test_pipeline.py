from services.pipeline_service import process_video



youtube_url = (
    "https://www.youtube.com/watch?v=mMv6OSuitWw"
)



cleaned_file = process_video(
    youtube_url
)



print(
    "Cleaned transcript saved:",
    cleaned_file
)