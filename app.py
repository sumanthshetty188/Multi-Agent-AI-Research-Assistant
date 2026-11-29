from pathlib import Path
import streamlit as st
from config import CHUNK_SIZE, CHUNK_OVERLAP, UPLOAD_DIR
from llm import get_llm
from rag.loader import save_and_load_upload
from rag.retriever import Retriever
from orchestrator import Orchestrator
from database.history import init_db, save_report, get_reports, get_report

st.set_page_config(page_title="Multi-Agent AI Research Assistant", page_icon="🧠", layout="wide")
Path(UPLOAD_DIR).mkdir(parents=True, exist_ok=True)
init_db()
if "documents" not in st.session_state: st.session_state.documents = []
if "retriever" not in st.session_state: st.session_state.retriever = Retriever(CHUNK_SIZE, CHUNK_OVERLAP)
if "result" not in st.session_state: st.session_state.result = None

st.markdown("""
<style>
.block-container{padding-top:1.6rem;max-width:1200px}
[data-testid="stMetric"]{background:#1c2432;padding:14px;border-radius:12px}
.stButton>button{border-radius:9px;font-weight:600}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.title("🧠 Research AI")
    page = st.radio("NAVIGATION", ["Dashboard","Documents","AI Research","Agent Monitor","Research History","Settings"])
    st.divider()
    st.caption("LLM • RAG • Agentic AI")

if page == "Dashboard":
    st.title("Multi-Agent AI Research Assistant")
    st.write("Research across your uploaded documents and create reports with traceable source references.")
    a,b,c = st.columns(3)
    a.metric("Uploaded documents", len(st.session_state.documents))
    b.metric("AI agents", 4)
    c.metric("Saved reports", len(get_reports()))
    st.subheader("Four-agent workflow")
    cols = st.columns(4)
    for col, title, desc in zip(cols, ["1. Planner","2. Researcher","3. Critic","4. Writer"],
        ["Breaks the question into tasks","Retrieves relevant document chunks","Checks source coverage","Creates the final report"]):
        with col:
            st.markdown(f"### {title}")
            st.write(desc)
    st.info("Go to Documents and upload PDF, TXT or Markdown files to begin.")

elif page == "Documents":
    st.title("Document Management")
    uploads = st.file_uploader("Upload research documents", type=["pdf","txt","md"], accept_multiple_files=True)
    if st.button("Process documents", type="primary", disabled=not uploads):
        docs = []
        for file in uploads:
            try:
                text, safe_name = save_and_load_upload(file.name, file.getvalue())
                if text.strip():
                    docs.append((safe_name, text))
                    st.success(f"Read {safe_name}")
                else: st.warning(f"No readable text found in {safe_name}")
            except Exception as exc: st.error(f"{file.name}: {exc}")
        if docs:
            st.session_state.documents = docs
            n = st.session_state.retriever.index_documents(docs)
            st.success(f"Indexed {len(docs)} documents into {n} chunks.")
    if st.session_state.documents:
        st.subheader("Indexed files")
        for name, text in st.session_state.documents:
            st.write(f"📄 **{name}** — {len(text.split())} words")
        if st.button("Clear current index"):
            st.session_state.documents = []
            st.session_state.retriever = Retriever(CHUNK_SIZE, CHUNK_OVERLAP)
            st.session_state.result = None
            st.rerun()

elif page == "AI Research":
    st.title("AI Research Workspace")
    question = st.text_area("Research question", placeholder="Example: Explain the architecture, benefits and limitations of RAG.", height=110)
    mock = st.toggle("Offline mock mode (no API key required)", value=True)
    if st.button("🚀 Start research", type="primary", disabled=not question.strip()):
        if not st.session_state.documents:
            st.warning("Upload and process documents first.")
        else:
            try:
                with st.spinner("The four agents are working..."):
                    result = Orchestrator(get_llm(force_mock=mock), st.session_state.retriever).run(question.strip())
                    st.session_state.result = result
                    save_report(question.strip(), result["report"])
                st.success("Research workflow completed.")
            except Exception as exc: st.error(f"Could not complete research: {exc}")
    result = st.session_state.result
    if result:
        st.subheader("Planner Agent — research plan")
        for i, item in enumerate(result["plan"],1): st.write(f"{i}. {item}")
        st.subheader("Critic Agent — evidence review")
        st.metric("Evidence coverage (source presence)", f"{result['review']['score']:.0%}")
        st.caption("This is a source-presence indicator, not a factual accuracy score.")
        with st.expander("Researcher Agent — findings and retrieved citations", expanded=True):
            for item in result["findings"]:
                st.markdown(f"**{item['question']}**")
                st.write(item["answer"])
                for src in item["sources"]:
                    st.caption(f"[{src['number']}] {src['source']} — chunk {src['chunk_id']} — score {src['score']:.3f}")
        st.subheader("Writer Agent — final report")
        st.markdown(result["report"])
        st.download_button("Download Markdown report", result["report"], "research_report.md", "text/markdown")

elif page == "Agent Monitor":
    st.title("Agent Monitoring")
    if not st.session_state.result: st.info("Run a research task to see agent activity.")
    else:
        for step in st.session_state.result["trace"]:
            st.markdown(f"### ✅ {step['agent']} Agent")
            st.write(step["detail"])

elif page == "Research History":
    st.title("Research History")
    rows = get_reports()
    if not rows: st.info("No saved research reports yet.")
    for rid, question, created in rows:
        with st.expander(f"#{rid} — {question} ({created})"):
            record = get_report(rid)
            if record:
                st.markdown(record[1])
                st.download_button("Download report", record[1], f"research_{rid}.md", "text/markdown", key=f"dl{rid}")

elif page == "Settings":
    st.title("Settings")
    st.write("Optional Claude API configuration")
    st.code("ANTHROPIC_API_KEY=your_key_here\nCLAUDE_MODEL=claude-3-5-sonnet-latest")
    st.write(f"Chunk size: {CHUNK_SIZE} words")
    st.write(f"Chunk overlap: {CHUNK_OVERLAP} words")
    st.warning("Offline mock mode demonstrates the workflow but does not provide real LLM reasoning or external web research.")
