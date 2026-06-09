import streamlit as st
import google.generativeai as genai

from pdf_reader import extract_text, chunk_text
from embeddings import create_embeddings, create_query_embedding
from faiss_db import create_faiss_index, search_index

from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Configure Gemini
genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

# Gemini model
model = genai.GenerativeModel("gemini-2.5-flash")

# Page config
st.set_page_config(
    page_title="AI Study Assistant",
    page_icon="📚"
)

st.title("📚 AI Study Assistant")

# PDF Upload
uploaded_file = st.file_uploader(
    "Upload PDF",
    type="pdf"
)

if uploaded_file:

    pdf_text = extract_text(uploaded_file)

    bad_phrases = [
        "Springer Nature",
        "Content courtesy of",
        "Rights reserved",
        "terms of use apply"
    ]

    for phrase in bad_phrases:
        pdf_text = pdf_text.replace(phrase, "")


    # Handle scanned PDFs
    if not pdf_text.strip():
        st.error(
            "No text found in PDF. This may be a scanned PDF."
        )
        st.stop()

    # Debug information
    st.write(f"Extracted {len(pdf_text)} characters")

    # Chunk text
    chunks = chunk_text(pdf_text)


    # Create embeddings
    embeddings = create_embeddings(chunks)

    # Create FAISS index
    index = create_faiss_index(embeddings)

    st.success(
        f"PDF processed into {len(chunks)} chunks"
    )

    # User question
    question = st.text_input(
        "Ask a question from the PDF"
    )
    if st.button("Generate Summary"):

        summary_context = pdf_text[:8000]

        summary_prompt = f"""
        Create a concise study summary of the document.

        Include:
        - Main topic
        - Important concepts
        - Key findings
        - Important terminology

        Document:
        {summary_context}
        """

        with st.spinner("Generating summary..."):
            response = model.generate_content(summary_prompt)

        st.write("## Summary")
        st.write(response.text)
    
    if st.button("Generate Quiz"):

        quiz_context = pdf_text[:10000]

        quiz_prompt = f"""
        Create 10 multiple-choice questions from the document.

        Rules:
        - Each question must have 4 options (A, B, C, D)
        - Clearly indicate the correct answer
        - Focus on important concepts
        - Use exam-style questions

        Document:
        {quiz_context}
        """

        with st.spinner("Generating quiz..."):
            response = model.generate_content(quiz_prompt)

        st.write("## Quiz")
        st.write(response.text)

    if st.button("Get Answer"):

        # Create embedding for question
        query_embedding = create_query_embedding(
            question
        )

        # Retrieve top 3 chunks
        results = search_index(
            index,
            query_embedding,
            k=5
        )

        # Gather relevant chunks
        relevant_chunks = []

        for i in results:
            relevant_chunks.append(chunks[i])

        context = "\n\n".join(relevant_chunks)


        # RAG prompt
        prompt = f"""
        You are a study assistant.

        Answer ONLY using the context below.

        If the answer is not present in the context,
        say:
        "I could not find this information in the PDF."

        Context:
        {context}

        Question:
        {question}
        """

        # Generate answer
        with st.spinner("Thinking..."):
            response = model.generate_content(
                prompt
            )

        st.write("### Answer")
        st.write(response.text)