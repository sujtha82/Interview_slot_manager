import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

class FAISSMemory:
    def __init__(self, dim=384):
        self.model = SentenceTransformer("all-MiniLM-L6-v2")
        self.index = faiss.IndexFlatL2(dim)
        self.contexts = []

    def add_memory(self, text):
        """Add new text memory into FAISS index"""
        embedding = self.model.encode([text])
        self.index.add(np.array(embedding, dtype="float32"))
        self.contexts.append(text)

    def search_memory(self, query, top_k=2):
        """Retrieve most relevant past memories"""
        if len(self.contexts) == 0:
            return []
        query_emb = self.model.encode([query])
        distances, indices = self.index.search(np.array(query_emb, dtype="float32"), top_k)
        results = [self.contexts[i] for i in indices[0] if i < len(self.contexts)]
        return results