import requests
import numpy as np

class OllamaEmbeddings:
    def __init__(self, model="gte-large"):
        self.model = model
        self.api_url = "http://localhost:11434/api/embeddings"

    def __call__(self, text):
        payload = {"model": self.model, "prompt": text}
        response = requests.post(self.api_url, json=payload)
        response.raise_for_status()
        data = response.json()
        return np.array(data["embedding"])

    def embed_documents(self, texts):
        embeddings = []
        for text in texts:
            embeddings.append(self.__call__(text))
        return np.vstack(embeddings)

    def embed_query(self, text):
        return self.__call__(text)
