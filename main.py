import streamlit as st
from app.utils import detect_content_type
from app.handlers import text_handler, url_handler, pdf_handler, youtube_handler

def main():
    st.set_page_config(page_title="Smart AI Summarizer", page_icon="🧠", layout="centered")
    st.title("🧠 Smart AI Summarizer")

    st.markdown("""
    Welcome to **Smart AI Summarizer**!  
    Upload or paste your content, and click **Summarize** to get a short, simple explanation.

    **Supported types:**
    - 📄 PDF documents
    - 🌐 Web article URLs
    - 🎞️ YouTube video links
    - ✍️ Raw text  
    """)

    st.divider()

    user_text = st.text_area("📌 Step 1: Paste text or a link (optional)", help="This can be a news article, YouTube video URL, or any paragraph.")

    user_file = st.file_uploader("📁 Step 2: Or upload a file", type=["pdf", "jpg", "jpeg", "png", "mp3", "wav"])

    if st.button("🔍 Summarize"):
        input_data = None
        if user_file:
            input_data = user_file
        elif user_text.strip() != "":
            input_data = user_text.strip()
        else:
            st.warning("⚠️ Please provide text, a link, or upload a file first.")
            return

        detected_type = detect_content_type(input_data)

        if detected_type in ["unknown", "unknown_file"]:
            st.warning("⚠️ We couldn't detect the content type.")
            detected_type = st.selectbox("Please choose the content type manually:", options=[
                "raw_text", "url", "pdf_file", "youtube", "image", "audio"
            ])

        st.success(f"✅ Detected content type: **{detected_type.replace('_', ' ').title()}**")

        with st.spinner("⏳ Summarizing..."):
            if detected_type == "raw_text":
                summary = text_handler.handle_text_input(input_data)
            elif detected_type == "url":
                summary = url_handler.handle_url_input(input_data)
            elif detected_type == "pdf_file":
                summary = pdf_handler.handle_pdf_input(input_data)
            elif detected_type == "youtube":
                summary = youtube_handler.handle_youtube_input(input_data)
            # elif detected_type == "audio":
            #     summary = audio_handler.handle_audio_input(input_data)
            # elif detected_type == "image":
            #     summary = image_handler.handle_image_input(input_data)
            else:
                summary = "❗ Sorry, this content type isn't supported yet."

        st.success("✅ Summary Ready!")
        st.subheader("📝 Summary Output")
        st.write(summary)
        st.download_button("💾 Download Summary", summary, file_name="summary.txt")

        st.markdown("---")
        st.caption("Made with ❤️ using Groq, Streamlit, and Python.")

if __name__ == "__main__":
    main()

