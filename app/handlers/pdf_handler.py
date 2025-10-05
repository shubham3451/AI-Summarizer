import pdfplumber
from app.services.groq_summarizer import summarize_text_groq

def handle_pdf_input(uploaded_file) -> str:
    try:
        with pdfplumber.open(uploaded_file) as pdf:
            text = ""
            for page in pdf.pages:
                text += page.extract_text() or ""

        if not text or len(text) < 100:
            return "❗ Couldn't extract enough text from the PDF."

        summary = summarize_text_groq(text[:500])
        return summary

    except Exception as e:
        return f"❗ Failed to process PDF: {str(e)}"