"""Payload and report isolation (ref-raa-demo GOV-001 AUTH-068, HRD-054 D-54-6).

The prompt builder and the acceptance pipeline must never call load_payload
and never open a validation report. Logging of prompts and responses is not
allowed: the generation modules import no logging and print nothing.
"""

import ast
import builtins
import io
import pathlib

import pytest

from ai.config import GatewayConfig
from ai.gateway import FakeGateway
from ai.uispec import generate_layout
from conftest import VIEWS

ROOT = pathlib.Path(__file__).resolve().parents[1]
GENERATION_MODULES = [ROOT / "ai" / n for n in ("__init__.py", "config.py", "errors.py", "gateway.py",
                                                  "models.py", "uispec.py")] + [
    ROOT / "domain" / "completeness.py", ROOT / "api" / "routes" / "uispec_generate.py"]


@pytest.fixture
def opened(monkeypatch):
    seen = []
    real_open, real_io_open, real_path_open = builtins.open, io.open, pathlib.Path.open

    def rec_open(file, *a, **k):
        seen.append(str(file))
        return real_open(file, *a, **k)

    def rec_path_open(self, *a, **k):
        seen.append(str(self))
        return real_path_open(self, *a, **k)

    monkeypatch.setattr(builtins, "open", rec_open)
    monkeypatch.setattr(io, "open", rec_open)
    monkeypatch.setattr(pathlib.Path, "open", rec_path_open)
    return seen


@pytest.fixture
def no_payload(monkeypatch):
    def forbidden(*_a, **_k):
        raise AssertionError("load_payload called during generation")

    monkeypatch.setattr("adapter.report_adapter.load_payload", forbidden)
    monkeypatch.setattr("api.routes.uispec_generate.load_payload", forbidden)


@pytest.mark.parametrize("view", VIEWS)
def test_generation_opens_only_the_view_fixture(view, opened, no_payload):
    generate_layout(view, FakeGateway(), GatewayConfig(provider="fake"))
    names = [pathlib.Path(p).as_posix() for p in opened]
    assert names, "the example fixture should be read"
    for p in names:
        assert p.endswith(f"fixtures/layouts/{view}.json"), "unexpected file opened during generation"
        assert "/validation/" not in p


def test_generation_modules_do_not_import_the_adapter_except_route_after_acceptance():
    for path in GENERATION_MODULES:
        tree = ast.parse(path.read_text(encoding="utf-8"))
        imported = {(n.module or "") for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)}
        imported |= {a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names}
        if path.name == "uispec_generate.py":
            continue  # the route calls load_payload only after acceptance (route tests)
        assert not any(m.startswith("adapter") for m in imported), path.name


def test_generation_modules_do_not_log_print_or_write():
    for path in GENERATION_MODULES:
        tree = ast.parse(path.read_text(encoding="utf-8"))
        imported = {a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names}
        imported |= {(n.module or "") for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)}
        assert "logging" not in imported, path.name
        calls = {n.func.id for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name)}
        assert "print" not in calls and "eval" not in calls and "exec" not in calls, path.name
        attrs = {n.func.attr for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)}
        assert not ({"write", "write_text", "write_bytes", "dump"} & attrs), path.name
