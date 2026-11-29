"""Command-line entry point. Put PDF/TXT/MD files in data/docs."""
import argparse
from pathlib import Path
from llm import get_llm
from rag.loader import load_document
from rag.retriever import Retriever
from orchestrator import Orchestrator

def main():
    p = argparse.ArgumentParser()
    p.add_argument("question")
    p.add_argument("--docs", default="data/docs")
    p.add_argument("--out", default="reports/report.md")
    p.add_argument("--mock", action="store_true")
    args = p.parse_args()
    docs = [(f.name, load_document(f)) for f in Path(args.docs).glob("*")
            if f.suffix.lower() in {".pdf",".txt",".md"}]
    retriever = Retriever()
    retriever.index_documents(docs)
    result = Orchestrator(get_llm(args.mock), retriever).run(args.question)
    out = Path(args.out); out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(result["report"], encoding="utf-8")
    print(result["report"])

if __name__ == "__main__": main()
