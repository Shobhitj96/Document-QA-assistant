from langchain_anthropic import ChatAnthropic

from app.config import Settings


class Claude(ChatAnthropic):
    """ChatAnthropic that never sends sampling settings.

    Current Claude models want temperature, top_p and top_k left out. Some libraries
    (NeMo Guardrails, RAGAS) add a temperature by themselves: it is dropped here.
    """

    def _get_request_payload(self, *args, **kwargs) -> dict:
        for name in ("temperature", "top_p", "top_k"):
            kwargs.pop(name, None)
        return super()._get_request_payload(*args, **kwargs)


def get_llm(settings: Settings, model: str | None = None) -> ChatAnthropic:
    """The chat model used everywhere in DocuMind (`model`: another one, e.g. VISION_MODEL)."""
    return Claude(
        model=model or settings.llm_model,
        api_key=settings.anthropic_api_key,
        max_retries=2,  # retry short network hiccups automatically
        # How much the model thinks before it writes: low = faster and cheaper
        reasoning_effort=settings.llm_effort,
        # Section 15: the longest answer it may write, thinking included. Claude needs a number
        max_tokens=settings.max_answer_tokens or DEFAULT_MAX_TOKENS,
    )


DEFAULT_MAX_TOKENS = 8000
