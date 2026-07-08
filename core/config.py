from pathlib import Path

class Config:
    # Project Paths
    PROJECT_ROOT = Path(__file__).resolve().parent.parent
    UPLOAD_DIR = PROJECT_ROOT / "uploads"
    DATA_DIR = PROJECT_ROOT / "data"
    PROCESSED_DIR = DATA_DIR / "processed"
    CHUNKS_DIR = DATA_DIR / "chunks"
    VECTOR_STORE_DIR = PROJECT_ROOT / "vector_store"
    LOGS_DIR =  PROJECT_ROOT / "logs"
    
    # Chunk Settings
    CHUNK_SIZE = 1000
    CHUNK_OVERLAP = 200
    
    # Model Settings
    EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
    LLM_MODEL = "llama3"
    
    # Retrieval Setting
    TOP_K = 5 