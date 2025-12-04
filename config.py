import os

# Confluence credentials and page URL
CONFLUENCE_USERNAME = os.getenv("CONFLUENCE_USERNAME", "satyam.mittal59@gmail.com")
CONFLUENCE_PASSWORD = os.getenv("CONFLUENCE_PASSWORD", "")
CONFLUENCE_PAGE_URL = os.getenv(
    "CONFLUENCE_PAGE_URL",
    "https://satyammittal59.atlassian.net/wiki/rest/api/content/688129?expand=body.storage"
)

# Embedding and LLM models
EMBEDDING_MODEL = "gte-large"
LLM_MODEL = "llama-3.2-3b-it"

# Chunking
CHUNK_SIZE = 150
CHUNK_OVERLAP = 5

# FAISS index file
FAISS_INDEX_PATH = "faiss_index.index"

# Prompt template
PROMPT_TEMPLATE = '''
You are a knowledgeable assistant. You will be provided with a context and a user query.

Instructions:
- Answer the user query using only the information in the context.
- Be concise and factual.
- Do NOT answer anything that is not present in the context.
- If the answer is not in the context, respond EXACTLY with: "The answer is not available in the provided context/confluence."

--- CONTEXT START ---
{context}
--- CONTEXT END ---

User Query:
{query}
'''
