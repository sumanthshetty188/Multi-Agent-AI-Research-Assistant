from rag.chunker import chunk_text
from rag.retriever import Retriever

def test_chunk_overlap():
    chunks = chunk_text(" ".join(f"w{i}" for i in range(100)), "x.txt", 40, 10)
    assert len(chunks) == 3
    assert chunks[0].text.split()[-10:] == chunks[1].text.split()[:10]

def test_retrieval():
    r = Retriever(40, 5)
    r.index_documents([("a.txt","Transformers use attention to process language."),
                       ("b.txt","Plants need water and sunlight.")])
    hits = r.retrieve("attention in transformers", 2)
    assert hits and hits[0][0].source == "a.txt"
