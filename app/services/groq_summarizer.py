from groq import Groq
from app.config  import Settings

client = Groq(api_key=Settings.GROK_API_KEY)

def summarize_text_groq(text, max_sentences=3):

    prompt = f"Summarize the following content in {max_sentences} sentences:\n\n{text}"

    """
    Calls Groq API using official SDK and returns the response text.
    """
    try:
        completion = client.chat.completions.create(
            model=Settings.MODEL_NAME,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
            max_completion_tokens=512,
        )
        return completion.choices[0].message.content.strip()
    except Exception as e:
        raise RuntimeError(f"Groq API request failed: {e}")
