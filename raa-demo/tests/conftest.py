"""Shared test setup for the RAA demonstration (ref-raa-demo GOV-001 AUTH-068).

SYNTHETIC DATA ONLY (ref-raa-demo CLAUDE.md §10 (d); HRD-054 D-54-4): no assurance value,
report text, project identifier, region, model identifier or
environment-specific value appears in these tests. No test makes a network
call; only FakeGateway is used.
"""

from __future__ import annotations

import copy
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

VIEWS = ("overview", "findings", "governance", "recommendations")


def fixture_layout(view: str) -> dict:
    with (ROOT / "fixtures" / "layouts" / f"{view}.json").open("r", encoding="utf-8") as fh:
        return json.load(fh)


def model_layout(view: str) -> dict:
    """A valid model-sourced layout: the fixture re-labelled as 'model'."""
    layout = copy.deepcopy(fixture_layout(view))
    layout["meta"]["layout_source"] = "model"
    return layout


def synthetic_payload(view: str) -> tuple[dict, list]:
    """Synthetic stand-in for load_payload: invented strings only."""
    from domain.validator import VIEW_BINDING_KEYS

    return {k: f"SYNTHETIC-{i}" for i, k in enumerate(sorted(VIEW_BINDING_KEYS[view]))}, []


@pytest.fixture(autouse=True)
def _no_provider_env(monkeypatch):
    """Tests never inherit a provider setting from the machine."""
    for name in ("RAA_MODEL_PROVIDER", "RAA_MODEL_TIMEOUT_SECONDS",
                 "RAA_MODEL_MAX_OUTPUT_TOKENS", "RAA_MODEL_MAX_OUTPUT_BYTES"):
        monkeypatch.delenv(name, raising=False)


@pytest.fixture
def client():
    from fastapi.testclient import TestClient

    from api.main import create_app

    app = create_app()
    with TestClient(app) as c:
        c.app_ref = app
        yield c


def use_gateway(client, gateway, config=None):
    """Inject a gateway into the generate route for one test."""
    from ai.config import GatewayConfig
    from api.routes import uispec_generate

    cfg = config or GatewayConfig(provider="fake")
    client.app_ref.dependency_overrides[uispec_generate._resolve_generation] = (
        lambda: uispec_generate._Generation(cfg, gateway)
    )
