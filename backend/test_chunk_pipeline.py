from services.chunk_pipeline_service import create_and_save_chunks


cleaned_file = (
    "data/cleaned/mMv6OSuitWw_cleaned.json"
)


chunk_file = create_and_save_chunks(
    cleaned_file
)


print(
    "Chunks saved:",
    chunk_file
)