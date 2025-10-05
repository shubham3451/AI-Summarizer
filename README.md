##  Hybrid Multimodal Summarizer

**Smart AI-powered summarization tool** that can take in multiple types of content — like raw text, web articles, PDFs, YouTube videos — and return a concise summary powered by large language models (Groq + Transformers).


---

## Features

*  Summarize **raw text**
*  Summarize content from **URLs**
*  Summarize **YouTube video transcripts**
*  Summarize uploaded **PDF files**
*  Powered by **Groq LLMs** for fast, high-quality summaries
*  Streamlit-based UI for ease of use
*  Download summary as text

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/text-summarizer.git
cd text-summarizer
```

### 2. Create and activate virtual environment

```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
# or
source .venv/bin/activate  # macOS/Linux
```

### 3. Install dependencies

You can use `pip` or `uv`:

```bash
pip install -r requirements.txt
```

Or with `uv`:

```bash
uv pip install -r requirements.txt
```

---

## 🧪 Usage

### Run the app

```bash
streamlit run main.py
```

### Then open in your browser:

```
http://localhost:8501
```

### How to Use

1. Paste text, a URL, or upload a file
2. App detects the type (or lets you pick it)
3. Click **“Summarize”**
4. Read or download the summary!

---

## Supported Input Types

| Type     | Input Example                               |
| -------- | ------------------------------------------- |
| Raw Text | Any paragraph or block of text              |
| URL      | News articles, blog posts, YouTube links    |
| PDF File | Research papers, reports, eBooks            |
| YouTube  | Public videos with subtitles (auto/manual)  |
| Image    | OCR-based summarization *(coming soon)*     |
| Audio    | Voice-to-text summarization *(coming soon)* |

---

##  Powered By

* [Groq LLMs](https://groq.com/)
* [Transformers (Hugging Face)](https://huggingface.co/)
* [Streamlit](https://streamlit.io/)
* [Newspaper3k](https://github.com/codelucas/newspaper)
* [youtube-transcript-api](https://pypi.org/project/youtube-transcript-api/)

---


## Example Use Cases

* Quickly summarize long news articles
* Extract key insights from research PDFs
* Summarize spoken lectures (via YouTube)
* Read less, understand more

---

##  FAQ

**Q: Do I need a Groq API key?**
A: Yes, your `.env` file should contain your API key like:

```
GROQ_API_KEY=your_key_here
```

**Q: Can I deploy this online?**
A: Yes! Use platforms like [Streamlit Cloud](https://streamlit.io/cloud), [Render](https://render.com), or [Hugging Face Spaces](https://huggingface.co/spaces).

---
