"""Claude via Vertex AI gateway (ref-raa-demo GOV-001 AUTH-069, Ph6). STUBBED CLIENT ONLY.

No test here makes a network call, reads a credential or uses a real model,
project or region: values are synthetic, and every socket connection attempt
during these tests fails the test.
"""

import socket
import types

import pytest

from ai.anthropic_gateway import AnthropicVertexGateway, _category_for
from ai.config import GatewayConfig
from ai.errors import GenerationError
from ai.gateway import create_gateway
from ai.uispec import build_request, generate_layout
from conftest import model_layout

CFG = GatewayConfig(provider="vertex", model_id="synthetic-model-0",
                    gcp_project="synthetic-proj-0", gcp_region="synthetic-region0")


_LOOPBACK = {"127.0.0.1", "::1", "localhost"}
ATTEMPTS: list = []


@pytest.fixture(autouse=True)
def _no_network(monkeypatch):
    """Refuse every non-loopback connection. Loopback stays allowed because the
    Windows event loop used by TestClient opens a local socket pair to itself."""
    real_connect, real_connect_ex = socket.socket.connect, socket.socket.connect_ex

    def _check(address):
        host = address[0] if isinstance(address, tuple) else address
        if host not in _LOOPBACK:
            ATTEMPTS.append(host)
            raise AssertionError("network connection attempted in an offline test")

    def connect(self, address):
        _check(address)
        return real_connect(self, address)

    def connect_ex(self, address):
        _check(address)
        return real_connect_ex(self, address)

    def create_connection(address, *a, **k):
        _check(address)
        raise AssertionError("create_connection is not expected in offline tests")

    monkeypatch.setattr(socket.socket, "connect", connect)
    monkeypatch.setattr(socket.socket, "connect_ex", connect_ex)
    monkeypatch.setattr(socket, "create_connection", create_connection)


def test_guard_refuses_external_connections():
    s = socket.socket()
    try:
        with pytest.raises(AssertionError):
            s.connect(("192.0.2.1", 443))  # TEST-NET-1, never routed
    finally:
        s.close()
    ATTEMPTS.clear()


class StubMessages:
    def __init__(self, result=None, exc=None):
        self.result, self.exc, self.calls = result, exc, []

    def create(self, **kwargs):
        self.calls.append(kwargs)
        if self.exc is not None:
            raise self.exc
        return self.result


def message(text=None, stop_reason="end_turn", blocks=None):
    content = blocks if blocks is not None else [types.SimpleNamespace(type="text", text=text)]
    return types.SimpleNamespace(content=content, stop_reason=stop_reason,
                                 usage=types.SimpleNamespace(input_tokens=11, output_tokens=7))


def gateway_with(messages, seen=None):
    def factory(cfg):
        if seen is not None:
            seen.append(cfg)
        return types.SimpleNamespace(messages=messages)

    return AnthropicVertexGateway(CFG, client_factory=factory)


def test_request_uses_config_model_and_only_the_built_prompt():
    msgs, seen = StubMessages(message("{}")), []
    gw = gateway_with(msgs, seen)
    req = build_request("overview", CFG)
    out = gw.generate(req)
    assert seen == [CFG]
    (call,) = msgs.calls
    assert call == {"model": "synthetic-model-0", "max_tokens": CFG.max_output_tokens,
                    "messages": [{"role": "user", "content": req.prompt}], "timeout": CFG.timeout_seconds}
    assert out.raw_text == "{}"
    assert out.metadata == {"gateway": "vertex", "stop_reason": "end_turn", "input_tokens": 11, "output_tokens": 7}


def test_valid_layout_through_the_full_pipeline():
    import json

    layout = generate_layout("findings", gateway_with(StubMessages(message(json.dumps(model_layout("findings"))))), CFG)
    assert layout["meta"] == {"view": "findings", "layout_source": "model"}


def test_invalid_model_layout_is_rejected_by_the_pipeline():
    import json

    bad = model_layout("overview")
    bad["nodes"][4]["props"]["value"] = "invented"
    with pytest.raises(GenerationError) as exc:
        generate_layout("overview", gateway_with(StubMessages(message(json.dumps(bad)))), CFG)
    assert exc.value.category == "layout_rejected"


@pytest.mark.parametrize("msg,detail", [
    (message("{}", stop_reason="max_tokens"), "[output_truncated] <response>"),
    (message(blocks=[]), "[no_text_content] <response>"),
    (message(blocks=[types.SimpleNamespace(type="tool_use", text=None)]), "[no_text_content] <response>"),
    (types.SimpleNamespace(content=None, stop_reason="end_turn", usage=None), "[no_text_content] <response>"),
])
def test_unusable_responses_are_invalid(msg, detail):
    with pytest.raises(GenerationError) as exc:
        gateway_with(StubMessages(msg)).generate(build_request("overview", CFG))
    assert exc.value.category == "invalid_response" and exc.value.details == (detail,)


def _exc(name, status=None, module="anthropic"):
    cls = type(name, (Exception,), {"__module__": module})
    e = cls("provider detail SECRET-SHOULD-NOT-LEAK")
    if status is not None:
        e.status_code = status
    return e


@pytest.mark.parametrize("exc,category", [
    (_exc("APITimeoutError"), "timeout"),
    (TimeoutError(), "timeout"),
    (_exc("AuthenticationError", 401), "authentication_failed"),
    (_exc("PermissionDeniedError", 403), "authentication_failed"),
    (_exc("DefaultCredentialsError", module="google.auth.exceptions"), "authentication_failed"),
    (_exc("RateLimitError", 429), "rate_limited"),
    (_exc("APIConnectionError"), "provider_unavailable"),
    (_exc("OverloadedError", 529), "provider_unavailable"),
    (_exc("APIStatusError", 503), "provider_unavailable"),
    (_exc("BadRequestError", 400), "provider_unavailable"),
    (_exc("RuntimeError"), "provider_unavailable"),
])
def test_errors_map_to_fixed_categories_without_detail(exc, category):
    with pytest.raises(GenerationError) as err:
        gateway_with(StubMessages(exc=exc)).generate(build_request("overview", CFG))
    assert err.value.category == category
    assert "SECRET" not in str(err.value.body()) and err.value.__cause__ is None


def test_real_sdk_exception_classes_map_as_expected():
    import anthropic

    assert _category_for(anthropic.APITimeoutError.__new__(anthropic.APITimeoutError)) == "timeout"
    for name, category in [("AuthenticationError", "authentication_failed"),
                           ("PermissionDeniedError", "authentication_failed"),
                           ("RateLimitError", "rate_limited"),
                           ("APIConnectionError", "provider_unavailable"),
                           ("InternalServerError", "provider_unavailable"),
                           ("BadRequestError", "invalid_response"),
                           ("NotFoundError", "invalid_response")]:
        cls = getattr(anthropic, name)
        assert _category_for(cls.__new__(cls)) == category, name


def test_incomplete_config_fails_closed_before_any_client():
    for cfg in (GatewayConfig(provider="vertex"), GatewayConfig(provider="fake"),
                GatewayConfig(provider="vertex", model_id="m", gcp_project="synthetic-proj-0")):
        with pytest.raises(GenerationError) as exc:
            AnthropicVertexGateway(cfg, client_factory=lambda c: pytest.fail("client built"))
        assert exc.value.category == "configuration_error"


def test_client_construction_failure_is_configuration_error():
    def boom(_):
        raise RuntimeError("SECRET-SHOULD-NOT-LEAK")

    with pytest.raises(GenerationError) as exc:
        AnthropicVertexGateway(CFG, client_factory=boom)
    assert exc.value.category == "configuration_error"


def test_default_factory_builds_the_sdk_client_offline_without_sending():
    # Constructing the real SDK client sends nothing; the socket guard proves it.
    gw = create_gateway(CFG)
    assert type(gw).__name__ == "AnthropicVertexGateway"
    assert type(gw._client).__name__ == "AnthropicVertex"
    assert gw._client.max_retries == 0
    assert "synthetic" not in repr(gw)


def test_route_with_vertex_provider_and_stub(client, monkeypatch):
    import json

    calls = []
    monkeypatch.setattr("api.routes.uispec_generate.load_payload",
                        lambda v: (calls.append(v), ({}, []))[1])
    from conftest import use_gateway

    use_gateway(client, gateway_with(StubMessages(message(json.dumps(model_layout("overview"))))), CFG)
    r = client.post("/api/raa/views/overview/generate")
    assert r.status_code == 200 and calls == ["overview"]
    use_gateway(client, gateway_with(StubMessages(exc=_exc("RateLimitError", 429))), CFG)
    r = client.post("/api/raa/views/overview/generate")
    assert (r.status_code, r.json()["error"]) == (503, "provider_rate_limited")
    assert "SECRET" not in r.text


def test_zz_no_external_connection_was_attempted_by_any_test_above():
    assert ATTEMPTS == []
