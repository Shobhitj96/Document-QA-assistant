from functools import lru_cache
from threading import Lock

from langchain_core.embeddings import Embeddings

from app.config import ROOT, Settings

_LOADING = Lock()


class LocalEmbeddings(Embeddings):
    """Text → vector, on this computer: free, no API key, documents never leave for this step.

    Claude's API has no embedding model, so search uses a small open model instead.
    It is downloaded once, on first use, into storage/models.
    """

    def __init__(self, model_name: str) -> None:
        self.model_name = model_name

    def _model(self):
        with _LOADING:  # two requests at once must not both load (or download) it
            return _load_model(self.model_name)

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        return [vector.tolist() for vector in self._model().passage_embed(texts)]

    def embed_query(self, text: str) -> list[float]:
        return next(iter(self._model().query_embed(text))).tolist()


@lru_cache
def _load_model(model_name: str):
    """Load the model once, and only when something is really embedded."""
    from fastembed import TextEmbedding

    return TextEmbedding(model_name=model_name, cache_dir=str(ROOT / "storage" / "models"))


def get_embeddings(settings: Settings) -> Embeddings:
    """The embedding model used everywhere in DocuMind (text → vector)."""
    return LocalEmbeddings(settings.embedding_model)
