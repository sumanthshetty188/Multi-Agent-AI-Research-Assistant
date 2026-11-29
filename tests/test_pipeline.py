from llm import MockLLM
from rag.retriever import Retriever
from orchestrator import Orchestrator

def test_full_pipeline():
    r = Retriever(50, 5)
    r.index_documents([("sample.txt", "Retrieval augmented generation retrieves relevant document passages and uses them as context for a language model. It can improve grounding and provide source references.")])
    result = Orchestrator(MockLLM(), r).run("What is retrieval augmented generation?")
    assert result["plan"]
    assert result["report"].startswith("# Research Report")
    assert len(result["trace"]) == 4
