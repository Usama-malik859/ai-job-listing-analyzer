"""
AI Document Analyzer - Job Listing Analyzer
--------------------------------------------
A Streamlit app that lets you upload a job listing (PDF, DOCX, or TXT),
then uses a locally running Ollama model to summarize it and answer
your questions about it.

HOW TO RUN:
1. Install Ollama on your machine: https://ollama.com/download
2. Pull a model (in your terminal):      ollama pull llama3
3. Make sure Ollama is running (it usually starts automatically,
   or run:  ollama serve  )
4. Install Python dependencies:
       pip install streamlit ollama PyPDF2 python-docx
5. Run the app:
       streamlit run document_analyzer.py
"""

import streamlit as st
import ollama
from PyPDF2 import PdfReader
from docx import Document
import io

# ----------------------------
# App configuration
# ----------------------------
st.set_page_config(page_title="AI Job Listing Analyzer", page_icon="📄", layout="wide")
MODEL_NAME = "llama3"   # change this to any model you have pulled in Ollama


# ----------------------------
# Helper functions
# ----------------------------
def extract_text_from_pdf(file) -> str:
    """Read all text out of an uploaded PDF file."""
    reader = PdfReader(file)
    text = ""
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"
    return text


def extract_text_from_docx(file) -> str:
    """Read all text out of an uploaded Word (.docx) file."""
    doc = Document(file)
    return "\n".join(paragraph.text for paragraph in doc.paragraphs)


def extract_text_from_txt(file) -> str:
    """Read all text out of an uploaded plain text file."""
    return file.read().decode("utf-8")


def get_document_text(uploaded_file) -> str:
    """Figure out the file type and extract text accordingly."""
    name = uploaded_file.name.lower()
    if name.endswith(".pdf"):
        return extract_text_from_pdf(uploaded_file)
    elif name.endswith(".docx"):
        return extract_text_from_docx(uploaded_file)
    elif name.endswith(".txt"):
        return extract_text_from_txt(uploaded_file)
    else:
        st.error("Unsupported file type. Please upload a PDF, DOCX, or TXT file.")
        return ""


def ask_ollama(prompt: str) -> str:
    """Send a prompt to the local Ollama model and return its reply."""
    response = ollama.chat(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": prompt}],
    )
    return response["message"]["content"]


def summarize_job_listing(job_text: str) -> str:
    """Ask the model for a structured summary of the job listing."""
    prompt = f"""
You are an expert HR assistant. Read the job listing below and summarize it
in a clear, structured way using these headings:

- Job Title
- Company (if mentioned)
- Key Responsibilities
- Required Skills / Qualifications
- Salary / Benefits (if mentioned)
- Location / Work Type (remote, hybrid, on-site)

If any section isn't mentioned in the listing, write "Not specified".

JOB LISTING:
\"\"\"
{job_text}
\"\"\"
"""
    return ask_ollama(prompt)


def answer_question(job_text: str, question: str) -> str:
    """Ask the model a specific question about the uploaded job listing."""
    prompt = f"""
You are an assistant answering questions about a job listing.
Only use information found in the job listing text below. If the answer
isn't in the text, say "The listing doesn't mention that."

JOB LISTING:
\"\"\"
{job_text}
\"\"\"

QUESTION: {question}
"""
    return ask_ollama(prompt)


# ----------------------------
# Streamlit UI
# ----------------------------
st.title("📄 AI Job Listing Analyzer")
st.caption("Upload a job listing and let a local Ollama model summarize it and answer your questions.")

# Keep the extracted text and chat history across reruns
if "job_text" not in st.session_state:
    st.session_state.job_text = ""
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

uploaded_file = st.file_uploader(
    "Upload a job listing (PDF, DOCX, or TXT)",
    type=["pdf", "docx", "txt"],
)

if uploaded_file is not None:
    with st.spinner("Reading document..."):
        st.session_state.job_text = get_document_text(uploaded_file)

    if st.session_state.job_text:
        st.success("Document loaded successfully!")

        with st.expander("View extracted text"):
            st.text_area("Document content", st.session_state.job_text, height=250)

        # Summary section
        st.subheader("📋 Summary")
        if st.button("Generate Summary"):
            with st.spinner("Analyzing job listing with Ollama..."):
                summary = summarize_job_listing(st.session_state.job_text)
                st.markdown(summary)

        # Q&A section
        st.subheader("💬 Ask Questions About This Listing")
        question = st.text_input("Type your question here (e.g. 'Is this remote?', 'What's the required experience?')")

        if st.button("Ask") and question:
            with st.spinner("Thinking..."):
                answer = answer_question(st.session_state.job_text, question)
                st.session_state.chat_history.append((question, answer))

        # Show chat history
        if st.session_state.chat_history:
            st.markdown("---")
            for q, a in reversed(st.session_state.chat_history):
                st.markdown(f"**You:** {q}")
                st.markdown(f"**AI:** {a}")
                st.markdown("---")
else:
    st.info("Upload a job listing above to get started.")
