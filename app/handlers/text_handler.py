from app.services.groq_summarizer import summarize_text_groq

def handle_text_input(text: str) -> str:
    if not text or len(text.strip()) < 10:
        return "❗ Please enter a longer piece of text to summarize."

    summary = summarize_text_groq(text)
    return summary
