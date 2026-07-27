import re
from urllib.parse import urlparse, parse_qs


def extract_video_id(url: str):
    """
    Extract YouTube video ID from URL.
    """

    patterns = [
        r"(?:youtube\.com\/watch\?v=)([^&]+)",
        r"(?:youtu\.be\/)([^?]+)",
        r"(?:youtube\.com\/embed\/)([^?]+)"
    ]

    for pattern in patterns:
        match = re.search(pattern, url)

        if match:
            return match.group(1)

    return None


def validate_youtube_url(url: str):
    """
    Validate YouTube URL.
    """

    video_id = extract_video_id(url)

    return video_id is not None