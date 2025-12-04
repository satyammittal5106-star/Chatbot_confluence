# Confluence Chatbot

This is a Python web-based chatbot that retrieves content from a Confluence page, processes it, and answers user queries using local LLM and embeddings.

## Features
- Retrieves and cleans Confluence page content (including tables)
- Chunks text into 100-token segments with 20-token overlap
- Generates embeddings using `gte-large:latest`
- Stores embeddings in FAISS with metadata
- Uses LangChain retriever for relevant chunk search
- Answers queries with `llama-3.2-3b-it:latest` using a strict prompt template

## Setup
1. **Install dependencies:**
   ```powershell
   python -m pip install -r requirements.txt
   ```
2. **Configure environment variables (optional):**
   - `CONFLUENCE_USERNAME`, `CONFLUENCE_PASSWORD`, `CONFLUENCE_PAGE_URL`
3. **Start your local Llama-3.2-3b-it server** (ensure it listens at `http://localhost:8001/generate`)
4. **Run the FastAPI app:**
   ```powershell
   uvicorn app:app --reload
   ```

## Usage
- POST to `/chat` with `{ "query": "your question" }`
- The answer will be based strictly on the Confluence page context.

## Prompt Template
```
You are a knowledgeable assistant. You will be provided with a context and a user query.

Instructions:

Answer the user query using only the information in the context.

Be concise and factual.

You may slightly rephrase or organize the information for clarity, but do not add any information that is not in the context.

If the answer is not present in the context, respond with: "The answer is not available in the provided context/confluence."

Context:
{context}

User Query:
{query}
```
