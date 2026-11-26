import ctypes
import os
import sys
from pathlib import Path
from dotenv import load_dotenv


def _ensure_windows_msvc_runtime() -> None:
    """Garante que uma versão compatível do MSVCP140.dll do ambiente Python
    seja carregada antes das extensões nativas do ChromaDB no Windows,
    evitando crash 0xC0000005 em sistemas com runtime desatualizado."""
    if sys.platform != "win32":
        return

    candidates = [
        Path(sys.prefix) / "Lib" / "site-packages" / "chromadb" / "msvcp140.dll",
        Path(__file__).resolve().parent / ".venv" / "Lib" / "site-packages" / "chromadb" / "msvcp140.dll",
    ]

    for dll_path in candidates:
        if dll_path.exists():
            try:
                ctypes.CDLL(str(dll_path))
                break
            except OSError:
                continue


_ensure_windows_msvc_runtime()
load_dotenv()

BASE_DIR = Path(__file__).resolve().parent
CHROMA_DIR = BASE_DIR / "chroma_db"

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

MODELS = {
    "OpenAI": {
        "chat": "gpt-4.1-mini",
        "embedding": "text-embedding-3-small",
        "collection": "rag_openai_v1",
    },
    "Gemini": {
        "chat": "gemini-3.6-flash",
        "chat_fallbacks": [
            "gemini-3.5-flash",
            "gemini-3.1-flash-lite",
            "gemini-3.8-flash",
        ],
        "embedding": "gemini-embedding-001",
        "collection": "rag_gemini_001_v1",
    },
}

CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200
TOP_K = 4
