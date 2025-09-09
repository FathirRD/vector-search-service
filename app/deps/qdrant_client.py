from qdrant_client import QdrantClient
from app.settings import settings

_qdrant = None

def get_qdrant() -> QdrantClient:
    """
    Singleton ringan untuk Qdrant client.
    Dipakai via Depends(get_qdrant).
    """
    global _qdrant
    if _qdrant is None:
        _qdrant = QdrantClient(
            url=settings.QDRANT_URL,
            api_key=settings.QDRANT_API_KEY or None,
            timeout=10.0,
        )
    return _qdrant
