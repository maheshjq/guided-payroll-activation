"""Fail-closed configuration (ref-raa-demo GOV-001 AUTH-068). Synthetic values only."""

import pytest

from ai.config import GatewayConfig, load_config
from ai.errors import GenerationError
from ai.gateway import FakeGateway, create_gateway


def test_no_provider_means_disabled_and_no_gateway():
    cfg = load_config({})
    assert cfg.provider is None and cfg.enabled is False
    with pytest.raises(GenerationError) as exc:
        create_gateway(cfg)
    assert exc.value.category == "configuration_error"


def test_fake_provider_is_explicit():
    cfg = load_config({"RAA_MODEL_PROVIDER": "fake"})
    assert cfg.provider == "fake"
    assert isinstance(create_gateway(cfg), FakeGateway)


@pytest.mark.parametrize("value", ["anthropic", "live", "FAKE2", "openai", "gemini"])
def test_unsupported_provider_is_configuration_error(value):
    with pytest.raises(GenerationError) as exc:
        load_config({"RAA_MODEL_PROVIDER": value})
    assert exc.value.category == "configuration_error"


def test_defaults_and_bounds():
    cfg = load_config({"RAA_MODEL_PROVIDER": "fake"})
    assert (cfg.timeout_seconds, cfg.max_output_tokens, cfg.max_output_bytes) == (30.0, 2048, 16384)
    cfg = load_config({"RAA_MODEL_PROVIDER": "fake", "RAA_MODEL_TIMEOUT_SECONDS": "5",
                       "RAA_MODEL_MAX_OUTPUT_TOKENS": "512", "RAA_MODEL_MAX_OUTPUT_BYTES": "2048"})
    assert (cfg.timeout_seconds, cfg.max_output_tokens, cfg.max_output_bytes) == (5.0, 512, 2048)


@pytest.mark.parametrize("name,value", [
    ("RAA_MODEL_TIMEOUT_SECONDS", "0"), ("RAA_MODEL_TIMEOUT_SECONDS", "abc"),
    ("RAA_MODEL_MAX_OUTPUT_TOKENS", "999999"), ("RAA_MODEL_MAX_OUTPUT_BYTES", "-1"),
])
def test_out_of_range_limits_fail_closed(name, value):
    with pytest.raises(GenerationError) as exc:
        load_config({"RAA_MODEL_PROVIDER": "fake", name: value})
    assert exc.value.category == "configuration_error"


def test_repr_shows_only_provider_and_limits():
    text = repr(GatewayConfig(provider="fake"))
    assert text.startswith("GatewayConfig(provider='fake'")
    for forbidden in ("project", "region", "model_id", "credential", "token=", "key="):
        assert forbidden not in text.lower()


# --- vertex provider (AUTH-069). Synthetic, obviously-fake values only. ---

VERTEX_ENV = {"RAA_MODEL_PROVIDER": "vertex", "RAA_MODEL_ID": "synthetic-model-0",
              "RAA_GCP_PROJECT": "synthetic-proj-0", "RAA_GCP_REGION": "synthetic-region0"}


def test_vertex_requires_all_three_settings_with_no_default():
    cfg = load_config(VERTEX_ENV)
    assert (cfg.model_id, cfg.gcp_project, cfg.gcp_region) == (
        "synthetic-model-0", "synthetic-proj-0", "synthetic-region0")
    for missing in ("RAA_MODEL_ID", "RAA_GCP_PROJECT", "RAA_GCP_REGION"):
        env = {k: v for k, v in VERTEX_ENV.items() if k != missing}
        with pytest.raises(GenerationError) as exc:
            load_config(env)
        assert exc.value.category == "configuration_error"


@pytest.mark.parametrize("name,value", [
    ("RAA_MODEL_ID", "bad model id"), ("RAA_GCP_PROJECT", "UPPER"), ("RAA_GCP_PROJECT", "x"),
    ("RAA_GCP_REGION", "../etc"), ("RAA_MODEL_ID", ""),
])
def test_vertex_malformed_settings_fail_closed(name, value):
    with pytest.raises(GenerationError):
        load_config({**VERTEX_ENV, name: value})


def test_vertex_accepts_a_numeric_project_number():
    # AUTH-072 / PCR-040. Synthetic number only.
    cfg = load_config({**VERTEX_ENV, "RAA_GCP_PROJECT": "123456789012"})
    assert cfg.gcp_project == "123456789012"
    assert "123456789012" not in repr(cfg)


@pytest.mark.parametrize("value", ["12345", "123456789012345678901", "1234-5678", "12345678901a", " 123456789012x"])
def test_vertex_rejects_malformed_project_numbers(value):
    with pytest.raises(GenerationError) as exc:
        load_config({**VERTEX_ENV, "RAA_GCP_PROJECT": value})
    assert exc.value.category == "configuration_error"


def test_vertex_values_never_in_repr_or_error():
    cfg = load_config(VERTEX_ENV)
    assert "synthetic" not in repr(cfg)
    with pytest.raises(GenerationError) as exc:
        load_config({**VERTEX_ENV, "RAA_GCP_PROJECT": "UPPER"})
    assert "UPPER" not in str(exc.value.body())


def test_fake_provider_ignores_vertex_settings():
    cfg = load_config({**VERTEX_ENV, "RAA_MODEL_PROVIDER": "fake"})
    assert (cfg.model_id, cfg.gcp_project, cfg.gcp_region) == (None, None, None)


def test_config_module_reads_no_project_region_or_model_variables():
    import inspect

    import ai.config as module

    source = inspect.getsource(module).lower()
    for forbidden in ("google_cloud_project", "cloud_ml_region", "anthropic_api_key",
                      "application_credentials", "vertex_project"):
        assert forbidden not in source
