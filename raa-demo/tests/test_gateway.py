"""Gateway protocol and FakeGateway behaviour (ref-raa-demo GOV-001 AUTH-068)."""

import json
import pathlib

import pytest

from ai.config import GatewayConfig
from ai.errors import GenerationError
from ai.gateway import FakeGateway
from ai.models import ModelResponse
from ai.uispec import build_request

ROOT = pathlib.Path(__file__).resolve().parents[1]


def test_fake_default_relabels_example_as_model():
    req = build_request("findings", GatewayConfig(provider="fake"))
    out = FakeGateway().generate(req)
    layout = json.loads(out.raw_text)
    assert layout["meta"] == {"view": "findings", "layout_source": "model"}
    assert out.metadata == {"gateway": "fake"}


def test_fake_does_not_mutate_the_request_example():
    req = build_request("overview", GatewayConfig(provider="fake"))
    FakeGateway().generate(req)
    assert req.example_layout["meta"]["layout_source"] == "fixture"


def test_fake_fixed_text_and_responder_and_recording():
    gw = FakeGateway("{}")
    req = build_request("overview", GatewayConfig(provider="fake"))
    assert gw.generate(req).raw_text == "{}"
    assert gw.requests == [req]
    gw2 = FakeGateway(lambda r: ModelResponse("x", {"n": 1}))
    assert gw2.generate(req).metadata == {"n": 1}


@pytest.mark.parametrize("category", ["provider_unavailable", "authentication_failed",
                                      "rate_limited", "timeout"])
def test_fake_can_raise_each_provider_category(category):
    req = build_request("overview", GatewayConfig(provider="fake"))
    with pytest.raises(GenerationError) as exc:
        FakeGateway(raise_category=category).generate(req)
    assert exc.value.category == category


SDK_MODULE = ROOT / "ai" / "anthropic_gateway.py"


def test_no_provider_sdk_is_imported_outside_the_vertex_gateway():
    # AUTH-069: only ai/anthropic_gateway.py may reference the SDK.
    sources = [p for d in ("ai", "api", "domain", "adapter") for p in (ROOT / d).rglob("*.py")]
    assert sources
    for path in sources:
        if path == SDK_MODULE:
            continue
        text = path.read_text(encoding="utf-8")
        for forbidden in ("import anthropic", "from anthropic", "import google", "from google",
                          "import vertexai", "from vertexai", "import openai", "import requests",
                          "import urllib.request", "import httpx"):
            assert forbidden not in text, f"{path.name} imports a provider or network client"


def test_vertex_gateway_imports_the_sdk_only_lazily():
    import ast

    tree = ast.parse(SDK_MODULE.read_text(encoding="utf-8"))
    top = [n for n in tree.body if isinstance(n, (ast.Import, ast.ImportFrom))]
    names = {a.name for n in top if isinstance(n, ast.Import) for a in n.names}
    names |= {n.module or "" for n in top if isinstance(n, ast.ImportFrom)}
    assert not any(m.split(".")[0] in {"anthropic", "google", "httpx", "httpx2", "requests"} for m in names)


def test_importing_the_app_does_not_load_the_sdk():
    import subprocess
    import sys

    code = ("import sys; sys.path.insert(0, r'%s'); import api.main, ai.gateway, ai.anthropic_gateway; "
            "print('anthropic' in sys.modules)") % ROOT
    out = subprocess.run([sys.executable, "-B", "-c", code], capture_output=True, text=True, timeout=60)
    assert out.returncode == 0 and out.stdout.strip() == "False"
