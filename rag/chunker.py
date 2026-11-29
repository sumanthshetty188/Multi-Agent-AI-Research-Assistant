from dataclasses import dataclass

@dataclass
class Chunk:
    text: str
    source: str
    chunk_id: int

def chunk_text(text, source, size=120, overlap=30):
    if size < 1 or overlap < 0 or overlap >= size:
        raise ValueError("size must be positive and overlap must be from 0 to size-1")
    words = text.split()
    chunks, step = [], size - overlap
    for idx, start in enumerate(range(0, len(words), step)):
        part = words[start:start + size]
        if not part:
            break
        chunks.append(Chunk(" ".join(part), source, idx))
        if start + size >= len(words):
            break
    return chunks
