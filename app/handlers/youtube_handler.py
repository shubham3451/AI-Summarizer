from youtube_transcript_api import YouTubeTranscriptApi, TranscriptsDisabled, NoTranscriptFound
from app.services.groq_summarizer import summarize_text_groq
import re

def extract_video_id(url):
    match = re.search(r"(?:v=|\/)([0-9A-Za-z_-]{11})", url)
    return match.group(1) if match else None

def fetch_transcript(video_url):
    video_id = extract_video_id(video_url)
    if not video_id:
        return None, "❗ Invalid YouTube URL."

    try:
        ytt_api = YouTubeTranscriptApi()
        transcript = ytt_api.fetch(video_id=video_id)
        text=  ""
        for snippet in transcript:
             text += snippet.text
     #   text = " ".join([t["text"] for t in transcript])
        return text, None
    except TranscriptsDisabled:
        return None, "❗ Transcripts are disabled for this video."
    except NoTranscriptFound:
        return None, "❗ No transcript available for this video."
    except Exception as e:
        return None, f"❗ Error: {str(e)}"

def handle_youtube_input(url) -> str:
    transcript, error = fetch_transcript(url)
    if error:
        return error

    # if len(transcript) < 30:
    #     return "❗ Transcript is too short to summarize."

    summary = summarize_text_groq(transcript)
    return summary
