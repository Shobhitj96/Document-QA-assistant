import pytest
from pydantic import ValidationError

from app.config import Settings
from app.providers.llm import get_llm


def test_defaults(settings):
    assert settings.app_name == "DocuMind"
    assert settings.llm_model == "claude-haiku-5-5"
    assert settings.llm_effort == "low"


def test_environment_variables_override_defaults(monkeypatch):
    monkeypatch.setenv("LLM_MODEL", "claude-sonnet-5-6")
    monkeypatch.setenv("LLM_EFFORT", "high")
    settings = Settings(_env_file=None)
    assert settings.llm_model == "claude-sonnet-5-6"
    assert settings.llm_effort == "high"


def test_bad_values_fail_early(monkeypatch):
    monkeypatch.setenv("LLM_EFFORT", "very hard")
    with pytest.raises(ValidationError):
        Settings(_env_file=None)


def test_api_key_is_hidden_when_printed(settings):
    assert "sk-test" not in str(settings)
    assert "sk-test" not in repr(settings.anthropic_api_key)


def test_get_llm_uses_settings(settings):
    llm = get_llm(settings)  # builds the client only; no API call is made
    assert llm.model == settings.llm_model
    assert llm.reasoning_effort == settings.llm_effort
