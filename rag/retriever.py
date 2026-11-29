from rag.chunker import chunk_text
from rag.embeddings import HashTfidfEmbedder
from rag.vector_store import VectorStore

class Retriever:
    def __init__(self, chunk_size=120, overlap=30):
        self.chunk_size, self.overlap = chunk_size, overlap
        self.embedder = HashTfidfEmbedder()
        self.store = VectorStore()

    def index_documents(self, documents):
        chunks = []
        for source, text in documents:
            chunks.extend(chunk_text(text, source, self.chunk_size, self.overlap))
        vectors = self.embedder.fit_transform([c.text for c in chunks])
        self.store.build(chunks, vectors)
        return len(chunks)

    def retrieve(self, query, top_k=4):
        return self.store.search(self.embedder.transform([query]), top_k)
