import requests
from requests.packages.urllib3.exceptions import InsecureRequestWarning

# Disable SSL warnings globally
requests.packages.urllib3.disable_warnings(InsecureRequestWarning)

# Patch requests to default to verify=False
_original_request = requests.Session.request
def _patched_request(self, *args, **kwargs):
    if 'verify' not in kwargs:
        kwargs['verify'] = False
    return _original_request(self, *args, **kwargs)

requests.Session.request = _patched_request

from fastapi import FastAPI
from pydantic import BaseModel
from confluence import fetch_confluence_page, clean_confluence_html
from chunking import chunk_text
from vectorstore import FaissVectorStore
from retriever import OllamaRetriever
from llm import Ollama
from config import CONFLUENCE_PAGE_URL

app = FastAPI()

class QueryRequest(BaseModel):
    query: str

@app.on_event("startup")
def startup_event():
    # Fetch and process Confluence page on startup
    html = fetch_confluence_page()
    if html is None:
        print("[ERROR] Could not fetch Confluence page.")
        return

    text = clean_confluence_html(html)
    chunks = chunk_text(text)
    page_id = "163922"  # Example
    vectorstore = FaissVectorStore()
    vectorstore.add_chunks(chunks, page_id)
    print(f"[INFO] Startup: added {len(chunks)} chunks to vectorstore.")

@app.post("/chat")
def chat(req: QueryRequest):
    retriever = OllamaRetriever()
    relevant_chunks = retriever.get_relevant_chunks(req.query)

    # Only use the actual chunk text
    # Correct way
    context = "\n".join([chunk["text"] for chunk in relevant_chunks if chunk["text"].strip() != ""])


    llm = Ollama()
    answer = llm.generate(context, req.query)
    return {"answer": answer}
