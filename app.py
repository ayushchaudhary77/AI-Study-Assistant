import streamlit as st
import google.generativeai as genai

from dotenv import load_dotenv
import os

from pdf_reader import extract_text

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel("gemini-2.5-flash")
st.set_page_config(
    page_title="AI Study Assistant",
    page_icon="📚"
)
st.title("📚 AI Study Assistant")

uploaded_file = st.file_uploader(
    "Upload PDF",
    type="pdf"
)

if uploaded_file:

    pdf_text = extract_text(uploaded_file)

    # Show extracted text length
    st.write(f"Extracted {len(pdf_text)} characters")

    # Handle scanned/empty PDFs
    if not pdf_text.strip():
        st.error("No text found in PDF. This may be a scanned PDF.")
        st.stop()

    st.success("PDF uploaded successfully!")

    question = st.text_input(
        "Ask a question from the PDF"
    )

    if st.button("Get Answer"):

        prompt = f"""
        Answer using ONLY the PDF content below.

        PDF Content:
        {pdf_text}

        Question:
        {question}
        """

        # Loading spinner
        with st.spinner("Thinking..."):
            response = model.generate_content(prompt)

        st.write("### Answer")
        st.write(response.text)

