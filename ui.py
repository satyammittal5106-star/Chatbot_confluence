import os

# Fix Streamlit file-watcher conflict with PyTorch
os.environ["STREAMLIT_SERVER_FILE_WATCHER_TYPE"] = "none"

# Fix OpenMP runtime conflict
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"
import streamlit as st
from streamlit_chat import message
from retriever import OllamaRetriever
from llm import Ollama

st.set_page_config(page_title="Confluence Chatbot", page_icon="💬")
st.title("Confluence Chatbot")

if "history" not in st.session_state:
    st.session_state.history = []

user_input = st.text_input("Ask a question about the Confluence page:")

if st.button("Send") and user_input:
    retriever = OllamaRetriever()
    relevant_chunks = retriever.get_relevant_chunks(user_input)

    # Extract actual text content from chunks
    chunk_texts = []
    for chunk in relevant_chunks:
        # Depending on how your retriever stores chunks, adjust this:
        if isinstance(chunk, dict) and "text" in chunk:
            chunk_texts.append(chunk["text"])
        elif hasattr(chunk, "text"):
            chunk_texts.append(chunk.text)
        else:
            chunk_texts.append(str(chunk))  # fallback

    context = "\n\n---\n\n".join(chunk_texts)  # separate chunks visually
    #st.write("### Chunks Used as Context:")
    #st.text(context)  # display chunks in readable form

    llm = Ollama()
    answer = llm.generate(context, user_input)
    st.session_state.history.append((user_input, answer))

for i, (q, a) in enumerate(st.session_state.history):
    message(q, is_user=True, key=f"user_{i}")
    message(a, is_user=False, key=f"bot_{i}")
