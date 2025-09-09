from fastapi import FastAPI, Depends
from qdrant_client import QdrantClient
from app.deps.qdrant_client import get_qdrant

app = FastAPI(title="Vector Search Service", version="0.1.0")

@app.get("/health")
def health(qdrant: QdrantClient = Depends(get_qdrant)):
    """
    Cek liveness FastAPI + konektivitas Qdrant.
    """
    qdrant_ok = False
    err = None
    try:
        # Panggilan ringan ke Qdrant; gagal bila Qdrant belum up.
        _ = qdrant.get_collections()
        qdrant_ok = True
    except Exception as e:
        err = str(e)[:200]

    return {
        "service": "ok",
        "qdrant": "ok" if qdrant_ok else f"error: {err}",
    }

@app.get("/")
def root():
    return {"name": "Vector Search Service", "docs": "/docs", "health": "/health"}
