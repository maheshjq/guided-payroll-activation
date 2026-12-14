"""UISpec generation service: prompt context, strict parsing, acceptance (AUTH-068)."""

import json

import pytest

from ai.config import GatewayConfig
from ai.errors import GenerationError
from ai.gateway import FakeGateway
from ai.uispec import build_request, generate_layout, parse_response
from conftest import VIEWS, model_layout
from domain.validator import VIEW_BINDING_KEYS, _APPROVED_LABELS

CFG = GatewayConfig(provider="fake")


@pytest.mark.parametrize("view", VIEWS)
def test_request_holds_only_approved_context(view):
    req = build_request(view, CFG)
    assert set(req.view_binding_keys) == VIEW_BINDING_KEYS[view]
    assert set(req.approved_labels) == _APPROVED_LABELS
    for c in req.components:
        assert set(c.binding_keys) <= VIEW_BINDING_KEYS[view]
    # the example is the view's fixture: layout, labels and keys only
    assert req.example_layout["meta"] == {"view": view, "layout_source": "fixture"}
    for field in ("payload", "diagnostics", "report"):
        assert not hasattr(req, field)


@pytest.mark.parametrize("view", VIEWS)
def test_prompt_context_strings_come_only_from_the_contract(view):
    req = build_request(view, CFG)
    context = json.loads(req.prompt.split("Context (JSON):\n", 1)[1])
    assert set(context) == {"view", "components", "view_binding_keys", "approved_labels", "example_layout"}
    allowed = set(_APPROVED_LABELS) | VIEW_BINDING_KEYS[view] | {
        view, "raa-v0", "fixture", "task", "date", "status", "info", "strong", "$bind", "member",
    }

    def strings(v):
        if isinstance(v, str):
            yield v
        elif isinstance(v, dict):
            for k, x in v.items():
                yield from strings(x)
        elif isinstance(v, list):
            for x in v:
                yield from strings(x)

    example_strings = set(strings(context["example_layout"]))
    component_names = {c["name"] for c in context["components"]}
    prop_names = {p for c in context["components"] for p in c["data_props"] + c["label_props"]}
    leftovers = example_strings - allowed - component_names - prop_names
    assert leftovers == set()


def test_every_schema_prop_is_listed_with_required_flag_and_options():
    # AUTH-073: the prompt describes each component's full prop contract.
    from ai.uispec import schema_props
    from domain.validator import _SCHEMA

    listed = schema_props()
    defs = [d for d in _SCHEMA["$defs"].values() if "component" in d.get("properties", {})]
    assert len(listed) == len(defs) == 8
    for d in defs:
        name = d["properties"]["component"]["const"]
        props = d["properties"]["props"]
        got = {p["name"]: p for p in listed[name]}
        assert set(got) == set(props["properties"]), name
        for pname, spec in props["properties"].items():
            assert got[pname]["required"] == (pname in props.get("required", [])), (name, pname)
            assert got[pname]["kind"] != "unsupported", (name, pname)
            if "enum" in spec:
                assert got[pname] == {"name": pname, "required": got[pname]["required"],
                                      "kind": "fixed_options", "options": spec["enum"]}
    heading = {p["name"]: p for p in listed["Heading"]}
    assert heading["level"]["options"] == [1, 2, 3] and heading["level"]["required"] is True


@pytest.mark.parametrize("view", VIEWS)
def test_prompt_components_carry_their_props(view):
    req = build_request(view, CFG)
    context = json.loads(req.prompt.split("Context (JSON):\n", 1)[1])
    from ai.uispec import schema_props

    from ai.uispec import view_props

    for c in context["components"]:
        assert c["props"] == view_props(c["name"], bool(c["binding_keys"]))
        assert {p["name"] for p in c["props"]} == {p["name"] for p in schema_props()[c["name"]]}
    assert "Use only the props listed for a component; include every required prop." in req.prompt


# --- per-view props (AUTH-074) ---

@pytest.mark.parametrize("view", VIEWS)
def test_label_or_binding_becomes_label_only_without_keys(view):
    context = json.loads(build_request(view, CFG).prompt.split("Context (JSON):\n", 1)[1])
    for c in context["components"]:
        kinds = {p["kind"] for p in c["props"]}
        if not c["binding_keys"]:
            assert "approved_label_or_binding" not in kinds and "binding" not in {
                p["kind"] for p in c["props"] if p["required"]}, (view, c["name"])
    text = next(c for c in context["components"] if c["name"] == "Text")
    expected = "approved_label_or_binding" if view == "overview" else "approved_label"
    assert {p["name"]: p["kind"] for p in text["props"]}["text"] == expected


@pytest.mark.parametrize("view", VIEWS)
def test_unusable_components_are_left_out_of_request_and_prompt(view):
    from ai.uispec import schema_props

    req = build_request(view, CFG)
    context = json.loads(req.prompt.split("Context (JSON):\n", 1)[1])
    names = [c.name for c in req.components]
    assert names == [c["name"] for c in context["components"]]
    for name, props in schema_props().items():
        needs_binding = any(p["required"] and p["kind"] == "binding" for p in props)
        has_keys = any(c.name == name and c.binding_keys for c in req.components)
        if needs_binding and name not in names:
            assert not has_keys
        if name in names and needs_binding:
            assert next(c for c in req.components if c.name == name).binding_keys, (view, name)


@pytest.mark.parametrize("view", VIEWS)
def test_fixture_uses_only_components_left_in_the_prompt(view):
    from conftest import fixture_layout

    names = {c.name for c in build_request(view, CFG).components}
    used = {n["component"] for n in fixture_layout(view)["nodes"]}
    assert used <= names, used - names


@pytest.mark.parametrize("view", VIEWS)
def test_every_component_left_can_be_used_validly(view):
    """Build a minimal valid node for each kept component and validate it alone
    inside the view's fixture (appending must keep the layout schema-valid)."""
    import copy

    from conftest import fixture_layout
    from domain.validator import validate

    req = build_request(view, CFG)
    for c in req.components:
        props = {}
        for p in [x for x in json.loads(req.prompt.split("Context (JSON):\n", 1)[1])["components"]
                  if x["name"] == c.name][0]["props"]:
            if not p["required"]:
                continue
            if p["kind"] in ("approved_label", "approved_label_or_binding"):
                props[p["name"]] = sorted(_APPROVED_LABELS)[0]
            elif p["kind"] == "fixed_options":
                props[p["name"]] = p["options"][0]
            elif p["kind"] == "binding":
                key = c.binding_keys[0]
                props[p["name"]] = {"$bind": key}
        layout = copy.deepcopy(fixture_layout(view))
        layout["nodes"] = layout["nodes"][:1] + [{"component": c.name, "props": props}]
        result = validate(layout, view)
        assert result.valid, (view, c.name, [(e.rule, e.path) for e in result.errors])


def test_prompt_is_deterministic():
    assert build_request("overview", CFG).prompt == build_request("overview", CFG).prompt


@pytest.mark.parametrize("raw,category", [
    ("", "invalid_response"),
    ("   ", "invalid_response"),
    (None, "invalid_response"),
    ("not json", "invalid_json"),
    ('```json\n{"a": 1}\n```', "invalid_json"),
    ('{"a": 1} trailing', "invalid_json"),
    ('{"a": 1, "a": 2}', "invalid_json"),
    ('{"a": NaN}', "invalid_json"),
    ("[1, 2]", "invalid_json"),
])
def test_strict_parse_rejects_without_repair(raw, category):
    with pytest.raises(GenerationError) as exc:
        parse_response(raw, 16384)
    assert exc.value.category == category


def test_oversize_response_rejected_before_parsing():
    with pytest.raises(GenerationError) as exc:
        parse_response('{"pad": "' + "x" * 5000 + '"}', 1024)
    assert exc.value.category == "invalid_response"
    assert exc.value.details == ("[response_size_limit] <response>",)


@pytest.mark.parametrize("view", VIEWS)
def test_valid_model_layout_is_accepted(view):
    layout = generate_layout(view, FakeGateway(), CFG)
    assert layout["meta"] == {"view": view, "layout_source": "model"}


def _gw(layout):
    return FakeGateway(json.dumps(layout))


def test_fixture_source_from_model_is_rejected():
    layout = model_layout("overview")
    layout["meta"]["layout_source"] = "fixture"
    with pytest.raises(GenerationError) as exc:
        generate_layout("overview", _gw(layout), CFG)
    assert exc.value.category == "layout_rejected"
    assert "[layout_source_mismatch] meta.layout_source" in exc.value.details


def test_wrong_view_rejected():
    with pytest.raises(GenerationError) as exc:
        generate_layout("findings", _gw(model_layout("overview")), CFG)
    assert exc.value.category == "layout_rejected"


def test_unsupported_component_rejected():
    layout = model_layout("overview")
    layout["nodes"].append({"component": "Script", "props": {"text": "Overview"}})
    with pytest.raises(GenerationError) as exc:
        generate_layout("overview", _gw(layout), CFG)
    assert exc.value.category == "layout_rejected"


def test_unexpected_top_level_field_rejected():
    layout = model_layout("overview")
    layout["html"] = "<b>x</b>"
    with pytest.raises(GenerationError) as exc:
        generate_layout("overview", _gw(layout), CFG)
    assert exc.value.category == "layout_rejected"


def test_invented_literal_value_rejected():
    layout = model_layout("overview")
    layout["nodes"][4]["props"]["value"] = "99%"
    with pytest.raises(GenerationError) as exc:
        generate_layout("overview", _gw(layout), CFG)
    assert exc.value.category == "layout_rejected"


def test_unapproved_label_rejected():
    layout = model_layout("overview")
    layout["nodes"][4]["props"]["label"] = "All checks passed"
    with pytest.raises(GenerationError) as exc:
        generate_layout("overview", _gw(layout), CFG)
    assert exc.value.category == "layout_rejected"


def test_key_from_another_view_rejected():
    layout = model_layout("overview")
    layout["nodes"][4]["props"]["value"] = {"$bind": "findings.test_cases"}
    with pytest.raises(GenerationError) as exc:
        generate_layout("overview", _gw(layout), CFG)
    assert exc.value.category == "layout_rejected"


def test_missing_mandatory_binding_rejected_by_completeness():
    layout = model_layout("overview")
    layout["nodes"] = [n for n in layout["nodes"]
                       if n.get("props", {}).get("value") != {"$bind": "overview.operating_mode"}]
    with pytest.raises(GenerationError) as exc:
        generate_layout("overview", _gw(layout), CFG)
    assert exc.value.category == "completeness_rejected"
    assert exc.value.details == ("[mandatory_binding_missing] overview.operating_mode",)


@pytest.mark.parametrize("category", ["provider_unavailable", "authentication_failed",
                                      "rate_limited", "timeout"])
def test_provider_errors_pass_through_as_safe_categories(category):
    with pytest.raises(GenerationError) as exc:
        generate_layout("overview", FakeGateway(raise_category=category), CFG)
    assert exc.value.category == category


def test_unexpected_gateway_exception_is_masked():
    def boom(_):
        raise RuntimeError("internal provider detail SECRET-SHOULD-NOT-LEAK")

    with pytest.raises(GenerationError) as exc:
        generate_layout("overview", FakeGateway(boom), CFG)
    assert exc.value.category == "provider_unavailable"
    assert "SECRET" not in str(exc.value.body())


def test_gateway_timeout_error_maps_to_timeout():
    def slow(_):
        raise TimeoutError()

    with pytest.raises(GenerationError) as exc:
        generate_layout("overview", FakeGateway(slow), CFG)
    assert exc.value.category == "timeout"
