import os
from dotenv import load_dotenv
load_dotenv()
CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", "120"))
CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", "30"))
TOP_K = int(os.getenv("TOP_K", "4"))
MAX_ITERATIONS = int(os.getenv("MAX_ITERATIONS", "2"))
MIN_SCORE = float(os.getenv("MIN_SCORE", "0.7"))
CLAUDE_MODEL = os.getenv("CLAUDE_MODEL", "claude-3-5-sonnet-latest")
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
UPLOAD_DIR = "data/uploads"
REPORT_DIR = "reports"
