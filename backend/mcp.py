from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

class MCPContextManager:
    """
    MCP: context memory + tool executor
    """

    def __init__(self):
        self.model = SentenceTransformer("all-MiniLM-L6-v2")
        self.memory = []       # text memories
        self.embeddings = []   # vector embeddings
        self.tools = {}        # registered tools

    # ---------------- Memory ----------------
    def add(self, text: str):
        if not text.strip():
            return
        emb = self.model.encode([text])[0]
        self.memory.append(text)
        self.embeddings.append(emb)
        print(f"[MCP] Added memory: {text[:60]}...")

    def retrieve_similar(self, query: str, top_k: int = 1):
        if not self.memory:
            return ""
        query_emb = self.model.encode([query])[0]
        sims = cosine_similarity([query_emb], self.embeddings)[0]
        top_idx = np.argsort(sims)[::-1][:top_k]
        results = [self.memory[i] for i in top_idx]
        print(f"[MCP] Retrieved context for '{query}': {results}")
        return "\n".join(results)

    # ---------------- Tools ----------------
    def register_tool(self, name: str, func):
        """Register a callable tool"""
        self.tools[name] = func
        print(f"[MCP] Tool registered: {name}")

    def call_tool(self, name: str, *args, **kwargs):
        """Execute a registered tool"""
        if name not in self.tools:
            raise ValueError(f"Tool '{name}' not registered.")
        print(f"[MCP] Calling tool '{name}' with args={args}, kwargs={kwargs}")
        result = self.tools[name](*args, **kwargs)
        # Store tool output in memory
        self.add(f"Tool '{name}' output: {result}")
        return result

    # ---------------- Utility ----------------
    def clear(self):
        self.memory.clear()
        self.embeddings.clear()
        print("[MCP] Memory cleared.")