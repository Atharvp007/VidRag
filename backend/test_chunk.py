import json

from services.chunking_service import create_chunks



with open(
    "data/cleaned/mMv6OSuitWw_cleaned.json",
    encoding="utf-8"
) as f:

    data = json.load(f)



chunks = create_chunks(
    data["segments"]
)



print(
    len(chunks)
)


print(
    chunks[0]
)