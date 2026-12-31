"""Request and response models for the model gateway.

Newly written under ref-raa-demo GOV-001 AUTH-068.

A ModelRequest carries ONLY the approved generation context (HRD-054 D-54-6):
the component vocabulary, the view's binding keys, the approved labels and
an optional fixture layout example. It has no field for an assurance
payload, report text, credentials or free-form user input.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Mapping, Optional


@dataclass(frozen=True)
class ComponentSpec:
    """What a component may carry: its data props (bindings only), its label
    props (approved labels only) and the binding keys it may use in this view."""

    name: str
    data_props: tuple[str, ...]
    label_props: tuple[str, ...]
    binding_keys: tuple[str, ...]


@dataclass(frozen=True)
class ModelRequest:
    view: str
    components: tuple[ComponentSpec, ...]
    view_binding_keys: tuple[str, ...]
    approved_labels: tuple[str, ...]
    example_layout: Optional[Mapping[str, Any]]
    prompt: str
    max_output_tokens: int
    timeout_seconds: float


@dataclass(frozen=True)
class ModelResponse:
    """Raw text returned by a gateway, plus safe metadata only.

    ``metadata`` may hold non-sensitive facts such as the gateway name or
    token counts. It never holds credentials, provider response bodies or
    prompt text.
    """

    raw_text: str
    metadata: Mapping[str, Any] = field(default_factory=dict)
