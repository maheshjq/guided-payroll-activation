"""Regression of the fixture GET route (ref-raa-demo GOV-001 AUTH-068 T4; Gate 2 G2-A1 to A4).

This file uses the real deterministic adapter, as Gate 2 did. Assertions
compare hashes and booleans only, so a failure can never print a value.
"""

import hashlib
import json

import pytest

from adapter.report_adapter import load_payload
from conftest import VIEWS, fixture_layout


def _h(obj) -> str:
    return hashlib.sha256(json.dumps(obj, sort_keys=True).encode("utf-8")).hexdigest()


@pytest.mark.parametrize("view", VIEWS)
def test_get_view_unchanged(client, view):
    r = client.get(f"/api/raa/views/{view}")
    assert r.status_code == 200
    assert r.headers["content-type"].startswith("application/json")
    assert r.headers["cache-control"] == "no-store"
    body = r.json()
    assert sorted(body) == ["diagnostics", "layout", "payload"]
    assert body["layout"]["meta"]["layout_source"] == "fixture"
    layout_same = _h(body["layout"]) == _h(fixture_layout(view))
    assert layout_same, "served layout differs from fixture"
    expected, _ = load_payload(view)
    payload_same = _h(body["payload"]) == _h(json.loads(json.dumps(expected)))
    assert payload_same, "served payload differs from load_payload"


@pytest.mark.parametrize("path", ["unknown", "OVERVIEW", "%2E%2E", "..%5Cschemas"])
def test_get_unknown_views_404(client, path):
    r = client.get(f"/api/raa/views/{path}")
    assert r.status_code == 404
    assert r.json() == {"error": "not_found", "detail": "unknown view"}
    assert r.headers["cache-control"] == "no-store"


@pytest.mark.parametrize("view", VIEWS)
def test_post_to_get_route_not_allowed(client, view):
    assert client.post(f"/api/raa/views/{view}").status_code == 405
