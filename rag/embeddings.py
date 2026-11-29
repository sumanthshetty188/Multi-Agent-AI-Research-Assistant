"""Offline, deterministic bag-of-words embeddings using NumPy."""
import re
import hashlib
import numpy as np

def tokenize(text):
    return re.findall(r"[a-zA-Z0-9_]+", text.lower())

class HashTfidfEmbedder:
    def __init__(self, dimension=2048):
        self.dimension = dimension
        self.idf = np.ones(dimension, dtype=np.float32)

    def _vector(self, text):
        vec = np.zeros(self.dimension, dtype=np.float32)
        for token in tokenize(text):
            # Stable hash across Python sessions.
            idx = int(hashlib.md5(token.encode("utf-8")).hexdigest(), 16) % self.dimension
            vec[idx] += 1
        return vec

    def fit_transform(self, texts):
        if not texts:
            return np.zeros((0, self.dimension), dtype=np.float32)
        counts = np.vstack([self._vector(t) for t in texts])
        df = (counts > 0).sum(axis=0)
        self.idf = (np.log((1 + len(texts)) / (1 + df)) + 1).astype(np.float32)
        weighted = np.log1p(counts) * self.idf
        norms = np.linalg.norm(weighted, axis=1, keepdims=True)
        return weighted / np.where(norms == 0, 1, norms)

    def transform(self, texts):
        if not texts:
            return np.zeros((0, self.dimension), dtype=np.float32)
        weighted = np.log1p(np.vstack([self._vector(t) for t in texts])) * self.idf
        norms = np.linalg.norm(weighted, axis=1, keepdims=True)
        return weighted / np.where(norms == 0, 1, norms)
