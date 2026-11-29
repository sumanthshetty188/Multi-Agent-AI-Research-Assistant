# Multi-Agent AI Research Assistant Using LLM, RAG and Agentic AI

A starter implementation for an MCA project. It includes four cooperating agents:
Planner, Researcher, Critic and Writer; document ingestion; chunking; offline vector retrieval; report history; and a Streamlit interface.

## Requirements
- Windows 10/11
- Python 3.10 or newer
- VS Code

## Install on Windows PowerShell
```powershell
cd path\to\multi_agent_ai_research_assistant
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```

If PowerShell blocks activation, run:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## Run the web app
```powershell
streamlit run app.py
```
Open the local URL printed by Streamlit, usually http://localhost:8501.

## Use the application
1. Open **Documents** and upload searchable PDF, TXT or MD files.
2. Click **Process documents**.
3. Open **AI Research**, enter a question and click **Start research**.
4. Review the plan, evidence, source references and report.
5. Download the report as Markdown. Research history is stored in `data/history.db`.

## Optional Claude API
Add your key to `.env`:
```env
ANTHROPIC_API_KEY=your_actual_key
CLAUDE_MODEL=claude-3-5-sonnet-latest
```
Turn off Offline mock mode in the app to use Claude. API usage may incur charges. Never commit `.env` to GitHub.

## Run tests
```powershell
pytest -q
```

## Important implementation note
The included retriever uses stable hashed TF-IDF vectors with NumPy so it works offline without downloading an embedding model or requiring a vector database service. It demonstrates the RAG retrieval pipeline but is not a pretrained semantic embedding model or ChromaDB. The offline mock LLM is for testing and demonstration only; use a configured LLM for natural-language synthesis. The Critic's displayed score measures whether findings have retrieved sources, not factual accuracy. Source labels refer to actual uploaded filenames and chunk IDs.

## Current scope
- PDF/TXT/Markdown ingestion
- Text chunking with overlap
- NumPy vector similarity retrieval
- Planner, Researcher, Critic and Writer agents
- Bounded retry loop
- Markdown report export
- SQLite research history
- Offline mock mode and optional Claude API
- Basic automated tests

## Suggested future extensions
- Replace hashed TF-IDF with Sentence Transformers embeddings
- Add ChromaDB persistent storage
- Add web search with source URL capture
- Add PDF report export and user authentication
- Add more detailed evaluation metrics and human review
