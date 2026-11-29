class ResearcherAgent:
    def __init__(self, llm, retriever):
        self.llm, self.retriever = llm, retriever

    def research(self, question, top_k=4):
        hits = self.retriever.retrieve(question, top_k)
        if not hits:
            return {"question": question, "answer": "Insufficient evidence found in the uploaded documents.", "sources": []}
        evidence = []
        sources = []
        for number, (chunk, score) in enumerate(hits, 1):
            evidence.append(f"[{number}] {chunk.text}")
            sources.append({
                "number": number, "source": chunk.source, "chunk_id": chunk.chunk_id,
                "score": score, "text": chunk.text
            })
        answer = self.llm.complete(
            "You are the Researcher Agent. Answer only from supplied evidence. Do not invent facts. Keep [n] references.",
            f"EVIDENCE:\n" + "\n\n".join(evidence) + f"\n\nQUESTION:\n{question}"
        )
        return {"question": question, "answer": answer, "sources": sources}
