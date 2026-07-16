# AskMyDocs 📄

An AI-powered document question-answering chatbot that lets users upload a PDF and ask questions about its content in natural language.

## 🚀 Problem

Finding specific information inside long documents is time-consuming. Manually skimming through pages to find one answer is inefficient, especially for lengthy reports, policies, or research papers.

## 💡 Solution

AskMyDocs lets users upload a PDF and ask questions in plain English. The app extracts the document's content and uses AI to generate answers based on what's actually in the file — instead of the user having to read the whole thing.

## ✨ Features

- Upload PDF documents
- Extract text from PDF files
- Ask natural-language questions about the document
- AI-generated answers grounded in the document content
- Fallback response when the answer isn't found in the document

## 🔄 How It Works
Upload PDF
↓
Extract Document Text
↓
Ask a Question
↓
AI Processes the Document
↓
Receive an Answer
## 🛠️ Tech Stack

- Python
- Streamlit — web interface
- OpenAI API — answer generation
- PyPDF — PDF text extraction
- python-dotenv — environment variable management

## 🚧 Project Status

This is an **MVP (v1)**. The current version sends the full extracted document text directly to the LLM as context — it doesn't yet use retrieval, so it works best on smaller documents.

**Planned improvements:**
- [ ] Retrieval-Augmented Generation (RAG) — retrieve only relevant chunks instead of sending the full document
- [ ] Embeddings + vector database integration (e.g., ChromaDB) — for scaling to longer documents
- [ ] Source citations — show which part of the document an answer came from
- [ ] AI response evaluation — measure answer accuracy and relevance

## 🎯 Why This Project

As someone exploring AI product management, I built this to understand the practical tradeoffs behind RAG-based products firsthand — not just the concepts, but the real decisions: when full-context works vs. when retrieval becomes necessary, and what breaks as document size grows.

## 👩‍💻 Author

Varsha
