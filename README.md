# RAG PDF Assistant

A Retrieval-Augmented Generation (RAG) system for asking questions over large PDF documents in natural language and getting answers grounded in the document content, instead of scrolling through hundreds of pages to find the relevant section.

Built with **LangChain, FAISS, HuggingFace embeddings, Ollama and Llama 3** — the full pipeline runs with a local LLM, so documents do not need to be sent to a cloud model.

## The problem

Useful information is often buried in long PDFs — reports, manuals, research papers, company documents. Keyword search only finds exact words, and reading the whole document for one answer is slow. This project lets a user upload a PDF and simply ask a question about it.

## How it works

```
PDF document
    |
    v
Text extraction and chunking        (split the document into smaller passages)
    |
    v
Embeddings                          (HuggingFace embedding model converts
    |                                 each chunk into a vector)
    v
Vector store                        (FAISS indexes the vectors for fast
    |                                 similarity search)
    v
Question -> embedding -> retrieval  (the most relevant chunks for the
    |                                 question are fetched from FAISS)
    v
Answer generation                   (Llama 3, running locally via Ollama,
                                      answers using the retrieved chunks
                                      as context)
```

1. **Chunking** — the PDF text is split into smaller, overlapping passages so that each piece carries enough context to be meaningful on its own.
2. **Embedding** — a HuggingFace embedding model turns every chunk into a vector that captures its meaning, not just its keywords.
3. **Indexing** — FAISS stores those vectors and makes similarity search over them fast, even for large documents.
4. **Retrieval** — when a question comes in, it is embedded the same way and the closest matching chunks are pulled back.
5. **Generation** — Llama 3 (served locally through Ollama) reads the retrieved chunks and writes the answer from them, which keeps answers tied to what the document actually says.

## Tech stack

| Layer | Tools |
|---|---|
| Orchestration | LangChain |
| Embeddings | HuggingFace |
| Vector search | FAISS |
| LLM | Llama 3 via Ollama (local inference) |
| Language | Python |

## Why RAG instead of just asking an LLM

- **Grounded answers** — the model answers from retrieved document text, which reduces made-up answers compared with asking the model directly.
- **Private by design** — with Ollama, inference runs on your own machine; the document content stays local.
- **Scales to long documents** — only the relevant chunks go into the prompt, so document length is not limited by the model's context window.

## What I learned

- Chunking strategy matters as much as the model: chunk size and overlap directly change retrieval quality.
- Embedding choice drives everything downstream — if retrieval brings back the wrong passages, even a strong LLM cannot fix the answer.
- Local LLM serving with Ollama makes RAG practical without API costs, at the trade-off of generation speed.

## Limitations and next steps

- Retrieval quality depends on how well the PDF text extracts; scanned or heavily formatted PDFs need extra cleaning.
- Add source citations showing exactly which page each answer came from.
- Add a simple web UI for uploading PDFs and chatting with them.
- Try hybrid search (keyword + vector) and re-ranking to improve retrieval on technical terms.

## Author

**Akhil Kumar Chidella** — final-year B.Tech AI/ML student at Sandip University.
[GitHub](https://github.com/akhilkumar15) · [LinkedIn](https://www.linkedin.com/in/akhil-kumar-chidella-74719b2b8/)
