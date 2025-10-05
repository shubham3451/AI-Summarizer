import re
from urllib.parse import urlparse

def is_url(text):
    regex = re.compile(r'^(https?://)?(\w+\.)?[\w\-]+\.\w{2,}(/[^\s]*)?$')
    return re.match(regex, text) is not None

def detect_content_type(input_data):
    if isinstance(input_data, str):
        if is_url(input_data):
            parsed_url = urlparse(input_data)
            domain = parsed_url.netloc.lower()
            if "youtube.com" in domain or "youtu.be" in domain:
                return "youtube"
            if parsed_url.path.lower().endswith(".pdf"):
                return "pdf_url"
            return "url"
        return "raw_text"

    if hasattr(input_data, 'name'):
        filename = input_data.name.lower()
        if filename.endswith(".pdf"):
            return "pdf_file"
        if filename.endswith((".mp3", ".wav", ".m4a", ".flac")):
            return "audio"
        if filename.endswith((".jpg", ".jpeg", ".png", ".bmp", ".gif", ".tiff")):
            return "image"
        return "unknown_file"

    return "unknown"
