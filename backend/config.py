import os
from dotenv import load_dotenv

load_dotenv()


class Settings:

    PROJECT_NAME = "VidRAG"

    OLLAMA_MODEL = os.getenv(
        "OLLAMA_MODEL",
        "llama3.1:8b"
    )

    EMBEDDING_MODEL = os.getenv(
        "EMBEDDING_MODEL",
        "BAAI/bge-m3"
    )

    WHISPER_MODEL = os.getenv(
        "WHISPER_MODEL",
        "base"
    )

    TOP_K = int(
        os.getenv(
            "TOP_K",
            5
        )
    )

    CHUNK_SIZE = int(
        os.getenv(
            "CHUNK_SIZE",
            500
        )
    )


settings = Settings()