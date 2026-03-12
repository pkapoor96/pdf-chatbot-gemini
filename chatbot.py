import os
import pdfplumber
import streamlit as st
from dotenv import load_dotenv
from google import genai

load_dotenv()

st.set_page_config(page_title="PDF Chatbot with Gemini", page_icon="📄")
st.header("Chatbot")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    st.error("Gemini API key not found in .env file.")
    st.stop()

client = genai.Client(api_key=GEMINI_API_KEY)

with st.sidebar:
    st.title("Your Documents")
    file = st.file_uploader("Upload a PDF file and start asking questions", type="pdf")


def extract_text_from_pdf(uploaded_file):
    text = ""
    with pdfplumber.open(uploaded_file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text


# If no file uploaded
if file is None:
    st.info("Please upload a PDF file from the sidebar to start asking questions.")

# If file uploaded
else:
    text = extract_text_from_pdf(file)

    if not text.strip():
        st.warning("No readable text was found in the PDF.")
        st.stop()

    user_question = st.text_input("Type your question here")

    if user_question:
        with st.spinner("Thinking..."):

            context = text[:5000]

            prompt = f"""
You are a helpful assistant answering questions about a PDF document.

Rules:
1. Answer only from the PDF content below.
2. If the answer is not in the PDF, say politely: "I couldn't find that in the PDF."
3. Keep the answer clear and complete.
4. Use bullet points if helpful.

PDF Content:
{context}

Question:
{user_question}
"""

            response = client.models.generate_content(
                model="gemini-3-flash-preview",
                contents=prompt,
            )

            st.subheader("Answer")
            st.write(response.text)