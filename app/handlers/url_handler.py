import requests
from bs4 import BeautifulSoup
from newspaper import Article
from app.services.groq_summarizer import summarize_text_groq

def extract_text_from_url(url: str) -> str:
    """Try to extract article text using newspaper3k, fallback to BeautifulSoup."""
    try:
        article = Article(url)
        article.download()
        article.parse()
        if len(article.text) > 100:
            return article.text
    except Exception:
        pass

    try:
        response = requests.get(url, timeout=10)
        soup = BeautifulSoup(response.text, 'html.parser')

        paragraphs = soup.find_all('p')
        text = '\n'.join([p.get_text() for p in paragraphs])

        if len(text.strip()) > 100:
            return text.strip()
        else:
            return "❗ Could not extract meaningful content from this page."
    except Exception as e:
        return f"❗ Error scraping content: {str(e)}"

def handle_url_input(url: str) -> str:
    """Main handler: extract and summarize text from a URL."""
    extracted_text = extract_text_from_url(url)
    
    if not extracted_text or extracted_text.startswith("❗"):
        return extracted_text  

    return summarize_text_groq(extracted_text)

