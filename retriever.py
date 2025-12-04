from vectorstore import FaissVectorStore

class OllamaRetriever:
    def __init__(self, embedding_model="gte-large", index_path="faiss_index.index"):
        self.vectorstore = FaissVectorStore(embedding_model=embedding_model, index_path=index_path)

    def get_relevant_chunks(self, query, k=2):
        results = self.vectorstore.search(query, top_k=k)
        return [r["text"] for r in results]  # return only actual chunk text


