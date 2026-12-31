"""Claude + local embeddings, checked offline."""

import numpy as np
from fastembed import TextEmbedding
from langchain_core.messages import AIMessage
from langchain_core.output_parsers import StrOutputParser

from app.config import Settings
from app.providers import embeddings as module
from app.providers.embeddings import get_embeddings
from app.providers.llm import get_llm


def test_request_to_claude_has_no_temperature(settings):
    # NeMo Guardrails and RAGAS pass one with each call: it must not get through
    payload = get_llm(settings)._get_request_payload("hi", temperature=0.1)
    assert payload["model"] == "claude-haiku-5-5"
    assert "temperature" not in str(payload)


def test_thinking_blocks_never_reach_the_answer():
    reply = AIMessage(
        [{"type": "thinking", "thinking": "hmm", "signature": "x"},
         {"type": "text", "text": "chat"}]
    )
    assert StrOutputParser().invoke(reply) == "chat"


def test_embedding_model_name_is_supported(settings):
    assert settings.embedding_model in {m["model"] for m in TextEmbedding.list_supported_models()}


def test_embeddings_return_plain_lists(settings, monkeypatch):
    class Fake:
        def passage_embed(self, texts):
            return (np.ones(3, dtype=np.float32) for _ in texts)

        def query_embed(self, text):
            return iter([np.ones(3, dtype=np.float32)])

    monkeypatch.setattr(module, "_load_model", lambda name: Fake())
    embedder = get_embeddings(settings)
    assert embedder.embed_documents(["a", "b"]) == [[1.0] * 3] * 2
    assert embedder.embed_query("a") == [1.0] * 3


def test_blank_keys_in_env_mean_not_set(monkeypatch):
    # .env.example has `API_KEY=`: copied as it is, the API must not ask clients for a key
    monkeypatch.setenv("API_KEY", "")
    monkeypatch.setenv("ANTHROPIC_API_KEY", " ")
    settings = Settings(_env_file=None)
    assert settings.api_key is None and settings.anthropic_api_key is None
