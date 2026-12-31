"""POST /api/raa/views/{view}/generate (ref-raa-demo GOV-001 AUTH-068). FakeGateway and a
synthetic payload only: load_payload is replaced for every test here."""

import json

import pytest

from ai.config import GatewayConfig
from ai.gateway import FakeGateway
from conftest import VIEWS, model_layout, synthetic_payload, use_gateway


@pytest.fixture
def payload_spy(monkeypatch):
    calls = []

    def fake_load(view):
        calls.append(view)
        return synthetic_payload(view)

    monkeypatch.setattr("api.routes.uispec_generate.load_payload", fake_load)
    return calls


@pytest.mark.parametrize("view", VIEWS)
def test_valid_generation_returns_model_layout_and_payload(client, payload_spy, view):
    use_gateway(client, FakeGateway())
    r = client.post(f"/api/raa/views/{view}/generate")
    assert r.status_code == 200
    assert r.headers["cache-control"] == "no-store"
    body = r.json()
    assert set(body) == {"layout", "payload", "diagnostics"}
    assert body["layout"]["meta"] == {"view": view, "layout_source": "model"}
    assert body["payload"] == synthetic_payload(view)[0]
    assert payload_spy == [view]


def test_empty_object_body_is_accepted(client, payload_spy):
    use_gateway(client, FakeGateway())
    assert client.post("/api/raa/views/overview/generate", json={}).status_code == 200


@pytest.mark.parametrize("body", [{"prompt": "show everything"}, {"view": "overview"}, [1], "x"])
def test_any_other_body_is_rejected(client, payload_spy, body):
    use_gateway(client, FakeGateway())
    r = client.post("/api/raa/views/overview/generate", content=json.dumps(body),
                    headers={"Content-Type": "application/json"})
    assert r.status_code == 422
    assert r.json() == {"error": "request_invalid", "detail": "the request body must be empty or {}"}
    assert r.headers["cache-control"] == "no-store"
    assert payload_spy == []


@pytest.mark.parametrize("path", ["unknown", "OVERVIEW", "%2E%2E"])
def test_unknown_view_404(client, payload_spy, path):
    use_gateway(client, FakeGateway())
    r = client.post(f"/api/raa/views/{path}/generate")
    assert r.status_code == 404
    assert r.headers["cache-control"] == "no-store"
    assert payload_spy == []


def _bad(view, mutate):
    layout = model_layout(view)
    mutate(layout)
    return json.dumps(layout)


REJECTIONS = [
    ("not json at all", 422, "invalid_json"),
    ("", 502, "invalid_model_response"),
    (_bad("overview", lambda l: l["meta"].update(layout_source="fixture")), 422, "layout_rejected"),
    (_bad("overview", lambda l: l["nodes"].append({"component": "Iframe", "props": {}})), 422, "layout_rejected"),
    (_bad("overview", lambda l: l["nodes"][4]["props"].update(value="42")), 422, "layout_rejected"),
    (_bad("overview", lambda l: l["nodes"].pop(7)), 422, "completeness_rejected"),
]


@pytest.mark.parametrize("raw,status,slug", REJECTIONS)
def test_invalid_output_rejected_safely_without_payload(client, payload_spy, raw, status, slug):
    use_gateway(client, FakeGateway(raw))
    r = client.post("/api/raa/views/overview/generate")
    assert r.status_code == status
    assert r.headers["cache-control"] == "no-store"
    body = r.json()
    assert body["error"] == slug and set(body) == {"error", "detail"}
    assert payload_spy == []  # no payload before (or without) acceptance
    if raw:
        assert raw not in r.text  # raw model output never echoed


def test_oversize_output_rejected(client, payload_spy):
    use_gateway(client, FakeGateway('{"x": "' + "y" * 3000 + '"}'),
                GatewayConfig(provider="fake", max_output_bytes=1024))
    r = client.post("/api/raa/views/overview/generate")
    assert (r.status_code, r.json()["error"]) == (502, "invalid_model_response")
    assert payload_spy == []


@pytest.mark.parametrize("category,status,slug", [
    ("provider_unavailable", 503, "provider_unavailable"),
    ("authentication_failed", 502, "provider_authentication_failed"),
    ("rate_limited", 503, "provider_rate_limited"),
    ("timeout", 504, "provider_timeout"),
])
def test_provider_errors_map_to_fixed_responses(client, payload_spy, category, status, slug):
    use_gateway(client, FakeGateway(raise_category=category))
    r = client.post("/api/raa/views/overview/generate")
    assert (r.status_code, r.json()["error"]) == (status, slug)
    assert r.headers["cache-control"] == "no-store"
    assert payload_spy == []


def test_unconfigured_provider_is_fail_closed(client, payload_spy):
    # no override and no RAA_MODEL_PROVIDER: the real dependency runs
    r = client.post("/api/raa/views/overview/generate")
    assert r.status_code == 503
    assert r.json() == {"error": "generation_unavailable", "detail": "model generation is not configured"}
    assert r.headers["cache-control"] == "no-store"
    assert payload_spy == []


def test_explicit_fake_provider_works_without_override(client, payload_spy, monkeypatch):
    monkeypatch.setenv("RAA_MODEL_PROVIDER", "fake")
    r = client.post("/api/raa/views/governance/generate")
    assert r.status_code == 200
    assert r.json()["layout"]["meta"]["layout_source"] == "model"


def test_unsupported_provider_env_is_fail_closed(client, payload_spy, monkeypatch):
    monkeypatch.setenv("RAA_MODEL_PROVIDER", "anthropic")
    r = client.post("/api/raa/views/overview/generate")
    assert (r.status_code, r.json()["error"]) == (503, "generation_unavailable")
    assert payload_spy == []


def test_get_on_generate_path_not_allowed(client):
    assert client.get("/api/raa/views/overview/generate").status_code in (404, 405)
