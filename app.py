import streamlit as st
from openai import OpenAI
from pypdf import PdfReader
import os
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

st.title("📄 Ask My Docs")

uploaded_file = st.file_uploader(
    "Upload a PDF",
    type=["pdf"]
)

if uploaded_file:

    reader = PdfReader(uploaded_file)

    document_text = ""

    for page in reader.pages:
        document_text += page.extract_text()

    st.success("Document uploaded successfully!")

    question = st.text_input(
        "Ask a question about your document"
    )

    if question:

        prompt = f"""
        You are a document question-answering assistant.

        Answer the question ONLY using the document below.

        If the answer is not present in the document,
        say: "I could not find this information in the document."

        Document:
        {document_text}

        Question:
        {question}
        """

        response = client.responses.create(
            model="gpt-4.1-mini",
            input=prompt
        )

        answer = response.output_text

        st.subheader("Answer")
        st.write(answer)