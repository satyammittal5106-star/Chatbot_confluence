import faiss
import os
import numpy as np
from ollama_embeddings import OllamaEmbeddings
from config import FAISS_INDEX_PATH

class FaissVectorStore:
    def __init__(self, embedding_model="gte-large", index_path=FAISS_INDEX_PATH):
        self.model = OllamaEmbeddings(model=embedding_model)
        self.index_path = index_path
        self.index = None
        self.metadata = []
        self.chunk_texts = {}  # store actual chunk text

        if os.path.exists(index_path):
            self.load()
        else:
            # Use OllamaEmbeddings to determine embedding dimension
            dummy_emb = self.model.embed_query("dimension test")
            self.index = faiss.IndexFlatL2(len(dummy_emb))

    def add_chunks(self, chunks, page_id):
        """
        Add chunks to the FAISS index along with metadata and store the actual text.
        chunks: list of dicts with "chunk_id" and "text"
        page_id: ID of the Confluence page
        """
        texts = [chunk['text'] for chunk in chunks]
        embeddings = self.model.embed_documents(texts)
        self.index.add(embeddings)

        for chunk in chunks:
            self.metadata.append({"page_id": page_id, "chunk_id": chunk["chunk_id"]})
            self.chunk_texts[(page_id, chunk["chunk_id"])] = chunk["text"]

        self.save()

    def save(self):
        """
        Save FAISS index, metadata, and chunk texts to disk.
        """
        faiss.write_index(self.index, self.index_path)
        np.save(self.index_path + ".meta.npy", self.metadata)
        np.save(self.index_path + ".texts.npy", self.chunk_texts)

    def load(self):
        """
        Load FAISS index, metadata, and chunk texts from disk.
        If files are missing, initialize empty metadata/texts.
        """
        self.index = faiss.read_index(self.index_path)

        meta_file = self.index_path + ".meta.npy"
        texts_file = self.index_path + ".texts.npy"

        if os.path.exists(meta_file):
            self.metadata = np.load(meta_file, allow_pickle=True).tolist()
        else:
            self.metadata = []

        if os.path.exists(texts_file):
            self.chunk_texts = np.load(texts_file, allow_pickle=True).item()
        else:
            self.chunk_texts = {}

    def search(self, query, top_k=5):
        """
        Search FAISS index for top_k most similar chunks to the query.
        Returns a list of dicts with metadata and actual chunk text.
        """
        embedding = self.model.embed_query(query).reshape(1, -1)
        D, I = self.index.search(embedding, top_k)
        results = []

        for idx in I[0]:
            if 0 <= idx < len(self.metadata):
                meta = self.metadata[idx]
                text = self.chunk_texts.get((meta["page_id"], meta["chunk_id"]), "")
                results.append({"meta": meta, "text": text})

        return results
