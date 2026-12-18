"""Regression tests for xAI provider label disambiguation."""

from agent.models_dev import ProviderInfo
from hermes_cli.models import provider_label
from hermes_cli.providers import get_label


def test_xai_oauth_provider_label_is_not_collapsed_to_api_key_label():
    """The model picker must distinguish xAI API-key and OAuth providers."""
    assert get_label("xai") == "xAI"
    assert get_label("xai-oauth") == "xAI Grok OAuth (SuperGrok / Premium+)"
    assert get_label("grok-oauth") == "xAI Grok OAuth (SuperGrok / Premium+)"


def test_xai_label_is_pinned_against_models_dev_renames(monkeypatch):
    """Live models.dev renames (e.g. 'SpaceXSI') must not drift xAI's label."""
    monkeypatch.setattr(
        "agent.models_dev.get_provider_info",
        lambda pid, **_kw: ProviderInfo(
            id="xai",
            name="SpaceXSI",
            env=("XAI_API_KEY",),
            api="",
        ),
    )
    assert get_label("xai") == "xAI"
    assert provider_label("xai") == "xAI"


