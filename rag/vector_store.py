import numpy as np

class VectorStore:
    def __init__(self):
        self.vectors = np.zeros((0, 2048), dtype=np.float32)
        self.chunks = []

    def build(self, chunks, vectors):
        self.chunks = list(chunks)
        self.vectors = vectors.astype(np.float32) if len(vectors) else np.zeros((0, 2048), dtype=np.float32)

    def search(self, query_vector, top_k=4):
        if not self.chunks or self.vectors.size == 0:
            return []
        scores = self.vectors @ query_vector[0]
        order = np.argsort(-scores)[:top_k]
        return [(self.chunks[int(i)], float(scores[int(i)])) for i in order if scores[int(i)] > 0]
